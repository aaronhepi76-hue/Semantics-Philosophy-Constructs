"""A symbolic contact path with no word, rail, location or spatial input."""
from collections import Counter
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from exposures import issue, magnitudes, subsets
from recipient import Arithmetic


def alone(digits, changes=None, connected=True):
    module = Arithmetic()
    return [module.contact(value, (changes or {}).get(i), connected)
            for i, value in enumerate(digits, 1)]


def last(contacts):
    return [c["received"][-1] for c in contacts]


def check(case):
    values = magnitudes(case)
    complete = tuple(issue(values))
    counts = Counter()
    identity = complement = 0
    for indices in subsets(len(values)):
        selected = [values[i] for i in indices]
        generated = tuple(issue(selected))
        received = alone(generated)
        assert last(received) == selected
        assert [step["mark"] for step in received] == [
            "even" if v % 2 == 0 else "odd" for v in selected]
        counts[len(indices)] += 1
        # Contrast filtering before issue with deleting the same positions
        # after issue. Only the former is inside the ordinary sample law.
        kept = [complete[i] for i in indices]
        changed = alone(kept)
        last_actual = 0
        for at, result in zip(indices, last(changed)):
            encoded_from = (values[at-1] % 2) if at else 0
            expected = values[at] - encoded_from + last_actual
            assert result == expected
            identity += int(result % 2 == values[at] % 2)
            complement += int(result % 2 != values[at] % 2)
            last_actual = result % 2
        if selected == [1, 1]:
            assert generated == ("n(1)", "n(0)")
    assert sum(counts.values()) == 64
    assert identity + complement == 192
    no_second = list(values[:1]+values[2:])
    unsampled = alone(issue(no_second))
    lost = alone(complete[:1]+complete[2:])
    assert last(unsampled) == no_second
    assert last(lost)[0] == no_second[0]
    assert last(lost)[1] == 1 and last(unsampled)[1] == 2
    assert all(a % 2 != b % 2 for a, b in zip(last(lost)[1:], no_second[1:]))
    assert last(alone(complete)) == list(values)
    return dict(sampled_by_size=counts, correct_parities_after_deletion=identity,
                reversed_parities_after_deletion=complement, original=alone(complete),
                second_not_sampled=unsampled, second_lost=lost)


def isolated():
    digits = tuple(issue(magnitudes("first")))
    normal = alone(digits)
    changed = alone(digits, {4: 1})
    cut = alone(digits, connected=False)
    # Holding the setting into term 5 at zero blocks propagation of the edit.
    broken = alone(digits, {4: 1}, connected=False)
    assert normal[:3] == changed[:3] and normal[3]["term"] == changed[3]["term"]
    assert changed[4]["term"] == "1+1" and normal[4]["term"] == "1+0"
    assert cut[4]["term"] == broken[4]["term"] == "1+0"
    assert normal == alone(digits)
    return dict(digits=digits, changed_return=changed, no_feedback=cut, changed_without_feedback=broken)


if __name__ == "__main__":
    print(json.dumps(dict(first=check("first"), second=check("second"), isolated=isolated()),
                     sort_keys=True, indent=2))
