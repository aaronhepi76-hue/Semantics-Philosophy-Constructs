# What arrives with the end of a record?

Return to A giving **2 0 3** and B giving **0 3 0**. Add a final 0 to A. Keep the limit of one loss per contact. Does the extra 0 settle that B's 3 went with A's 3?

**Before closure, no.** Here are two possibilities. An asterisk means still on the way.

| History | Contact | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| I | A | 2 | 0 | 3 | 0 |  |
| I | B | - | 0 | 3 | 0 |  |
| II | A | - | 2 | 0 | 3 | 0 |
| II | B | 0 | 3 | 0 | 2* | 0* |

The delivered records agree. With unrestricted delay they can even arrive in the same order across contacts. In I the answer is yes. In II it is no. The last two B reports in II can arrive later in order.

**At a trustworthy close, yes.** If no further reports for the period can arrive, B's three and its one allowed loss limit the total to four. A must be complete. B misses the first place, since it starts quiet. Its high goes with the 3. Time passing with no known limit on delay cannot supply this conclusion. A signal that sampling stopped while messages can still be travelling cannot supply it either.

## The general bound for two contacts

Here is a short way to check the reasoning on longer records. Assume the same joint opportunities and exact agreement on activity. Let the two received lengths be m and n. Find the greatest number L of readings that can be paired in order without reuse, agreeing on activity. This is the length of a longest common subsequence after replacing both positive levels by “active”.

**The fewest common occasions required is m + n - L.**

Count each delivery once. Each pair that can share an occasion saves one place. No more than L pairs can share. Conversely, take L such pairs. Put the unmatched readings between them one at a time in their own order, filling in a lost compatible partner for each. That produces a history with exactly the stated number.

At a closed record, with at most p and q losses on the respective contacts, the most occasions allowed is the smaller of **m + p** and **n + q**. If it is below the minimum, the promises conflict. Otherwise every whole number in the interval works. Add occasions lost on both contacts until the desired length is reached. This assumes no further law about spacing or whether both can fail together.

With no limits on loss there is no finite upper bound. The minimum number of lost reports at closure is **m + n - 2L**. In our opposing triples L is 2. Four occasions and two losses are the minima. Quiet and active may each occur more than once. Sharing a stretch of unchanging activity is weaker than sharing a single opportunity to report.

## How much was already lost before the end?

Without a loss limit and with arbitrary delay, try each pair of starting portions of lengths i and j for which **i = m or j = n**. Allow empty portions. Find the common length L for just those portions. The smallest **i + j - 2L** over these choices is the minimum number of permanently missing reports already forced.

To see necessity when both have delivered, stop in the outside history at the earlier of the two occasions that produced their respective last received reports. One record has contributed its entire received portion. On both contacts, any undelivered report up to that place would have to precede, or occupy the place of, a report already received. It cannot be pending. Apply the preceding count there.

For sufficiency, realise the best pair of portions by the earlier construction. Any remaining readings belong to just one contact. Put them afterwards and let all their partners be pending in order. If either received list is empty, the minimum is zero by the same construction. For the opposing triples one loss already suffices with a partner still due at the end. A reliable close raises the minimum to two. These are deductions available to an investigator with both records.

[Consequences](consequences.md) · [Start](README.md)
