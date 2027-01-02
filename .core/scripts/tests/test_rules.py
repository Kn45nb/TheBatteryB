"""Regression tests using in-memory Platform and Project documents."""
from pathlib import Path
import sys
import unittest
from copy import deepcopy

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import rules

def core_ids():
    directory = rules.ROOT / ".core/rules"
    return {r["key"]: r["uid"] for path in directory.glob("*/RULES.yaml")
            for r in rules.read(path)["rules"]}


IDS = core_ids()
QA = IDS["workflow.qa_interval"]
READ = IDS["access.automatic_read_classes"]
SECRET = IDS["security.protect_secrets"]
NAME = IDS["coding.naming"]
CHECKS = IDS["coding.checks"]


def proposal(owner, uid, value, **extra):
    return owner, owner + "/RULES.yaml", {
        "schema_version": rules.SCHEMA_VERSION,
        "rules": [{"target_uid": uid, "value": value, **extra}],
    }


class Policy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        core = rules.ROOT / ".core"
        cls.schema = rules.read(core / "schemas/RULES.schema.json")
        cls.registries = {}
        cls.base = rules.documents("Core", core / "rules", cls.registries, True)

    def run_layers(self, peers=(), project=()):
        return rules.resolve(self.schema, [self.base, peers, project], self.registries)

    def test_schema_independent_of_core(self):
        self.assertEqual(self.schema["properties"]["schema_version"]["const"], "0.4.0")
        self.assertEqual(rules.SCHEMA_VERSION, "0.4.0")
        self.assertEqual((rules.ROOT / ".core/VERSION").read_text().strip(), rules.CORE_VERSION)

    def test_lifecycle_policy(self):
        import lifecycle
        report = self.run_layers()
        values = lifecycle.settings(report)
        self.assertIn("BLOCKED", values["workflow.status_values"])
        uid = next(k for k, r in report["effective"].items()
                   if r["key"] == "permissions.require_valid_approval")
        self.assertTrue(self.run_layers([], [proposal("Project", uid, False)])["errors"])

    def test_core(self):
        report = self.run_layers()
        self.assertFalse(report["errors"])
        self.assertEqual(report["effective"][QA]["value"], 10)
        self.assertEqual(len(self.base), 6)

    def test_v02_locked_and_restricted(self):
        for key, value, policy in [(SECRET, False, "LOCKED"), (READ, ["external"], "RESTRICT_ONLY")]:
            with self.subTest(key=key):
                result = self.run_layers([], [proposal("Project", key, value)])
                self.assertNotIn(key, result["effective"])
                self.assertIn(QA, result["effective"])
                for text in [policy, ".core/rules/", "Project/", key]:
                    self.assertIn(text, result["errors"][0])

    def test_no_reopening(self):
        result = self.run_layers([proposal("A", READ, [])],
                                 [proposal("Project", READ, ["ordinary_related_in_scope"])])
        self.assertNotIn(READ, result["effective"])

    def test_v03_conflict(self):
        peers = [proposal("A", NAME, "camel"), proposal("B", NAME, "snake")]
        project = [proposal("Project", NAME, "other")]
        result = self.run_layers(peers, project)
        self.assertEqual(result, self.run_layers(peers[::-1], project))
        self.assertNotIn(NAME, result["effective"])
        for text in ["A/", "B/", "camel", "snake", NAME]:
            self.assertIn(text, result["errors"][0])

    def test_set_merge(self):
        old = self.run_layers()["effective"][CHECKS]["value"]
        peers = [proposal(k, CHECKS, old + [k]) for k in ("A", "B")]
        result = self.run_layers(peers)
        self.assertEqual(result, self.run_layers(peers[::-1]))
        self.assertEqual(result["effective"][CHECKS]["value"], sorted(old + ["A", "B"]))
        self.assertNotIn(CHECKS, self.run_layers([proposal("A", CHECKS, [])])["effective"])

    def test_precedence(self):
        result = self.run_layers([proposal("A", QA, 5)], [proposal("Project", QA, 12)])
        rule = result["effective"][QA]
        self.assertEqual(rule["value"], 12)
        self.assertEqual(rule["sources"][1:], ["A/RULES.yaml", "Project/RULES.yaml"])

    def test_invalid_parameter(self):
        for v in (True, 0, -1, 2.5, None, "10", ["x", "x"]):
            with self.subTest(v=v):
                try:
                    result = self.run_layers([proposal("A", QA, v)])
                except ValueError:
                    continue
                self.assertNotIn(QA, result["effective"])

    def test_policy_injection(self):
        with self.assertRaises(ValueError):
            self.run_layers([proposal("A", SECRET, False, policy="OVERRIDABLE")])

    def test_unknown(self):
        self.assertTrue(self.run_layers([proposal("A", rules.identity.generate(), True)])["errors"])

    def test_duplicate(self):
        row = proposal("A", QA, 1)
        with self.assertRaises(ValueError):
            self.run_layers([row, row])
        with self.assertRaises(ValueError):
            rules.unique([("value", 1), ("value", 2)])

    def test_redeclaration(self):
        row = self.base[0][2]["rules"][0]
        doc = {"schema_version": rules.SCHEMA_VERSION, "rules": [row]}
        with self.assertRaises(ValueError):
            self.run_layers([("A", "A/RULES.yaml", doc)])

    def test_legacy_reference_rejected(self):
        doc = {"schema_version": rules.SCHEMA_VERSION,
               "rules": [{"target": "workflow.qa_interval", "value": 8}]}
        with self.assertRaisesRegex(ValueError, "target_uid"):
            self.run_layers([], [("Project", "old", doc)])

    def test_rename_and_regroup(self):
        base, regs = deepcopy((self.base, self.registries))
        source = next(doc for _, _, doc in base if any(r["uid"] == QA for r in doc["rules"]))
        row = next(r for r in source["rules"] if r["uid"] == QA)
        source["rules"].remove(row)
        base[0][2]["rules"].append(row)
        row.update(key="other.interval", code="RUL-1000")
        reg = regs["Core"]
        reg["last_number"] = 1000
        next(r for r in reg["allocations"] if r["uid"] == QA)["code"] = row["code"]
        result = rules.resolve(self.schema, [base, [], [proposal("Project", QA, 7)]], regs)
        self.assertEqual(result["effective"][QA]["value"], 7)
        self.assertEqual(result["effective"][QA]["key"], "other.interval")

    def test_scoped_lookup(self):
        regs = deepcopy(self.registries)
        scope, uid = rules.identity.generate(), rules.identity.generate()
        regs["A"] = {"schema_version": rules.SCHEMA_VERSION, "uid": scope, "last_number": 1,
                     "allocations": [{"uid": uid, "code": "RUL-001"}]}
        row = dict(self.base[0][2]["rules"][0], uid=uid, code="RUL-001", key="custom.flag")
        doc = {"schema_version": rules.SCHEMA_VERSION, "rules": [row]}
        result = rules.resolve(self.schema, [self.base, [("A", "A/rules", doc)],
                               [proposal("Project", uid, row["value"])]], regs)
        self.assertFalse(result["errors"])
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            rules.select(result, "code", "RUL-001")
        self.assertEqual(list(rules.select(result, "code", "RUL-001", scope)), [uid])
        self.assertEqual(list(rules.select(result, "key", "custom.flag")), [uid])
        self.assertEqual(list(rules.select(result, "uid", uid)), [uid])

    def test_registry_mismatch(self):
        regs = deepcopy(self.registries)
        regs["Core"]["allocations"][0]["code"] = "RUL-999"
        with self.assertRaises(ValueError):
            rules.resolve(self.schema, [self.base], regs)

    def test_invalid_uid(self):
        with self.assertRaises(ValueError):
            self.run_layers([proposal("A", "RUL-011", 8)])

    def test_path(self):
        with self.assertRaises(ValueError):
            rules.load(["../bad"])


    def test_cannot_weaken_historical_guard(self):
        report = rules.load([])
        row = next(r for r in report["effective"].values() if r["code"] == "RUL-030")
        row["value"] = False
        with self.assertRaises(ValueError):
            rules.profile_guards(report)

    def test_document_guards(self):
        report = rules.load([])
        self.assertIn("id", rules.document_requirements(report))
        next(r for r in report["effective"].values() if r["code"] == "RUL-032")["value"] = False
        with self.assertRaises(ValueError):
            rules.document_requirements(report)


    def test_context_guards(self):
        report = rules.load([])
        rules.context_guards(report)
        next(r for r in report["effective"].values() if r["code"] == "RUL-035")["value"] = False
        with self.assertRaises(ValueError):
            rules.context_guards(report)


if __name__ == "__main__":
    unittest.main()
