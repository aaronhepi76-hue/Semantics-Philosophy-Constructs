# An address from the other reports

30 December 2026 · [Question](../agenda/without-an-address.md) · [Timing alone](which-arrival-can-still-have-reported.md) · [What has to survive](what-an-anonymous-report-can-change.md)

## Try to place the first zero

The first two arrivals, A and B, give different signals. A later 0 and a later 1 each have just these two possible sources. Which earlier arrival gave the zero?

There is no way to tell yet. Now two more zeros arrive. Neither can belong to A or B. They can each belong to C or D. C and D both gave the same signal as A.

Return to the [eight earlier arrivals](a-grouping-made-before-use.md). Of the four with each signal, exactly two have a covered zero and two a covered one. Any arrangement within those counts is allowed. Each later report uncovers the value of one different arrival. Reports may be lost and may overtake one another. No address is sent.

1. The last two zeros have to use C and D between them.
2. They use up both zeros for A's kind. A must have a one.
3. So the first zero belongs to **B**. It is still impossible to tell which of the last two belonged to C.

Change only the last two readings to ones. They exhaust the ones for A's kind. Now the first zero belongs to **A**. Change them to 0 and 1. Both possibilities remain. None of the reports places itself by its own timing. In the first case, B could already be identified on receipt 3 **if** the second zero were then inevitable. It is not. A second return from C or D might never come. At the third receipt both assignments of the first two still fit.

Here is the entire local preparation.

| Earlier record | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tick | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 |
| Signal | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 |

Permit a delay from 15 through 18 ticks. At 17, 18 the eligible places are AB. At 21, 22 they are CD. At 25, 26 they are EF. At 29, 30 they are GH. The examples use these times. Other timings could give overlapping lists. The special construction below is for disjoint pairs.

| Values at the same six receipt times | First zero | When settled |
| --- | --- | --- |
| 01 00 01 | B | 4 |
| 01 01 00 | A | 6 |
| 01 01 01 | A or B | Still open |

Even the number of zeros and ones is the same in the first two rows. There is also an immediate conflict control. With 00 00 in the first two pairs, three zeros would have to belong to A's kind, although the overall number of zeros is legal.

This refutes an **extension** of the timing result. That result allows every assignment to distinct places within the lists. Here one cannot vary the assignment while disregarding the values. The same past and the same future timings can lead to either of two sole addresses. Content can determine *which*, even after timing has done all it can.

## The supplies that do the work

The receiver gets separated contacts, a local order, the earlier signals, the means to retain effects at different places, a delay range and a way to register passage of local time. At most one truthful contribution per earlier occurrence. Each receipt comes from one of those occurrences. Missing reports need never arrive. Signal names may have been exchanged once throughout the preparation. The receiver knows the counts associated with equality of signals. These are substantial provisions. In particular a range of delay can give a **pair** of possible places. We are explaining how an individual position can be determined within it. The [timing example with overlapping lists](which-arrival-can-still-have-reported.md) does not assume disjoint pairs.

For a general result take two kinds of signal, X and Y. Each kind has m zeros and m ones, m ≥ 1. The earlier 4m places fall into disjoint pairs. Any report from a pair has those two and only those two eligible places. There can be zero, one or two reports there. A pair is *uniform* when its signals are equal and *mixed* otherwise. Reports in different pairs have no common eligible place. Their order of receipt carries no further information. The receiver can construct the pairs from identical or disjoint two-place lists as they occur. No unseen pairing has to be communicated to it.

We shall prove a counting rule. It answers three different questions for the investigator.

* Does any history fit?
* For a particular receipt, which earlier places are possible?
* For a particular earlier place, which covered values are possible?

The last question still makes sense when the second has no unique answer.

## What has already been taken?

Count H(g,v), the reports of value v in uniform pairs of kind g. Count D(v), the mixed pairs that have returned **two** copies of v. For kind g and bit v let

    R(g,v) = m − H(g,v) − D(v).

A uniform pair contributes a known kind for each report. A double return of the same value in a mixed pair uses one copy of that value for each kind. R counts what remains after **only these** consequences. A pair of opposite bits from a mixed pair does not yet contribute to these counts. Neither does a single report from a mixed pair.

**Feasibility.** Provided each pair has at most two reports, a history fits exactly when all four R are nonnegative and neither value occurs more than 2m times in all the reports.

**An individual address.** Work with a feasible record.

* Neither report in a double return of equal values can be placed individually. Nor can any receipt within a uniform pair. Exchanging places within the pair preserves all reports and counts, allowing an exchange of concealed values too when required.
* For a lone v in a mixed pair, either place is possible unless R(g,v) = 0 for one kind. Then the other place must have sent it.
* For opposite bits in a mixed pair, an orientation is possible exactly when each of its two required counts R is positive. For example, to have 0 at X and 1 at Y requires R(X,0) and R(Y,1) both positive. Test the other orientation in the same way.

**A covered value.** Temporarily take the reports of one pair out of the count. Try its four complete assignments of two bits, respecting what has actually been received there. Charge both proposed bits to their respective kinds. Check feasibility for the remaining pairs with these charges included. Keep all values occurring in at least one successful completion. A silent pair can be handled the same way. Below we justify why the count remains exact after this reservation.

## Why the count suffices

Use up the uniform reports and the double equal returns. We can also reserve an entire pair by specifying both values, or fix a single report at a specified place and leave its silent partner uncommitted. Subtract any such fixed contributions just once. In this proof R denotes the counts left after those subtractions as well. Exclude the reserved reports from the following numbers.

There are w mixed pairs with opposite bits and u(v) mixed pairs with the lone value v. All have both places still available. For each value v,

    w + u(v) ≤ R(X,v) + R(Y,v)

is precisely the remaining total count restriction. For each kind g,

    w ≤ R(g,0) + R(g,1)

because each of the w untouched mixed pairs still contains one place of each kind. Every charge made so far has its own distinct actual place. Also require all R ≥ 0.

Let a of the w pairs use 0 at X and 1 at Y. The others use the reverse. The bounds on a are

    max(0, w − R(X,1), w − R(Y,0)) ≤ a ≤ min(w, R(X,0), R(Y,1)).

Compare each lower term with each upper term. The inequalities just given imply all nine comparisons. So some integer a works. Choose that many pairs in either order. For each v distribute the u(v) lone reports among the remaining capacities. There is space by the total restriction, and each has a different pair with either place available. Fill all silent places with the remaining values of their own kinds.

This proves feasibility, including after reserving a pair. To test a lone mixed report at a particular place, fix it there and subtract it. The overall totals do not change. All remaining counts stay nonnegative exactly when its original R was positive. The same argument fixes both opposite reports together. This proves both directions of the address rule. In particular, a more elaborate search cannot decide a still open address from this record alone.

## How early could it happen?

There must be the same number h of uniform pairs of each kind, since every mixed pair consumes one place of each. There are r = 2m − 2h mixed pairs.

* If h = m all pairs are uniform. No report ever has a unique origin.
* If h = 0 all pairs are mixed. Any arrangement can be reflected by exchanging the two places within every pair. This exchanges the roles of the two kinds and preserves the equal totals. Again there is no unique origin.
* For 0 < h < m the fewest receipts with which **any** individual address can be determined, over feasible contents and orders permitted by the pair model, is

      1 + max(m, 2m − 2h).

For a mixed receipt to be determined, some R must be zero through other pairs. At most 2h of the required m copies can have cost just one report apiece. Every other copy requires both reports of a mixed pair. This costs at least m + max(0,m − 2h) reports outside the target. Conversely take min(m,2h) zero reports in uniform X pairs, then double zeros in max(0,m − 2h) mixed pairs. Let another mixed pair give a single zero. There is room for that pair and Y can still contribute a zero since h > 0. Feasibility holds. Only Y can provide the last zero. This counts receipts. If the order of eligible times is prescribed one may have to wait for the relevant pair or reverse the order of the reports. The count is attained when only those receipts occur.

An imbalance of *arrangement* can therefore do something that many further repetitions cannot. Sixteen balanced earlier places with just one uniform pair of each kind require seven receipts for a first individual address. With two such pairs of each kind five can suffice. With none, even sixteen reports can fail to place a single one.

## A boundary for the simple rule

With three kinds, let each have two zeros and two ones. Use six pairs

    XY   XY   XY   XZ   YZ   ZZ
    00   0    0    0    –    –

Here a dash means no receipt. The first three pairs need all four zeros of X and Y together. The zero from XZ must be Z. All four earlier zero receipts remain individually open. The double has charged one zero to X and one to Y, with room for another of each. No individual count of already placed contributions is full. The two-kind test would miss the forced address if extended using just those individual charges. The [general test](what-an-anonymous-report-can-change.md) treats groups together.

## What the explanation commits us to

These are implications of a transmission law and accessible distinctions. They leave open which device implements them. A table over histories, a count updated at each receipt and a later calculation from a log could agree. To claim a particular connection made a contribution, inspect and vary its earlier formation and its use. The [recorded proposal](../agenda/without-an-address-test.md) sets out the comparison.

An old place can acquire a determinate value with no unique report to put there. On 01 00 the values at C and D are both zero, and G is one. An operation that passes along **only** individually located reports can supply just the one at A and the zero at B. The [earlier addressed receiver](../experiments/contact-basis/evidence/device.py) on those two assertions alone still allows zero at G. A later operation may need the consequence of the unresolved pair itself.
