"""The investigator's comparisons. The recipient never receives these sets."""
from collections import defaultdict, Counter
from itertools import product
from contacts import (TERMS, KEYS, SOURCES, ROUTES, EDITS, episode, expose, worlds, swap)


def events(row, name):
    return [event[1] for event in row["events"] if event[0] == name]


def record(row):
    return tuple(events(row, "letters")), "".join(events(row, "reply"))


def show_up_to(log, size):
    readings, trace = record(log)
    return readings[:size], trace[:size]


def changes(x, z):
    return (x[0][0] != x[1][0], x[0][1] != x[1][1], z[0] != z[1])


def classify(cases):
    # Each case is (accessible record, actual hidden ending).
    group = defaultdict(set)
    counts = Counter()
    for readings, ending in cases:
        group[readings].add(ending)
        counts[readings] += 1
    counts_out = dict(worlds=sum(counts.values()), reports=len(group),
                      unique_reports=sum(len(x) == 1 for x in group.values()),
                      unique_worlds=sum(counts[k] for k, v in group.items() if len(v) == 1))
    return group, counts_out


def partitions(rows):
    views = {
        "one_exposure": lambda x, z: (x[0], z[0]),
        "letters_only": lambda x, z: x,
        "replies_only": lambda x, z: z,
        "both_contacts": lambda x, z: (x, z),
        "all_three_changes": changes,
        "first_change_and_reply_change": lambda x, z: changes(x, z)[::2],
        "agreement_alone": lambda x, z: changes(x, z)[0] == changes(x, z)[2],
        "lose_slot_order": lambda x, z: (tuple("".join(sorted(a)) for a in x), z),
        "reply_order_unknown": lambda x, z: (x, "".join(sorted(z))),
        "full_ending_exposed": lambda x, z: (x, z)
    }
    data, classes = [], {}
    for source in SOURCES:
        part = [r for r in rows if r["source"] == source]
        def put(name, cases):
            groups, counts = classify(cases)
            classes[source, name] = groups
            data.append(dict(source=source, view=name, **counts))
        for name, view in views.items():
            if name == "full_ending_exposed":
                put(name, [((r["first"], r["ending"]), r["ending"]) for r in part])
            else:
                put(name, [(view(*record(r)), r["ending"]) for r in part])
        put("key_known", [((record(r), r["key"]), r["ending"]) for r in part])
        # Keep the displayed terms. Expand the admitted worlds, admitting either
        # recoding at time two, or an independently supplied term at time two.
        drift, other = [], []
        for r in part:
            x, z = record(r)
            for k in KEYS:
                j = expose([], (*x[1], r["ending"]), source, k)
                drift.append(((x, z[0] + j.reply), r["ending"]))
            for alternative in TERMS:
                j = expose([], (*alternative, r["ending"]), source, r["key"])
                other.append(((x, z[0] + j.reply), r["ending"]))
        put("key_may_change", drift)
        put("second_reference_may_differ", other)
    annotated = []
    for r in rows:
        x, z = record(r)
        groups = classes[r["source"], "both_contacts"]
        d1, d2, dz = changes(x, z)
        annotated.append(dict(source=r["source"], first=x[0], second=x[1],
            ending=r["ending"], key=r["key"], trace=z, first_change=int(d1),
            second_change=int(d2), reply_change=int(dz), compatible="".join(sorted(groups[x,z]))))
    return data, annotated


def extend(rows, trials):
    """Appraise three continuations only after their records exist."""
    output, examples = [], []
    for source in SOURCES:
        part = [r for r in rows if r["source"] == source]
        for rule in ("recipient", "always_ab", "change_first"):
            cases = []
            if rule == "recipient":
                for r in trials:
                    if (r["source"], r["route"], r["edit"]) == (source, "time", "intact"):
                        cases.append((record(r), r["ending"]))
            else:
                for r in part:
                    x, z = record(r)
                    choice = "ab" if rule == "always_ab" else swap(x[1][0]) + x[1][1]
                    third = expose([], (*choice, r["ending"]), source, r["key"])
                    cases.append(((x + (choice,), z + third.reply), r["ending"]))
            group, counts = classify(cases)
            output.append(dict(source=source, rule=rule, **counts))
            for ((marks, trace), ending) in cases:
                examples.append(dict(source=source, rule=rule, first=marks[0], second=marks[1],
                    third=marks[2], trace=trace, ending=ending,
                    compatible="".join(sorted(group[marks,trace]))))
    return output, examples


def response_trials(trials):
    # All interventions are separate episodes started from fresh copies.
    def index(r):
        return (r["source"], r["first"], r["second"], r["ending"], r["key"], r["route"])
    base = {index(r): r for r in trials if r["edit"] == "intact"}
    result = []
    for source, route, edit in product(SOURCES, ROUTES, EDITS):
        group = [r for r in trials if (r["source"], r["route"], r["edit"]) == (source, route, edit)]
        def count(e):
            return sum(events(r, e)[-1] != events(base[index(r)], e)[-1] for r in group)
        result.append(dict(source=source, route=route, edit=edit, pairs=len(group),
                      changed_choices=count("choose"), changed_presentations=count("letters"),
                      changed_last_replies=count("reply")))
    return result


def alternatives():
    # The three named rivals are run with the same candidate terms.
    stimulus = ("aa", "ba", "ab", "bb")
    named = [episode("original", "aa", "ba", rule, k, "time")
             for rule, k in product(("p", "q", "either"), KEYS)]
    profiles = []
    for n in range(1, 5):
        prefix = stimulus[:n]
        observed = "".join("uv"[int(s[0] == "b")] for s in prefix)
        for answers, k in product(product("ab", repeat=4), KEYS):
            table = dict(zip(TERMS, answers))
            traces = "".join(k[int(table[s] == "b")] for s in prefix)
            if traces == observed:
                profiles.append(dict(seen=" ".join(prefix), record=observed,
                    outputs_aa_ab_ba_bb="".join(answers), key=k,
                    first_slot_matters=answers[:2] != answers[2:],
                    second_slot_matters=(answers[0] != answers[1] or answers[2] != answers[3])))
    return named, profiles


def study():
    clean = [episode(*case) for case in worlds()]
    trials = [episode(*case, route, edit) for case in worlds()
              for route, edit in product(ROUTES, EDITS)]
    summary, rows = partitions(clean)
    last, expanded = extend(clean, trials)
    named, profiles = alternatives()
    return {"receptions.jsonl": clean, "comparisons.jsonl": trials,
            "views.csv": summary, "two.csv": rows, "three.csv": expanded,
            "continuations.csv": last, "interventions.csv": response_trials(trials),
            "rivals.jsonl": named, "tables.csv": profiles}
