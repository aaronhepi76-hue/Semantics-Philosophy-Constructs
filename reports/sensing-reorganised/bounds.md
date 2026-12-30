# Which parts generalise?

[Main argument](README.md) · [Rule and first proof](../../agenda/sensing-reorganised/proposal.md) · [Uniform continuation](../../agenda/sensing-reorganised/continuation.md) · [First tests](../../experiments/sensing-reorganised/evidence/run.json)

These are statements about the specified constructions. The deductions for other sizes are mathematical extensions. The principal field runs used six and eight sites. A separate calculation also checked formation in nine, arranged as three triples. The small unprepared example uses four.

## 1. A necessary difference and a sufficient construction

Suppose every site changes only its own private state from its own contacts. If two histories agree at a site, induction gives identical state and future local activity there under identical local continuations. A second site changing what the first can do therefore requires a route between their histories and the first site's response. A route through the world also counts. Two independent parts together can contain a difference an outside observer can read, without either obtaining it.

Suppose instead that every pair may accumulate arbitrary sums of fixed functions of those two simultaneous binary contacts during exposure. For any such function the sum is the sum of its four values multiplied by the corresponding counts of 00, 01, 10 and 11. Matched pair tables make **all** those sums identical. If they and the last pulses are the whole remaining state, a common fresh strong or low frame that resets the pulses without using the old ones leaves no distinction for that mechanism. An order-sensitive update or a third input is outside this argument. Indeed the rule used here takes information from the simultaneous total. It cannot distinguish histories that match every pair's joint count at every total once previous pulses have been overwritten.

The [first derivation](../../agenda/sensing-reorganised/proposal.md) applies to any \(g\ge2\) equal groups of \(m\ge3\) sites. A generating law favours odd totals within each source by a parameter \(\lambda\). The contrast between cross and within loads has the sign of \(\lambda\) for every prescribed complete multiset with the stated frequencies. For fewer than \(m\) input positions, the whole simultaneous frequency table is unchanged. A nonzero difference still reaches the apparatus, through the joint effect of all the active sites. For irrational frequencies the integral is a statement about the expected load difference per exposure. Exact empirical symmetry does not follow for an arbitrary finite sample.

Take a new frame with at most one strong contact per group. For positive separation the subsequent intermediate response at each previously silent site says exactly whether its own group was contacted. This follows from \(g(m-1)<mg-1\) in the [silent-site equation](../../agenda/sensing-reorganised/proposal.md#new-use-after-formation). It requires no supplied choice of which silent site to examine at the time. The examiner can vary the new event independently of the history that formed the sensitivity.

## 2. What must be retained, irrespective of implementation?

Fix the contract just described for all partitions into equal groups. Allow every singleton probe with its physical position held fixed. Two different partitions disagree on some pair \(i,j\). A probe at \(i\) therefore produces different responses at \(j\). In any deterministic receiver meeting that contract, the post-exposure states for the two partitions must be distinct if nothing else carries the history. This gives the lower bound
\[
\frac{(mg)!}{(m!)^g g!}
\]
on the number of distinguishable retained states. Count orderings of the sites, remove order within each group and remove order among groups. For the two sizes this is 10 and 35, requiring at least 4 and 6 binary positions respectively in a fixed-length code. For the restricted one-probe contract an examiner could achieve the bound by storing a partition index and supplying a table for its effects. That would put grouping and reading into the design. The bound does not tell us how to form the state, how each part of a distributed receiver accesses it, or how to keep it usable across updates.

The eight-site preparation has a different joint law but the same singleton property. For the generic counting argument we assume a history available for every partition. A deterministic receiver cannot meet that contract if the supposed partitions can be exchanged with identical accessible histories and starting conditions. Making the same observation at two times is also insufficient to establish identical state. The next common input can reveal a difference. When the *whole state* really has coalesced, by induction every common input sequence gives identical subsequent activity. A later new external difference could still inform the receiver.

## 3. What is acquired under a narrow reporting criterion?

Use the time-indexed [role criterion](../semantics-audit.md#observation-and-scope). Take two distinct sites \(i,j\). At time 0 the high-or-low port at \(i\) can be set alone. The other sites are held low. At time 1 all get an intermediate input. The proposed report is the pulse at \(j\) then. The admissible reverse interventions set just that pulse, with earlier settings fixed. We can also replace the row used in the report calculation by a different, previously formed sensitivity row, leaving the time-0 source alone. This last edit is a test of the reporting map. It need not be an ordinary local development. Replacing the *entire* field by the other reachable preparation at a singleton is a separate, joint comparison.

1. In the blank setting no singleton can affect a distinct site's next pulse in this scope. All loads are equal and a lone pulse adds nothing.
2. After positive formation, if the sites belong to the same group, the low and high settings at \(i\) give zero and one at \(j\). There is an effect.
3. For both source settings and all retained histories in this scope, setting either value of the later pulse cannot affect the earlier input. The unrolled update evaluates the earlier step before the later one, with no backward assignment. Both edits have a solution. The changed pulse can still affect subsequent activity.
4. At the fixed high setting exchange the reporting row for one formed where \(j\) and \(i\) are separated. Its contribution from \(i\) is now negative and the pulse goes quiet. If the fixed program is the only thing called the reporting relation, ordinary changes of its state alone do not change that program. In this comparison the effective input-to-report function at the retained setting is the relation. One can explicitly edit the coefficient row in the time-indexed assignment for \(j\). Holding the report constant by fiat was not needed.

Thus a particular directed reporting relation becomes available within this restricted comparison. The power to realise different maps is present from the start. There is a stronger timing limit. Starting at zero, **no** first frame can alter any second pulse under these intensities. With \(k\ge2\) active, each newly loaded row receives from every site with which it just fired. Its drive is \((k-1)/(n-1)-1\le0\). Other rows are zero, as are all rows when fewer than two sites fired. A common further step makes a difference possible. Force 12 versus 2, then 3 in both and then all intermediate. The third outputs are 12 versus silence for any \(n\ge3\). No claim of an absolute first moment of observation follows. A single-site pulse under unrestricted conditions need not identify even which other site fired. Additional evidence is needed for a judgement about a persistent subject.

## 4. More than two pairs

Here is a deduction from the eight-site comparison. Consider a prepared group of \(2s\) sites, \(s\ge2\), with \(W>0\) outside, common within and cross loads and positive separation \(\Delta\). Assume each outside row receives a strictly negative contribution from each member of the group, as in the equal-group construction. Let \(T=W\Delta\). Force any half \(A\) to pulse, leaving every other site low. Call the other half \(B\).

At the next uniform intermediate step the scaled inputs \((n-1)D\) are
\[
(s-1)T-(s+W)\ \text{on }A,\qquad sT\ \text{on }B.
\]
Each recently active member has added one unit, divided among its \(s-1\) active neighbours. Each member of \(B\) has so far added nothing. Therefore exactly \(B\) responds if and only if
\[
0<T\le (s+W)/(s-1).
\]
The equality is included because ties stay silent. Each further step involving only a half lowers the next influence within that half while increasing the mean relative to its links to the other half. More explicitly, after the last pulse of \(A\) the two expressions become \((s-1)T-(s+W)v_A\) and \(s(T+v_B)\), where \(v_A,v_B\) are their respective counts of half-only steps. Exchange the letters after a pulse of \(B\). This establishes continued alternation in the ideal rule.

Instead, clear all pulses immediately after each half has fired once. For a later singleton in \(A\) the scaled inputs are zero at the sender, \(T-(s+W)/(s-1)\) at the other members of \(A\) and \(T+1\) at \(B\). Thus exactly \(B\) responds again, with the reverse result for a singleton in \(B\). The cleared state cannot distinguish which half was first. Its later use distinguishes each of the \(\binom{2s}{s}/2\) unordered splits. A different device with a membership bit at each site and an appropriate comparison rule would suffice for that narrow use. Storing a separate connection for every potential pair is sufficient and has not been proved necessary.

This extension was derived after planning the two-pair result. The actual eight-site trial has \(s=2,W=4,\Delta=7/10\). Only the specified finite cases were run.

## 5. The role of the boundary

The changes are cumulative. The next contact is offered at exactly intermediate intensity. Actual responses use the sign of \(x+D/(1+\text{row sum})\). For a previously silent site after one fresh pulse in the eight-site positive preparation the two nonzero drives are \(2/5\) and \(-3/10\) before division by 561. An intensity change smaller in magnitude than \(3/(10\cdot561)\) preserves those two classifications. A positive change can immediately alter a zero-drive tie elsewhere. This is a local margin in the chosen units, not a general noise guarantee.

The [28-occurrence bound](../../agenda/sensing-reorganised/limit.md) covers some alterations of the exposures while all single and pair tables are preserved. Neither result licenses claims about unsynchronised input, imprecise weights, a finite lifetime of a change, or every source process. The load sums need not be bounded as time goes on. The proof of an indefinitely repeating output is not a proof of periodic complete state.
