"""Run the optional offline comparison on disposable copies. See README.md."""
import argparse
import gzip
import json
import os
import platform
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import baseline as base
import sweep
from baseline import require

PY = [sys.executable, '-ISB', str(HERE / 'baseline.py')]
VERSION = '0.0.26'


def run(cmd, cwd, data=None, code=0, env=None):
    t = time.perf_counter_ns()
    p = subprocess.run(cmd, cwd=cwd, input=data, capture_output=True,
                       timeout=180, env=env)
    ms = (time.perf_counter_ns() - t) / 1e6
    require(p.returncode == code, (cmd, p.returncode, p.stdout[-600:], p.stderr[-800:]))
    return ms, p.stdout


def copy_package(name, path):
    path.mkdir()
    for f in (HERE / name).iterdir():
        if f.suffix == '.blood' or f.name == 'package.lock':
            shutil.copyfile(f, path / f.name)


def test(path, *args, fails=0, total=5, fresh=False):
    env = os.environ.copy()
    if fresh:
        env['BLOOD_NO_VERDICT_CACHE'] = '1'
    ms, raw = run(['blood', '--json', 'test', '--offline', *args], path,
                  code=int(bool(fails)), env=env)
    x = json.loads(raw)
    require((x['picked'], x['passed'], x['failed'], x['refused'], x['skipped']) ==
            (total, total - fails, fails, 0, 0), 'unexpected test result')
    require(x['executed'] + x['cached'] == total, 'missing test')
    if fresh:
        require(x['cached'] == 0, 'fresh test was cached')
    record = {k: x[k] for k in ('executed', 'cached', 'failed')}
    record['ms'] = round(ms, 3)
    record['reused'] = [choice['name'] for choice in x['choices'] if choice['cached']]
    return record, x['choices']


def test_cycle(d):
    copy_package('marks', d)
    source = d / 'observations_tests.blood'
    good = source.read_text()
    require(good.count('if kinds == 2') == 1, 'changed test oracle')
    first, _ = test(d)
    warm, _ = test(d)
    source.write_text(good.replace('if kinds == 2', 'if kinds >= 2'))
    edited, choices = test(d, fails=1)
    failed = [c for c in choices if c['observation']['stop'] == 'Failed']
    require(len(failed) == 1 and 'match all eight' in failed[0]['name']
            and '15 != 7' in failed[0]['observation']['detail'], 'wrong failure')
    source.write_text(good)
    restored, _ = test(d)
    fresh, _ = test(d, fresh=True)
    return dict(first=first, unchanged=warm, edited=edited, restored=restored, forced=fresh)


def witness(d):
    # Adding a print requires native execution. Keep it outside the timed tests.
    source = d / 'search_tests.blood'
    good = source.read_text()
    source.write_text(good.replace('// The optional native demo prints the witness here.',
        'dbg("witness kinds=$kinds first=$left,$right common=$next")'))
    try:
        _, report = run(['blood', 'test', '--offline', '--show-output', '-k', 'search for'], d)
    finally:
        source.write_text(good)
    result = [tuple(map(int, m)) for m in re.findall(
        rb'witness kinds=(\d+) first=(\d+),(\d+) common=(\d+)', report)]
    require(sorted(r[0] for r in result) == [2, 3], 'missing trace')
    for q, *bits in result:
        require(tuple(bits) in base.collisions(q), 'incorrect counterexample')
    return result


def shrink(d):
    d.mkdir()
    for name in ('package.blood', 'package.lock', 'marks.blood'):
        shutil.copyfile(HERE / 'marks' / name, d / name)
    shutil.copyfile(HERE / 'overclaim.txt', d / 'challenge_tests.blood')
    _, generated = test(d, '--engine', 'vm', '--seed', '0', fails=1, total=1)
    fault = generated[0]['observation']
    short = fault['reduced']
    require(fault['original'].endswith('_0_2_0') and short.endswith('_0_1_0'),
            'unexpected draws for the pinned version')
    _, result = test(d, '--engine', 'vm', '--replay', short, fails=1, total=1)
    replay = result[0]['observation']
    require(replay['original'] == short and
            replay['detail'] == fault['detail'] == 'assertion_failed: 15 != 7', 'replay drifted')
    return {k:fault[k] for k in ('original', 'reduced', 'probes', 'detail')}


def build(d):
    copy_package('lights', d)
    times = {}
    for target, exe in [('lights.main', 'scan'), ('lights.grouped.main', 'group'),
                        ('lights.project.main', 'project'), ('lights.sweep.main', 'sweep')]:
        ms, _ = run(['blood', 'build', target, '--offline', '--release', '-o', exe], d)
        times[exe] = round(ms, 3)
    return times


def control(d, data):
    # Give 2719 the retained-view label from 87. Leave the originals alone.
    rows = base.decode(data)
    a, _, j = rows[2718]
    require(rows[86][0] == a and rows[86][2] != j, 'wrong control pair')
    rows[2718] = (a, rows[86][1], j)
    changed = b''.join(base.ROW.pack(*r) for r in rows)
    wanted = base.grouped(rows)
    require(wanted[0] == 1318 and wanted[1] > 0 and wanted == base.scan(rows), wanted)
    for name in ('scan', 'group'):
        actual = run([d / name], d, changed)[1]
        require(tuple(map(int, actual.split())) == wanted, 'missed control')
        run([d / name], d, data[:-1], code=2)
    run([d / 'project'], d, b'bad archive', code=2)
    return wanted


def separation_controls(d):
    # The archive cannot expose a missing fourth field or every high bit.
    # Force each bit of each column to be the sole decisive difference.
    blank = sweep.SIX.pack(0, 0, 0, 0, 0, 0)
    checked = 0
    for field in range(6):
        for bit in range(16):
            row = [0]*6
            row[field] = 1 << bit
            if field != 5:
                row[5] = 1
            data = blank + sweep.SIX.pack(*row)
            got = run([d / 'sweep'], d, data)[1]
            expected = []
            for selection in range(16):
                separates = field == 0 or (field < 5 and bool(selection & (1 << (field-1))))
                expected.append((selection, 2, 0, 0, 0) if separates else (selection, 1, 1, 1, 2))
            sweep.check(got, expected)
            checked += 1
    limit = sweep.SIX.pack(0, 0, 0, 0, 0, 0) * 65534 + sweep.SIX.pack(0, 0, 0, 0, 0, 65535)
    sweep.check(run([d / 'sweep'], d, limit)[1], [(s, 1, 1, 1, 65535) for s in range(16)])

    # Deliberately outside the motion law. Both change patterns have the
    # same sign at the first site. Exchanging their visit patterns changes
    # the complete relation while leaving the selected local pairs identical.
    def synthetic(v1, v2):
        observations = [
            [[4, 3, 'above', v1], [5, 3, 'above', 'again']],
            [[4, 3, 'above', v2], [5, 3, 'below', 'again']]]
        return (json.dumps(dict(observations=observations)) + '\n').encode()
    mock = gzip.compress(synthetic('again', 'new') * (base.N - 1) + synthetic('new', 'again'))
    packed = run([d / 'project'], d, mock)[1]
    require(packed == base.ROW.pack(0, 0, 0) * (base.N - 1) + base.ROW.pack(0, 0, 1),
            'answer leaking into local view')
    for method in ('group', 'scan'):
        require(run([d / method], d, packed)[1] == b'6440 6440\n', 'missed synthetic conflict')
    return dict(single_bit_checks=checked, longest_input=65535, synthetic_conflicts=6440)


def survey(d, repetitions):
    base.verify_inputs()
    base.check_marks()
    data = base.encode()
    answer = base.check_encoding(data)
    require(answer == (1318, 0), 'checked answer changed')
    version = run(['blood', '--version'], d)[1].decode().strip()
    require(version.startswith('blood ' + VERSION + ' '), 'use Blood ' + VERSION)
    out = dict(version=version, python=platform.python_version(),
               platform=platform.system() + ' ' + platform.machine(), answer=answer)
    cycles = [test_cycle(d / f'marks{i}') for i in range(3)]
    out.update(cycles=cycles, witnesses=witness(d / 'marks0'), shrink=shrink(d / 'challenge'))
    binaries = d / 'lights'
    out['build_ms'] = build(binaries)
    out['changed_answer'] = control(binaries, data)
    out['controls'] = separation_controls(binaries)
    cases, truth = sweep.example()
    packed = list(sweep.PACKED.iter_unpack(cases))
    # Complement every label. This changes the codes but preserves all equality tests.
    sweep.check(run([binaries / 'sweep'], d, bytes(v ^ 255 for v in cases))[1], truth)
    run([binaries / 'sweep'], d, cases[:-1], code=2)
    run([binaries / 'sweep'], d, b'', code=2)
    out['sweep'] = truth
    expected = b'1318 0\n'
    gz = base.LIGHTS.read_bytes()
    marks = (str([(base.collisions(q), base.collisions(q, True)) for q in [2, 3]]) + '\n').encode()
    tasks = {
        'Python marks': (PY + ['marks'], None, marks),
        'Python pairs': (PY + ['scan'], data, expected),
        'Blood pairs': ([binaries / 'scan'], data, expected),
        'Python groups': (PY + ['group'], data, expected),
        'Blood groups': ([binaries / 'group'], data, expected),
        'Python prepare': (PY + ['encode'], None, data),
        'Blood prepare': ([binaries / 'project'], gz, data),
        'Python archive': (PY + ['direct'], None, expected)
    }
    timings = {key: [] for key in tasks}
    timings.update({'Blood archive': [], 'Python prepare then Blood pairs': []})
    for i in range(repetitions):
        # Alternate order. Processes are new, files and toolchains may be warm.
        for key in list(timings)[::(-1 if i%2 else 1)]:
            if key in tasks:
                cmd, buf, target = tasks[key]
                ms, value = run(cmd, d, buf)
            else:
                t = time.perf_counter_ns()
                if key == 'Blood archive':
                    encoded = run([binaries / 'project'], d, base.LIGHTS.read_bytes())[1]
                    exe = 'group'
                else:
                    encoded = run(PY + ['encode'], d)[1]
                    exe = 'scan'
                value = run([binaries / exe], d, encoded)[1]
                ms = (time.perf_counter_ns() - t) / 1e6
                require(encoded == data, 'different labels in pipeline')
                target = expected
            require(value == target, f'{key} changed the result')
            timings[key].append(round(ms, 3))
    # Contrast a warm in-memory Python calculation with a fresh Blood process.
    # Include the Python startup-free grouped count to expose the cost of launching Python.
    for label in ('Python sweep in memory', 'Blood sweep', 'Python groups in memory'):
        timings[label] = []
    decoded = base.decode(data)
    for i in range(repetitions):
        for label in ('Python sweep in memory', 'Blood sweep', 'Python groups in memory')[::(-1 if i%2 else 1)]:
            t = time.perf_counter_ns()
            if label == 'Blood sweep':
                ms, raw = run([binaries / 'sweep'], d, cases)
                sweep.check(raw, truth)
            else:
                several = label == 'Python sweep in memory'
                got = sweep.measure(packed) if several else base.grouped(decoded)
                ms = (time.perf_counter_ns() - t) / 1e6
                require(got == (truth if several else answer), 'wrong in-memory answer')
            timings[label].append(round(ms, 3))
    out['elapsed_ms'] = timings
    out['median_ms'] = {k:statistics.median(v) for k, v in timings.items()}
    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repeat', type=int, default=9)
    args = parser.parse_args()
    require(args.repeat > 0, 'at least one run')
    with tempfile.TemporaryDirectory(prefix='blood-trial-') as tmp:
        print(json.dumps(survey(Path(tmp).resolve(), args.repeat), indent=2))
