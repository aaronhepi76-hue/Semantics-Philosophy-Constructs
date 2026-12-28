"""Connect the proposed examiner of its own activity to the unchanged body."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from body import operate, SETUPS
from observer import Practice, Question

EARLIER = tuple(k for k in SETUPS if k[0] == k[2] or k[1] == k[3])
LATER = tuple(k for k in SETUPS if k not in EARLIER)
FURTHER = (1, 1, 0, 0, 0)
CONTROL = (1, 1, 0, 0, 1)

# The questioner supplies a setting change and its correspondence to a register.
# The observer must work out any consequences. It is never told a history number.
QUESTIONS = dict(first_new=Question(read=0), second_new=Question(read=2),
                 fresh_first=Question(set_to=((0,1),)), fresh_second=Question(set_to=((2,1),)),
                 fresh_both=Question(set_to=((0,1),(2,1))),
                 last_change_absent=Question(set_to=((4,0),)),
                 last_change_present=Question(set_to=((4,1),)))


def show(bits):
    return {frozenset(): 'conflict', frozenset({0}): '0', frozenset({1}): '1',
            frozenset({0,1}): 'open'}[frozenset(bits)]


def observe(practice, settings, *, wires=False, values=(0,0)):
    """Persistent observer, reset body. No feedback about correctness."""
    diary = []
    for setup in settings:
        prediction = []
        trial = operate(setup, values, reversed_wires=wires,
                        before=lambda marks: prediction.append(show(practice.before(marks))))
        marks = tuple(trial.probe.slots)
        assert len(prediction) == 1
        practice = practice.given(marks, trial.probe.act)
        diary.append((marks, prediction[0], trial.probe.act, len(practice.accounts)))
    return practice, diary


def prepare(wires=False, unrestricted=False):
    base, diary = observe(Practice.start(unrestricted), EARLIER, wires=wires)
    control, other = observe(base, (CONTROL,), wires=wires)
    later, last = observe(base, (FURTHER,), wires=wires)
    return (base, control, later), (diary, other, last)


def inspect(practice, setup, *, values=(0,1), wires=False, sealed=(), lost=()):
    """On each new case the old experience is fixed. Snapshot before step 49."""
    prediction = []
    def at_48(marks):
        prediction.append((marks, practice.before(marks)))
    trial = operate(setup, values, before=at_48, reversed_wires=wires, sealed=sealed, lost=lost)
    probe = trial.probe
    (marks, expected), = prediction
    assert marks == tuple(probe.slots)
    work = practice.consider(marks, probe.act)
    return probe, expected, work


def use(work, probe, question, *, available=None, route='intact'):
    """Only a unique, sufficient request can open an envelope in the normal version."""
    access = probe.sealed if available is None else available
    calls = work.requests(question, access)
    if len(calls) != 1:
        return calls, None, None, work
    call, = calls
    # These are tests imposed on copies by the outside investigator.
    if route == 'unavailable':
        return calls, None, None, work
    if route == 'substitute':
        call, = (i for i in access if i != call)
    probe.raised.append(call)
    response = probe.open(call)
    return calls, call, response, work.receive(call, response)
