"""Prepare the expressions and counterfactual copies. No equality evaluator here."""
from argparse import ArgumentParser
import csv
from hashlib import sha256
import io
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from apparatus import ROUNDS, histories, episode, trial
from receiver import Register, Uses, prepare

ROOT = Path(__file__).resolve().parent


def record(rows):
    buff = io.StringIO(newline="")
    csv.writer(buff, lineterminator="\n").writerows(rows)
    return buff.getvalue().encode("ascii")


def signals(frames):
    return tuple("".join("." if x is None else str(x) for x in channel)
                 for channel in zip(*frames))


def refs(uses):
    return "".join("EL"[i] for i in uses.records) or "-"


def acts(values, uses):
    return " ".join(prepare(values, uses)) or "-"


def calibrate(name, reverse, log):
    pairs = set()
    order = ROUNDS[name][::-1] if reverse else ROUNDS[name]
    for i, (length, later) in enumerate(order):
        r = Register()
        seq = episode(r, {0: (0, "01")}, 0, length, later, False)
        pair = r.isolated_pair()
        log.append((name, int(reverse), i, *signals(seq), *pair))
        pairs.add(pair)
    return frozenset(pairs)


def edit_value(values, links, i):
    work = list(values)
    work[i] ^= 1
    result = acts(work, links)
    work[i] ^= 1
    return result, acts(work, links)


def edit_reference(values, links):
    changed = Uses(tuple(1-i for i in links.records), links.delayed)
    result = acts(values, changed)
    original = Uses(tuple(1-i for i in changed.records), changed.delayed)
    return result, acts(values, original)


def edit_release(h, i):
    item = h[i]
    altered = item[0] + str(1-int(item[1]))
    changed = h._replace(**{("first", "second")[i]: altered})
    r = Register()
    trace = trial(r, changed)
    return r, signals(trace)[1]


def stage():
    cal = [("round", "reverse_order", "episode", "immediate", "received",
            "sent", "measured_age", "measured_test")]
    steps = [("episode", "immediate", "received", "sent", "age_E", "age_L",
              "measured_test", "change_B_E", "change_B_L")]
    world = [("episode", "first", "second", "gap", "source", "travel", "test",
              "exchange")]
    staged = [("episode", "round", "before", "links", "words", "edit_E", "edit_L",
               "swap_refs", "restore_edits", "opposite_order", "other_body",
               "restore_duration", "edit_B_E_links", "edit_B_L_links",
               "edit_B_E_words", "edit_B_L_words")]
    tables = {(name, rev): calibrate(name, rev, cal)
              for name in ROUNDS for rev in (False, True)}
    for serial, h in enumerate(histories()):
        key = f"{serial:04d}"
        world.append((key, h.first, h.second, h.gap, "EL"[h.source],
                      h.travel, h.test, h.exchange))
        actual, prefix, body, restored = (Register() for _ in range(4))
        trace = trial(actual, h)
        before = trial(prefix, h, disconnect=True)
        twin = trial(body, h._replace(exchange=1-h.exchange))
        reset = trial(restored, h, restore=True)
        assert before == trace[:len(before)] == reset[:len(before)]
        assert trace == twin
        early, late = (edit_release(h, i) for i in (0, 1))
        steps.append((key, *signals(trace), *(z.age for z in actual.entries),
                      actual.elapsed, early[1], late[1]))
        for name in ROUNDS:
            known = tables[name, False]
            prior = prefix.attach(known)
            links = actual.attach(known)
            values = actual.contents()
            words = acts(values, links)
            # Intervention on the stored contents after attaching but before use.
            a, b = (edit_value(values, links, i) for i in (0, 1))
            switched = edit_reference(values, links)
            assert a[1] == b[1] == switched[1] == words
            opposite = actual.attach(tables[name, True])
            clone, back = body.attach(known), restored.attach(known)
            e, l = (r.attach(known) for r in (early[0], late[0]))
            assert acts(values, opposite) == acts(body.contents(), clone) == words
            staged.append((key, name, refs(prior), refs(links), words,
                           a[0], b[0], switched[0], a[1], refs(opposite), refs(clone),
                           refs(back), refs(e), refs(l), acts(early[0].contents(), e),
                           acts(late[0].contents(), l)))
    return {f"{name}.csv": record(rows) for name, rows in
            (("calibration", cal), ("outside", world), ("signals", steps),
             ("prepared", staged))}


def manifest(files):
    return "".join(f"{sha256(b).hexdigest()}  {k}\n" for k,b in sorted(files.items())).encode()


def main():
    if not __debug__:
        raise SystemExit("Keep assertions on.")
    p = ArgumentParser(description=__doc__)
    p.add_argument("--create", type=Path, help="Save to a new directory, never overwrite.")
    args = p.parse_args()
    data = stage()
    data["prepared.sha256"] = manifest(data)
    if args.create:
        args.create.mkdir(parents=True, exist_ok=False)
        for name, body in data.items():
            (args.create/name).write_bytes(body)
    else:
        for name, body in data.items():
            assert (ROOT/"records"/name).read_bytes() == body, name
    print("Prepared all inputs and acts before evaluation.")
    print(data["prepared.sha256"].decode(), end="")


if __name__ == "__main__":
    main()
