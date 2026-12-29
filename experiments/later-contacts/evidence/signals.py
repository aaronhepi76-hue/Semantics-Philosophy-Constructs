"""Run the original contact machines independently. Close each after use."""
import hashlib
from pathlib import Path
import sys

EARLIER = Path(__file__).resolve().parents[2] / "without-a-dictionary/evidence"
for filename, checksum in (
    ("parts.py", "2e6f7fe7e51f0c250634a6732f98275bc8b944f53d0f93a65f366499af823fa3"),
    ("contacts.py", "0fb39e38d023352f71c5301f6701a31bc8c595a1324f6219b8c3fd1a156e4fe8"),
):
    if hashlib.sha256((EARLIER / filename).read_bytes()).hexdigest() != checksum:
        raise RuntimeError("expected the original contact machines")
sys.path.insert(0, str(EARLIER))
try:
    from parts import Engine
    import contacts
finally:
    sys.path.pop(0)


def _close(g, requests):
    """The local report uses only free edge deliveries, in their private alphabet."""
    received = []
    for sender, pin, value in requests:
        g.offer(sender, pin, value)
        while (active := next((p for p in g.names if g.enabled(p)), None)):
            event = g.step(active)
            if event.send is not None and event.to is None:
                tag, letter = event.send
                if tag != "edge" or len(letter) != 2:
                    raise ValueError("unexpected free delivery")
                received.append((0, (int(letter[0]),), int(letter[1])))
    for source, port in g.wires:
        g.unwire(source, port)
    for source in g.names:
        assert g.view(source)[0] == "start"
        g.remove(source)
    assert not g.names and not g.wires
    return tuple(received)


def physical(law="112", requests="02"):
    g = Engine()
    g.add("sense", contacts.sense())
    g.add("motor", contacts.motor(law))
    g.wire("sense", "move", "motor", "move")
    g.wire("motor", "result", "sense", "answer")
    return _close(g, (("sense", "start", symbol) for symbol in requests))


def words(tokens="W to X X to X"):
    g = Engine()
    g.add("utterance", contacts.utterance())
    return _close(g, (("utterance", "token", word) for word in tokens.split()))


def numbers(k, requests="456"):
    g = Engine()
    g.add("calculate", contacts.calculate())
    g.add("structure", contacts.structure())
    g.add("evaluator", contacts.evaluator(k))
    g.wire("calculate", "term", "structure", "term")
    g.wire("structure", "operand", "evaluator", "operand")
    g.wire("evaluator", "result", "calculate", "answer")
    return _close(g, (("calculate", "start", symbol) for symbol in requests))
