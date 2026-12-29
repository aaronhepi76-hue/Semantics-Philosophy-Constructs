# Try Ada with a file of your own

[What the machine is for](../reports/private-kinds/README.md) · [What one interpreter can cover](../papers/a-machine-for-many-senses.md) · [Checks specified beforehand](Checks.md) · [Reader](ada.py) · [Tests](test_ada.py)

Start in the folder containing this directory. The examples work offline with Python 3.10 or later and its standard library. Use `python` where that is the name of your Python 3 installation. Each invocation starts afresh.

```sh
python3 -ISB machine/ada.py rail machine/examples/first.txt
python3 -ISB machine/ada.py rail machine/examples/second.txt
```

In [the first file](examples/first.txt) the motor goes to 22 and comes back to 12. In [the second](examples/second.txt) it goes to 28 and comes back to 18. The seven positions, the words, the amount to move and even the starting position of the motor are unchanged. **What changed which position it used?**

## Follow the same events inside

```sh
python3 -ISB machine/ada.py rail machine/examples/first.txt --inspect
```

Read this in order. Each calculation uses the previous returned result, beginning with zero. The comparison then finds which light reading the direction word could go with. Next comes the packet that sets up the rail assembly. Only then does either release arrive.

| Inside the first run | What it means |
| --- | --- |
| `1+1` at the third contact with a number | The preceding result was odd, so one is added to the incoming digit. |
| `possible` gives just entry 4 | Every history fitting the three records under the rule gives the same partner. |
| `sent` gives seven positions, 1, 10, 4 | Keep the positions. Move upwards by ten. Use the fourth position. |
| `out` then `back` | Read 12 from that entry and move to 22. On the second release, read 12 again and return to it. |

The [proof by hand](../reports/private-kinds/README.md) explains why a change in **order** on the arithmetic inlet changes the entry. The contents of the file are raw inputs and instructions from outside. No history, correct response or grouping across inlets is read from it. The investigator can see the examination on standard error. The rail assembly receives only the packet. Its reference register receives 4, the seven slots receive positions and the offset part receives a sign and amount. The motor itself receives only a request to seek 22 after the first release and another to seek 12 after the second. Look at `motor_input` in each `release` record. A held movement sends a hold message instead.

Try [open](examples/open.txt) and [conflict](examples/conflict.txt) instead. Both releases say `held`. In one case the comparison admits entries 2, 3, 4 and 5 and possible absence. In the other, no history fits. The register carries no entry in either case. A later part could need a distinction the present movement can do without.

## Change a contact

Copy the first file and replace `word up` by `word down`. The same position should now lead to 2 then 12. Restore the word. Replace just the first `number n(2)` by `number n(4)`. The amount should change to twelve without a change in entry. Try entering the first example a line at a time with `python3 -ISB machine/ada.py rail - --inspect`. Signal end of input after `back`.

* Each line carries one contact or outside instruction. Blank lines and lines beginning with # are ignored. Interleave the three inlets as you wish. Preserve order within each to repeat the same comparison.
* `light` takes 32 intensities from 0 to 7 written without spaces. Positions run from 0 to 31. Values 0 and 1 leave the detector quiet. One active cell gives its position and one of three marks from the bands 2–3, 4–5 and 6–7. Two active cells on the same strip exceed the instrument's range. Supply two to eight active strips.
* `word` takes the five words of “please move it up now” one at a time. The other permitted direction is “down”. Direction, courtesy and remaining words form three local kinds.
* `number` takes six numerals one at a time, each `n(0)` through `n(4)`. A small expression adds the parity of the last result. The comparator gets a local even or odd mark. The offset part takes the sum of the six results, in the range 0 to 24.
* `transfer` ends the intake. `out` and `back` release the two operations in order. An attempt to go outside positions 0 to 31 is a range error. Incomplete files, unrecognised forms and range errors stop the reader. It processes events as received, so a later error does not undo an earlier movement.

**The important assumption.** At most eight events occurred between reset and transfer. Each inlet can omit events but preserves the order of those it registers. Within one inlet, two marks agree exactly when the registered events have the same underlying kind. This is a strong condition on the source and the instruments. The comparison knows it. It receives no translation between the marks. These are statements about the model. Editing a file does not guarantee that a physical source would produce those contacts.

## Supply a different part

```sh
python3 -ISB machine/ada.py tables machine/examples/detector.txt --inspect
python3 -ISB machine/ada.py tables machine/examples/connected.txt --inspect
```

In [the detector](examples/detector.txt) high, low, high, high give one pulse. The low arms the detector silently. In [the connected case](examples/connected.txt) the pulse goes to a second part which counts whether it has received an even or an odd number of pulses. The wire comes off **before** the second part acts. It can still use the pulse. Try removing the wire before the third step instead.

A file for `tables` contains one JSON array per instruction on its own line. Use `-` to type the instructions yourself. This example reads one letter, stores it on the tape and emits a reply.

```json
["add","D",{"start":"wait","receive":["wait"],"rows":[["wait","",["in","a"],"done","a",0,["out","seen"]]]}]
["offer","D","in","a"]
["step","D"]
```

A row gives, in order, the state, tape symbol, arrival, new state, symbol to write, motion and outgoing message. A message is a pair of strings giving a port and a letter, or `null` for none. An arrival is required precisely in the states listed in `receive`. Use `""` for a blank and −1, 0 or 1 for motion. Optional `tape` lists the present and following symbols. Optional `left` lists earlier ones with the nearest last. A step without a matching rule leaves everything in place.

| Outside instruction | Effect |
| --- | --- |
| `["wire","D","out","C","in"]` | Deliver subsequent outputs from D there to C. Only a free outlet emits to the outside. |
| `["unwire","D","out"]` | Disconnect future deliveries. |
| `["change","C","in","b"]` | Replace the front pending input, for an intervention by the examiner. |
| `["remove","D"]` | Remove a disconnected part with an empty queue. |

The [interface guide](../reports/one-machine/interface.md) gives the other details. The parts cannot read the schedule or change their own tables using these commands. An examiner choosing a schedule in response to results would be supplying an additional influence. Allow for that in any claim about the origin of a result.

## Compare the earlier machines

```sh
python3 -ISB machine/ada.py shutters --inside
python3 -ISB machine/ada.py switches --case first
python3 -ISB machine/ada.py withdraw --case withdraw
python3 -ISB machine/ada.py comparison
python3 -ISB machine/test_ada.py
```

These four commands forward to the original demonstrations. Each has its own `--help`. The last command checks this interface against the earlier records, the original programs and deliberately altered inputs. The [complete study replay](../tools/README.md) is separate.

The rail uses specialised input and comparison routines and the same table interpreter for movement. The tables example uses that interpreter directly. A common entry point does not put every earlier capacity in one agent. The apparatus has no test for whether an agent can explain anything.
