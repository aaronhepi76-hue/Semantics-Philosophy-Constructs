# Two reasons to leave the answer open

31 December 2026 · Adjustment to the [planned comparisons](range-tests.md) after review, before trials.

On eight places hide 4 and 5. Here are three hand deductions, with digits for lit places.

| Earlier | Later | Answer at 01 with complete pictures |
| --- | --- | --- |
| 01357 | 01246 | Both possible |
| 01347 | 01256 | Opposition |
| 01457 | 01256 | Agreement |

In the first film 0 goes to 1 and all odd sites can send either left together or right together. The second film has the very same visible columns. It forces 7 to 6, 1 to 0, 3 to 2, 0 to 1 and 4 to 5. In the third film 5 goes to 6, 7 to 0 and 1 to 2 instead of the first three moves. The last two films look alike one place out, even with the full later picture given.

There are two demands.

1. To give the physical relation correctly on every history, a window has to permit just one verdict across **all** histories that share it. Some complete films already fail this demand.
2. To say exactly which relations remain possible given the **complete pictures**, first calculate a set of possible answers per film. Within each group with identical windows these sets have to be identical. The first two films above defeat this at radius two. Simply reporting both when the visible information permits both gives a different answer to a different question.

Supplying the whole last picture changes the second demand. For even n=2q with q+1≤k≤n−2, radius q−2 now suffices. In the two omitted neighbouring columns there is one old place in each cycle. The total old count on each cycle is the given new count there, so the two missing old readings are forced. The construction with fixed last picture in [the argument](dense.md) gives the lower bound. Without the extra picture, radius q−1 is required.

Check actual undirected crossing counts and the predicted ranges, since exchanging zero and two could pass a binary test. Check the unknown-count statement by merging histories from different counts before testing windows. Where a proof requires the same k in both films, keep counts separate. Preserve a small example of loss of time order and test the lower construction with the **whole** last picture held fixed.
