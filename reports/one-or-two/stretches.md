# When all the short connections still work

29 December 2026 · Deductions before testing · [Three possible requirements](theory.md)

## The smallest example

Three reports give three separate passages.

> L → X₁ &nbsp;&nbsp;&nbsp; Y₁ → X₂ &nbsp;&nbsp;&nbsp; Y₂ → R

There are two proposed continuations. The first connects X₁ with Y₁, the second X₂ with Y₂. For now let each require that the entrance closes no later than the exit opens. An arrow describes a passage outside. The space between two arrows marks a connection whose use we are investigating. The layout of possible connections is supplied.

A new report arrives from Y₂ through X₁. Keep the first continuation alone. An allowed order of rises is L, Y₂, X₁, Y₁, X₂, R. Keep the second alone. One order is L, Y₁, X₂, Y₂, X₁, R. But accepting both would require

> X₁ no later than Y₁, before X₂, no later than Y₂, before X₁.

**The long application fails although each short application remains possible.** A device restricted to switching either connection off for all uses cannot give those three answers at once. It can erase too much or keep too much.

Replacing Y₂ → X₁ with Y₂ → N and N → X₁ gives the same obstruction. Either extra report alone leaves the long connection possible. They need not arrive together. No new inlet names the long connection.

## Any finite chain

Fix k prospective connections. Write Y₀ for L and Xₖ₊₁ for R. All 2k + 2 sites have distinct places on the wiring. Each of the k + 1 primary reports Pᵢ goes from Yᵢ through Xᵢ₊₁ for i from 0 to k. There can be any number of other reported arrows among these and other sites. Keep the whole reported diagram consistent. We first suppose all primary reports have arrived. Below we also consider an individual stretch as soon as its own primary reports are present.

A stretch [a,b] uses Pₐ₋₁ through P_b, relying on the consecutive connections a through b. We ask in turn about each stretch **by itself**, with the same background of reports. A success for each of two stretches need not be a success for their union.

For each of the three requirements below, mark certain intervals [i,j], with 1 ≤ i ≤ j ≤ k. Paths use **only actual reports**, including the primary ones. No proposed continuation is on such a path.

| Requirement all along the stretch | Mark [i,j] when |
| --- | --- |
| Each entrance closes by the time its exit opens | A path goes from Yⱼ to Xᵢ. |
| Each pair shares a rise | Apply the preceding test. Also mark [i,i] when a path goes from Xᵢ to Yᵢ. |
| Each incoming passage precedes its next release | A path goes from Xⱼ₊₁ to Yᵢ₋₁. |

**A stretch is impossible exactly when it contains a marked interval.** The proofs work for any length and for arbitrary additional contacts allowed by the [outside rules](theory.md). No time readings enter them.

### Proof for closing by the time of opening

A marked interval contradicts the chain of earlier and no-later steps from Xᵢ to Yⱼ. Conversely suppose adding the required weak steps Xₕ to Yₕ makes a circuit. Read their indices round it. At some point the next index i does not exceed the previous index j. The intervening reported path Yⱼ to Xᵢ gives a mark. All sites were distinct on the split layout. The path contains a strict step.

### Proof for a shared rise at each pair

Contract each proposed pair in the stretch to one point. A new circuit includes a reported path between two contracted points, say j and i, where i ≤ j. It may be from a point back to itself. For i = j a path in either direction between the two sites gives one of our marks. For i < j the path can start at Yⱼ or Xⱼ and end at Xᵢ or Yᵢ.

If it starts at Xⱼ, prepend the primary arrow from Yⱼ₋₁. If it ends at Yᵢ, append the primary arrow to Xᵢ₊₁. This leaves a path from an exit to an entrance. The exit index is at least the entrance index unless j = i + 1 and both adjustments were made. That exception would already give a circuit with the primary arrow Yᵢ to Xᵢ₊₁, contrary to consistency. Thus we have a marked interval contained in the stretch. Each prescribed mark also precludes the claimed identifications by direct substitution.

### Proof for these particular passages

Use the separate pulse points from [the general comparison](theory.md). The proposed arrows give a chain Pₐ₋₁ to Pₐ to … to P_b. A circuit appears exactly when an old path goes from a later point Pⱼ back to an earlier point Pᵢ₋₁ in this chain. To see necessity, trace the circuit between visits to chain points. Some old segment has to decrease the index. Conversely such a path closes a circuit. Its reported part goes from Xⱼ₊₁ to Yᵢ₋₁. No other pulse ordering is being assumed.

## A short record with an exact limit

For an end b, retain the largest i among all marks [i,j] with j ≤ b, or zero if there is none. Call this number t(b). A beginning a can still be used at b exactly when **a is greater than t(b)**. Thus we can describe every surviving stretch by one unbroken suffix of beginnings at each end. This is conditional on the primary passages being present. A still missing primary report can separately prevent use. The obstruction part can be maintained throughout. Adding a report never revives an excluded stretch under these rules.

Here is a sharp count for *one chosen requirement at a time*, after all primary reports have arrived. The possible records of t are precisely the nondecreasing sequences with 0 ≤ t(b) ≤ b. Necessity follows from the definition. To realise any such sequence, start with the primary arrows. At each strict increase to i at position j, add Yⱼ → Xᵢ. For the first two requirements this realises exactly the desired record. All arrows go from exits to entrances, so none combines with another to give an extra path.

For the third requirement add Xⱼ₊₁ → Yᵢ₋₁ instead. Treat P₀,…,Pₖ as successive blocks of two rise sites. The new arrows all move backwards to an earlier block. The diagram is consistent. Every longer backwards path spans at least one original marked interval. It therefore rules out no new stretch.

The number of records is the Catalan number C(k + 1) = (2k + 2 choose k + 1) / (k + 2). Start t(0) at zero. On a square grid with k + 1 steps in each direction, take the horizontal step from column b at height t(b), moving up beforehand as necessary. Finish vertically. These are exactly the paths never above the diagonal. Of all balanced paths, those that first step above it correspond by reflecting their prefix through that first crossing to paths with k + 2 horizontal and k vertical steps. Subtract their count.

For one, two, three and four connections there are 2, 5, 14 and 42 different patterns of usable stretches. Two different patterns differ on a particular stretch. A system required to preserve every current permission, with no further access, must distinguish at least that many situations. Storing t suffices for that demand. This is a claim about permissions. One arithmetic sign can conceal many different permissions. The proof requires no explicit list of integers inside Ada.

## The same record fails for a different use

Suppose a second operation needs connections 1 and 3 together without using 2. This is the first possible gap. Use the closing requirement. Start with the primary reports and add Y₃ → X₁. Using the whole chain is impossible. Every shorter stretch is still possible. Using 1 and 3 together is possible.

Now add Y₁ → X₃. Every contiguous answer remains the same. But using 1 and 3 together would put X₁ no later than Y₁, before X₃, no later than Y₃, before X₁. The second operation has lost its permission. The two histories have **the same answers to every uninterrupted application**. They differ on the interrupted one. With fewer than three connections every nonempty selection is contiguous.

### How large can this difference be?

For k connections, add all Yᵢ → Xⱼ with i < j, and Yᵢ₊₁ → Xᵢ for every adjacent pair. Keep the outer primary reports too. Every single connection is possible and every longer stretch fails. For each non-neighbouring pair i < j one may independently add Yⱼ → Xᵢ. All these records remain consistent since every reported arrow goes from an exit to an entrance.

The pair {i,j} alone fails exactly when its reverse arrow was added. With just those two connections permitted, a cycle must use both, and no two reported arrows concatenate. The construction works for the shared-rise and closing requirements. Thus at least **2 to the power (k − 1)(k − 2)/2** different collections of answers to further uses can agree on every uninterrupted stretch, for k ≥ 2. This is a lower bound for the broader demand. It charges no cost for computing the answers.

### The same use later can also require more

For closing or sharing, keep one proposed connection, its two primary reports and m + n further sites A and B. Allow any subset of the m × n arrows from an A to a B. No such subset by itself affects the connection. Later give the same two additional reports in both histories, Y → Aₚ and B_q → X. The connection now fails exactly when Aₚ → B_q was present. All reports remain consistent. Each earlier difference can therefore matter to this **one** future use. For succession, use R → Aₚ and B_q → L instead. Each possible continuation starts afresh from the same earlier situation. The claim is about which histories a recipient must be able to tell apart before it knows which continuation will occur.

With these exact later possibilities, all 2^(mn) earlier records must be distinguishable somewhere still accessible. Keeping the m × n presences suffices on this family. Storing only what was usable at the time loses the distinction. Fresh inspection of the original reports would itself be extra access. These are requirements on particular future activities. There is no conclusion about every future investigation or every universal explainer.

[Mechanism](mechanism.md) · [What could refute it](../../agenda/one-or-two.md)
