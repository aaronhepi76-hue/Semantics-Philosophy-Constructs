"""Compare each pulse group and reconstruct every final load on two squares."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from groups import Groups, Record, check
from physical import Board, SQUARES, CENTRE, P


def main():
    b = Board(SQUARES)
    c = Board(SQUARES, dense=False)
    assert b.labels == c.labels and b.offset == c.offset and b.base == c.base
    d = 'D', CENTRE, 'r'
    result = {}
    for scenario in ('original', 'one_turn', 'both_turns', 'omit', 'repeated'):
        off = ({(-1, 1)} if scenario == 'one_turn'
               else {(-1, 1), (2, -1)} if scenario == 'both_turns' else set())
        rows = []
        for trial in (Record(b), Groups(c)):
            trial.form({P}, set(b.E)-{P}, b.L, cut=lambda q: q[4] in off)
            trial.read(watch=d, omit=d if scenario in ('omit', 'repeated') else None,
                       receiver_helper='helper' if scenario == 'repeated' else None)
            if scenario == 'repeated':
                trial.read(watch=d, silent=d)
            rows.append(trial)
        result[scenario] = check(*rows)
        assert (result[scenario]['shared'] > 0) == (scenario == 'repeated')
    return result


if __name__ == '__main__':
    print(json.dumps(main(), sort_keys=True, indent=2))
