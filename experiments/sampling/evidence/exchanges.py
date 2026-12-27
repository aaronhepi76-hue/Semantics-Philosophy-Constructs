"""Swap contributions after the seventh comparison. All inputs are generated locally."""
import copy
from itertools import product
from boundaries import run, ordinary, free, forecast
from reconstruct import LINK


def exchange_cases():
    for readings in product((0, 1), repeat=2):
        originals, stored = [], []
        def capture(t, worker, contacts):
            if t == 48:
                stored.append(copy.deepcopy((worker, contacts)))
        for d in (9, 10):
            originals.append(list(run(readings=readings, duplicates=(9, d), inspect=capture)))
        assert ordinary(originals[0], 49) == ordinary(originals[1], 49)
        assert stored[0][0].rows == stored[1][0].rows
        assert stored[0][1].retained == stored[1][1].retained
        changes = ('none', 'one', 'other', 'all', 'nearby', 'pockets', 'body', 'silent')
        for shift, op, value in product((0, 1), changes, (0, 1, None)):
            other_worker, other = stored[1-shift]

            def intervene(worker, bank):
                for key in bank.weights.keys() | other.weights.keys():
                    copy_key = (op == 'one' and key == LINK) or (op == 'other' and key != LINK)
                    if copy_key or op == 'all' or (op == 'nearby' and key == (4, 1, 5)):
                        bank.weights[key] = other.weights[key]
                if op == 'body':
                    worker.__dict__ = copy.deepcopy(vars(other_worker))
                if op == 'pockets':
                    bank.retained = copy.deepcopy(other.retained)

            case = list(run(readings=readings, duplicates=(9, 9+shift), value=value,
                            intervention=intervene, silence=op == 'silent'))
            moves = [[t-42, ports] for t, ports in free(case) if 47 <= t < 51]
            will_move = (shift == int(op in ('one', 'all'))) and op != 'silent'
            assert moves == ([[7, [1]]] if will_move else [])
            assert forecast(case) == (value if will_move else None)
            yield dict(shift=shift, previous=list(readings), operation=op, new=value,
                       impulse=case[49]['terms'], reaches=moves, answer=forecast(case))


def alterations():
    """The separate sweep that changes both duplicates. Intervene before the next display."""
    operations = ('intact', 'earlier', 'current', 'sever', 'delete_D', 'transplant_D',
                  'delete_G', 'transplant_motor', 'freeze_at_end', 'transplant_ordinary',
                  'empty_pocket')
    for profile, d in product(('short', 'full'), (9, 10)):
        other = []
        def save(t, worker, bank):
            if t == 46:
                other.append(copy.deepcopy((worker, bank)))
        list(run(profile, duplicates=(19-d, 19-d), inspect=save))
        other_worker, donor = other[0]
        for op, route, bit in product(operations, ('sample', 'request'), (0, 1)):
            earlier = []
            def change(t, worker, bank):
                if t in (25, 34):
                    earlier.append(bank.retained[1][2])
                if t in (28, 37):
                    if op == 'earlier':
                        bank.pending = earlier[-1]
                    if op == 'current':
                        bank.pending = bank.paths[1]
                    if op == 'sever':
                        bank.pending = ()
                if t != 46:
                    return
                if op == 'delete_D':
                    bank.weights[LINK] = 0
                if op == 'transplant_D':
                    bank.weights[LINK] = donor.weights[LINK]
                if op == 'delete_G' and profile == 'full':
                    bank.weights[0, 1, 7] = 0
                if op == 'transplant_motor':
                    bank.weights = donor.weights.copy()
                    bank.last = donor.last.copy()
                    bank.support = donor.support.copy()
                if op == 'transplant_ordinary':
                    worker.__dict__ = copy.deepcopy(vars(other_worker))
                if op == 'empty_pocket':
                    bank.retained.clear()
            case = list(run(profile, route, duplicates=(d, d), value=bit, inspect=change,
                            freeze_at=47 if op == 'freeze_at_end' else None))
            yield dict(profile=profile, route=route, dups=[d, d], operation=op, value=bit,
                       before=case[50]['stored'], final=forecast(case), free=[], job=[],
                       strokes=[[t-42, ports] for t, ports in free(case) if 47 <= t < 51],
                       terms=case[49]['terms'])
