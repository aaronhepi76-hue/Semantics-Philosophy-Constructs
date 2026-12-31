# Where does a loop make a difference?

31 December 2026 · [Try the five pictures](Loops.html) · [Argument](../../papers/going-round.md) · [Why six lights](../../papers/first-grid-failure.md) · [Study and replay](../../experiments/motion-topology/README.md)

**Yes, topological analysis helps here.** There are two different arrangements to examine. One tells us which movements of the lights are possible together. The other tells us which earlier signals inside Ada can affect a later response. A relation in one can be absent from the other. We can even show that happening in a specific field.

## Start with the smallest lasting failure

Imagine two groups of lights. On each side there are three earlier lights and three later places. The only step between the groups goes from an earlier light in one group to a later place in the other. If the light crosses, who can take the place it leaves unfilled on its own side? Nobody. There is no step going back.

The whole arrangement rules the step out. There are nine different ways for all the lights to move. None uses that step. We gave only the light at the crossing the earlier colour red. **Ada still passed red across.** She also passed blue there. No one had to ask her a question. The automatic activity was enough.

Why did this happen? She had two ways of blocking a route. One used the fact that some point had only one option. The other used a signal coming back to its starting point after passing through places with only two options. Neither occurred here. Every point had at least two choices. Every loop met at least two branches. The groups are simply two filled two-by-three rectangles touching by one step.

The [argument for the minimum](../../papers/first-grid-failure.md) and a [separate search](../../experiments/motion-topology/evidence/lattice.json) agree. With every point required once, the first grid failure **after no further change is possible under the two rules** takes six earlier points and six later points. The first failure in which the offending step is itself on a loop takes seven of each. These statements depend on including every axial contact one unit away. A machine with another rule can behave differently on the same films.

If we read after just one round, the minimum changes to four lights per picture. On a line of eight points there are seven possible steps. The two ends rule out steps two and six. Step four is impossible as well, but the field still lets red through there. In the second round the new restrictions reach it. [Both readings](../../experiments/motion-topology/evidence/rival.json) are recorded.

## What can be left out?

We do not have to know the length of every intervening path. If a point has only two possible movements touching it, using one prevents using the other. Along a stretch of such points the movement has to alternate between used and unused steps. If a path has an early point at one end and a late point at the other, the two end steps must agree about being used. If both ends have the same time role, the two end steps must disagree.

Keep every step whose use we want to follow. Keep all branches, ends and their earlier or later roles. Keep which lines join which points, including lines that return to their start, parallel lines and separate circles. Count isolated points too. Where there are other marked points keep their roles. All the possible combinations of use and non-use of the marked steps can now be reconstructed. [The proof](../../papers/going-round.md) covers any finite size under these conditions.

There is an especially simple result where no step belongs to two different loops. The two operations remove all impossible routes. Every remaining part is either a compulsory pair or a loop with exactly two ways of moving. In each loop changing one step changes all the others. Each loop can be changed independently of every other remaining loop. The whole film need never have just one possible history.

It matters what we kept. We could lose compass direction, the time a signal takes to arrive, a colour on an omitted point, even whether two marked places were directly adjacent. Shape on its own is insufficient. We must specify which distinction the analysis is meant to preserve.

## Why not keep just the answers at each place?

Take three marked steps on a three-by-four rectangle. Each pair can be used together. Any one can be used while either one of the other two is absent. Every pair can also be absent. The three cannot be used together. They would occupy all three destinations open to a fourth light. [See the picture and the assignments](../../agenda/moving-square/lines.md).

That is a reason to distinguish a joint restriction from a list of answers. It does not require storing the entire history. Keeping every possible step with both its ends identified, and the rule that every point is used exactly once, would also be enough to work it out again. That second calculation might happen much later. Similar answers could conceal very different activities.

## Which signal did Ada actually use?

In the smaller, two-square arrangement each square has two ways for a signal to go round it. All four returns contributed to a block. Interrupting any three left enough to block red. Interrupting the fourth let red reach the other side. We checked every subset. Two signals arriving at a different branch did not have this effect. Diverting one to the wrong place did stop red. There was a flaw in that test. Feeding in an unrelated active pulse produced **exactly the same** pulses and final connection strengths.

We therefore [exchanged which of two signals the block could use](../../experiments/motion-topology/evidence/origins.json). The two passages started at different places. On separate films each reached the same last turn on the third operation. We left the other three return contributions out of the read on both films. Switching these two weights let red through in the first film and prevented it in the second. The pulse histories within each film were unchanged for the forty preceding visits. With the other returns left intact, the first film was again insensitive to the switch. That is evidence of a difference in what this particular circuit uses. It leaves open whether another circuit would need to distinguish the two starts.

We then found a [rival](../../experiments/motion-topology/evidence/rival.json) that used an earlier block caused by a missing endpoint. With the right choice of that earlier signal, the same two films reproduced **every pulse and final load** after restoring the connections. The forty earlier visits had been matched within each film. The two films themselves differed in many ways. We kept only the two endpoints of the test step lit in a third film. The original relay selections let red through. The substitute stopped it. That is why both the actual intervention and the separating example matter.

On another picture there was a square in the middle with a loop at either end. Only earlier positions near the ends changed between two films. Every later position stayed fixed. So did the red light and the neighbours of the central step.

* In the first film every possible movement sent red to the right. In the second it could go left or up. The first had four complete movements and the second eight.
* In the first film the right return blocked the step to the left by round two. With the right suppressed throughout, the left return still blocked it in round three. With both suppressed the step remained open. Adding six places to both approaches changed the times to rounds five and six.
* With the right suppressed, an extra delivery upwards survived in the first film at the original read. An extra round removed the route. In the second film an entirely different effect became important. The middle square could send a return once one of its two outside connections had closed. Silencing it as well as the right return left an extra route in the second film only.

[First records](../../experiments/motion-topology/evidence/arms.json) · [Continued suppression](../../experiments/motion-topology/evidence/later.json). These are rounds of internal operation before one read. The longer preparations gave the machine more sites and rounds. Earlier and later internal blocks were inspected individually. A suppressed signal did not resume. Another path produced the later difference.

## A second reading can be about something else

Now use the small two-square arrangement again. Remove the influence of a single block just when red would have been suppressed. Red gets through. Return to a copy of the exact state before the omission. Leave the block intact and red stays out. That establishes a dependence on the block in this circuit.

What if we restore it **after** the red delivery and its receiver have fired? The delivery can now fire through the restored block. Even if we silence that delivery completely, the receiving site can still fire. A single unrelated pulse can elicit it. No repeated picture is required.

We next made one of two other sites, A or B, fire with the first group of receivers. On the next use, red delivery to this destination was kept silent. We changed only which of A and B fired with the other eight deliveries.

| Earlier companion | Next companion | Red receiver fires again |
| --- | --- | --- |
| A | A | No |
| A | B | Yes |
| B | A | Yes |
| B | B | No |

The row of a site that fired with seven other sites gained one in total. Its average over 277 connections rose by 1/277. Its connection to each of the seven rose by 1/7. Nine later pulses with zero initial contribution gave 9/277 if none of those seven returned. If even one returned, the drive became 9/277 minus 1/7, which is negative. In this apparatus positive drive makes the receiving site fire. This explains the [four cases and the separate one-pulse controls](../../experiments/motion-topology/evidence/second.json).

A red delivery and firing at the site we call the red receiver can therefore come apart. In a moving image this matters. We would have to show which history is responsible for an apparent continuation before crediting a machine with following a light over time.

## What was supplied, what changed and what we inferred

**We supplied** the division into pictures, locations, colours, possible unit steps, timing, capacity, separate routes for different starting points, tests for alternatives, and where a later response could occur. In particular, the possibility of recognising a return to a specific start was provided. No experiment here accounts for acquiring that ability. All operations are automatic.

**The apparatus formed and used** particular active turns, returns, restrictions and changed connections in response to these pictures. The same 278-site preparation handled 45 pairs of occupied pictures and all 219 early colourings in **one part** of the two-square camera. The first count was too easy to misread. Only positions with an even coordinate sum could come first in that preparation.

We [ran the larger comparison](../../experiments/motion-topology/evidence/camera.json) with both times available at every position. There are now 2,025 pairs of pictures and 47,961 colourings. The first read agreed with the individual movement possibilities on all of them, including simultaneous exchanges. A collision means two lights finishing in the same place. Forbidding swaps as well would reduce the number of coloured inputs to 36,405. Removing 432 unreachable sites left every group of pulses unchanged in this test. The larger comparison used exact signs for all cases and complete connection arrays on four selected films per preparation.

For the three-circle films and the grid failures an exact calculation from earlier firing groups gave the drives. We separately compared every pulse and final connection with the full array on five small schedules. We did not build complete arrays for those three-circle and failure trials. Even a site that never fires can be relevant in other circumstances, because it is included in the [row average](../representation/pictures.md#a-single-site-outside-the-picture).

**We inferred** which movements could have occurred, which combinations remained possible and where the supplied operations fell short. The apparatus made no judgment about its own failure. An outside interpretation of a route as a persistent individual can still be wrong. Even this assignment of lights to lights presupposes that a stationary field of lamps did not simply change its illumination.

## The next distinction

Topology can tell us what matters in these arrangements. It remains to be seen when a mechanism must actually identify a return. The same reduction that let us omit long stretches of unbranched line suggests a different investigation. Can something shared among neighbours block the crossing between the two rectangles without the apparatus keeping a separate way back to every starting point? A further constraint comes from the second use. Any such construction must tell us when a response depends on a current delivery and when it can be left over from a previous one.

[Next question for criticism](../../agenda/without-a-start/question.md)

The exact results apply to closed pictures. A light entering or leaving a camera, missed light, rest, a change of allowed speeds or a spatial direction read directly from the line requires new information or a different comparison. No present result establishes a universal perceptual architecture or the emergence of criticism from a signal.
