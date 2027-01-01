from test_codes import Fixture
import conflicts
import records


class Offline(Fixture):
    def test_equal_or_divergent(self):
        self.assertEqual(conflicts.compare([self.task, self.task.copy()]), [])
        other = dict(self.task, name="edited offline")
        issue, = conflicts.compare([self.task, other])
        self.assertEqual(issue["kind"], "UPDATE_CONFLICT")
        self.assertEqual(issue["versions"], [self.task, other])

    def test_offline_collision(self):
        other = self.clone(self.task, self.task["code"])
        first, second = sorted([self.task, other], key=lambda r: r["uid"])
        self.task["updated_at"] = "2030-01-01T00:00:00Z"
        original = conflicts.compare(self.rows)
        self.assertEqual(original, conflicts.compare(reversed(self.rows)))
        issue, = original
        self.assertEqual(issue["keep"], first["uid"])
        self.assertEqual(issue["proposals"], {second["uid"]: "TSK-002"})
        h = self.history()
        result = self.apply(h, self.prepare(h, second, "RENUMBER"))
        self.assertFalse(conflicts.diagnose(result))
        self.assertEqual(set(h.index), set(result.index))
        self.assertEqual(result.index[self.sub["uid"]]["parent_uid"], self.task["uid"])
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            result.history("TSK-001")
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            result.check_lookup(result.index[first["uid"]])
        result.check_lookup(result.index[second["uid"]])

    def test_confirmed_wins(self):
        other = self.clone(self.task, self.task["code"])
        other["code_state"] = "confirmed"
        self.assertEqual(conflicts.compare(self.rows)[0]["keep"], other["uid"])
        self.task["code_state"] = "confirmed"
        h = self.history()
        self.assertTrue(conflicts.diagnose(h)[0]["manual"])
        with self.assertRaises(ValueError):
            self.prepare(h, self.task, "RENUMBER")

    def test_both_published(self):
        other = self.clone(self.task, self.task["code"])
        issue, = conflicts.compare(self.rows, published={other["uid"], self.task["uid"]})
        self.assertTrue(issue["manual"])
        self.assertNotIn("proposals", issue)

    def test_distinct_scopes(self):
        branch = self.clone(self.branch, "BR-002")
        other = self.clone(self.task, self.task["code"])
        other["parent_uid"] = branch["uid"]
        self.assertFalse(conflicts.diagnose(self.history()))
        self.assertEqual(len(records.validate(self.rows, records.schemas())), 8)
