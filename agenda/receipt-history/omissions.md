# Which earlier receipts could still change a later activity?

30 December 2026 · Hand theory after [scope](scope.md) · Before trials

Compare a history with omissions only in its first k complete cycles. The examiner selects the site and positions **after** a summary has been made. Everything is held as specified in the scope. First no current field is available to this examiner, and no record of what was delivered separately. The response sought is the entire record of labelled pulses on any common future of complete cycles. The earlier [count proof](../../papers/what-the-recipients-retain.md) supplies the field-level calculation.

## What actually survives an omission?

Focus on one recipient, with receipt uₜ, number of complete opportunities aₜ and boundary count rₜ from zero. Let D be a set of named positions and compare the count after withholding at those positions. Let eₜ be the intact count minus the altered count. Then

`e₀=0,    eₜ = min(rₜ, eₜ₋₁ + uₜ [t belongs to D]).`

This follows by subtracting the two nonnegative-part recurrences. It applies also when a whole run of prior differences is cancelled by an activity with no receipt. Define the floor at t as the least intact count at any boundary **from t through k inclusive**,

`hₜ = min(rₜ,…,rₖ).`

These numbers are nondecreasing from h₀=0 to r=rₖ. Each increase is one and occurs on an actual receipt. Indeed hₜ₋₁=min(rₜ₋₁,hₜ), and if this is less than hₜ then hₜ≤rₜ≤rₜ₋₁+uₜ.

Name actual receipts in D in order. Start a loss counter at zero. At each named receipt t increase the counter by one, capping it at hₜ. The final loss is eₖ. To see this, the recurrence unrolls to the least of

`rₛ + number of named actual receipts strictly after s,    0≤s≤k.`

Replacing rₛ by hₛ does not alter this least value. A later minimising boundary for hₛ can have no more named receipts following it than s does. With these increasing floors no intervening position without a named receipt need be checked. With at most p deletions, capping the floors at p makes no difference.

A common new cycle with no new receipts and k opportunities for each recipient discloses every altered final count, through the actual pulses. Conversely, equal altered counts suffice for equal future pulses in this family. These two facts allow both lower and upper bounds. No count in this argument is an intention or a question of the field.

## One missing delivery

A single receipt survives as an influence on those future records exactly if its position comes after the last zero count. Call the actual receipt positions strictly after the last zero W. When the original count r is zero W is empty. For r>0 the first member of W is exactly where h rises to one. Omitting any one member leaves r−1, irrespective of which was omitted. A zero erases every previous difference from these counts, though other uses of the table can still be different.

Thus with arbitrary named positions, one can effectively ask whether a receipt occurred at a given position in W. This is a substantial demand even if the only visible output is a later pulse. With only **actual** receipts named, remembering the first position of W suffices in addition to the final count. The difference between those two grants will determine much of the answer.

## Promised actual receipts

Fix k≥0 and 0≤p≤k, put q=min(r,p), and record r and the q positions cⱼ where h first reaches j for 1≤j≤q. That is enough. At any legally named t the capped floor is just the number of recorded positions through t. Equivalently the loss is the minimum of q and all the quantities j−1 plus the number of named positions at or after cⱼ. For q=0 the loss is zero.

For each r, the cⱼ form any q-element subset of the first k−r+q positions. There must be room for r−q further rises. All choices can be realised with **every receipt present** by increasing the count on just the listed positions and the last r−q positions, offering one complete activity on all other cycles. Thus even if the examiner has no obligation on illegal queries, these histories share a common legal domain. Two different lists at fixed r, with cⱼ smaller in one, separate by naming its c₁ through cⱼ. That loses j in one and at most j−1 in the other. Different r separate with no omissions.

The exact number of needed summary values per recipient is therefore

`P(k,p) = sum of C(k,r) for 0≤r<p, plus C(k+1,p+1).`

Here C(n,j) denotes a binomial coefficient, zero for j<0 or j>n. The last term sums C(k−r+p,p) for r≥p. Thus P(k,0)=k+1, P(k,1)=1+k(k+1)/2 for k≥1, and P(k,k)=2ᵏ.

This is an exact minimum alphabet size. Compatibility of arbitrary pairs of histories on common legal queries need not be transitive. At two cycles, both receipts present and opportunities 01 or 10 give different answers on omitting the first. Receipts 01 with neither opportunity are compatible with both on their common legal queries. All three give one in the unaltered case. We do not claim a unique partition by compatibility.

## Arbitrary named positions

Assume p≥1. Store r and W. If W is nonempty of size w, store also the rises to levels 2 through q. The first is fixed by the first member of W. Only members of W need be processed. Necessity follows because the unaltered count and single deletions reveal r and W. Distinct rise lists with the same W are separated by the earlier reach argument. Every such list is realised with just the receipts W, one opportunity at each receipt without a rise and none elsewhere. Put the unrecorded last r−q rises at the end within W.

For 1≤r≤w the number of lists on that W is C(w−1−(r−q),q−1). The r−q places reserved for unrecorded rises cannot be used by the recorded ones. For r<p these terms sum to the sum of C(w−1,j) for j from 0 through p−2. For r≥p they sum to C(w,p). Combining by Pascal's identity gives the exact number per recipient

`N(k,p) = 1 + sum over 1≤w≤k of C(k,w) times the sum over 0≤j≤p of C(w−1,j).`

For p=0 store just r, giving k+1. For one omission the number is 1+k·2ᵏ⁻¹ for k≥1. For arbitrary omissions it is (3ᵏ+1)/2, since all choices of rises on W except the forced first one are free. Neither formula counts contact logs. With no opportunities, single-position omissions already disclose the entire receipt pattern. That consequence of the examiner's chosen convention must stay explicit.

## Updating and combining

When the new r is known, every old floor becomes the lesser of its former value and that new count. Drop any rise above it. If the count increases, append the current position when the new count is at most p. Clear W when the new count is zero. Otherwise append the current position to W if there was a receipt. This uses only the summary, the new receipt and opportunity count, and the current cycle number supplied by the examiner. It operates for a fixed p even before k reaches p, with the effective budget then limited by the number of elapsed cycles. These are numbers of boundary summary values. They do not count the space to perform an update or the cost of reading a query.

For m recipients with independent subsets and lists, take the m-th power of the one-site answer, with p capped at k. All combinations are realisable since the receipt subset is arbitrary and successful complete activities never affect another recipient's count. One separating query can use its entire budget at one site. This also proves the result for **a common total budget** instead of a budget per recipient. This reasoning does not automatically survive supplying the current table for free.

## A separation at each order

For any d≥1 give one site d+1 consecutive receipts and one activity in cycle d versus d+1. All other recipients are low at receipt and have no activities. The final tables and counts agree. With at most d−1 omissions, each history still makes its one successful activity and ends at d minus the number of omissions. Remove the first d receipts and the earlier opportunity fails, leaving one from the last cycle, while the later one succeeds and leaves zero. Shorter histories cannot exhibit such a new distinction at d in one recipient, since dropping every receipt makes zero under either history.

Even with the same opportunities, give the first d−1 receipts in both, followed by 110 versus 011, and give just one activity on the middle of those last three cycles. On actual receipts common to both, every deletion of fewer than d has the same final effect. Remove all d common receipts and the final count is zero in the first history and one in the other. The common legal query qualification matters here.

A new kind of effect at each order does not imply that the field can examine a single one of these alternatives. The field is responding to whatever input actually occurs. It never allocates any particular complete use to an earlier receipt by name.
