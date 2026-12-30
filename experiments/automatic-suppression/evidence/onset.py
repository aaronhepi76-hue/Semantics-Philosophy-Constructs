"""Check the earlier onset in the saved record and whose silence a route permits."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from crossed import A, F, cycle, drives, expression, prepare
from bench import emit


def paired():
    out = {}
    for tag, omission in [('intact', ''), ('without_final_R_increases', 'R')]:
        s = prepare(1, 1)
        path, read = cycle(s, final=omission)
        probes = [expression(drives(z)) for z in (s,) + path[:6]]
        assert read == F(1, 2)
        assert probes[:3] == [[0, 3, 3, 2]]*3
        assert probes[3:5] == [[0, 2, 2, 0]]*2
        assert probes[5] == ([0, 2, 2, 0] if omission else [0, 1, 1, -2])
        assert all([int(v > 0) for v in row] == [0, 1, 1, 0] for row in probes[3:6])
        assert probes[6][-1] == (2 if omission else 0)
        out[tag] = probes
    return out


def single():
    s = cycle(prepare(1, 1))[0][-1]
    cases = {}
    for sender, partner in [('X','Y'),('Y','X')]:
        one = A.send(s,'C')
        two = A.send(one,'D',sender)
        for keep in (True,False):
            three = A.send(two,'', 'XYR' if keep else sender + 'R')
            signed = A.read(three,sender)
            four = A.send(three,'','XY')
            five = A.send(four,'XY','R')
            assert A.has(three,partner) == keep and A.has(three,'R')
            assert signed == (F(29,2) if keep else -F(27,4))
            assert four.pulses == (A.bits(sender) if keep else 0)
            assert A.has(five,'R') == keep
            cases[sender+(' intact' if keep else ' withhold '+partner)] = {
                'active_2_through_5':[A.pulses(v) for v in (two,three,four,five)],
                'drive_at_admitted_site_before_4':str(signed)}
    return cases


if __name__ == '__main__':
    emit({'fresh_probes_x4_at_start_then_after_each_of_first_six':paired(),
          'single_admissions_after_first_joint':single()})
