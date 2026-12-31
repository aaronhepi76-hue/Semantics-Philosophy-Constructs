"""Exercise the handover on synthetic files. Inspect the public index read-only."""
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import memory as m


def output(function, *args):
    stream = StringIO()
    with redirect_stdout(stream):
        function(*args)
    return stream.getvalue()


def write(path, obj):
    path.write_text(m.pretty(obj), encoding="utf8")


def task(title, state="proposed"):
    return dict(title=title, state=state, why="One comparison remains.",
                last="Read the row.", next="Read the later contact.", test="A contrary row.",
                depends=["one"], refs=["claim.txt"])


def event(key, parent, action, updates, focus="trial", stack=()):
    return dict(id=key, parents=[parent] if parent else [], action=action, focus=focus,
                note="Synthetic check.", updates=updates, returns=list(stack), told=[])


def change(**updates):
    record = dict(kind="qualified", title="An earlier claim", before="Old scope.",
                  now="Narrower.", why="A condition changed.", survives="The original record.",
                  depends=["rule"], refs=["evidence.txt"])
    record.update(updates)
    return record


class LocalHandover(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.path = self.base / "memory"
        self.log = self.path / "checkpoints"
        self.log.mkdir(parents=True)
        # This synthetic book contains no Trace catalogue. Real integration
        # and status checks run separately in test_trace_memory.py.
        scanner = patch.object(m.trace_memory, "review", return_value={})
        scanner.start()
        self.addCleanup(scanner.stop)
        for module, key, value in [(m, "ROOT", self.base), (m, "MEM", self.path),
                                   (m.inventory, "ROOT", self.base)]:
            patcher = patch.object(module, key, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        folder = self.base / "experiments/one"
        (folder / "evidence").mkdir(parents=True)
        (folder / "README.md").write_text("# Trial")
        self.result = folder / "evidence/result.txt"
        self.result.write_text("Result")
        (folder / "SHA256SUMS").write_text(m.inventory.manifest(folder))
        (self.base / "claim.txt").write_text("One")
        (self.base / "evidence.txt").write_text("Two")
        write(self.path / "clarifications.json",
              {"rule": dict(title="Premise", origin="Project clarification",
                            statement="Initial", apply="Check.", depends=[], refs=["evidence.txt"])})
        write(self.path / "studies.json",
              {"one": dict(title="Trial", comparison="Scope", aliases=["old name"],
                           depends=["rule"], refs=["experiments/one/README.md"])})
        write(self.path / "changes.json", {"earlier": change()})
        jobs = dict(trial=task("Initial"), other=task("Alternative"),
                    outside=task("Awaited", "waiting"), later=task("Deferred", "deferred"))
        start = event("start", None, "start", jobs)
        write(self.log / "start.json", start)
        self.initial = {"start": start}
        b = m.Book()
        write(self.path / "reviewed.json", b.review_record(b.fingerprints()))
        m.render(b, True)

    def command(self, *args):
        opts = m.parser().parse_args(args)
        return output(m.edit, m.Book(), opts)

    def pause(self, title, ref="claim.txt"):
        return self.command("pause", title, "--at", m.Book().key, "--event", "p-" + title,
                            "--title", title, "--reason", "Interrupt", "--next", "Respond.",
                            "--test", "Check.", "--uses", "one", "--ref", ref,
                            "--last", "Seen.", "--return-to", "Return after " + title)

    def resume(self, name):
        self.command("resume", "--at", m.Book().key, "--event", name, "--reason", "Done.")

    def test_two_interruptions_resume_exact_operations(self):
        self.pause("citation")
        self.pause("path")
        self.assertEqual(m.Book().head["returns"], ["trial", "citation"])
        self.resume("back-one")
        self.assertEqual(m.Book().tasks["citation"]["next"], "Return after path")
        self.assertEqual(m.Book().tasks["citation"]["state"], "active")
        self.resume("back-two")
        b = m.Book()
        self.assertEqual(b.head["focus"], "trial")
        self.assertEqual(b.tasks["trial"]["next"], "Return after citation")
        self.assertEqual(b.tasks["trial"]["state"], "proposed")
        self.assertEqual(b.tasks["outside"]["state"], "waiting")
        self.assertEqual(b.tasks["later"]["state"], "deferred")
        self.assertFalse(b.changed())
        m.render(b)
        with self.assertRaises(ValueError):
            self.resume("too-far")

    def test_stale_writer_and_generated_references(self):
        for name in ("README.md", "reviewed.json", "clarifications.md", "studies.md", "changes.md"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.pause("query", "memory/" + name)
        self.assertEqual(m.Book().key, "start")
        self.pause("query")
        with self.assertRaisesRegex(ValueError, "Stale"):
            self.command("resume", "--at", "start", "--reason", "Already moved")
        self.assertEqual(m.Book().key, "p-query")

    def test_saved_reason_and_duplicate_keys(self):
        self.command("save", "--at", "start", "--reason", "New premise inspected.",
                     "--last", "Saw it.", "--next", "Continue.")
        self.assertIn("New premise inspected.", output(m.Book().status))
        with self.assertRaises(ValueError):
            json.loads('{"x": 0, "x": 1}', object_pairs_hook=m.unique)

    def test_source_change_blocks_return_and_review_preserves_hold(self):
        self.pause("query")
        rules = m.read(self.path / "clarifications.json")
        rules["rule"]["statement"] = "Withdraw the comparison."
        write(self.path / "clarifications.json", rules)
        b = m.Book()
        self.assertEqual(b.changed(), {"rule"})
        self.assertIn("trial", m.downstream(b.nodes, b.changed()))
        with self.assertRaisesRegex(ValueError, "Review changes"):
            self.resume("too-early")
        write(self.path / "changes.json", {"earlier": change(), "new": change()})
        self.command("review", "rule", "new", "--change", "new", "--at", "p-query",
                     "--event", "review-one", "--reason", "Reopen the comparison.", "--keep", "query")
        with self.assertRaisesRegex(ValueError, "Resolve"):
            self.resume("still-early")
        self.command("resolve", "trial", "--at", "review-one", "--reason", "Changed the use.",
                     "--last", "Checked again.", "--next", "Check the new pair.")
        self.resume("after-review")
        self.assertEqual(m.Book().tasks["trial"]["next"], "Check the new pair.")
        self.assertEqual(m.Book().tasks["outside"]["hold"], ["new"])

    def add_review(self, name, keep):
        path = self.path / "clarifications.json"
        rules = m.read(path)
        rules["rule"]["statement"] = "Changed in " + name
        write(path, rules)
        path = self.path / "changes.json"
        write(path, {**m.read(path), name: change()})
        self.command("review", "rule", name, "--change", name, "--at", m.Book().key,
                     "--event", "checked-" + name, "--reason", "Check affected claims.", "--keep", keep)

    def resolve(self, target, *extra):
        self.command("resolve", target, "--at", m.Book().key, "--last", "Inspected the claim.",
                     "--next", "Inspect the record.", "--reason", "Corrected scope.", *extra)

    def test_held_interruption_cannot_be_completed(self):
        self.pause("query")
        self.add_review("first", "trial")
        with self.assertRaisesRegex(ValueError, "query"):
            self.resume("premature")
        fake = event("fake", m.Book().key, "resume",
                     {"trial": {"state": "proposed"}, "query": {"state": "done", "hold": []}})
        with self.assertRaisesRegex(ValueError, "Wrong return"):
            m.Book(fake)
        self.resolve("query")
        self.resume("ready")
        self.assertEqual(m.Book().tasks["query"]["state"], "done")

    def test_changes_accumulate_even_when_reported(self):
        self.pause("query")
        for name in ("first", "second"):
            self.add_review(name, "query")
        self.command("tell", "first", "second", "--at", m.Book().key, "--reason", "Reported both.")
        self.assertIn("trial — see first, second", output(m.Book().status))
        self.assertIn("[first](changes.md#first), [second](changes.md#second)",
                      (self.path / "README.md").read_text())
        with self.assertRaisesRegex(ValueError, "Name one"):
            self.resolve("trial")
        self.resolve("trial", "--change", "first")
        self.assertEqual(m.Book().tasks["trial"]["hold"], ["second"])
        with self.assertRaisesRegex(ValueError, "Resolve"):
            self.resume("still-early")
        self.resolve("trial", "--change", "second")
        self.resume("back")
        self.assertEqual(m.Book().tasks["trial"]["state"], "proposed")

    def test_correction_inserted_mid_review_is_unreviewed(self):
        original = m.Book.fingerprints
        def insert_after_read(book):
            state = original(book)
            path = self.path / "clarifications.json"
            rows = m.read(path)
            write(path, {**rows, "outside-scope": rows["rule"]})
            return state
        with patch.object(m.Book, "fingerprints", insert_after_read), self.assertRaisesRegex(
                ValueError, "Inputs changed"):
            self.add_review("first", "trial")
        self.assertEqual(m.Book().key, "start")
        self.assertEqual(m.Book().changed(), {"rule", "first", "outside-scope"})

    def test_explicit_advance_must_be_preserved(self):
        extra = event("extra", "start", "advance", {"trial": {"next": "New step."}})
        write(self.log / "extra.json", extra)
        with patch.object(sys, "argv", ["memory.py", "status"]), self.assertRaisesRegex(
                ValueError, "new handovers"):
            output(m.main)
        with patch.object(sys, "argv", ["memory.py", "build"]):
            output(m.main)
        self.assertIn("extra", m.read(self.path / "reviewed.json")["checkpoints"])
        extra["note"] = "A later edit."
        write(self.log / "extra.json", extra)
        with self.assertRaisesRegex(ValueError, "rewritten"):
            m.Book().changed()

    def test_impact_does_not_reissue_a_finished_step(self):
        self.pause("query")
        self.resume("done")
        text = output(m.Book().show_impact, ["query"])
        self.assertIn("[done] query", text)
        self.assertIn("Done.", text)
        self.assertNotIn("Respond.", text)

    def test_edited_evidence_outside_inventory(self):
        self.pause("test")
        self.result.write_text("Changed silently")
        with self.assertRaisesRegex(ValueError, "inventory"):
            self.resume("wrong")

    def test_racing_input_is_not_marked_reviewed(self):
        original = m.Book.fingerprints
        def update_after_read(book):
            state = original(book)
            (self.base / "claim.txt").write_text("Another edit")
            return state
        with patch.object(m.Book, "fingerprints", update_after_read), self.assertRaises(ValueError):
            self.pause("query")
        self.assertIn("trial", m.Book().changed())
        self.assertEqual(m.Book().key, "start")

    def test_reworded_notice_and_rewritten_past(self):
        self.command("tell", "earlier", "--at", "start", "--reason", "Already reported.")
        self.assertNotIn("earlier", m.Book().pending)
        write(self.path / "changes.json", {"earlier": change(now="A different claim.")})
        with self.assertRaisesRegex(ValueError, "fresh ID"):
            m.Book().changed()
        write(self.path / "changes.json", {"earlier": change()})
        h = deepcopy(self.initial["start"])
        h["note"] = "Replaced"
        write(self.log / "start.json", h)
        with self.assertRaisesRegex(ValueError, "rewritten"):
            m.Book().changed()

    def test_redirect_has_to_name_route_and_use_a_ready_proposal(self):
        self.pause("query")
        for dest in ("outside", "later", "other"):
            with self.subTest(dest=dest), self.assertRaises(ValueError):
                self.command("redirect", "trial", "--by", dest, "--at", "p-query",
                             "--change", "earlier", "--reason", "Unrelated correction.")
        recorded = change(kind="superseded", route=["trial", "other"])
        write(self.path / "changes.json", {"earlier": change(), "new": recorded})
        self.command("review", "new", "--change", "new", "--at", "p-query",
                     "--event", "review-one", "--reason", "The replacement has another grant.")
        self.command("tell", "new", "--at", "review-one", "--event", "told",
                     "--reason", "Reported change before acting.")
        with self.assertRaisesRegex(ValueError, "Resolve"):
            self.resume("wrong-plan")
        with self.assertRaisesRegex(ValueError, "redirect"):
            self.resolve("trial")
        self.command("redirect", "trial", "--by", "other", "--at", "told",
                     "--change", "new", "--reason", "Avoid repeating an earlier comparison.")
        self.resume("new-plan")
        b = m.Book()
        self.assertEqual(b.head["focus"], "other")
        self.assertEqual(b.tasks["other"]["state"], "proposed")
        self.assertEqual(b.tasks["trial"]["state"], "superseded")
        self.assertIn("superseded → other", output(m.find, b, "trial", 8))

    def test_explicit_merge_only_and_no_priority_from_names(self):
        for a, z in [("a", "z"), ("z", "a")]:
            history = deepcopy(self.initial)
            for key, state in [(a, "active"), (z, "proposed")]:
                history[key] = event(key, "start", "advance", {"trial": {"state": state}})
                history[key + "1"] = event(key + "1", key, "pause", {
                    "trial": {"state": "paused", "return_state": state},
                    "side": task("Side", "active")}, "side", ["trial"])
            with self.assertRaisesRegex(ValueError, "heads"):
                m.handoff(history)
            merge = event("merge", a+"1", "merge", {}, "side", ["trial"])
            merge["parents"].append(z+"1")
            history["merge"] = merge
            with self.assertRaisesRegex(ValueError, "resolve"):
                m.handoff(history)
            resolution = task("Initial", "paused")
            resolution["return_state"] = "proposed"
            merge["updates"]["trial"] = resolution
            history["back"] = event("back", "merge", "resume",
                                    {"trial": {"state": "proposed"}, "side": {"state": "done"}})
            self.assertEqual(m.handoff(history)[1]["trial"]["state"], "proposed")

    def test_missing_parent_cycle_or_unindexed_study(self):
        with self.assertRaisesRegex(ValueError, "Missing parent"):
            m.handoff({"missing": event("missing", "gone", "save", {})})
        with self.assertRaisesRegex(ValueError, "heads"):
            m.handoff({"a": event("a", "a", "save", {})})
        (self.base / "experiments/forgotten/evidence").mkdir(parents=True)
        with self.assertRaisesRegex(ValueError, "Unindexed"):
            m.Book()

    def test_wrong_study_link_or_stale_view(self):
        path = self.path / "README.md"
        path.write_text("Old status.")
        with self.assertRaisesRegex(ValueError, "Outdated"):
            m.render(m.Book())
        m.render(m.Book(), True)
        m.render(m.Book())
        (self.base / "claim.txt").unlink()
        with self.assertRaisesRegex(ValueError, "reference"):
            m.Book()


class PriorWork(unittest.TestCase):
    def test_circularity_reminder_survives_a_new_handover(self):
        book = m.Book()
        self.assertIn(book.rules["circularity"]["title"], output(book.status))
        handover = m.pages(book)[m.MEM / "README.md"].split("## Return history")[0]
        self.assertIn("clarifications.md#circularity", handover)
        self.assertIn("episode.md#could-the-setup-already-settle-the-claim", handover)

    def test_retrieve_prior_records(self):
        book = m.Book()
        for phrase, expected in [
            ("math and epistemology", ["logic"]), ("silent hit no memory", ["quiet"]),
            ("tautological investigations", ["circularity"]),
            ("circular reasoning", ["circularity"]),
            ("unambiguous environment", ["pairing-scope"]),
            ("can the copy notify before the original", ["direction"]),
            ("what did Ada keep", ["sampling", "reading-count"]),
            ("could the next command replace memory", ["weighing"]),
            ("Next-comparison.txt", ["second-use"]),
            ("late evidence", ["late-evidence", "receipt-logic"]),
            ("position 24", ["third"]), ("why move upstream", ["stage"])]:
            with self.subTest(phrase=phrase):
                results = output(m.find, book, phrase, 5).split("Text leads")[0]
                for key in expected:
                    self.assertIn(key + " — [", results)


if __name__ == "__main__":
    unittest.main(verbosity=2)
