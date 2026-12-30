# What a history recorder needs

30 December 2026 · [The question](../agenda/receipt-history/question.md) · [The ordinary field](what-the-recipients-retain.md) · [Contact records](../experiments/receipt-history/evidence/literal.json) · [Replay guide](../experiments/receipt-history/README.md)

Give A a delivery on each of two cycles. Offer A one opportunity to respond, either in the first cycle or in the second. The other recipients get neither deliveries nor opportunities. In both histories A takes the opportunity and can respond once more. Even the complete table of connections and the last pulses agree.

Now withhold the first delivery in each history. Keep each opportunity where it was. In the first history the opportunity passes in silence and the second delivery remains available. In the second history A uses the second delivery at once.

| Cycle of the opportunity | Counts after cycles 1 and 2 | Counts with the first delivery withheld | Next opportunity without a new delivery on the altered history |
| --- | --- | --- | --- |
| First | 0, 1 | 0, 1 | A responds |
| Second | 1, 1 | 0, 0 | A is silent |

**No observation starting from the common intact state can tell these two answers apart.** A recorder that will have to answer the question later must have kept a distinction while the histories still differed. How many distinctions does it need? An important part of the answer depends on whether the question itself guarantees that a delivery occurred.

## What the field does

Use the [positive complete cycles](what-the-recipients-retain.md#sufficiency-with-continued-use) with a sender S, a partner C and m ≥ 2 recipients. The state consists of the previous pulse set and symmetric pair strengths Q. A group of b ≥ 2 sites firing together adds 1/(b−1) to each pair within it. Forced high and low contacts respectively produce a pulse and silence. At the intermediate contacts used here the previous pulse is from a single other site j. Site i fires just when its row total Tᵢ exceeds (m+1)Qᵢⱼ. With no pulse reaching it the intermediate site is silent.

Unmentioned sites are low at each contact. Start from blank. Force S with all recipients once, then all recipients alone m times, then give a blank contact. At a cycle boundary write

`dᵢ = Tᵢ − (m+1)QᵢS` and `rᵢ = dᵢ − (m−1/m)`.

Initially rᵢ = 0. A cycle begins by forcing C, then giving S an intermediate contact. S fires. On the next contact C is high and a chosen subset of recipients is intermediate. All others are low. Each intermediate recipient has positive dᵢ and fires. A recipient missing the pulse of S locally would instead be silent, just as with a low contact. Let uᵢ be one for an actual receipt and zero otherwise. Each participant gains one in dᵢ since C is present and S is absent. Force each pair Si once, subtracting m from the corresponding dᵢ. Its value is now

`rᵢ + uᵢ − 1/m.`

An opportunity at i consists of m successive tests, each preceded by forcing S alone. At each test i is intermediate. Its high partner is C for the first m−1 tests and S for the last. If the first test succeeds, each of the first m−1 responses adds one to dᵢ and the last subtracts m. Together they lower dᵢ by one. If the first test fails, all are silent at i and dᵢ stays put. Other recipients' d values are unchanged. Any finite list of complete opportunities can be supplied. Close by forcing all recipients together m times, then SC. This restores m to each dᵢ. The sender's corresponding difference on C starts at one, gains m from the forced pairs and one per success, then loses m at SC. Hence S keeps firing when cued.

For a single recipient suppress the site index. With aₜ opportunities in cycle t the boundary rule and the number of successes are therefore

`r₀ = 0,    rₜ = max(0, rₜ₋₁ + uₜ − aₜ),    successes = min(aₜ, rₜ₋₁ + uₜ).`

The successes come first. In the second row of the opening comparison the first test in cycle two uses a difference of 2−1/m on the intact history and 1−1/m on the altered one. Both give a response. The lost delivery shows up at the *next* opportunity. The count is a way of describing how the connections change and affect later pulses. The field has no operation assigning a success to a named delivery.

After k cycles a common further cycle with no receipts and k opportunities per site reveals every count in the labelled pulses. Equal count vectors give identical pulses on every subsequent sequence of complete cycles by the same calculation. Each coordinate can independently run from 0 to k by postponing all opportunities. Thus **(k+1)ᵐ** values suffice and are necessary for ordinary prediction in this family. Other contact sequences may expose more of Q.

## What the examiner asks

The examiner knows k, the site names and the cycle positions. A recorder reads the receipt bits and the numbers of opportunities. Its summary must be ready before the examiner selects up to p site and cycle positions, possibly none. On a copy, set the selected bits to zero, keep all other supplied contacts fixed and allow every consequent change. The requested answers are the labelled pulses on any common sequence of complete cycles **after** cycle k. The revealing cycle makes this equivalent to reporting the altered boundary counts. Earlier pulses need never be reported.

Initially the summary is all the decoder gets about the past. We count the fewest different summary values, or labels, that suffice at a given k. Two [conditions on requests](../agenda/receipt-history/scope.md) give different minima.

* **Promised receipts.** Every named delivery occurred. A common label is impossible if a request legal for both histories separates them. The decoder has no duty on an illegal request.
* **Arbitrary positions.** Every request within budget is legal. Withholding an absent delivery leaves it absent. With no earlier opportunities, even single requests can now disclose the entire receipt pattern.

With one cycle a request leaves each unselected count intact and each selected count zero. Thus the opening two cycles are shortest for equal intact states with different answers under either condition. The equality of their tables follows because every forced pair change, both receipts, and the changes from one successful activity occur in each. The last pulses are SC.

## How much of a loss survives?

For a set D of named cycles at one recipient put bₜ = 1 if t is in D and uₜ = 1, and zero otherwise. Let eₜ be the intact count minus the altered count. Subtracting the two recurrences gives

`e₀ = 0,    eₜ = min(rₜ, eₜ₋₁ + bₜ).`

Define the floor hₜ to be the least intact count from boundary t through boundary k, inclusive. The floors increase weakly from zero to r = rₖ. Each rise is by one and occurs at a receipt, since hₜ₋₁ = min(rₜ₋₁, hₜ) and hₜ ≤ rₜ ≤ rₜ₋₁ + uₜ.

**To find the final loss**, start at zero and visit the named actual receipts in order. At each such t add one, limited above by hₜ. Indeed, expanding the recurrence gives the minimum over 0 ≤ s ≤ k of

`rₛ + number of named actual receipts strictly after s.`

Replacing rₛ by hₛ never increases the expression at s. A boundary at or after s attaining hₛ has at most as many named receipts left, so the overall minimum stays the same. With increasing floors there is no need to revisit the cap between named receipts. No loss exceeds p, so every floor may also be capped at p.

In particular a single omission lowers r precisely at the actual receipts strictly after the last zero count. Call their set W. If r is positive, the first member of W is the first rise of h. If r is zero, no collection of omissions changes the count. This concerns all future complete cycles. For the next opportunity alone, two available units can make either single omission ineffective while the double omission stops the response.

Even perfect agreement on all smaller omissions can leave a new difference at order d ≥ 1. Give A d+1 consecutive receipts and one opportunity in cycle d or d+1. Under fewer than d omissions both opportunities still succeed. Omit the first d receipts. Only the later opportunity succeeds, leaving counts one and zero respectively. At one site this is shortest, since in d cycles omitting d positions leaves nothing.

With the **same opportunity schedule** and requests at arbitrary positions, the intact and single answers already settle all omissions. They give W. When W is nonempty, the count just before its first member is zero even under omissions. From there W gives the receipts and the common schedule gives the updates. A promise of actual receipts changes the comparison. For example, with one opportunity in cycle two, receipt patterns 110 and 011 give the same intact table. Omitting the receipt in cycle two, common to both, leaves zero and one. [Higher orders and the sharp lengths](../agenda/receipt-history/different-grants.md#with-the-opportunities-fixed) · [Tests through d = 4](../experiments/receipt-history/evidence/literal.json)

## Exact sizes without a table

Take 0 ≤ p ≤ k for one recipient and put q = min(p,r). Write cⱼ for the position where h rises to j. Use C(n,j) for a binomial coefficient, zero outside 0 ≤ j ≤ n.

### Promised receipts

Keep r and the first q rise positions. At a legally named position the number of listed rises so far is the capped floor. The list can be any q positions among the first k−r+q, leaving room for the last r−q rises. All choices are possible **with every receipt present**. Offer one opportunity on every cycle except the listed positions and the last r−q cycles. The resulting count never decreases.

Different r are separated by the empty request. At equal r suppose the lists first differ at entry j. Name the first j positions from the list with the earlier entry. On these all-received histories the request is legal for both. One loses j units and the other at most j−1. Summing C(k−r+q,q) over r gives the exact minimum

`P(k,p) = ∑_{r=0}^{p−1} C(k,r) + C(k+1,p+1).`

The last term sums C(k−r+p,p) for p ≤ r ≤ k. The lower bound uses a family with a common legal domain. In general, agreement on shared legal requests can fail to be transitive. The history with a receipt only in cycle two and no opportunities agrees with either opening history wherever both permit the request. The opening histories disagree with one another.

### Arbitrary positions

For p ≥ 1 keep r, W and the rises through level q. A zero count needs a single label. Otherwise W gives the first rise. For fixed W of size w and 1 ≤ r ≤ w the remaining q−1 rises have

`C(w−1−(r−q), q−1)`

choices. Reserve the last r−q members of W for the unlisted rises. Receive just on W and offer one opportunity at each receipt without a rise. This realises every choice. The intact and single answers reveal r and W. The same first differing entry test separates different lists on a common W.

For fixed w the terms with r < p sum to the first p−1 coefficients C(w−1,j) starting at j = 0. The terms with r ≥ p sum to C(w,p). Expanding the latter by Pascal's identity gives

`N(k,p) = 1 + ∑_{w=1}^k C(k,w) ∑_{j=0}^p C(w−1,j).`

| Budget at one recipient | Promised P | Arbitrary N |
| --- | --- | --- |
| None | k+1 | k+1 |
| One, k ≥ 1 | 1 + k(k+1)/2 | 1 + k·2^(k−1) |
| All | 2ᵏ | (3ᵏ+1)/2 |

For all omissions the first rise on a nonempty W is compulsory and each remaining member may be a rise or not. This gives the last entry by summing C(k,w)·2^(w−1) and adding the empty case.

The records can be [updated after each cycle](../agenda/receipt-history/omissions.md#updating-and-combining). The new count caps every earlier floor. Drop the rises above that count and append a new rise if the count increased to a level at most p. When W is needed, clear it at zero and otherwise add the current position on receipt. The time index is supplied. The [one-site calculation](../experiments/receipt-history/evidence/single.json) checks every budget through k = 5. At k = 5 one omission needs 16 promised labels or 81 arbitrary-position labels.

For **m recipients** the exact minima are **P(k,p)ᵐ and N(k,p)ᵐ**, capping p at k. Every combination of the lower-bound histories is possible. Any differing coordinate can be tested using the entire budget there, so a common total budget gives the same minima as separate budgets.

### If the domain must also be reported

There is a third count. At fixed k allow all omissions and include the legal domain in the answer. For one site write U for the actual receipt positions and L for *all* floor rises. The domain identifies U through its singletons. Given U, the answers identify L. The intact answer gives its size, and the first differing entry test works because both lists lie in U. Conversely U and L determine every answer by the floor calculation.

Every L ⊆ U occurs. Receive on U and offer exactly one opportunity at each member of U outside L, with none elsewhere. Each position can be absent, received without a rise, or received with a rise. The sites can be chosen independently. Hence the exact number of distinct domains together with their answers is **3^(mk)**. A promised decoder can reuse labels across domains. With arbitrary positions the domain is fixed and a receipt before the last zero can disappear from the answers.

## What an intact table supplies

At fixed k the number of successes at i is sᵢ = QᵢS − 1/m − k, by counting the forced and successful Si increments. The table also gives rᵢ, hence the total receipts nᵢ = sᵢ + rᵢ. Subtract the preparation, forced changes and the increments of one on Si and m−1 on iC for each success. The remaining table G is the sum of contributions E(V) of the simultaneous receipt subsets V. For nonempty V put 1/|V| on every pair of sites in V ∪ {C}, zero elsewhere. Empty V contributes zero.

Each recipient row of G sums to nᵢ. Thus G and the count vector determine the complete state at fixed k, since the last pulses are prescribed. In particular the records counted by 3^(mk) determine their intact table. Summing their numbers over tables counts each exactly once. The [two-recipient contact calculation](../experiments/receipt-history/evidence/literal.json) gives 1, 9, 81 and 729 through k = 3. At k = 3 the 729 records are spread across 125 states.

Suppose the encoder can inspect the whole history and the decoder is given the intact table. Only the largest number of extra labels needed at **one** table matters. With promised receipts this is exactly

`Mᵐ,    M = C(k, min(p, ⌊k/2⌋)).`

Indeed the list count C(k−r+q,q) is largest at r = min(p,⌊k/2⌋). Give every site every receipt and fix this r at each. Every list combination is then possible at the same table. If the table is available throughout, the recorder can decode the old conditional label using the old counts and encode the updated list with the new counts.

For arbitrary positions a table can restrict which W sets coexist. For example, at two sites each with one receipt and count one in two cycles, G says whether the receipts were together. Only two of the four position pairs remain at either table. In general retain each tuple of W sets that can be completed to G by earlier receipts, allowing unrestricted placement at zero-count sites. For p ≥ 1 multiply the rise choices above over the positive sites and sum over feasible tuples, once per tuple. The [exact completion rule](../agenda/receipt-history/current-table.md#the-joint-restriction) works because early receipts can be consumed immediately and later rises can then be chosen independently.

The difference between requests can be seen [at a single table](../experiments/receipt-history/evidence/joint.json). Take k = 3, two recipients receiving together twice, both ending at one. The two cycles of joint receipt are 12, 13 or 23. At each site dropping the later receipt loses one. Dropping the earlier one may or may not. For any positive budget there are 12 answers including domains, nine possible pairs of first rises, 11 arbitrary-position answers and just **seven** necessary promised labels.

The four choices on 12 and the three on 23 where at least one earlier loss is zero are pairwise separable. Within one pair of cycles test the earlier receipt at a site where losses differ. Across 12 and 23 test position 2 at a site with zero earlier loss on 23. Give each choice on 13 the matching 12 label. The remaining 23 choice loses one at either receipt at both sites and can join the label for that choice on 12 and 13. For arbitrary positions only the two cases on 13 and 23 with both earlier losses zero coincide. [Details of the different grants](../agenda/receipt-history/different-grants.md)

Even a free table leaves exponentially many arbitrary-position answers. With one varying site, n receipts, final count one and p = 1, choose w members of W among the last k−n+w positions. The first n−w cycles can hold the other receipts. Summing C(k−n+w,w) for w = 1 through n gives C(k+1,n)−1, exponential for central n.

For fixed m put d = m(m+1)/2, the number of entries of G on unordered pairs. The [joint bounds](../agenda/receipt-history/size-with-table.md) give the following orders for the largest number of arbitrary-position answers at one table as k grows.

| Requests | Order of the maximum |
| --- | --- |
| Fixed p ≥ 1 | `2^(mk) k^(m(p−1)−d/2)` |
| All omissions | `3^(mk) k^(−(d+m)/2)` |

The powers of k reflect two effects. For fixed p the first rise is given by W, leaving up to p−1 more rise positions per site. A prescribed sum G restricts the simultaneous receipt patterns in d independent directions. With all omissions, recording each member of W with or without a rise also gives the count vector as m further sums. The proof bounds how many words can share these sums, including the possible contributions from receipts before each W starts. The constants may depend on m and on the fixed budget.

## When the table arrives too late to help with updates

Fix m ≥ 2 and p ≥ 1, and let the known horizon K grow. A deterministic recorder sees only the current receipt bits and opportunity counts, with the cycle index free. It sees neither successes nor the field during updates. The intact terminal table is supplied for answering requests about at most p actual receipts in total. Width is the largest number of possible recorder states at any one boundary. Transition costs are outside this count.

The required width is **of order K^(m(p+1))**. Keeping the P records gives the upper bound. Seeing the table throughout would give order K^(mp). The larger bound holds even under either of two separate restrictions.

1. Everyone receives every cycle. Zero opportunities increase a site's count by one, one preserves it and two lower it by one down to a minimum of zero.
2. One schedule of opportunities is fixed in advance for the entire comparison. Each recipient in turn gets two cycles with an opportunity only on the second. Only that recipient may receive. Receipt words 11, 01 and 00 implement the same three changes. One step for everyone costs 2m cycles.

In the second construction the second position of both 11 and 01 is an actual receipt. A request there can test a rise without being told which of these two steps occurred. Equal counts give equal tables in the first construction. In the second one also keeps the total number of singleton receipts at each site equal in the comparisons.

The [one-site proof](../agenda/receipt-history/late-table.md) explains why a count can cost an extra factor even if the decoder will be given it. Prepare many counts R with any p early rise positions L. At a common R different lists must remain separate. If histories of different counts are merged, give both the same decreases, taking the higher to p and, with counts spaced by p, the lower to zero. Preserve except for one later rise at a freely chosen T. The higher histories still distinguish L. The lower histories distinguish T by a single omission. Compare higher with higher at equal tables, and lower with lower at equal tables. The two members of a merged pair can have different tables.

The [joint proof for both restrictions](../agenda/receipt-history/many-records.md) allows one recorder to mix information from every site. At each stage keep families of histories, all members of a given family in the same recorder state. Each family has a designated history. The designated histories have equal intact tables and zero counts at the unprocessed sites. Any two families have witnesses, one from each, with equal tables and an earlier request separating them. Start with just the initial history.

Extend each family by every combination of preparations on the remaining sites, preserving all processed counts. In 2n steps per preparation take R among the positive multiples of p through n and L among the p-subsets of the first n steps. Increase on L and the last R−p steps and preserve otherwise. There are D = ⌊n/p⌋ C(n,p) choices per site. At a fixed vector of prepared counts, differing lists on designated histories or an earlier separating request on witnesses force different states.

Within any one state at most one such extension can attain the minimum on every remaining coordinate. If at least half do so, the width already has the required order. Otherwise some site exceeds a smaller companion in the same state on a fixed fraction of the extensions. Keep the old family and L at that site. For each retained choice fix one such pair. Only the selected site needs to be higher. Apply identical inputs within that pair for another 2n steps. In the first n steps lower the selected count R to p and the other unprocessed counts by the amounts prepared on the higher extension. In the last n steps choose the time T of one increase at the selected site. Fill all unused steps with preservations.

The two extensions together now form one family for each choice of T. Use the higher extension for the designated history. Its remaining unprocessed counts are zero again. Under the fixed schedule each increase uses two receipts, each preservation one and each decrease none. Over the 4n steps the designated totals added are 4n+p+1 at the selected site and 4n at the other unprocessed sites, independent of the prepared counts. Earlier witnesses of equal tables keep equal tables on the higher extensions, since any initial count x on an unprocessed site simply has p+1 or zero added to it. Different lists use the higher histories. Different T at a fixed list and old family use the same lower companion, so their totals agree too.

Each stage thus retains a constant fraction of D choices for one more site, since n possible times replace at most ⌊n/p⌋ counts. At most m stages fit with n = ⌊(K−1)/(8m²)⌋, leaving a final common cycle. This proves the order even if the table reaches the final update. Constants may depend on m and p. The [contact checks](../experiments/receipt-history/evidence/steps.json) test both translations and the equal-table comparisons. The lower bound is a deduction about all deterministic recorders.

The second restriction asserts **existence** of a difficult fixed schedule at each horizon. With no opportunities the decoder can subtract the numbers of promised omissions from the terminal counts. With one opportunity per site per cycle every count stays zero. Both schedules need just one recorder value. So does p = 0 with a terminal table.

## How much of the grouping survives?

Give every recipient one opportunity every cycle. Even after any omissions the complete-cycle future is the same from all these zero counts. Yet G can vary. It takes order kᵈ values at fixed m. Each entry lies on a fixed rational grid between zero and k. The singleton and pair contributions give d independent directions, since each pair has its own recipient edge and each singleton its own edge to C. Vary their multiplicities with total at most k and fill with empty groups. This gives at least C(k+d,d) different tables.

At known k, when can two different **multisets** of receipt groups first give the same G?

| Recipients | First length | Reason or example |
| --- | --- | --- |
| 2 | Never | Twice G on the recipient pair counts joint receipts. Row totals then give both singleton counts. |
| 3, 4 or 5 | 6 | Three copies of 123 and one each of 1, 2, 3 give the same G as two copies each of 12, 13, 23. |
| 6 or more | 4 | The triples 123, 145, 246, 356 and 124, 135, 236, 456 have the same pair frequencies. |

For the lower bound put the entries GᵢC on the diagonal of the recipient matrix and use Gᵢⱼ off the diagonal. Its trace counts nonempty groups. A site occurring once reveals its whole group by its positive row entries. Subtract and repeat. With at most three groups remaining and all participants occurring at least twice, each participant is in every group or misses just one. Among sites missing one, two miss the same group precisely when the sum of their diagonal entries minus twice their mutual entry vanishes. Each group contributes its reciprocal size if it contains exactly one of them, zero otherwise. This recovers the groups up to order.

For three recipients the six independent singleton and pair contributions leave just the displayed relation involving the triple, whose singleton coefficients force integral multiples. The [five-site argument](../agenda/receipt-history/five.md) excludes lengths four and five also at four or five sites. The [enumeration](../experiments/receipt-history/evidence/multisets.json) checks all 376,992 multisets of length five at five sites. [General proof and examples](../agenda/receipt-history/pairings.md)

Equal G still requires equal counts to give equal states. Keep the written orders of the four triples and offer just site 3 one opportunity in cycle one. It receives then only in the first history. On a common continuation without receipts it responds once versus twice. The [actual pulses](../experiments/receipt-history/evidence/literal.json) expose the difference.

The field forms and uses its strengths in the course of the supplied activity. The recorder gets a clock, site identities, receipt bits and opportunities. The investigator supplies the alternatives, the request and the revealing continuation. What the calculation establishes is how much must survive for that later investigation. It leaves open how a recipient could itself come to ask about a particular earlier delivery.
