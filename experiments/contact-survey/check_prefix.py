"""Recalculate two progress counters without access to a run or a GPU.

This is an examiner's check of a known schedule, not a new observation.
It uses the same example generator and pair calculation as the survey.
It does not read, verify or write a saved checkpoint. Requires CPU PyTorch
and NumPy for the shared module. Run with an explicit number of complete
panels, e.g. python3 check_prefix.py 80 --seed 2801.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'evidence' / 'checks'))
from ada_colab import make_panel, predicted_bits


def visible(panel):
    """Can a list allow 1 under the pairs but lose it under the extra triple?"""
    k, events, pairs = panel['k'], panel['events'], panel['gates']
    with_pairs = predicted_bits(k, events, pairs)[1]
    # With the extra restriction at least one of those three controls must
    # be off. Forbid each control separately using a repeated literal and
    # take the union. The examiner knows which three. The recipient does not.
    with_triple = 0
    for control in panel['hidden']:
        forced_off = pairs + ((control, control),)
        with_triple |= predicted_bits(k, events, forced_off)[1]
    if with_triple & ~with_pairs:
        raise ValueError('An extra restriction cannot create a possible 1.')
    return bool(with_pairs & ~with_triple)


def count(n, seed):
    subsets = changes = states = 0
    for i in range(n):
        panel = make_panel(i, seed)
        subsets += 1 << panel['m']
        states += 4 ** panel['k']
        changes += int(visible(panel))
    return subsets, changes, states


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('completed', type=int, help='Number fully saved, excluding a partial panel')
    parser.add_argument('--seed', type=int, default=2801)
    args = parser.parse_args()
    if args.completed < 0:
        parser.error('Use a nonnegative number of completed panels.')
    lists, changed, states = count(args.completed, args.seed)
    print(f'{args.completed:,} panels, {lists:,} active lists, {changed:,} panels expose an extra restriction.')
    print(f'{states:,} states in completed panels. Schedule check only.')
