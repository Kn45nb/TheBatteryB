"""Regression tests using in-memory Platform and Project documents."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import rules

QA = "workflow.qa_interval"
READ = "access.automatic_read_classes"
SECRET = "security.protect_secrets"
NAME = "coding.naming"
CHECKS = "coding.checks"


def proposal(owner, code, value, **extra):
    return owner, owner + "/RULES.yaml", {
        "schema_version": rules.VERSION,
        "rules": [{"target": code, "value": value, **extra}],
    }


class Policy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        core = rules.ROOT / ".core"
        cls.schema = rules.read(core / "schemas/RULES.schema.json")
        cls.base = rules.documents("Core", core / "rules", True)

    def run_layers(self, peers=(), project=()):
        return rules.resolve(self.schema, [self.base, peers, project])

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
        self.assertTrue(self.run_layers([proposal("A", "missing.rule", True)])["errors"])

    def test_duplicate(self):
        row = proposal("A", QA, 1)
        with self.assertRaises(ValueError):
            self.run_layers([row, row])
        with self.assertRaises(ValueError):
            rules.unique([("value", 1), ("value", 2)])

    def test_redeclaration(self):
        entry = self.base[0][2]["rules"][0]
        doc = {"schema_version": rules.VERSION, "rules": [entry]}
        result = self.run_layers([("A", "A/RULES.yaml", doc)])
        self.assertNotIn(entry["code"], result["effective"])

    def test_path(self):
        with self.assertRaises(ValueError):
            rules.load(["../bad"])


if __name__ == "__main__":
    unittest.main()
