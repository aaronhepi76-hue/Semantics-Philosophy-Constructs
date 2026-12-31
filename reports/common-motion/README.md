# Can Ada tell that two movements must differ?

31 December 2026 · [General argument](../../papers/when-motion-can-agree.md) · [What ran](../../experiments/shared-motion/README.md) · [Starting question](../../agenda/common-motion/question.md)

**She can tell that somewhere the movements differ without there being any one contact where she can tell they differ.** This is about what the possible movements have in common. We still do not know which individual moved where.

## The smallest example

Imagine lights occupying the top left and bottom right of a square. In the next picture the other two corners are occupied. Each light must go one step to an adjacent corner. Both destinations must be filled.

* One possible movement goes right across the top and left across the bottom.
* The other goes down on the left and up on the right.

In both movements the steps disagree. So we can rule out a common movement. But choose any side of the square. One of those movements uses that very side. In that movement the step from its earlier corner and the step into its later corner are one and the same. No side forces a difference.

There is a third comparison. The two later corners have opposite movements in both possibilities. They are a **pair of simultaneous arrivals**. The sides we just checked each join a place in one picture to a place in the other. A mechanism that compares along the sides has yet to compare the two arrivals directly.

## What must the senses supply?

On this grid, distinguishing horizontal from vertical is enough to determine both whether all the lights could have moved together and where a difference is forced across a contact. Even the names of the axes can go. Each end can report how its possible steps relate to the same side of the square. They can continue straight or turn a corner. If one end can only go straight and the other can only turn then their steps must differ.

Why is it enough to know an axis? Suppose two opposite steps meet across some third contact. Their other ends are also joined because we included **all** the allowed contacts. Exchanging the steps uses both cross contacts. Thus a comparison across a contact that can never itself be used cannot conceal opposite steps. At such a contact the earlier and later choices can also be made independently. The [proof](../../papers/when-motion-can-agree.md) establishes both facts and the exact conditions on any number of axes.

There is a useful reversal from the [previous study](../relative-turn/README.md). Combine east with south and west with north. That one distinction can preserve the whole arrangement of contacts and the roles of its places, up to renaming. Yet take a row of four dots alternating between earlier and later. Move just the last dot from a step east of its neighbour to a step south of that neighbour. With that sensory grouping the pattern of contacts and every supplied reading remain the same. In the first case both forced steps go east. In the second they go east and south. A distinction sufficient to recover the contact arrangement can lose a fact about movement.

## What actually changed a response?

The designer gave a receiver the contacts and a rule to settle the steps still possible at each place. It formed and kept separate reports at both ends of every contact. At one contact it could get the following nine combinations.

| Earlier end and later end | Horizontal only | Vertical only | Both available |
| --- | --- | --- | --- |
| Horizontal only | Quiet | Pulse | Quiet |
| Vertical only | Pulse | Quiet | Quiet |
| Both available | Quiet | Quiet | Quiet |

This table describes the response to the same later pulse in the nine drawings. We copied just one end's report from one preparation to another at that contact. A change from horizontal to vertical on the right released a pulse if the left was horizontal. The same change stopped it if the left was vertical and had no effect if both were available there. No other contact changed its response. The test establishes that both stored reports mattered in this construction. An observer reading the original two pictures again would have missed the intervention.

On the four by four board, take one assignment of earlier and later places to alternating squares. Of 3,130 connected placements admitting a movement, 152 could move together, 2,054 forced a difference at some fixed contact, and 924 could not move together despite no fixed contact forcing a difference. Interchanging the time roles gave the same counts.

## A check that changed the evidence

The initial examples had a weakness. Would it matter to either answer if we stopped settling possibilities as soon as all the obvious choices were made? On all 3,130 board cases and all 51 larger drawings per time order the two answers survived. Some possibilities were wrong, but neither requested bit exposed the difference.

We then joined two little squares using four more points in two different ways. On both twelve-point drawings, no point starts with just one option. In one drawing one end of the tested contact must go horizontally. The other looks free to go either way until we rule out a step that cannot be used in any complete movement. It must go vertically. Without finishing the calculation a later pulse is blocked. Finish it and the pulse passes. [New controls](../../agenda/common-motion/shorter.md)

## What is still missing?

A side of that little square is a relation we supplied across time. The calculation never had to form it from changing brightness. Two things moving together may have an edge between them. A single turning thing may have parts moving differently. Two separate lists of possible arrivals need not tell us which arrivals can happen together. In a three by two rectangle two destinations can each receive an eastward step, but taking both steps would strand the last light. The [three comparisons](../../experiments/shared-motion/evidence/board_exam.json) make the difference exact.

We can even keep both lists the same in two films. At the first destination the incoming step can go north or west. At the second it can go south or west. In one film the allowed pairs are north with west, and west with south. In the other, west with west is also possible. [Same lists, different pairs](../../experiments/shared-motion/evidence/bypass.json)

The [next question](../../agenda/detailed-video/question.md) starts with the brightness reaching each Ada. It removes the network of candidate contacts we supplied across the frames. The examiner alone enumerated the complete movements. That changes what a positive result could mean.
