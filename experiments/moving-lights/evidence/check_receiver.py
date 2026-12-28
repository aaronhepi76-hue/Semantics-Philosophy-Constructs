"""Check the reconstruction against the unchanged six-place receiver."""
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Run with assertions enabled.")
base = Path(__file__).resolve().parent
sys.path[:0] = [str(base), str(base / "receiver")]
from circle import Circle
from read_records import decode, freeze, load_lines


def compare():
    rows = load_lines("motion.jsonl.gz")
    assert len(rows) == 6441
    for line, row in enumerate(rows, 1):
        receiver = Circle()
        # Only the two views reach the original receiver at each step.
        for pair in row["views"]:
            report = receiver.step(freeze(pair))
        # Only the independent examination uses the possible paths.
        assert (report, receiver.state()) == decode(row), line
    print("Every last report and every final state agrees for all 6,441 sequences.")
    # One wider display and one logically inconsistent pair of views.
    for pair in [((1, 1, 1), (1, 1, 1)), ((1, 1, 1), (3, 0, 0))]:
        receiver = Circle()
        response = receiver.step(pair)
        assert response is None and receiver.state() == (True, None)
        print("Boundary case", pair, "no report, stopped, no history.")


if __name__ == "__main__":
    compare()
