# Can a machine form the particular grouping it will use?

30 December 2026 · [Question](../agenda/candidate-basis.md) · [General result on memory and communication](which-parts-have-to-communicate.md) · [Proposed checks](../agenda/candidate-basis-test.md)

## Four arrivals

We know four things have been sent. Each has a mark and a covered value. The four combinations are

| Mark | Covered value |
| --- | --- |
| 0 | 0 |
| 0 | 1 |
| 1 | 0 |
| 1 | 1 |

They all arrive once in an arbitrary order. Only a signal for the mark arrives at first. The same two signal names are used throughout. They could be reversed. Ada knows the arrangement of the four kinds sent and the rules of transmission. She receives neither the order of sending nor an identity or time of departure. She can distinguish successive arrivals locally. A later contact can reveal the covered value **at a specified arrival place**. This last provision matters. No attempt is being made to explain how that later contact finds its place.

A truthful revelation is always compatible. The actual order itself witnesses that. For the separate conflict job allow external **assertions** at specified places that may be false or mutually incompatible. For example on 0101 the assertions 1=0 and 3=0 cannot both be true. Even consistent assertions need not describe the actual covered values.

Compare the two arrival records.

| Arrival number | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| A | 0 | 1 | 0 | 1 |
| B | 0 | 1 | 1 | 0 |

In both records either value remains possible at every place. In A the two with equal signals at 1 and 3 must have opposite values. In B it is 1 and 4. Reveal 0 at place 1. At place 3 only 1 remains possible in A, but either value remains possible in B. At place 4 the reverse holds.

No machine that closes with just the four separate sets of possible values and the common provisions can do this. And no machine has to settle the individual sources. For record A even revealing all four values as 0011 still permits orders 1324 and 3142 of the rows of the table, under opposite conventions.

### A short construction

Keep the first signal and compare each following one with it. On a valid record precisely one of the last three matches. Store the number of this partner. The remaining two places form the other pair. Erase the signal names. The six possible balanced records reduce to three arrangements. Later pass the complement of any revealed bit to the other place in its pair. A place can use the result in a further local operation, for instance allowing a contact of a particular kind through only when that value is still possible there.

These three states are necessary at closure for even one possible revelation. For any two different pairings, reveal 0 at place 1. The partner in the first pairing must exclude 0 there, and that place admits 0 in the other pairing. No continuation testing the truth of the inferred identity was used. This is a lower bound on distinguishable preparations. An implementation can employ many more physical states.

## The law that makes the shortcut possible

Suppose there are m ≥ 2 different marks. For **each** mark there are k objects, with the same known collection of covered values. At least two values occur. Write t(v) for the positive number of copies of v in each collection, and d for the least such count. There are n=mk arrivals. The signal names are an unknown fixed one-to-one renaming of the marks. Continue to require each object exactly once, arbitrary order. Different covered values can share a signal. There is no permission to reuse an object.

Equal signals divide the arrival places into m blocks of size k. The possible complete values are precisely the arrangements of the prescribed collection within each block, independently.

* Any actual order respects these counts by the transmission provisions.
* Conversely choose any one signal convention. Within each block assign the distinct objects of the corresponding mark to the places with their respective values. The counts are exactly right. Every object is used once. This supplies an allowed order.

A fragment fits precisely when no block uses more than t(v) pins of any v. The still missing objects can fill its still unpinned places arbitrarily. A minimal exclusion consists of t(v)+1 copies of v in a single block. These copies fit in a block since some other value occurs too.

## A transition in what has to be preserved

1. **With fewer than d further revelations, one state at closure suffices.** Every unpinned place still admits every value. A pin sets the content of its own place. No incompatibility is possible.
2. **From d revelations onwards the entire division into blocks has to remain recoverable.** Take any two different divisions. Some pair i,j is together in the first and separated in the second. At d places in the first block including j and excluding i reveal the same least frequent value v. Such places exist since d ≤ k−1. These pins fit both divisions. Place i loses v in the first division and retains it in the second, where fewer than d of the pins can be in its block. Hence any two divisions require different accessible states. The division also suffices, by counting the pins within each block.
3. There are exactly **n! / ((k!)^m m!)** required states in the second case. Arrange the n places in order, discount the k! internal orders in each of the m blocks and the m! orders of blocks. Every division is realizable. The count is for the closure state of a central reader, across all the records, with no retained source elsewhere. It is a requirement on distinguishability, not on storage format or speed.

For two marks each with values 0,0,1,1 there are eight arrivals. With at most one new revelation every division can be forgotten. With up to two there must be **35** distinguishable states. With three externally asserted values, impossible inputs can occur. An obligation to register those conflicts everywhere adds a further demand on communication. The first distinction between two preparations can therefore appear before either can suffer an actual conflict.

## What has to travel?

For one known division, below d the places need no later influence on one another. From d onwards, every two places in the same block need routes in both directions for exact contents. This follows by the preceding d-pin comparison, varying whether j is pinned, or directly from the [general result](which-parts-have-to-communicate.md). No compatible case requires a path between blocks. If arbitrary pins may be asserted and every place must indicate a conflict, from d+1 onward every place needs to be able to reach all the others. Every place can then be involved in an actual conflict.

If the physical network is fixed before any arrivals, from d onwards **every pair of places** must have potential access in both directions even for the compatible job. Each pair could find itself in one block in some preparation. A directed ring with relaying could suffice for the later contacts. This leaves open how the relevant preparation itself was distributed. A common receiving register with local access to all positions is a different implementation.

## How to construct the particular connections

Allocate one place per successive arrival. On a new signal compare it with each retained signal. Record the equalities in both directions. A signal can now be discarded once it has had its last comparison. In the construction for the general case keep all the signals through the comparisons and remove them before the revelations. All potential comparisons and the ability to reuse their results are supplied. The actual pattern of equalities is written as contacts arrive. Within each block count the revealed copies of each value. At an unpinned position leave a value enabled while its number is below the supplied multiplicity. At a pinned position keep exactly the revealed value when the pins fit. An overflow anywhere can shut all positions if that is the required job.

A device can instead keep the signals and compare them on demand. Both devices have enough state. A change to a retained equality after preparation matters only if the subsequent operation uses it. A third device could directly select one of three responses in the four-arrival case. Settling which device is present requires access to its operations. No finite set of visible answers proves that internal arrows, names or separate possibilities were stored.

## What the designer has already done

The law gives a way to recognize membership of the same group. A stable renaming need never be discovered to use equality. The balance within each group makes a further contact limit a different contact. The recipient can form **which places** are related under that law. It has not discovered that equality should count or why the law holds.

If the convention can be changed independently at each arrival, signals 0101 can accompany the order 1324 with values 0011 or the order 1234 with values 0101. After revealing 0 at the first place, 0 at the third is now possible. With a stable convention but permission to repeat sources, 1313 allows the same first and third value. Vary the payload counts between marks and a different calculation can also be required. For instance, give one mark two zeros and the other two ones. Two equal signals now require *equal* values. The comparison alone does not prescribe the subsequent relation.

There is no claim to have reconstructed the individual origins of overlapping transmissions, the persistence of an individual, a new explanatory rule or a general ability to learn. The question of [using one possibility consistently](../reports/one-possibility.md) survives. The block construction shows how an exact consequence of joint possibilities can be used without listing them.
