# E1 · revision 1 · Conflict and eventual agreement

Analytic review of plans 10, 06 and 08. No empirical tests run.

## What increases

Let f give a stable bit on every nonempty word over a fixed finite nonempty alphabet. Write x ~ y when f(uxv) = f(uyv) for every pair of possibly empty words u,v. This is a two-sided congruence. Let m be its index. Keep the alphabet in P, the empty pair in C, every admitted word even after a row collision, and all prior columns. Let r(x) list the actual answers on C. Count k = |r(P)|. Each difference of rows certifies different true classes, so k ≤ m. A split at fixed P increases k, although the number of true classes present in P is unchanged.

Closure gives r(PP) ⊆ r(P). Consistency on both sides gives a well-defined product r(x)·r(y) = r(xy) for x,y in P by changing one argument at a time. If r(x) = r(y) but r(xz) ≠ r(yz) at (u,v), then (u,zv) is new and separates x,y. A left partner gives (uz,v). Admitting a previously unrepresented product row also increases k.

Suppose a failed triple x,y,z is repaired by admitting xy,yz. If k stays fixed, and closure and consistency hold again, the product on the old rows is unchanged. But both groupings now equal r(xyz), a contradiction. Likewise, after a wrong left fold, admitting the nonempty prefixes already suffices. With unchanged k and consistent closure, induction gives each prefix fold its actual row and hence its actual bit. Thus the *repair*, possibly after admitting equal-row words, forces growth. A collision by itself need not do so.

The retention condition matters. For (pq)*a, single letters give both bits and all two-letter products give zero. The first table is associative with constant zero product. If repair of pqa discards every additional word having an old row, it discards them all and can repeat forever. Keeping pq exposes pq and q as equal at first and different before a.

## One new column from a wrong answer

Fix representatives ρ of a closed consistent table. For w = a₁…aₙ let qᵢ be the left fold through position i. Set z₀ = w and zᵢ = ρ(qᵢ)aᵢ₊₁…aₙ. The known answers on z₀ and zₙ disagree. Bisect an interval with unequal endpoints by contacting its midpoint and retaining a half with unequal endpoints. No monotonicity is needed. At most ⌈log₂ n⌉ additional contacts find unequal adjacent answers. At that boundary let x = a₁ for i = 1 and x = ρ(qᵢ₋₁)aᵢ otherwise, y = ρ(qᵢ), and v the remaining suffix. Then r(x) = r(y) = qᵢ yet f(xv) ≠ f(yv). Retain x in P and add (empty,v) to C. The suffix cannot be empty. This yields one strict split using ordinary answers, with further contacts still needed to fill the column and restore closure or consistency.

For a failed triple put p = ρ(r(xy)), q = ρ(r(yz)). At a distinguishing column (u,v), the known answers on upzv and uxqv disagree. Compare uxyzv once. It exposes xy versus p at (u,zv), or yz versus q at (ux,v).

## Scope of convergence

With finite m, available contacts and finite fair scans, at most m − k₀ growth steps occur. Every unresolved internal defect forces one, so internal repairs finish. Assume any persistent wrong table would eventually encounter a disagreement, either new or replayed. The last table then agrees everywhere. Exact agreement also identifies the quotient. Equal folds imply ~ by associativity under arbitrary surroundings, so the reachable states number at least m. Since k ≤ m, all rows are reached and there are exactly m. Now r distinguishes all true classes, so its product agrees with concatenation on every word.

For a fixed target a finite initial segment suffices. In the disjoint union of the true m classes and a candidate's k rows, partition first by output, then refine by the blocks reached on appending each letter. With both bits present there are at most m+k−2 strict refinements. The i-th refinement tests suffixes through length i by induction. For a wrong table, the two states reached after the first letter of any error word admit some distinguishing suffix. The bound therefore gives an error word of length at most m+k−1 ≤ 2m−1. This is an examiner's bound. One exhaustive enumeration with replay suffices. Without replay, require a separating encounter after the wrong table is installed.

There is also a converse. For uniform eventual success over **all** unbounded finite-index targets by a deterministic recipient using only word replies, every run must eventually contact every word. Any never-contacted w leaves precisely the same history if just its bit is flipped. The rival still has finite index by taking a product with a finite recogniser for the singleton w. No common eventual table works for both. The same argument at every finite time rules out a general finite certificate. Restrictions on admissible rivals or extra observations can change this conclusion.

## An infinite-index obstruction

Take a as opening and b as closing parenthesis, accepting exactly balanced words with no negative prefix height. Suffix bⁿ singles out aⁿ among positive powers. In any closed consistent table, e = r(ab) has a representative p in P with bit one. Inserting balanced p preserves every answer in every surrounding, so e acts as a two-sided identity on all rows. In a finite associative table r(a)·r(b) = e makes left multiplication by r(a) surjective, hence injective. Cancelling r(a) gives r(b)·r(a) = e, contradicting the empty-column bit of ba. Even the first associative table can therefore fail to materialise with all contacts available. Witnessed separations remain sound. Pointwise correctness on each logged word at subsequent releases needs continued releases and replay.
