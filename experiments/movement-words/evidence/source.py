"""Use exactly the earlier switch receiver, emitter and many-line family."""
from hashlib import sha256
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parents[1] / "new-switch" / "evidence"
for name, expected in {
    "connections": "373f0832f671573235260575fb2aea83cb6cd81c1b330e53b5bf0be24bbfda22",
    "switches": "225e85281773616bf65ca11528767dee04625be29fbe6bcd02a32546d61781e9",
    "memory_cases": "658df5638b06f828e4ef348dd0bc661b07102b6620f3e867559d06acda0b2421",
}.items():
    if sha256((PRIOR / (name + ".py")).read_bytes()).hexdigest() != expected:
        raise ValueError("changed prior source " + name)
sys.path.insert(0, str(PRIOR))
from switches import Bench, Inlet, send, run
from memory_cases import emit, separate, names
from connections import Starts, OPEN


def one(controls, permitted, driver):
    if not permitted or driver not in permitted or not set(permitted) <= set(controls):
        raise ValueError("expected true driver among the selected controls")
    b = Bench({"W": driver})
    b.read("W")
    for last in controls:
        for name in (*[x for x in controls if x != last], last):
            if name == last and last not in permitted:
                b.deliver("W")
            b.operate(name)
            if name == driver:
                b.take("W")
        if last in permitted:
            b.deliver("W")
    return b


def register(bench):
    inbox = Inlet()
    replies = []
    for event in bench.contacts:
        send(inbox, event)
        replies.append(inbox.receiver.address("W"))
    return inbox.receiver, replies
