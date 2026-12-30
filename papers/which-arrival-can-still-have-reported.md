# Which arrival can still have reported?

30 December 2026 · [Question and earlier evidence](../agenda/without-an-address.md) · [When the values are related](an-address-from-the-other-reports.md)

## Three earlier arrivals

A, B and C name successive entries in the receiver's own record. Each can produce at most one later report. It may produce none. A report gives no name. Suppose the range of delay leaves these possibilities.

| Report | Early enough and recent enough |
| --- | --- |
| First | A, B |
| Second | B, C |
| Third | B, C |

After the second, the first could still belong to B. The third changes this. The last two require B and C between them. **The first belongs to A. The very reports that settle this need never acquire individual addresses.** If every list has at least two places, this takes at least two other reports and three places. One other report can always avoid any single place.

This is possible on one local count. Record the earlier contacts at 0, 2, 3. Permit delays from 4 through 7 inclusive. Receive at 6, 8, 9. Move the middle receipt to 7. It can now concern A as well. Both A,B,C and B,A,C in receipt order fit. The external origin may stay A in both trials.

There is a stronger claim. Under the conditions below, when an initially ambiguous report comes in, **there is already at most one place that could ever become its sole remaining address**. A device can calculate this place when the report arrives. It would be a mistake to use it as settled then. It may even be the wrong place. For AB, AB neither report can ever be placed individually. Their places can always be exchanged.

## What is given?

1. There are n distinguishable earlier occurrences, in local order. A later reading is a contribution from exactly one of them. One occurrence can contribute at most once. There may be omissions. Reports can overtake one another. Nothing else can send. A reading counts as a particular receipt, even when its value repeats.
2. Local evidence gives each report j a set Cⱼ of eligible earlier places. **Every** assignment of the observed reports to distinct eligible places is possible. Values impose no additional restriction in this paper. Every feasible prefix may end without another receipt. The absence of a later report adds no constraint.
3. For the stronger claim each Cⱼ is an interval [Lⱼ, Uⱼ] of integer positions. Both ends stay fixed or advance as reports come in. A common inclusive minimum and maximum delay, a reliable local count for both streams and nondecreasing contact times imply this form. The receiver can count locally. It need not share a clock with the sender. If an interval is empty the input already conflicts. We take the earlier records to be in place before the first report.

A pair of ends can supply considerable information. One can restrict a contact to a single earlier place. The examples below leave at least two eligible for **every** report. A, B and so on are the examiner's labels. The receiver can count its own arrivals, but sees no earlier position in the later signal. A relation to that local record is weaker than identifying an enduring individual outside it.

## The limit for arbitrary eligibility sets

For reports S write N(S) for the union of their lists. A consistent assignment exists exactly when every such group has at least as many places as reports. This is Hall's marriage theorem for finite sets. A short proof starts with any largest partial matching. If a report is unmatched, start from it and follow all eligible places and from each occupied place follow its owner. A free place would let us reverse the path and match one more. Otherwise all reached places are occupied and their owners together with the starting report have fewer places than reports. Necessity follows by counting.

For a consistent record, a candidate i on report t is possible **unless** some group S of *other* reports has exactly as many places as reports and includes i among those places. Reserve i for t and delete both. Only a group that previously had no spare place can now violate the count. This also covers unequal totals and silent earlier occurrences. It is the use here of the [earlier reservation argument](../reports/count-together/reservation.md). Restricting the lists jointly by a law of values changes the problem.

## A calculation on ordered intervals

Index places from 1. Write m for the current number of receipts. Starting at the left and then independently at the right, calculate

    p₀ = 0                   pⱼ = max(Lⱼ, pⱼ₋₁ + 1)
    qₘ₊₁ = n + 1             qⱼ = min(Uⱼ, qⱼ₊₁ − 1).

If an earlier report used a greater place than a later report, swapping these two places is legal. The two left ends and the two right ends are ordered. Sort by such swaps. This proves that if any assignment exists there is an increasing one. Every increasing assignment lies between p and q entry by entry, by induction from each end. Thus a pⱼ above Uⱼ detects conflict, and otherwise p itself works. In a feasible record q works too. **Sorting proves existence. It can change the very address we are investigating.**

The following bounds give all possible places for report t, allowing overtaking. Use 0 for a missing earlier maximum, n + 1 for a missing later minimum.

    aₜ = max(Lₜ, 1 + max { Uₛ | s < t and pₛ = Uₛ })
    bₜ = min(Uₜ,     min { Lₛ | s > t and qₛ = Lₛ } − 1).

**Claim.** Exactly the places from aₜ through bₜ inclusive are possible. This is a separate list for each report. It gives no permission to combine entries of different lists arbitrarily.

*Necessity.* If pₛ = Uₛ, unroll the recurrence to find h ≤ s with Lₕ + s − h = Uₛ. The initial 0 contributes no larger term since L₁ ≥ 1. Reports h through s can use only the places from Lₕ through Uₛ. They occupy that entire interval. A later report starts no further left than Lₕ. It must use a place above Uₛ. The reverse argument at qₛ = Lₛ accounts for the other end.

*Attainment.* Both p and q are feasible, so aₜ ≤ pₜ ≤ qₜ ≤ bₜ. To put t at a place i between pₜ and qₜ, use p before it and q after it. For aₜ ≤ i < pₜ, start with p. Move t to i. Move every earlier report with pⱼ ≥ i one place right. All of those reports have room, since an earlier pⱼ = Uⱼ ≥ i would contradict the bound on i. The shifted places are distinct and stop at or before the old pₜ. No other report is displaced. Reverse the construction starting with q for qₜ < i ≤ bₜ.

## What can be computed on receipt?

The lower end **aₜ is permanent** throughout every feasible continuation under these grants. Only the upper end can retreat. In particular, a report that eventually has just one place must then have aₜ. When it enters, the upper end is Uₜ. It is settled immediately if and only if aₜ = Uₜ. The earliest place on the raw list can already be unavailable. Lists AB, AB, BC force C on the third report.

Here is an exact rule for delaying use, requiring neither the later lists in advance nor a reverse pass through them. For an initially open report remember a = aₜ. Wait for the first later report s whose left end is a + 1. From s onwards release the old report at the first k for which

    Uₖ − a = k − s + 1.

These reports s through k need the whole interval from a + 1 through Uₖ. Thus they settle the old report at a. Conversely, if bₜ falls to a, some s > t has Lₛ = a + 1 and qₛ = Lₛ. Expanding q shows that Uₖ − (k − s) = Lₛ for some k ≥ s. This gives precisely the equality above. A previous later report with the same left end would have to fit in that very interval as well, which is impossible. It suffices to watch the first such s. A skip past a + 1 before encountering it rules out any later resolution under the same law. When an input conflicts, report conflict separately. There is no assignment left.

So a receiver for this particular job can maintain the most recent forward equality, the current p and count, and for each report its a, its first s if any and whether release is possible. Its measure of delay belongs to the **supplied** sense. The earlier place and the change that makes it usable can be formed at distinct stages of processing. How they affect another operation is an additional question.

## Could any later record settle it?

**There is a single feasible continuation that eliminates every current possibility that any continuation could ever eliminate.** Here allow arbitrary further advancing intervals, or the stated physical delay law with unrestricted omissions, distinct integer early ticks, one return per tick and no further restriction on eligible future ticks. Keep n fixed. In particular, allow lists with just one place. This is a statement about possible inputs to a receiver. It gives Ada no means to procure them.

Stop **at the instant of receipt** of report m ≥ 1 in a feasible record. Cut every current list off just after place pₘ. The assignments left by this cut are exactly the assignments that remain possible under **every** feasible continuation.

1. Take any feasible continuation and sort a witness for the whole record. The first m in this sorted witness cannot end before pₘ. All future reports therefore use places above pₘ. Replace the entire prefix by **any** assignment that fits the cut. Leave the future as it was. This proves survival, including for an unsorted earlier assignment.
2. Conversely append one report for each i from pₘ + 1 through n with list [i,n]. This is a permitted sequence of advancing ends. In the physical case append them instead at each of those places' last legal ticks. They occur strictly after the current tick since place pₘ is still in range and early ticks are distinct. Each new report can use its own place, and no place earlier than that. The prefix p witnesses feasibility. The new reports between them have to take **all** places above pₘ. If there are no such places, the empty continuation suffices.

What if time has since passed? After processing a tick with no further report, let e be the number of earlier places whose last legal tick has passed **or is the tick just processed**. Cut instead at max(pₘ, e). Every future place in the sorted witness must be above **both** bounds. Appending reports at expiry for the places above this revised cut is still possible and fills them all. This proves the same result with the larger cut. For earlier ticks 0 and 2, delays 4 through 7, the lone receipt at 6 could belong to either A or B. At 6 only A survives every possible future. After silence through 9 both survive every possible future. **Silence has removed no current possibility. It has removed a way of later distinguishing them.**

At the instant a report t arrives, the cut is just after pₜ. The permanently possible places for this report then run exactly from aₜ to pₜ. The proof of attainment above uses nothing higher on that prefix. **It can ever become settled if and only if aₜ = pₜ** under these permissions. A future in which this happens need never occur. If other observations later become available, if earlier records can still be added or if only some future timings are allowed, the claim requires fresh examination. In particular a newly supplied observation might distinguish even two assignments that survive this cut.

## Keeping the target, clock and report count the same

Record A through F at 0, 2, 4, 6, 8, 10. Delays range from 11 to 14. The target for the examiner is always the third receipt at 17.

| Receipt times | Eligible places | Third receipt |
| --- | --- | --- |
| 13, 14, 17, 19, 20 | AB AB CD DE DE | C, first settled at receipt 5 |
| 15, 16, 17, 21, 22 | BC BC CD EF EF | D, settled at receipt 3 |
| 13, 14, 17, 21, 22 | AB AB CD EF EF | Open |
| 15, 16, 17, 19, 20 | BC BC CD DE DE | Conflict at 5 |
| 13, 14, 17, 18, 21 | AB AB CD CD EF | Open, even though sorting would give C |

The first two rows have **different pasts** at 17. The first and third share that past. One later settles and the other stays open. No common past can lead to two different sole addresses under these assumptions. With the [additional law on values](an-address-from-the-other-reports.md), it can.

## How small could a reversal be?

Compare two feasible records with the same n, m, target rank t and target interval. Require at least k ≥ 2 eligible places on every raw list. If one record forces a lower place and the other forces a higher place, the first has to eliminate the higher end with a later full interval, and the second must eliminate the lower end with an earlier one. Each requires at least k reports since each list already has k places. Thus m ≥ 2k + 1. If n = m, the increasing assignment must put report t at t. A forced place cannot differ between records. Hence n ≥ 2k + 2.

Both bounds are attained. Space 2k + 2 places k ticks apart, starting at zero. Give them a common delay from D through D + k² − 1 with D after the last place. Write Wⱼ for the k places starting at j. This list occurs for the k ticks starting at D + (j + k − 2)k for the windows used below. Give k reports the first list, one report the common middle list Wₖ₊₁, and k reports the last list. Use the first tick of the middle list.

| First | Last | Forced place |
| --- | --- | --- |
| W₁ | Wₖ₊₂ | k + 1 |
| W₂ | Wₖ₊₃ | k + 2 |

The first and last groups take all their places. In each row only the indicated place remains in the middle list. This is a bound for this comparison. A single late settlement needs less.

The proof is about what a particular restriction permits. A false delay bound, a repeated sender, a constraint on which values can occur together or additional access may defeat its use. The [pre-run comparisons](../agenda/without-an-address-test.md) separate those possibilities.
