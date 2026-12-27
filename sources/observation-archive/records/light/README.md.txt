# What can a sense afford to miss?

**Suppose a part of a creature begins listening one instant late. Can it ever tell whether the lamp is on?**

The [illustrated guide](reader/What-can-a-sense-afford-to-miss.pdf) follows two rooms through a loss of contact. Page 2 compares passive detectors alone. Pages 5 and 6 show when knowing the time of an interruption helps.

Two old Fable runs opened with twelve presses of A. In one, the lamp stayed dark. In the other, it lit on every press. Those are actual replies from two different simulated devices. I used them to build a new test.

Imagine a window facing the lamp and a second window facing a patch of wall. The wall receives the room light alone. Give the dark lamp a room with 12 units of light. Give the lit lamp a room with 4 units and let the lamp add 8. Each room starts at 8 before the first press. The forward pickup receives 12 every time in both rooms. No increase in precision on that line can settle the matter.

The two pickups pass on the raw intensities. A separate connection can send one more signal, a zero or a one, from the wall side. One design compares the wall with the last total. It sends a one when the wall is dimmer by more than zero and at most seven units. The other design uses its own last signal to set a cutoff.

| What sets the next comparison | Dark lamp, bright room | Lit lamp, dim room |
|---|---|---|
| Previous total light | 0 0 0 0 0 0 … | 1 0 0 0 0 0 … |
| Previous signal from the wall | 1 1 1 1 1 1 … | 0 0 0 0 0 0 … |

On the first connection the initial total is 8. The dim wall at 4 is four units below it, which gives a one. From then on the last total is 12. The same wall is now eight units below it, which gives a zero. The bright wall gives a zero throughout.

Block the first signal to the listener while leaving the internal connections alone. The first arrangement can now leave the listener in doubt forever if the rooms stay as they are. The second distinguishes these two rooms at once when contact resumes.

We supplied the rooms, routes and question. The two lines are all the listener could receive. The outside examiner checked what those signals could have meant. We built no listener that actually makes that judgement.

## Before any processing

Is it enough to list the bands of light a detector admits? In a separate experiment I let two detectors face the same spot. **Both respond to both bands.** Only the first band carries lamp light. The two bands of room light can differ by at most one unit. A lit lamp adds 7 to 9. Each current can be disturbed independently by up to a quarter of a unit.

Let the detectors give the second band 40% and 60% of their respective weights. The two currents can be exactly 11.85 and 11.15 with the lamp on or off. Change those weights to 37.5% and 62.5%, leaving the bands alone. Now the first current exceeds the second by at least 1 when lit. The difference is at most 0.75 when dark. These are bounds we worked out as examiners. The detectors receive light and produce currents. There is no comparison in either detector.

If the disturbance must be the same in both, either pair works. The difference between the currents then cancels the disturbance. Section 4 of the evidence gives the precise conditions, including cases in which even the incoming light is identical.

## What the last signal changes

Return to the shielded wall. In the second arrangement a zero sets the next cutoff at 7. A one sets it at 10. At or above the cutoff, the current signal is one. Otherwise it is zero.

Keep the room between 0 and 16. Let it change by at most 4 per sample. A lit lamp can add any of 7, 8 and 9. The following ranges come from the connections themselves.

| Last two wall signals | Possible room light |
|---|---|
| 00 | 0 through 6 |
| 01 | 7 through 13 |
| 10 | 3 through 9 |
| 11 | 10 through 16 |

For example, after a zero the previous room light was at most 9. It can now be at most 13. If the following signal is one it must now be at least 7. So 01 puts the room between 7 and 13. A lit lamp adds at least 7. The total would then be at least 14. A dark lamp would give at most 13.

The same separation holds in each row. **Wall signals from two consecutive exposures and the present total suffice to settle the present lamp state.** No previous total is needed for this reading. Earlier flashes can remain lost. A listener would still need the means to take advantage of that fact.

## How could the listener tell the exposures were consecutive?

Make three exposures and lose one of the first two on the way to the listener. Each arrival carries the total and the wall signal. Suppose the listener receives **(14, 1), then (16, 1)**. Both of the following histories fit.

| Exposure | First | Second | Third |
|---|---|---|---|
| Room light in A | 10 | 14 | 16 |
| Lamp adds in A | 0 | 0 | 0 |
| What arrives in A | Lost | (14, 1) | (16, 1) |
| Room light in B | 7 | 8 | 9 |
| Lamp adds in B | 7 | 0 | 7 |
| What arrives in B | (14, 1) | Lost | (16, 1) |

**If the first exposure was lost, the lamp must be off at the third.** Two consecutive ones put the room at 10 or above. A lit lamp would bring the total to at least 17.

**If the second exposure was lost, the lamp must be on at the third.** The room began at 8 and could reach only 12 on the first exposure. To give 14, the lamp had to contribute at least 7. The first room level was therefore at most 7. Two further moves of four could take it only to 15. Something else had to supply the rest.

The gap's position alone decides this case. We can even let both rooms meet at 12 with both lamps dark on the next exposure. Nothing in the later light need ever reveal when contact was lost. And for other pairs, even knowing the position leaves room for either answer.

This adds a question for the designer. **What evidence of uninterrupted contact actually reaches the part that would need it?** A clock on my recording equipment does the listener no good unless there is a route from that clock to the listener.

## What else has the connection preserved?

Take three steadily lit rooms. All give the same total of 15. In these examples the initial wall signal is zero and the initial total is 8.

| Room | Lamp | Using the previous wall signal | Using the previous total |
|---|---|---|---|
| 6 | 9 | 0 0 0 0 … | 1 0 0 0 … |
| 7 | 8 | 1 0 1 0 … | 1 0 0 0 … |
| 8 | 7 | 1 0 1 0 … | 0 1 1 1 … |

Among these three rooms, returning the previous wall signal singles out the strongest lamp. Holding the previous total singles out the weakest. Each loses a distinction the other preserves. In the middle room the wall signal keeps changing on the first of these paths while **everything illuminating the two windows stays still**. The return path changes the cutoff.

A change of signal alone would be poor evidence for a judgement that something outside had changed.

## Where to start designing

For each prospective sense I would write down a pair of circumstances that later work might need to distinguish. Describe which other influences can vary, which parts have access, how long they have had it and when the distinction must be available. Look for a pair of allowed circumstances that would reach those parts in exactly the same way. Repeat after an interruption. Repeat for a second use.

This is one method of checking different organs. It places no common design requirement on a microphone, a light receptor and a connection carrying program bytes. [The evidence](EVIDENCE.md) includes all three, the limits of the two connections, and the original overlapping button patterns. [The study record](STATUS.md) gives the files, sources and checks.

## Try the examples

From this directory, using standard Python 3.10 or later with assertions enabled, run the following commands.

~~~sh
python3 -ISB show.py bands
python3 -ISB show.py steady --route total --hide none
python3 -ISB show.py steady --route total
python3 -ISB show.py steady --route bit
python3 -ISB show.py gap
python3 -ISB show.py change --route bit --hide none
python3 -ISB show.py overlap --route direct
python3 -ISB show.py overlap --route bit
python3 -ISB check.py --reproduce
~~~

The gap example withholds a whole exposure. In the other examples the default interruption withholds the first signal from the wall path. Everything is local. No installation, GPU, model service or historical program execution is required.
