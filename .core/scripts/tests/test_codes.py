"""Reusable in-memory checkout for Code tests."""
import unittest
import test_records
import code_events as log
import codes
import identity
import moves
import records


class Fixture(unittest.TestCase):
    setUp = test_records.Records.setUp
    clone = test_records.Records.clone

    def history(self):
        index = records.validate(self.rows, records.schemas(), diagnostic=True)
        events = [log.make(row, "BASELINE", {}, self.device["uid"], "test", "initial")
                  for row in self.rows]
        return log.History(index, events)

    def prepare(self, history, row, action, destination=None):
        return codes.request(history, action, row["uid"], destination, identity.generate(),
                             self.device["uid"], "reviewer", "in-memory test")

    def apply(self, history, proposal):
        writes = []
        updated = codes.apply(history, set(), proposal, moves.digest(proposal),
                              lambda *args: writes.append(args))
        self.assertEqual(len(writes), 1)
        return updated


class Codes(Fixture):
    def test_next_and_scope(self):
        second = self.clone(self.branch, "BR-002")
        history = self.history()
        self.assertEqual(history.next_code("TASK", second["uid"]), "TSK-001")
        self.assertEqual(history.next_code("TASK", self.branch["uid"]), "TSK-002")
        with self.assertRaises(ValueError):
            history.next_code("TASK", self.device["uid"])

    def test_extended_code_types(self):
        history = self.history()
        history.include_baselines([{"scope_uid": self.project["uid"], "last_number": 24}])
        self.assertEqual(history.next_code("QUESTION", self.project["uid"]), "Q-025")
        self.assertEqual(history.next_code("QUESTION", self.branch["uid"]), "Q-001")
        for kind, code in (("APPROVAL", "APR-001"), ("VERIFICATION", "VER-001")):
            self.assertEqual(history.next_code(kind, self.task["uid"]), code)
        with self.assertRaises(ValueError):
            history.next_code("QUESTION", self.device["uid"])

    def test_999_and_retire(self):
        self.task["code"] = "TSK-999"
        history = self.history()
        retired = log.make(self.task, "RETIRE", history.chains[self.task["uid"]][-1],
                           self.device["uid"], "test", "retired")
        after = log.History(history.index, history.events + [retired])
        self.assertEqual(after.next_code("TASK", self.branch["uid"]), "TSK-1000")
        with self.assertRaises(ValueError):
            self.prepare(after, self.task, "RENUMBER")

    def test_confirm_and_renumber(self):
        history = self.history()
        confirmed = self.apply(history, self.prepare(history, self.task, "CONFIRM"))
        self.assertEqual(confirmed.history("TSK-001")[-1]["state"], "confirmed")
        result = self.apply(confirmed, self.prepare(confirmed, self.task, "RENUMBER"))
        self.assertEqual(result.history("TSK-001")[-1]["code"], "TSK-002")
        self.assertEqual(result.next_code("TASK", self.branch["uid"]), "TSK-003")

    def test_stale(self):
        history = self.history()
        proposal = self.prepare(history, self.task, "CONFIRM")
        history.index[self.task["uid"]]["name"] = "concurrent"
        with self.assertRaisesRegex(ValueError, "stale"):
            self.apply(history, proposal)

    def test_reject_unapproved(self):
        history = self.history()
        proposal = self.prepare(history, self.task, "CONFIRM")
        with self.assertRaisesRegex(ValueError, "unapproved"):
            codes.apply(history, set(), proposal, "", self.fail)
