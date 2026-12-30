# Can a shared recorder dispense with separate histories?

30 December 2026 · Theory after the [late table argument](late-table.md). No new trials. The issue here is how an investigator could answer questions about an alteration of the past. Ada performs no such investigation.

Let m≥2 and p≥1 be fixed. As in the one-site proof, K is known. At each complete cycle the investigator gets the current receipt bits and opportunities. Only at the terminal boundary is the ordinary field supplied. Requests can name at most p **actual receipts in total**, even across all the recipients. A deterministic recorder reading in order needs width of order

`K^[m(p+1)].`

The upper bound follows from [keeping the m ordinary lists and counts](omissions.md) without seeing any table. The difficulty is proving the lower bound for a recorder that can mix information from different sites. For instance, count pairs (2,1) and (1,2) are unordered. We cannot assume every pair merged in a state has a larger member in all coordinates.

**Either of two restrictions alone still gives the lower bound.**

1. Every recipient receives every time. Vary only the number of opportunities, allowing zero, one or two per recipient per cycle.
2. Fix all the opportunities in advance, identically on every history. At most one recipient can receive per cycle. Vary only the receipts.

These are two different sets of histories. If both the receipts and opportunities are supplied in advance, this problem disappears.

## A common construction

Use steps which can increase a count by one, preserve it, or lower it by one with zero as the lower limit. In the first construction these are one cycle with a receipt and respectively zero, one or two opportunities. All recipients take the step in parallel. Keep the within-cycle order of opportunities by recipient fixed.

In the second construction, fix an order of recipients and give each a turn of two successive cycles. One step takes 2m cycles. All other recipients are low with no offered activities on that turn. The recipient has no opportunity on its first cycle and one on its second. Give the following receipts.

| Step | First | Second | New count from x |
| --- | --- | --- | --- |
| Increase | 1 | 1 | x+1 |
| Preserve | 0 | 1 | x |
| Lower | 0 | 0 | max(0,x−1) |

With an increase or preservation the **second** receipt is actual on either choice. Call that position the selected position of the step. In the first construction use the single receipt. Any omission used below names only selected positions in stretches containing increases and preservations. At such a position the count after the turn is exactly the new count. Omitting the selected receipt reduces it by one, stopping at zero. Subsequent decreases act on the reduced count in the ordinary way.

For equal-length histories the full table in the first construction agrees whenever the counts agree, since everyone received throughout. In the second construction it agrees whenever both the counts and the total receipts per recipient agree. Each contribution to G is from a singleton. See [what the table contains](current-table.md).

## What must be kept apart?

Start with count zero. In 2n steps prepare a count R chosen among the multiples of p from p to n. Choose a p-element set L from the first n steps and increase on those steps. Increase also on the last R−p steps. Preserve otherwise. There are

`H = C(n,p)` choices of L, `q = floor(n/p)` choices of R and `D = Hq` choices in all.

At the same R, two different L can be separated by a request at this recipient. At the first differing entry j name the selected positions on the first j increases from the list with the earlier entry. Both histories allow this query. One loses j units. On the other the count at that last selected position had reached only j−1, so at most j−1 units are lost. Later increases and preservations preserve the difference. The same argument works if we first lower the unaltered count from R to p and then add a further rise. The first p rises still suffice to separate the lists. Even after j deletions, R−j is at least R−p, so none of those differences is lost in lowering.

One more observation will be useful. After the preparation lower a count R exactly R−p times, filling the rest of n steps with preservations. Its new value is p. Any smaller prepared count on the same input is now zero, since the counts were p apart or more. Give another n steps with a single increase at a freely chosen time T, preserving everywhere else. The two counts become p+1 and 1. On the former the first p rises still reveal L under the earlier tests. On the latter the single surviving rise can be located exactly. Given two choices of T, withhold the selected receipt on the earlier of them. There is a loss of one versus zero.

## A lower bound without assuming a separate recorder for each recipient

Allow at most m stages, each of 4n steps. Reserve one final untouched cycle. The following families and labels are mathematical devices used in the proof. A family consists of several possible histories that currently leave the recorder in **one and the same state**. Each family has one designated history. With j recipients already processed we will have at least a constant times D^j labels for such families, with the following properties.

* On each designated history all unprocessed counts are zero and the intact full table is common to all the designated histories.
* Between any two distinct labels one can choose a history from each family with equal intact full tables, for which a common request at one already processed recipient gives different altered counts there. The two witnesses need not be the designated histories. After the request the recorder is required to answer from its stored state and the intact table, without access to the altered table.

The second property implies different recorder states. To see this at any intermediate stage, finish by preserving all counts, then expose the altered counts with sufficiently many opportunities. Equal intact tables stay equal. When restricting future activities as well, use repeated decreases. In the first construction the extra success disappears earlier at the smaller count. In the second the repeated pairs 00 do the same. We use the original contract allowing any complete future. Padding at the end may also be neutral complete cycles with no delivery or opportunity, common to all, outside the repeated steps.

Start with one label and the blank history after preparation. For the induction suppose there are A labels and d=m−j recipients still unprocessed. Extend each family by every one of the D^d tuples of preparations on these recipients. Processed recipients always preserve. In each extension the inputs are identical for every history of that family. This gives M=A D^d records at one boundary, each in one recorder state. Index each by its old label and preparation tuple.

**At a fixed vector of the prepared counts R no two different records can share a state.** If the old labels differ use their equal-table witnesses. On unprocessed sites these witnesses can have nonzero counts. Preparing from such a count x still adds exactly R. In the second construction the preparation uses exactly 2n+R receipts per site, independent of L. Thus equal counts and tables survive and the old separating query still works. If the old label is the same but a list differs, use the designated histories and the test of the first differing entry. In either case the recorder would have to distinguish the records.

In a recorder state at most one record can attain all d coordinate minima for that state. If at least half the records do this, the width is already at least M/2. Otherwise some single unprocessed coordinate i occurs above a smaller count in the same state on at least M/(2d) records. Project those higher records onto the pair **old label and L at i**. There are at least AH/(2d) such pairs, since each pair has at most q D^(d−1) preimages.

Choose one higher record and one lower companion in that same state for each surviving pair. The lower companion need only be lower at i. Use a common suffix **within the pair**, determined by the higher record. In n steps lower i exactly Rᵢ−p times and every other unprocessed site l exactly Rₗ times. Fill with preservations. In n further steps give i the one rise T and preserve everywhere else. Use the same suffix on every history represented by these two records. Different pairs may get different suffixes. Make a new label from the old label, L at i and T. Its family includes both extensions and is in one state. Its designated history is the higher extension of the old designated history.

Check the two required properties.

* At i the designated count is now p+1 and at all still unprocessed sites it is zero. In the second construction the full stage contributes **4n+p+1** receipts at i and **4n** at each other unprocessed site. The dependence on R cancels. These totals are common across higher extensions. The designated tables therefore agree.
* If the old labels differ, use the old witnesses on the two higher extensions. At an unprocessed site with starting count x each such extension changes x to x+p+1 at i or x elsewhere. None hits the lower limit prematurely. The equal tables therefore remain equal, and the old query separates. For the same old label but different L use the designated histories on the two higher extensions. For the same old label and L but different T, use the **same chosen lower companion's designated history** in the two extensions. At i it was reduced to zero and the T test works. The other sites are identical across these two lower extensions. All receipt totals also agree within this comparison. No claim of equal tables between the higher and lower companions is needed.

There are at least AHn/(2d) new labels, at least AD/(2d). This proves the induction. Either an earlier boundary already required the claimed width, or after m stages at least D^m/(2^m m!) distinct states are required. Each early stopping bound is at least that large as well. Take n=floor((K−1)/(8m²)) for both constructions. The unused cycles can be filled with common neutral inputs. Since D has order K^(p+1) at fixed m,p, the result follows.

## Limits

The second construction fixes the complete schedule. Reserving neutral padding in the first can be done entirely with actual receipts and one opportunity per recipient, including the final reserved cycle. Counts are only used for analysis. The recorder does not get the actual number of successes or the count at any intermediate stage. Neither model has a second source of history. We count states at a boundary with cycle index free, without a cost for computing a transition. The constant in the bound can depend strongly on m and p. The argument gives neither an exact minimum width nor a uniform asymptotic formula for growing m or p.

An assumption that every pair of histories in the same state has identical tables would make the argument considerably easier and invalid. Conversely, letting a device consult the table throughout the activity reduces the sufficient number of extra states to order K^(mp). That is a genuine change in the information available to the investigator.

## Which fixed schedules?

After the check at 1692f83 the scope of the second claim should be explicit. **There exists** one schedule for each horizon, identical on all the histories being compared, even disclosed in advance. This gives a worst-case lower bound over schedules. Two other fixed schedules require just one recorder value. If there is never an opportunity, the terminal counts minus the number of promised omissions at each site suffice. If each recipient always gets one opportunity, every count stays zero even under omissions. In either case the assumed terminal table remains available and we require answers only on legal requests. Nothing forces large records on each individual schedule.
