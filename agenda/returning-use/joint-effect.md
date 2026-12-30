# Can the field change one pairing only when both originally received?

30 December 2026 · Hand theory for [the complete comparison](every-receipt.md). No run on the following proposed sequences. The earlier [comparisons with two histories](control-limits.md) did fail to match all four. They added one to B and S if B originally missed.

## What tables are even possible?

Write i,j for the bits recording which of A,B originally received the conditional pulse, solely in the examiner's description. Using the original first round, the gains in pair order (AB,AC,AS,BC,BS,CS) are

`(1, 1, 1+i, 1+j, 1+j, 0).`

This follows by adding the forced pairs and groups, the conditional AS if A received and the conditional BC and BS if B received. A substitute preserving the totals and x at the start of round two must have gains

`(1+t, 1−t, 1+i, 1+j, 1+j−t, t).`

The fixed BC and all row sums force precisely these changes. Since only increases are permitted, 0≤t≤1 by CS and AC. Since BC gains an integer, all gains are half-integral. Contributions of size one third from groups of all four affect every pair identically, so the difference between any two gains is a multiple of ½. Thus t is 0, ½ or 1.

Every ordinary first round ends at x=−½. A reached gives a=1½, missed gives a=−½. For B reached, z is 1 if A also reached and 2½ otherwise. B missed gives z=−½. Any change adds 3t to a and subtracts 3t from z. The recurring part demands

* t=0 when A missed, or its later response would occur,
* t=½ or 1 when both received, or B's later response would return,
* any of the three t when A alone received.

These are precisely six candidate assignments of t to the four histories. The equations characterise boundary tables giving the stipulated behaviour. Realisation by **one common finite sequence** on all histories is a further requirement. Matching the later signed number at A on both-reached histories is impossible here, since it would require t=0.

## A selective change

Prepare and receive as usual. Replace the entire first round by the following 18 contacts, then repeat the original block forever from round two.

`C S?B C C?B C S?A C C?S B C?A S C?A C B?A AS S?B AB BC`

Here are signed numbers calculated by hand before each response in that round.

| Step | Neither | A alone | B alone | Both |
| --- | ---: | ---: | ---: | ---: |
| 2 B | −½ | −½ | ½ | ½ |
| 4 B | −½ | −½ | 1½ | 1½ |
| 6 A | −½ | ½ | −½ | ½ |
| 8 S | −2 | 0 | 0 | 1 |
| 10 A | −½ | 1½ | −½ | 0 |
| 12 A | 1 | −2 | 1 | −1½ |
| 14 A | −2½ | −½ | −2½ | 1½ |
| 16 B | ½ | ½ | ½ | −½ |

The first three responses add BS and BC according to j, then AS according to i. S now responds to C only when both received, since its number is its total minus three and its total is 1 plus one for either original recipient being active plus i+j. Step 8 adds CS just in that case. The next two opportunities add AC precisely once unless both received. Step 14 adds AB only for both. With AS as the cue at 16, B's number is the negative of its number for C. The new AB gain turns this positive response off just in that case. The remaining contacts are forced. In all the gains should have **t=ij**.

So only on the both-reached history do the connections differ from the original comparison. The different final pulse set BC is replaced by the next forced C. The ordinary word ends in AC. Test the tables at the boundary and full states after this forced first step separately. Observe the later conditional pulses and every signed number. In particular the changed triple should be (−½,−2,4½). Ties at 8 and 10 matter.

## A less selective change with fewer altered opportunities

Replace round one instead by

`C C?B C S?A BC AC?S SAB A S?B A AB?S`

In the four columns as above, step 6 S receives BC with −1,3,−2,1½. It responds exactly on A's two histories. The step 9 B reads 0,0,2,½. Finally S at 11 sees A with ½,−4,2½,−1½. The two groups at 6 and 11 are AC and SAB if A missed, ACS and AB if A received. Other gains agree. This gives **t=i/2**. Thus both alternatives meet the same selected behaviour in round two and beyond. Only the first should leave the table of the A-only case unchanged. It should also be possible to expose such a difference on an alternative ordinary continuation. The two constructions differ in their first-round contacts and this time also their lengths.

## What would tell against this?

Compute each pulse from ordinary contacts alone, with the blank preparation, four original local interceptions and their low-contact equivalents. No lookup of i,j or t may enter the later contacts. A wrong sign or signed value, incorrect gain, changed total or x in any one history, a false full-state match on a changed history, or later loss of the protected dependence defeats the corresponding prediction. Show the recurring effects by induction on the original word. Attempt ordinary contacts exposing the otherwise silent difference between constructions. A claimed causal role for one conditional activity should survive cancelling the response and cancelling only its ensuing gain as separate tests. Audit these predictions before running.

## What if a perfect indicator of joint receipt does nothing to B?

In the 18 contacts, S's extra response at 8 occurs exactly for both reached. Yet step 9 forces B. CS is the only extra increase at 8. Every later conditional read of this block and the subsequent ordinary repetitions is at A or B. CS contributes to neither row. Therefore omitting this one pulse or retaining the pulse but suppressing just its gain should change no subsequent response on these contacts, even though C and S now have one fewer participation reflected in their totals (after a diagnostic cancellation the actual pulses remain). Compare an undo and a restoration separately.

At 14 instead, suppress A's pulse or only the new AB gain on the both-reached history. The next AS is forced. B should see +½ instead of −½ at 16, replacing the missing unit of AB by BS. At the next round x is still −½, z becomes 1, and a falls from 4½ to 3½. B should respond again at step 8 of round two and step 2 of round three. A should remain active. This would separate a site accurately indicating the original pairing from another change which actually makes the later difference. Distinguish forced replacement of a pulse from deletion of every consequence of firing.

To expose the difference between the two proposals when A alone received, x at B is −½ and z is −½ versus −2. Force BC once on both, then A alone, then B alone at intermediate contact. The BC adds one to z. The two numbers are now ½ and −1, so B should respond only after the first proposal. Here the examiner changes the continuation.
