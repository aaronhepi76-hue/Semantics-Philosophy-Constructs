"""Make a new project with a replayable check, one conclusion and a stopping point."""
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
import trace_agent as tool

if len(sys.argv) != 2:
    raise SystemExit("Give one NEW output name, e.g. python3 -B examples/save_work.py my-study.json")
packet = tool.make((root / "examples/repeat.txt").read_text(encoding="utf-8"),
                   tool.load(root / "examples/roles.json"))
finding = tool.report(packet, "Question")
if finding["state"] != "conflict" or finding["conflicts"] != 4:
    raise SystemExit("Reconsider the example before using its conclusion.")
book = tool.revise(tool.journal.fresh("Repeating a reading"), [
    {"action": "add", "item": {"kind": "Check", "title": "Is the final setting sufficient?",
      "mode": "Question", "packet": packet, "text": "Only f3 can be read."}},
    {"action": "add", "item": {"kind": "Conclusion", "title": "The last value can be identical",
      "text": "First low and Same low require different acts even though both leave 0.", "depends": ["M1"]}},
    {"action": "checkpoint", "step": {"title": "Identify the earlier contribution",
      "last": "Checked all six stated cases.",
      "next": "Compare access to the earlier preparation with access only to the later setting.",
      "why": "A claim about real use requires more than a table.", "depends": ["M2"]}}
])
print(tool.save(sys.argv[1], book["data"]))
print(tool.journal.status(tool.load(sys.argv[1])))
