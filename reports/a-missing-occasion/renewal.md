# What makes another pulse possible?

Take one contact in the [earlier wire study](../../experiments/reading-count/evidence/earlier/wire/stream.py). At first it is ready. A reading of at least 5 while ready makes it pulse and leaves it unable to pulse. A reading of 3 or less makes it ready again. Everything in between leaves readiness alone. A call with no sample does too.

Suppose the contact has just pulsed. Read 7 again and again. It never pulses. Read 4 and then 7. Still nothing. Read 3 and then 7. Now there is a pulse.

The device needs only its present readiness to make this distinction. It keeps no date of the low reading. It cannot tell whether there was one such reading or twenty. With an uninterrupted device and no other way to restore readiness, **between any two pulses there must have been a sampled level of 3 or less**. At least one such sample since the last pulse also suffices for readiness before the next high. Replacing the device or independently restoring readiness would break the first inference.

## The old record gives a more exact test

Here are the last four sampled levels in two cases of [the saved comparison](../../experiments/reading-count/evidence/wire.json), at sampling offset 2. Both contacts under comparison have just pulsed at the first number in the table. The two middle levels in the second row are rounded.

| What happened on the wire | High | Next | Next | Last | Pulse at last |
| --- | --- | --- | --- | --- | --- |
| Wrote a dark value | 7.29 | 0 | 0 | 7.29 | Yes |
| The write failed | 7.29 | 4.78 | 3.14 | 7.29 | No |

Up to the last input, the pulses agree. A separate recorder that puts its dividing line at 5 even has identical states throughout that part. Yet the first contact has already recovered and the second has not. In the saved controls the examiner exchanged just their readiness before the final input. The last pulses exchanged places. Giving each a 3 before that input makes both pulse.

At offset 3 the failed write leaves a sampled level of about 2.82 before the last high. Both pulse. This is a useful limit on the account. A write failure can leave a voltage. A voltage can be low enough for one operation and too high for another. Saying “the write failed” leaves out precisely what determined the later act.

## Whose occasion was it?

The investigator supplied the sampling times, the wire, the thresholds and the change in readiness. The sampled levels actually put the contact into one condition or the other before the final high. That condition participated in generating the pulse. In the comparison the examiner collected the outputs of the two kinds of recorder. We have no downstream machine there making our deduction from the pulses.

The low level **was sampled**. It gives a zero pulse result at that step. A listener given every step would receive that zero. A listener given positive pulses alone would receive no separate message then. Even for the first listener, both 3 and 4 can give zero. The later high can expose a difference the immediate output concealed.

The contact cannot by itself tell whether a lamp went out, a path was covered or a circuit recovered. The [shutter example](../../experiments/occasions/evidence/observations.json) has a lamp on for three successive positions and a path closed at the middle one. A lamp that goes out in the middle behind an open path gives exactly the same five contact values, 0 1 0 1 0. Removing the middle sample hides even the interruption in the sampled line.

There is a distinction here between the recurrence of a response, a change at a contact and a change in the thing we say it is sensing. Which one is at issue determines what could refute the explanation.

[Two further paths](inside.md) · [Start](README.md)
