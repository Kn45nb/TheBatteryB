from test_codes import Fixture
import identity
import records
from test_approvals import sample


class Move(Fixture):
    def test_task_with_collision(self):
        branch = self.clone(self.branch, "BR-002")
        self.clone(self.task, "TSK-001")["parent_uid"] = branch["uid"]
        h = self.history()
        req = self.prepare(h, self.task, "MOVE", branch["uid"])
        self.assertEqual(req["plan"]["after"], "PRJ-001/BR-002/TSK-002")
        after = self.apply(h, req)
        self.assertEqual(records.full_code(self.session, after.index),
                         "PRJ-001/BR-002/TSK-002/SUB-001/SES-001")
        self.assertEqual(after.next_code("TASK", self.branch["uid"]), "TSK-002")
        self.assertEqual(set(after.index), set(h.index))

    def test_preserve_unused_code(self):
        branch = self.clone(self.branch, "BR-002")
        h = self.history()
        req = self.prepare(h, self.task, "MOVE", branch["uid"])
        self.assertEqual(req["plan"]["code"], "TSK-001")

    def test_subtask_and_resources(self):
        task = self.clone(self.task, "TSK-002")
        self.sub["resources"]["owned"] = ["source/app/"]
        task["resources"]["owned"] = ["source/"]
        h = self.history()
        result = self.apply(h, self.prepare(h, self.sub, "MOVE", task["uid"]))
        self.assertEqual(result.index[self.sub["uid"]]["parent_uid"], task["uid"])
        task["resources"]["excluded"] = ["source/app/private"]
        with self.assertRaisesRegex(ValueError, "restricted"):
            self.prepare(self.history(), self.sub, "MOVE", task["uid"])

    def test_wrong_parent_and_device(self):
        task = self.clone(self.task, "TSK-002")
        task["assignment"] = dict(mode="UNASSIGNED", device_uids=[])
        h = self.history()
        for uid in (task["uid"], self.branch["uid"], self.sub["uid"]):
            with self.assertRaises(ValueError):
                self.prepare(h, self.sub, "MOVE", uid)


    def add_approval(self, owner, **values):
        row = sample()
        row.update(type="APPROVAL", schema_version="0.7.0", uid=identity.generate(),
                   parent_uid=owner["uid"], device_uid=self.device["uid"],
                   project_uid=self.project["uid"], code="APR-001", code_state="provisional",
                   name="Move review", created_at=row["starts_at"], performed_at="",
                   expires_at="2099-01-01T00:00:00Z")
        row.update(values)
        self.rows.append(row)
        return row

    def test_move_checks_task_and_child(self):
        branch = self.clone(self.branch, "BR-002")
        approval = self.add_approval(self.task)
        for owner in (self.task, self.sub):
            with self.subTest(owner=owner["type"]):
                approval["parent_uid"] = owner["uid"]
                with self.assertRaisesRegex(ValueError, "approval.*scope review"):
                    self.prepare(self.history(), self.task, "MOVE", branch["uid"])

    def test_subtask_pending_and_future_approval(self):
        target = self.clone(self.task, "TSK-002")
        approval = self.add_approval(self.sub, status="PENDING")
        for status, start in (("PENDING", approval["starts_at"]), ("APPROVED", "2098-01-01T00:00:00Z")):
            with self.subTest(status=status):
                approval.update(status=status, starts_at=start)
                with self.assertRaisesRegex(ValueError, "approval.*scope review"):
                    self.prepare(self.history(), self.sub, "MOVE", target["uid"])

    def test_move_keeps_inactive_approval_history(self):
        branch = self.clone(self.branch, "BR-002")
        approval = self.add_approval(self.task, expires_at="2026-02-01T00:00:00Z")
        for status in ("EXPIRED", "REVOKED"):
            with self.subTest(status=status):
                if status == "REVOKED":
                    approval.update(status=status, revoked_at="2026-01-05T00:00:00Z",
                                    expires_at="2099-01-01T00:00:00Z", reason="withdrawn")
                h = self.history()
                after = self.apply(h, self.prepare(h, self.task, "MOVE", branch["uid"]))
                self.assertEqual(after.index[approval["uid"]], approval)

    def test_unrelated_approval_allows_move(self):
        branch = self.clone(self.branch, "BR-002")
        self.add_approval(self.clone(self.task, "TSK-002"))
        self.prepare(self.history(), self.task, "MOVE", branch["uid"])

    def test_apply_rechecks_new_child_approval(self):
        branch = self.clone(self.branch, "BR-002")
        h = self.history()
        proposal = self.prepare(h, self.task, "MOVE", branch["uid"])
        approval = self.add_approval(self.sub)
        h.index[approval["uid"]] = approval
        with self.assertRaisesRegex(ValueError, "approval.*scope review"):
            self.apply(h, proposal)
        self.assertEqual(h.index[self.task["uid"]]["parent_uid"], self.branch["uid"])

    def test_pending_hybrid_review(self):
        import moves
        from test_proposals import example
        p, a, _ = example(parent_uid=self.task["uid"])
        with self.assertRaisesRegex(ValueError, "scope review"):
            moves.check_move_approvals({a["uid"]: a}, self.task["uid"])
