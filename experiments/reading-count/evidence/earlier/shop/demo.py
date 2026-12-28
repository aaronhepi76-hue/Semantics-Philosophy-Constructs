"""Run isolated clerk processes. Only this examiner has access to the toy devices."""
from pathlib import Path
from subprocess import Popen, PIPE
import json
import sys
import tempfile
sys.path.insert(0, str(Path(__file__).resolve().parent))
from shop import all_real, book, device, order, read, ARM, WATER, DRY, SIDE, CATCH

HERE = Path(__file__).resolve().parent


def session(kind, jobs, mode="continue"):
    h = book(kind)
    transcript = {"examiner":kind, "book":h, "mode":mode, "turns":[]}
    real = all_real(kind)
    with tempfile.TemporaryDirectory() as tmp, Popen(
            [sys.executable, "-ISB", str(HERE/"worker.py")],
            cwd=tmp, stdin=PIPE, stdout=PIPE, text=True, encoding="utf-8") as proc:
        def send(public):
            proc.stdin.write(json.dumps(public)+'\n')
            proc.stdin.flush()
        def get():
            line = proc.stdout.readline()
            if not line:
                raise RuntimeError("worker stopped without a decision")
            return json.loads(line)
        try:
            send({"book":h, "mode":mode})
            for state, job in jobs:
                if state not in real or read(state, job["first"][0]) != job["first"][1]:
                    raise ValueError("unrealisable order")
                turn = dict(job=job, examiner_state=state, tests=[])
                send(job)
                record = get()
                while "question" in record:
                    q = record["question"]
                    if q["start"] not in h["openings"] or set(q["forecasts"]) != {0, 1}:
                        raise ValueError("invalid experiment")
                    copy = q["start"]
                    for key in q["keys"]:
                        copy = device(copy, key, kind)
                    reply = read(copy, q["port"])
                    turn["tests"].append({"committed":q, "received":reply})
                    send(reply)
                    record = get()
                turn["before_reading"] = record
                extra = record["response"]["ask"]
                if extra is not None:
                    if extra not in job["available"]:
                        raise ValueError("reading not offered")
                    turn["reading"] = read(state, extra)
                    send(turn["reading"])
                turn["issued"] = get()["issued"]
                turn["examiner_truth"] = {p:read(state,p) for p in job["claims"]}
                transcript["turns"].append(turn)
            proc.stdin.close()
            if proc.wait(timeout=15):
                raise RuntimeError("clerk error")
        finally:
            if proc.poll() is None:
                proc.terminate()
    return transcript


def days(kind):
    first = "11000"
    other = "10110" if kind == "turn" else "11100"
    unavailable = order(1, spares=(SIDE, CATCH))
    return [(first, order(1)), (first, order(1)), (first, order(1)),
            (other, order(1)), (first, unavailable), ("01100", order(0)),
            ("00010", order(0))]


def cases():
    return [session(k, days(k)) for k in ("turn","fill")]


def show(history):
    print("Device", "that reverses the water" if history["examiner"]=="turn"
          else "that can only fill")
    print("Day  Procedure   Arm    Test results   Read dry?   Water report   Actual")
    for i,t in enumerate(history["turns"], 1):
        r = t["before_reading"]
        tests = "".join(str(row["received"]) for row in t["tests"]) or "-"
        arm = "up" if t["job"]["first"][1] else "down"
        dry = "yes" if r["response"]["ask"] == DRY else "no"
        words = {0:"empty",1:"full",None:"open"}
        claim = words[t["issued"].get(WATER)]
        actual = words[t["examiner_truth"][WATER]]
        print(f"{i:>3}  {r['phase']:<12}{arm:<7}{tests:<15}{dry:<12}{claim:<15}{actual}")
    print()


if __name__ == "__main__":
    results = cases()
    if "--json" in sys.argv:
        print(json.dumps(results, indent=2))
    else:
        for h in results:
            show(h)
        print("The clerk received only the book, orders and requested readings.")
        print("The last column was kept by the examiner. Use --json for the full trace.")
