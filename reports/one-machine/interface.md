# Adding a process to the same apparatus

[Return to the worked example](README.md) · [Interpreter](../../experiments/one-machine/evidence/host.py) · [Replay or try another word](../../experiments/one-machine/README.md)

An outlet of one process can feed an inlet of another. A process is permitted to read its own control, the letter at its own head and a delivered input in a receiving state. A process cannot ask for a snapshot of the apparatus. The examiner can take one. The distinction matters whenever an earlier difference reaches one part of Ada but has yet to affect another.

## The description

Each program has a starting state, a set of states requiring an arrival and a finite table. Each input key consists of a state, the present tape symbol and either one (inlet, letter) pair or no input. Each result gives a new state, a symbol to write, motion by −1, 0 or +1 and optionally one (outlet, letter) pair. The names and delivered letters are nonempty strings. The empty string on a tape means blank.

The description is data. There is no row containing a command to run an outside program. Decide in advance which contacts reach it. Enter a row for each local case it can handle. An absent row stops that local step. Test how it reacts to both an expected delivery and one that it has no operation for. Establish whether anything else was meant to tell it that a letter failed to arrive.

Here is a small example. A low signal arms a detector silently. The next high emits a pulse and disarms it. Continuing high signals then have no outward effect.

```python
from host import Engine, Program, Row

detector = Program("waiting", {"waiting", "armed"}, {
    ("waiting", "", ("sense", "low")): Row("armed", "", 0),
    ("waiting", "", ("sense", "high")): Row("waiting", "", 0),
    ("armed", "", ("sense", "low")): Row("armed", "", 0),
    ("armed", "", ("sense", "high")): Row("waiting", "", 0, ("pulse", "yes")),
})
g = Engine()
g.add("D", detector)
for reading in ("high", "low", "high", "high"):
    g.offer("D", "sense", reading)
    print(g.step("D").send)
```

Only the third step emits a pulse. Low and high can both leave the output quiet in the waiting state. They do different things to the next contact. This reuses the distinction between registering an interruption and passing it on from [the earlier detector work](../a-missing-occasion/README.md).

[Try both examples from files](../../machine/README.md). The [reader checks](../../machine/Checks.md) extend this example to input from a file. The interpreter and the tables used in the original studies are unchanged.

## Operations at the outside boundary

| Operation | Effect |
| --- | --- |
| `add(name, program, tape=(), left=())` | Start a process with an empty queue. Supply the left side farthest first and the rest from the head rightwards. Pass left by keyword. |
| `offer(name, pin, letter)` | Append the addressed letter to the queue at that process. |
| `wire(source, outlet, destination, pin)` | Future emissions on a free outlet go to the stated inlet. |
| `unwire(source, outlet)` | Future emissions there go outside until connected again. Queued arrivals stay where they are. |
| `change(name, pin, letter)` | Replace the front pending arrival for a controlled examination. |
| `step(name)` | If a row applies, update that process and deliver its output, returning a record of the event. Otherwise return None and preserve everything. |
| `remove(name)` | Allowed only with an empty queue and no incident wires. |
| `enabled(name)`, `view(name)`, `names`, `wires` | Let the examiner check the current apparatus. |

In this table positional argument names describe their purposes. In the sensory example the environment never reads a private record and sends its solution to another process. Body and language processes use their wires. Unless a change is explicitly under investigation the wiring persists.

## How to test a new claim

1. Record the starting situation, admissible external actions, possible interleavings and how to recognize a completed act. Include the required opportunities for future action.
2. Identify the input on which a local operation should depend, when it could first have arrived, and what it could have affected before the outcome in question.
3. Keep the physical source fixed and change the delivered value. Separately change the source. Examine what the receiving rule actually read. Compare an interruption with an ordinary low value.
4. Check recovery when delivery is restored. Do not have the examiner restart the process unless a fresh start is part of the claim.
5. Distinguish what the designer supplied from what these transitions constructed on this occasion. A new program placed there by an experimenter is an addition to the recipient. It leaves open how the recipient could invent it.

For the proof of coverage and its limitations see [One construction for many possible recipients](../../papers/a-machine-for-many-senses.md).
