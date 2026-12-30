# When one response prevents a second

Planned comparison and possible refutations · 30 December 2026 · [At the destination](destination.md)

## A stronger requirement than yesterday's exercise

In H, require all 27 comparisons at o and j. In addition require that j respond exactly to the present pulse from o with either value of site 2 held fixed, even on an input which never ordinarily reaches j. Maintain the other original activity on 13. In B, cutting 2 must prevent 4's scheduled response. This would give an example of a joint activity maintaining one use at its destination while another remains effective. Test it at each partial stage as well as between blocks. No choice of the schedule in response to k is allowed.

## Limit on identical additions

Keep H through the two recipient responses. Permit a fixed list of further joint changes repeated every block, identical at j in all histories. Suppose these changes involve j in N writes per block. Each contributes one to its total. Let V be twelve times their contribution to j's strengths from 2, 5 and 8 together. The usual 4j response in C adds one to j's total and nothing to those three. Count that separately. Preserve the ordinary 13 responses in A, B and C. Write k for the earlier original count as in the [destination comparison](destination.md).

1. In B the input 258o must continue to work however many new blocks we complete. Its initial drive times twelve is 4. Each block changes it by at most 4N−V. Increasing the strength to o can only lower this bound. Thus V ≤ 4N.
2. In C on 258 without o, the initial drive times twelve is 3k−42. Each block adds 3N+3−V. Recovery from arbitrarily large initial k requires a strictly negative increment. Thus V > 3N+3 and **N ≥ 4**.
3. If reception has to return by block k for every k, we need V ≥ 3N+6. Together with the other inequality that gives **N ≥ 6**.

These are requirements on any such fixed additions. No site is given a goal to write less. We use the limit to distinguish an explanation in terms of equal changes from one in terms of different responses.

### A common addition meeting the second bound

Replace the two G at the end of H with two forced j6 then four G. At the boundary in A and B, T = 46+6t and q = −14−2t, so T+3q remains 4. In C, T = 46+k+7t and q = k−14−t. Thus T+3q = 4+4(k+t). Site j should transmit o fully from t≥k, including all partial stages. Before the four G, q can rise by at most 3. Each G reduces q by 1 and the 258o drive times twelve by 2. None changes the outlet. At 2 the gain on 13 cancels the increase in the connection to 3. This does change dependence on the latest 4j. After one or more blocks without earlier damage, omitting just the last 4j increase should leave j responding on the next scheduled exercise.

### The smaller bound

Try j6 then j with 5, 6, 7, 8, h and l, then G twice. The lower-case names here are sites. V = 16, N = 4. In A and B the 258o and 58o drives times twelve remain 4 and 18. In C the 258 and 58 drives times twelve are −42+3k−t and −28+2k−2t. Expect complete recovery at boundaries exactly from t ≥ max(k, 3k−42). For k=30, that is 48 blocks. Check explicitly that the other named activity has survived. A failed additional use would limit the construction even if the inequality stands.

## Can the ordinary response itself determine which addition is made?

Here is the more important proposal. Start H as before. Keep the fixed prelude and the first three frames of every block. Then supply the **same following contacts** in this order in every block, in all three histories.

1. Make 1, 3, 4 and 9 high together. Call this W.
2. Make 6 high and j intermediate.
3. Make 4, 5 and 6 high together. Call this F.
4. Give G twice.

The idea is that 4 and j responding together makes the response at step 2 less likely. If they responded together, they will have already made the increment needed at j. If they did not, a different increment can occur through 6. W and F have been designed with the earlier measurements in mind. The schedule supplies no contingent signal for which occasion requires a change. All sites obey the ordinary [rule](../../experiments/sharing-and-loss/evidence/field.py).

### What should happen

At a boundary let c indicate C. Predict

`T = 46+3t+ck,     q = −14−t+ck,     T+3q = 4+4ck.`

For this to hold, j must add exactly one at **one** of the two opportunities as well as two in the G contacts. The read of the picture 13 gives the usual A, B, C recipient sets empty, 4, 4j. Site 4 initially has total 49. Every W and F together increase the total by two and the strength to 5 by 1/2, missing 2 and 8. Thus in B its drive on 258 remains 1/20. On 58 without 2 it is −3/10−t/6. In C extra 4j increments only improve its response on 258o. In A 4 remains quiet. Inserting W before F can raise the 58 drive temporarily by 1/6 and the 258 drive by 1/4. Neither changes the required sign. The two sender responses to 13 and the 27 outlet comparisons are as in the earlier H construction, since the new groups omit 2 and o.

Taking account of this block's 4j change, twelve times j's drive on W is

`4 + 8t − 8ck − 12ct − 8c.`

Indeed, its total is T+c. Of the four connections involved, 1, 3 and 9 initially sum to 15. Only 3 is used in G. The strength on 4 is c(k+t+1). W is prescribed and changes none of j's connections. Thus in A and B the drive is 4+8t in twelfths, positive. In C it is −4−4t−8k in twelfths, negative. The joint change on j6 occurs exactly in A and B. The two G then restore the required equations for the next boundary. This is an induction with an experimentally checkable pulse and connection consequence.

It follows that at boundaries j should follow either offered value of o, regardless of 2, for all t with t≥k. During a block q can rise by at most one before falling again, and T+3q cannot fall below its boundary minimum. The stronger property and the two named dependencies should hold on fresh copies from **every intervening stage** once t≥k. The outlet, and in C the destination, should still miss the 12 negatives on M58 if t<k. Check the passage into the actual 4j increment too.

This candidate uses three extra writes at j in A and B, two in C. If it works, the lower bound on **identical additions** gives a concrete way of seeing why that condition matters. It says nothing about the fewest possible contacts in an unrestricted field.

## Try to refute the mechanism

* Let the scheduled 4 and j both fire in C but withhold only their increase before W. In the first block with k=0 the drive on W should change from −4/12 to 4/12. Keep j6 if it now occurs. It makes up for the missing increase, so the next pulse on 258o should still get through. Remove that extra change too and j should tie on 258o. Restore the 4j change before W and restore the original withholding of j6. This distinguishes the first change from mere continuation of the two pulses. It also predicts no such automatic substitution after removing only the latest 4j in the next block. The later test on W then ties.
* In C with k=0 omit the latest 4j **after** the conditional opportunity. Twelve times the next drive on 258o should fall from 4 to 0. Restore the connection and it should return to 4. Contrast the six common additions. Compare absence of just the last change with repeated omission at every 4j during use. Repeated omission before W should allow j6 instead every time when k=0, preserving the destination by a different history. Do not infer preservation of the actual 4j write if it was withheld throughout.
* Force j6 every time in the conditional version, even in C. Then in C, q stays at k−14. Even at t=k=15 the 27 outlet answers should be right while j responds without o. Force no j6 every time, keeping 6 high. The growth then fails in A/B as in H. Test both fixed policies including k=0, where the always-present j6 can preserve the main results. A claim that this suppression helps in every history would be too strong.
* Remove F only in B. The site 4 test on 58 without 2 should turn positive after two W. This extra contact protects a different dependence. Omit W instead but retain F and replace W by silence. Without that occasion j should stay quiet beside 6. Here even the drive at 4 on 258 should fall below zero.
* Try the earlier k list from the [destination plan](destination.md), adding 22 and 42. For the two schedules meeting the bounds, test both sides of the boundary. For conditional replacement test onward through at least two complete blocks beyond t=k, with all stages from t=k and selected earlier partial stages. Use every picture on copies, the indicated input changes and separate arithmetic. A single contradictory case changes the relevant claim. If unchanged behaviour survives omitting a particular event, narrow the proposed causal role to what can be shown by reinstatement or another separating case. Numbers of tested cases do not decide the indefinite result.
