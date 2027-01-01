from unittest.mock import patch
import codes
import conflicts
import fixtures
import rules


class V04(fixtures.Case):
    def test_01(self):
        a, b = self.collide()
        issue, = conflicts.diagnose(codes.load()[0])
        self.assertEqual(set(issue["uids"]), {a["uid"], b["uid"]})
        with self.assertRaisesRegex(ValueError, "duplicate scoped"):
            self.load()

    def test_02(self):
        a, b = self.collide()
        issue, = conflicts.diagnose(codes.load()[0])
        self.assertEqual(issue["keep"], min(a["uid"], b["uid"]))
        self.assertEqual(list(issue["proposals"].values()), ["TSK-003"])

    def test_03(self):
        a, b = self.collide(("provisional", "confirmed"))
        issue, = conflicts.diagnose(codes.load()[0])
        self.assertEqual(issue["keep"], b["uid"])
        self.assertIn(a["uid"], issue["proposals"])

    def test_04(self):
        a, b = self.collide(("confirmed", "confirmed"))
        issue, = conflicts.diagnose(codes.load()[0])
        self.assertTrue(issue["manual"])
        with self.assertRaisesRegex(ValueError, "resolve conflicts"):
            self.prepare(b, "RENUMBER")

    def test_05(self):
        copies = []
        for side in ("Device-A", "Device-B"):
            self.task["name"] = side
            self.seed(side)
            with fixtures.checkout(self.folder(side)):
                copies.append(self.load()[self.task["uid"]])
        issue, = conflicts.compare(copies)
        self.assertEqual(issue["kind"], "UPDATE_CONFLICT")
        self.assertEqual(issue["versions"], copies)
        self.assertTrue(issue["manual"])

    def test_06(self):
        a, b = self.collide(("provisional", "confirmed"))
        child = self.clone(self.sub, "SUB-001")
        child["parent_uid"] = a["uid"]
        self.write(child)
        self.apply(self.prepare(a, "RENUMBER"))
        index = self.load()
        self.assertEqual(index[a["uid"]]["code"], "TSK-003")
        self.assertEqual(index[b["uid"]]["code"], "TSK-002")
        self.assertEqual(index[child["uid"]]["parent_uid"], a["uid"])
        self.assertEqual(codes.load()[0].history(a["uid"])[-1]["retained_uid"], b["uid"])

    def test_07(self):
        self.seed()
        request = self.prepare(self.task, "RENUMBER")
        self.task["name"] = "edited after approval"
        self.write(self.task)
        with self.assertRaisesRegex(ValueError, "stale"):
            self.apply(request)
        self.assertEqual(self.load()[self.task["uid"]], self.task)

    def test_08(self):
        self.seed()
        request = self.prepare(self.task, "RENUMBER")
        with patch.object(codes.os, "replace", side_effect=OSError("simulated interruption")):
            with self.assertRaisesRegex(OSError, "simulated interruption"):
                self.apply(request)
        with self.assertRaisesRegex(ValueError, "partial update"):
            self.load()
        path = codes.record_path(self.task)
        self.assertEqual(rules.read(path), self.task)
        # Operator-reviewed recovery in this fixture only. Preserve the committed event.
        event = rules.read(codes.log.DIRECTORY / (request["event_uid"] + ".yaml"))
        fixtures.save(path, dict(self.task, code=event["code"], updated_at=event["created_at"]))
        self.assertEqual(self.load()[self.task["uid"]]["code"], "TSK-002")

    def test_09(self):
        self.seed()
        self.apply(self.prepare(self.task, "RENUMBER"))
        h = codes.load()[0]
        self.assertEqual(h.next_code("TASK", self.branch["uid"]), "TSK-003")
        self.assertEqual(h.history("TSK-001")[-1]["code"], "TSK-002")

    def test_10(self):
        self.collide()
        h = codes.load()[0]
        one = conflicts.compare(h.index.values(), h.events)
        two = conflicts.compare(reversed(list(h.index.values())), h.events[::-1])
        self.assertEqual(one, two)
        self.assertTrue(one[0]["proposals"])
