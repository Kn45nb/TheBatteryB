"""Disk fixtures for integration tests. All writes stay under a fresh test workspace."""
from contextlib import contextmanager
from copy import deepcopy
import json
from pathlib import Path
import shutil
import unittest
from unittest.mock import patch

import code_events as log
import codes
import identity
import moves
import records
import rules
import test_records

WORK = None
ORIGINAL = None
STAMP = "2025-01-01T00:00:00+00:00"


def save(path, data):
    if WORK is None or not path.resolve().is_relative_to(WORK):
        raise ValueError("test path outside sandbox")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


@contextmanager
def checkout(folder):
    if WORK is None or not folder.resolve().is_relative_to(WORK):
        raise ValueError("not a test checkout")
    context = folder / ".context"
    with patch.object(rules, "ROOT", folder), patch.object(records, "CONTEXT", context), \
            patch.object(log, "DIRECTORY", context / "events/codes"):
        yield


class Case(unittest.TestCase):
    clone = test_records.Records.clone

    def setUp(self):
        test_records.Records.setUp(self)
        for r in self.rows:
            r.update(created_at=STAMP, updated_at=STAMP)
        self.other = self.clone(self.device, "DEV-002")
        self.other.update(name="Device-B", hostname="B", profile=".context/devices/b.md")
        self.branch2 = self.clone(self.branch, "BR-002")
        self.branch2.update(name="Second", git_branch="second")
        self.label = self.__class__.__name__ + self._testMethodName
        self.extra = []
        self.events = {}
        self.room = self.enterContext(checkout(self.folder("Integrated")))

    def folder(self, side):
        return WORK / side / self.label

    def seed(self, side="Integrated", rows=None):
        folder = self.folder(side)
        source = WORK / "Baseline/.core"
        core = folder / ".core"
        if not core.exists():
            for category in ("rules", "schemas", "profiles"):
                shutil.copytree(source / category, core / category)
            shutil.copy2(source / "VERSION", core / "VERSION")
        with checkout(folder):
            for row in (self.rows if rows is None else rows):
                self.write(row)
            for path, row in self.extra:
                save(records.CONTEXT / path / (row["uid"] + ".yaml"), row)

    def write(self, row):
        uid = row["uid"]
        save(codes.record_path(row), row)
        if row["type"] == "DEVICE":
            path = rules.ROOT / row["profile"]
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text("# Fixture", encoding="utf-8")
        if uid not in self.events:
            self.events[uid] = log.make(row, "BASELINE", {}, self.device["uid"], "fixture", "test")
        event = self.events[uid]
        save(log.DIRECTORY / (event["uid"] + ".yaml"), event)

    def load(self):
        return records.read_records()[0]

    def prepare(self, row, action, parent=None):
        return codes.request(codes.load()[0], action, row["uid"], parent and parent["uid"],
                             identity.generate(), self.device["uid"], "fixture", "isolated test")

    def apply(self, request):
        return codes.apply(*codes.load(), request, moves.digest(request), codes.persist)

    def collide(self, states=("provisional", "provisional")):
        a = self.clone(self.task, "TSK-002")
        b = self.clone(self.task, "TSK-002")
        a.update(name="offline A", code_state=states[0])
        b.update(name="offline B", code_state=states[1])
        b["assignment"]["device_uids"] = [self.other["uid"]]
        for side, own, skip, device in (("Device-A", a, b, self.device),
                                        ("Device-B", b, a, self.other)):
            self.events[own["uid"]] = log.make(own, "BASELINE" if own["code_state"] == "confirmed"
                                               else "ALLOCATE", {}, device["uid"], "fixture", side)
            self.seed(side, [r for r in self.rows if r is not skip])
            with checkout(self.folder(side)):
                own.update(self.load()[own["uid"]])
                self.assertNotIn(skip["uid"], self.load())
        self.seed()
        return a, b

    def linked(self, kind, code, parent, **values):
        row = dict(schema_version="0.7.0", type=kind, code=code, uid=identity.generate(),
                   parent_uid=parent["uid"], project_uid=self.project["uid"], code_state="provisional",
                   device_uid=self.device["uid"], created_at=STAMP, updated_at=STAMP, name=code)
        row.update(values)
        self.rows.append(row)
        return row

    def auxiliary(self, path, kind, scope, **values):
        event = dict(schema_version="0.7.0", type=kind, uid=identity.generate(),
                     scope_uid=scope["uid"], project_uid=self.project["uid"], created_at=STAMP)
        event.update(values)
        self.extra.append((path, event))
        return event

    def track(self, task, **values):
        life = dict(status="ACTIVE", phase="IMPLEMENTATION", revision="r1",
                    reason="", resume_condition="", invalidated_uids=[], approval_uids=[],
                    verification_uids=[], required_subtask_uids=[], criteria_met=False,
                    handoff="", conflicts=[])
        life.update(values)
        task["lifecycle"] = life
        self.auxiliary("events/lifecycle", "LIFECYCLE_EVENT", task, previous_uid="",
                       device_uid=self.device["uid"], action="INIT",
                       **{k: life[k] for k in ("status", "phase", "revision", "reason",
                                               "resume_condition", "invalidated_uids")})
        return life

    def approval(self, **values):
        row = self.linked("APPROVAL", "APR-001", self.task, status="APPROVED", operation="UPDATE",
                          resource="src/a.c", revision="r1", proposal="design", approver="fixture",
                          starts_at=STAMP, expires_at="2099-01-01T00:00:00Z", revoked_at="",
                          reason="", evidence="test only", performed_at="")
        row.update(values)
        self.track(self.task, approval_uids=[row["uid"]])
        return row

    def hybrid(self):
        self.seed(rows=[])
        from test_proposals import example
        p, a, e = example(project_uid=self.project["uid"], parent_uid=self.sub["uid"],
                          session_uid=self.session["uid"], device_uid=self.device["uid"])
        self.rows.append(a)
        for scope in (self.task, self.sub):
            scope["resources"]["owned"] = ["src/"]
            self.track(scope, approval_uids=[a["uid"]] if scope is self.sub else [])
        self.extra.extend([("proposals", p), ("events/approvals", e)])
        return p, a, e
