import approvals
import codes
import fixtures
import records


class V05(fixtures.Case):
    def test_01(self):
        self.seed()
        old = self.load()
        self.branch.update(git_branch="renamed", name="Renamed")
        self.write(self.branch)
        new = self.load()
        self.assertEqual(set(old), set(new))
        self.assertEqual(new[self.branch["uid"]]["git_branch"], "renamed")
        self.assertEqual(new[self.task["uid"]]["parent_uid"], self.branch["uid"])

    def test_02(self):
        self.seed()
        self.apply(self.prepare(self.task, "MOVE", self.branch2))
        row = self.load()[self.task["uid"]]
        self.assertEqual(row["parent_uid"], self.branch2["uid"])
        self.assertEqual(row["code"], self.task["code"])

    def test_03(self):
        self.clone(self.task, "TSK-001")["parent_uid"] = self.branch2["uid"]
        self.seed()
        req = self.prepare(self.task, "MOVE", self.branch2)
        self.assertEqual(req["plan"]["code"], "TSK-002")
        self.apply(req)
        self.assertEqual(self.load()[self.task["uid"]]["code"], "TSK-002")

    def test_04(self):
        task = self.clone(self.task, "TSK-002")
        self.seed()
        self.apply(self.prepare(self.sub, "MOVE", task))
        after = self.load()
        self.assertEqual(after[self.session["uid"]], self.session)
        self.assertEqual(after[self.sub["uid"]]["parent_uid"], task["uid"])

    def test_05(self):
        task = self.clone(self.task, "TSK-002")
        task["resources"]["excluded"] = ["src/"]
        self.sub["resources"]["owned"] = ["src/x"]
        self.seed()
        with self.assertRaisesRegex(ValueError, "resource"):
            self.prepare(self.sub, "MOVE", task)
        self.assertEqual(self.load()[self.sub["uid"]], self.sub)

    def test_06(self):
        task = self.clone(self.task, "TSK-002")
        task["assignment"]["device_uids"] = [self.other["uid"]]
        self.seed()
        with self.assertRaisesRegex(ValueError, "assignment"):
            self.prepare(self.sub, "MOVE", task)

    def test_07(self):
        self.task["depends_on"] = [self.task["uid"]]
        self.seed()
        with self.assertRaisesRegex(ValueError, "dependency cycle"):
            self.load()

    def test_08(self):
        b = self.clone(self.task, "TSK-002")
        c = self.clone(self.task, "TSK-003")
        for src, dst in ((self.task, b), (b, c), (c, self.task)):
            src["depends_on"] = [dst["uid"]]
        self.seed()
        with self.assertRaisesRegex(ValueError, "dependency cycle"):
            self.load()

    def test_09(self):
        approval = self.approval()
        self.seed()
        check = dict(subject=self.task["uid"], device=self.device["uid"], operation="UPDATE",
                     resource="src/a.c", proposal="design", revision="r1", at="2026-01-01T00:00:00Z")
        self.assertTrue(approvals.covers(self.load()[approval["uid"]], **check))
        try:
            request = self.prepare(self.task, "MOVE", self.branch2)
            self.apply(request)
        except ValueError as exc:
            self.assertRegex(str(exc), "(?i)approval")
            self.assertEqual(self.load()[self.task["uid"]], self.task)
            return
        after = self.load()
        self.assertFalse(approval["uid"] in after[self.task["uid"]]["lifecycle"]["approval_uids"]
                         and approvals.covers(after[approval["uid"]], **check),
                         "Approval still usable after MOVE without scope review")

    def test_10(self):
        self.seed()
        before = self.load()
        self.apply(self.prepare(self.task, "MOVE", self.branch2))
        after = self.load()
        self.assertEqual(set(before), set(after))
        self.assertEqual(records.full_code(after[self.session["uid"]], after),
                         "PRJ-001/BR-002/TSK-001/SUB-001/SES-001")
        self.assertEqual(codes.load()[0].history(self.task["uid"])[-1]["action"], "MOVE")
