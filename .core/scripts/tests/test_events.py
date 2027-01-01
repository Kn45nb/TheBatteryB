from test_codes import Fixture
import code_events as log
import identity


class Events(Fixture):
    def test_missing(self):
        history = self.history()
        with self.assertRaisesRegex(ValueError, "missing"):
            log.History(history.index, history.events[:-1])

    def test_fork(self):
        history = self.history()
        extra = dict(history.events[0], uid=identity.generate())
        with self.assertRaisesRegex(ValueError, "forked"):
            log.History(history.index, history.events + [extra])

    def test_replay_and_broken_links(self):
        history = self.history()
        after = self.apply(history, self.prepare(history, self.task, "CONFIRM"))
        result = log.History(after.index, list(reversed(after.events)))
        self.assertEqual(result.chains, after.chains)
        for changes in [dict(old_code="TSK-004"), dict(previous_uid=identity.generate()),
                        dict(uid=self.branch["uid"]), dict(device_uid=self.task["uid"]),
                        dict(created_at="2027-01-01"), dict(action="MOVE")]:
            with self.assertRaises(ValueError):
                log.History(after.index, after.events[:-1] + [dict(after.events[-1], **changes)])

    def test_partial_write(self):
        history = self.history()
        updated = self.apply(history, self.prepare(history, self.task, "CONFIRM"))
        with self.assertRaisesRegex(ValueError, "partial"):
            log.History(history.index, updated.events)

    def test_reuse_by_different_uid(self):
        import conflicts
        h = self.history()
        moved = self.apply(h, self.prepare(h, self.task, "RENUMBER"))
        other = self.clone(self.task, "TSK-001")
        event = log.make(other, "ALLOCATE", {}, self.device["uid"], "test", "reuse")
        rebuilt = log.History({**moved.index, other["uid"]: other}, moved.events + [event])
        self.assertEqual(conflicts.diagnose(rebuilt)[0]["kind"], "HISTORICAL_REUSE")

    def test_allocate(self):
        history = self.history()
        events = [dict(e, action="ALLOCATE") for e in history.events]
        log.History(history.index, events)
        events[0]["state"] = "confirmed"
        with self.assertRaises(ValueError):
            log.History(history.index, events)
