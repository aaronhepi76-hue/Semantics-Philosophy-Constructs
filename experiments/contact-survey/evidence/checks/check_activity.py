"""Test only the recording and resumption logic. The activity readings are synthetic."""
from tempfile import TemporaryDirectory
from pathlib import Path
import time
import threading
from itertools import cycle
from unittest.mock import patch
import ada_colab as ac

meter = ac.SurveyActivity


def clean():
    ac.insist(not any(t.name == 'Ada-device-activity' for t in threading.enumerate()), "live meter")


def test_meter():
    numbers = cycle([0, 100, None, -17, 150])
    def fake():
        return next(numbers)
    with meter("cpu", 0.003, fake, True) as m:
        # The window ends only after at least one complete cycle, or failure.
        limit = time.monotonic() + 2
        while m.snapshot()['unavailable'] < 3 and time.monotonic() < limit:
            time.sleep(.003)
    clean()
    stats = m.snapshot()
    ac.insist(stats['observed_utilization_samples'] >= 2 and stats['unavailable'] >= 3,
              "observed and missing measurements")
    ac.insist(0 < stats["mean_gpu_percent"] < 100, "real zeros must be included")
    def unavailable():
        raise RuntimeError('counter unavailable')
    with meter('cpu', .002, unavailable, True) as m:
        m.stop.wait(.04)
    ac.insist(m.snapshot()['unavailable'] and m.snapshot()['mean_gpu_percent'] is None, "missing counter")
    clean()
    def slow():
        time.sleep(.018)
        return 50
    with meter('cpu', .003, slow, True) as m:
        m.stop.wait(.1)
    ac.insist(m.snapshot()['missed_intervals'] > 0, 'late readings')
    clean()


def run(tmp, end, error=None):
    b = ac.RecordBook(tmp, ac.VERSION, 2801, True)
    def panel(i, seed):
        return ac.make_panel(i, seed, (7,10))
    original = ac.measured_hist
    def intercept(p, *args):
        if p['number'] == 9 and error:
            raise error
        return original(p, *args)
    with patch.object(ac, "measured_hist", intercept):
        ac.run_series(b, "cpu", (11, 4), 2801, end, time.monotonic()+60,
                      chunk_limit=3, factory=panel, verbose=False)
    return ac.RecordBook(tmp, ac.VERSION, 2801, True)


def rows(b):
    return [record for f in ac.block_paths(b.blocks) for record in ac.read_block(f)['rows']]


def test_interruption(tmp):
    control = run(tmp/'base', 21)
    baseline = rows(control)
    ac.insist(len(baseline) == 21, "base rows")
    stream = cycle([0, 100, None])
    with patch.object(ac, 'SurveyActivity', lambda d: meter(d, .002, lambda: next(stream), True)):
        for mode, error in [('normal', None),('manual', KeyboardInterrupt()),
                            ('fault', RuntimeError('injected failure'))]:
            target = tmp/mode
            try:
                run(target, 21, error)
            except RuntimeError as caught:
                ac.insist(caught is error, "unexpected failure")
            else:
                ac.insist(mode != 'fault', "lost injected fault")
            clean()
            completed = run(target, 21)
            clean()
            ac.insist(ac.serialize(rows(completed)) == ac.serialize(baseline), "row mismatch")
            rate = completed.telemetry
            ac.insist(rate["observed_utilization_samples"] > 0, "meter was active")
            ac.insist(rate["verified_new_states"] == (21-rate['start_id'])*4**7, "meter coverage")
            print(mode, "21 rows agree after replay")


if __name__ == '__main__':
    ac.torch.set_num_threads(min(3, ac.torch.get_num_threads()))
    test_meter()
    print("Injected idle, busy, missing, invalid and slow readings handled.")
    with TemporaryDirectory() as name:
        test_interruption(Path(name))
    print("Synthetic counter checks complete. No CUDA performance measurement.")
