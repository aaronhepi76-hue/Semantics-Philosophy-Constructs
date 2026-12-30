# What did the earlier use select?

[Main report](README.md) · [Pictures](pictures.md) · [Plan](../../agenda/representation/use.md) · [Corrections](../../agenda/representation/repairs.md) · [Saved comparisons](../../experiments/representation/evidence/installation.json)

Take the two nine-site fields. One saw 12 and the other 13. Call them A and B. Both have ongoing pulses and changing links. Under the scheduled upper-row contacts, on pictures 45 then 46, A produces 1 then 0 at site 1. B produces 0 then 1. Repeat the two pictures as often as desired.

Imagine two terminals carrying independent values. A pulse connects the terminal on the right, silence the one on the left. During installation each field passes the value it connects to a relay. A separate contact passes the value at its own terminal to the other side of that relay. An inequality trips a latch. After six encounters disconnect any candidate that tripped. Remove the installation circuit. The surviving line can carry a further value.

All that machinery, and both candidate fields, were supplied. Neither field can read the reference or ask whether it was correct.

## Two different histories

Consider two independent ways the installer could have connected the reference. Call those contacts X and Y. In each block below use 45 then 46. The two letters in a schedule specify the terminals connected on those two encounters. A gives RL and B gives LR.

| Block | X | Y | Values at L and R |
| --- | --- | --- | --- |
| First | RL | RL | 0 and 1 |
| Second | LR | RL | 0 and 0 |
| Third | RL | LR | 1 and 1 |

In both installations A remains connected. The first block rules B out. In the second and third blocks the choice of terminal makes no difference to the voltage. The fields have identical histories of pictures in the two installations.

Exchange just the first and second schedules of X. Only the installation using X now retains B. Restore X. Exchange just the first and third schedules of Y. Only the installation using Y now retains B. Even the frequencies of each pair of variables among picture, A's address, B's address, X, Y and the voltage pair stay the same under either exchange. It matters **which correspondence was present while the voltages differed**.

The 4,096 combinations in the scheduled comparison have a weakness. Within each block reversing both terminal choices preserves the outcome of the comparison. A relay that only reads 45 gives the same survivors throughout. So we made a case outside that grid. Let X select R twice in the first block. A passes the first encounter and trips on the second. B trips on the first. Neither survives. The first-only relay retains A. Making the second sample alone disagree can trip A. Restoring it restores A's connection.

## Does this decide what A was right or wrong about?

Return to the original installation. Give 78 with values 0 and 1. Both surviving fields pass 1. If X would designate L and Y would designate R, only the second voltage agrees with its former reference. That conditional sits in our description. Both reference contacts are gone. Replacing A with B switches the result to 0. Restoring A returns it to 1.

There is a definite historical fact here. The fit to the voltage designated by a particular circuit affected which use remained possible. Yet an address disagreement in the second block could pass unnoticed. The history of voltage agreement does not by itself assign responsibility for getting the address right, much less for any use wherever the dots move.

Try a third candidate A′. Only during its very first exposure exchange positions 8 and 9. It survives alongside A. With every original installation schedule A′ lives or dies with A. Yet on 78 it passes 0 where A passes 1. Use 78 in place of the very first 45 while the terminals carry different voltages. Now only A survives.

That is why a history of selection can be revealing while leaving two questions apart. Which relation affected what stayed? Which applications of the surviving arrangement did that relation distinguish? A history can decide the first while leaving an application of interest completely untested.

## The role of the Semantics

The working text in Part IV, lines 345–381, distinguishes why an occurrence concerns a particular target from whether it tracks that target on an application. It also anticipates cases where present powers leave the history undecidable. Our results give a particular instance and suggest a useful further requirement. When claiming that selection gave a use a subject, specify the range of applications and which competing uses the history could have separated **there**. Compare the [previous pair of openings](../about-an-opening/README.md) and [its symmetric case](../about-an-opening/symmetry.md).

On the restricted installation conditions the mapping from pulse to terminal to the actual voltage is fixed in advance and executed by the circuit. The external reference enters through a distinct physical route. On later applications it need not enter at all. A terminal identity, a voltage and the maintenance of balance differ as proposed contents. We have given no proof that a particular interpretation satisfies every condition for a faithful representation under every edit in Part V of the manuscript. An interpretation requiring an established purpose of the agent would demand further work. Nothing here forces a change to the order of development or a rewrite of the Semantics.
