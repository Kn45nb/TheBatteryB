import unittest
import qa


def row(uid, scope="project", state="CONCLUDED"):
    return dict(uid=uid, parent_uid=scope, state=state)


class Questions(unittest.TestCase):
    def test_scopes(self):
        scopes = ["project", "branch", "task", "subtask"]
        rows = [row((scope, i), scope) for n, scope in enumerate(scopes) for i in range(n+1)]
        for n, scope in enumerate(scopes):
            self.assertEqual(qa.summarize(scope, rows, 10)["total"], n+1)

    def test_revisions(self):
        rows = [row("same"), dict(row("same"), answer="updated", code="Q-003",
                                 device_uid="new", session_uid="next")]
        self.assertEqual(qa.summarize("project", rows, 10)["total"], 1)

    def test_review(self):
        entries = [row("a"), row("b", state="REVIEW"), row("c", state="OPEN"), row("d", state="MERGED")]
        info = qa.summarize("project", entries, 10)
        self.assertEqual(info["total"], 1)
        self.assertEqual(info["review_uids"], ["b"])
        with self.assertRaises(ValueError):
            qa.summarize("project", [row("a"), row("a", state="OPEN")], 10)

    def test_duplicate_titles_wait_for_review(self):
        questions = [dict(row("a"), name="Same title"), dict(row("b"), name="same  TITLE")]
        result = qa.summarize("project", questions, 10)
        self.assertEqual(result["review_uids"], ["a", "b"])
        self.assertEqual(result["total"], 0)
        questions[1]["state"] = "MERGED"
        self.assertEqual(qa.summarize("project", questions, 10)["total"], 1)

    def test_baseline(self):
        info = qa.summarize("project", [row("new")], 10, 24, [10, 20])
        self.assertEqual((info["total"], info["next_checkpoint"], info["remaining"]), (25, 30, 5))
        self.assertFalse(info["pending"])

    def test_offline_crossing(self):
        rows = [row(str(i)) for i in range(9)]
        combined = rows + [row("deviceA")] + rows + [row("deviceB")]
        info = qa.summarize("project", combined, 10)
        self.assertEqual(info["total"], 11)
        self.assertEqual(info["pending"], [10])
        self.assertEqual(info["next_checkpoint"], 20)
