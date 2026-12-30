# What if B itself has not changed?

Take five sites. Every round has the [same nine contacts](../../agenda/returning-use/changed-cue.md), even the first round. S has an opportunity to send the original signal to A and B in every round. In fact S only sends **at that position** in round one.

Consider B at step 8 in rounds two and three. On both occasions the sum of all its connections is four. Its connections to D, S and C respectively are 1, 0 and 2½. With five sites, the contribution of a sender is the sum minus four times its connection to B. Add the contributions of the senders actually present. B fires if the result is positive.

| What reaches B | Sum | Response |
| --- | ---: | --- |
| D, S, C | 0 + 4 − 6 = −2 | Quiet |
| D, S | 0 + 4 = +4 | Active |
| S, C | 4 − 6 = −2 | Quiet |
| D, C | 0 − 6 = −6 | Quiet |

The first row occurs in round two. The second occurs in round three. **All of B's own connections are identical on the two occasions.** We also obtained each two-sender case in round two by preventing one delivery on a copy. Two arrivals can have opposite effects depending on which two arrive.

## Where the difference began

B's first response at step 8 paired it with C. This strengthened BC. That is enough to let C respond to D at step 7 in round two. C then joins S and D, strengthening CD. This matters twice.

* C's pulse reaches B and prevents B responding. At step 9, S would have responded had B fired. Instead S now stays quiet. The change to SD which would have followed is absent.
* The increase in CD helps prevent a response by C to D. C's signed number for D drops from one to zero after the joint increase. So next time, C stays quiet at step 7, D and S reach B without C, and B responds again.

The present high contact at C during step 8 should be kept distinct from the **earlier** pulse from step 7 which B receives. C can accompany B even when C has sent no pulse to B.

## Pulling the consequences apart

Withhold only C's delivery to B in round two. B responds and S's number at step 9 goes from zero to six. This time SD gains a unit. B also strengthens BC again. The silence at B moves to round three.

Now let B respond just as before on the altered copy, but remove only the resulting increase to BC. The immediate consequence at S still occurs. B also responds in round three. This distinguishes the effect of the pulse on S from the effect of the accompanying change on C.

Or keep C's pulse and let it reach B. Remove just the new half unit on CD at step 7. B is quiet as before. But now B stays quiet through round four and returns in round five. Removing the half on SC instead leaves B's return at round three. The two increases were made together. They have different consequences.

This is also a caution about attributing a later silence to one earlier event. With the original delivery withheld only at B, B is again quiet in round two but S's signed number at step 9 is **one**. Even B's numbers when quiet are different, zero on that history and −2 on the intact one. We must say which history we are changing. The [records](../../experiments/returning-use/evidence/changed.json) include restorations and a separate change preserving every site's total.

On the unaltered sequence B continues to alternate. S at step 9 eventually responds every round. A continuing difference at one site need not make the same difference to a further process indefinitely.
