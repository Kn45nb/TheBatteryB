from copy import deepcopy
import fixtures
import records
import rules


class V07(fixtures.Case):
    def question(self, number, scope=None, name=None, device=None, session=None):
        owner = scope or self.project
        q = self.linked("QUESTION", f"Q-{number:03d}", owner, alias="", state="CONCLUDED",
                        answer="chosen", merged_into="", device_uid=(device or self.device)["uid"],
                        session_uid=session["uid"] if session else "")
        q["name"] = name or q["code"]
        self.event(q, "CONCLUDE")
        return q

    def event(self, q, action):
        prev = next((e["uid"] for _, e in reversed(self.extra)
                     if e.get("question_uid") == q["uid"]), "")
        self.auxiliary("events/qa", "QA_EVENT", {"uid": q["parent_uid"]},
                       previous_uid=prev, device_uid=q["device_uid"], session_uid=q["session_uid"],
                       action=action, answer=q["answer"], question_uid=q["uid"], reason="fixture")

    def baseline(self, n):
        row = self.auxiliary("qa/baselines", "QA_BASELINE", self.project, count=n,
                             last_number=n, completed=[], evidence=["test baseline"])
        self.project["qa_baseline_uid"] = row["uid"]

    def counts(self, owner=None):
        info = records.read_records()[1]["assessment"][1]
        return info[(owner or self.project)["uid"]]

    def interval(self, n):
        policy = rules.load([])
        uid = next(u for u, r in policy["effective"].items() if r["key"] == "workflow.qa_interval")
        fixtures.save(records.CONTEXT / "overrides/workflow/RULES.yaml",
                      {"schema_version": rules.SCHEMA_VERSION, "rules": [{"target_uid": uid, "value": n}]})

    def test_01(self):
        owners = [self.project, self.branch, self.task, self.sub]
        for n, owner in enumerate(owners, 1):
            for k in range(n):
                self.question(k + 1, owner)
        self.seed()
        self.assertEqual([self.counts(r)["total"] for r in owners], [1, 2, 3, 4])

    def test_02(self):
        new = self.clone(self.session, "SES-002")
        q = self.question(1, self.sub, session=self.session)
        q["session_uid"] = new["uid"]
        self.event(q, "REVISE")
        self.seed()
        self.assertEqual(self.counts(self.sub)["total"], 1)

    def test_03(self):
        for row in (self.task, self.sub):
            row["assignment"] = dict(mode="COLLABORATIVE",
                                     device_uids=[self.device["uid"], self.other["uid"]])
        s = self.clone(self.session, "SES-002")
        s["device_uid"] = self.other["uid"]
        q = self.question(1, self.sub, session=self.session)
        q.update(session_uid=s["uid"], device_uid=self.other["uid"])
        self.event(q, "REVISE")
        self.seed()
        self.assertEqual(self.counts(self.sub)["total"], 1)

    def test_04(self):
        self.baseline(9)
        baseline = deepcopy(self.extra)
        a = self.question(10)
        a_events = deepcopy(self.extra)
        self.seed("Device-A")
        self.extra = deepcopy(baseline)
        b = self.question(11, device=self.other)
        self.seed("Device-B", [r for r in self.rows if r is not a])
        for side in ("Device-A", "Device-B"):
            with fixtures.checkout(self.folder(side)):
                self.assertEqual(self.counts()["total"], 10)
        self.extra.append(a_events[-1])
        self.seed()
        self.assertEqual(self.counts()["total"], 11)
        self.assertEqual(self.counts()["pending"], [10])
        self.assertEqual(self.counts()["next_checkpoint"], 20)
        self.auxiliary("qa/checkpoints", "CHECKPOINT", self.project,
                       milestone=10, state="COMPLETED", evidence="reviewed test")
        self.seed()
        self.assertEqual(self.counts()["pending"], [])

    def test_05(self):
        self.baseline(29)
        self.question(30)
        self.seed()
        self.assertEqual(self.counts()["pending"], [10, 20, 30])

    def test_06(self):
        q = self.question(1)
        q["answer"] = "revised"
        self.event(q, "REVISE")
        self.seed()
        self.assertEqual(self.counts()["total"], 1)

    def test_07(self):
        q = self.question(1)
        self.seed()
        self.apply(self.prepare(q, "RENUMBER"))
        self.assertEqual(self.load()[q["uid"]]["code"], "Q-002")
        self.assertEqual(self.counts()["total"], 1)

    def test_08(self):
        a = self.question(1, name="Topic")
        b = self.question(2, name="TOPIC", device=self.other)
        self.seed()
        self.assertEqual(set(self.counts()["review_uids"]), {a["uid"], b["uid"]})
        self.assertEqual(self.counts()["total"], 0)

    def test_09(self):
        a = self.question(1, name="Topic")
        b = self.question(2, name="Topic")
        self.event(b, "REVIEW")
        b.update(state="MERGED", merged_into=a["uid"])
        self.event(b, "MERGE")
        self.seed()
        self.assertEqual(self.counts()["total"], 1)

    def test_10(self):
        self.baseline(6)
        self.seed()
        self.interval(5)
        self.assertEqual(self.counts()["pending"], [5])
        self.assertEqual(self.counts()["next_checkpoint"], 10)

    def test_11(self):
        self.seed()
        self.interval(0)
        with self.assertRaisesRegex(ValueError, r"overrides/workflow/RULES.yaml: check schema"):
            self.counts()

    def test_12(self):
        self.baseline(7)
        self.auxiliary("qa/checkpoints", "CHECKPOINT", self.project, milestone=7,
                       state="COMPLETED", evidence="early")
        self.seed()
        self.assertEqual(self.counts()["next_checkpoint"], 10)

    def test_13(self):
        self.baseline(10)
        self.auxiliary("qa/checkpoints", "CHECKPOINT", self.project, milestone=10,
                       state="COMPLETED", evidence="")
        self.seed()
        with self.assertRaisesRegex(ValueError, "no evidence"):
            self.counts()

    def test_14(self):
        with fixtures.checkout(fixtures.WORK / "Baseline"):
            copied = records.read_records()
        self.assertEqual(copied[0], fixtures.ORIGINAL[0])
        self.assertEqual(copied[1]["assessment"][1], fixtures.ORIGINAL[1]["assessment"][1])
