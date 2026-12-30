# What else must vary for a dependence to return?

30 December 2026 · Argument before trials · [Question and rejected examples](limits.md) · [Rule and notation](../../papers/one-signal-two-uses.md)

In the ordinary field every connection can only grow. Yet at an intermediate contact the response can switch from present to absent when the connection to the sender crosses the rising row average.

Write 10 for a pulse in the intact history and silence in the one with just the original delivery withheld at B. Write 01 for the reverse effect. Both are dependence. At 00 and 11 this particular delivery has no effect on this particular response in this comparison. A and B receive the same conditional S simultaneously on the intact history. Only its delivery at the named destination can differ at the original intervention. After that step the outside sequence recurs without any intervention in either history.

## What a single variable response cannot do

Take the same position in identical repeated blocks on two histories. Suppose its incoming set is always the same, and the only variation in the **entire** pulse sequence of the block across either history or repetition is whether this one site pulses at that position. Companions at the response are therefore fixed. More generally, it is enough that every contribution to its signed input between corresponding positions is fixed except for a fixed additional amount when that pulse occurs.

Let x be the signed input there, multiplied by any fixed positive constant. Then

`x next = x + b + c [x>0].`

Indeed all other changes to the table, and the difference between the increases for a pulse and for silence with its fixed companions, are constant. The input on the fixed cue is linear. This is a restriction on what actually happens. There may be any number of sites and steps.

* If c≥0 the return map preserves order. On a single history each iteration continues in the direction of the first change. For 10 to become 00, the initially positive input must fall, so it cannot rise to positive again. To become 11, the initially silent input must rise and cannot fall to silence again. A reversal is excluded by order preservation.
* If c<0, write h=−c. After n occurrences the difference between the two inputs is Δ₀−h(N₁₀−N₀₁), where Δ₀ is the original signed difference and the two counts cover those n occurrences. A new 10 requires that expression to be strictly positive. In particular if 01 never occurs then N₁₀≤max(0,ceil(Δ₀/h)). Infinitely many 10 require infinitely many 01. Since 01 requires a negative difference, the excess of either count over the other stays bounded.

Thus a return of a **one-directional effect infinitely often with intervening agreement** is impossible here. For b=1 and c=−2, starting at 1 and −3 in this scalar rule gives 10,00,10,00 then 11 and permanent agreement of the two orbits. A short return is not excluded in general. These numbers illustrate the return map. We make no claim that they are the two states produced by an intercepted pulse in the field.

## The cost of a continuing difference

Keep the cue fixed and allow other effects on the signed input. Let bₜ and b′ₜ be the two remaining displacements on round t once a common effect −h of the monitored pulse is accounted for, h>0. Before a further 10,

`Δ₀ + sum of (bₜ−b′ₜ) > h(N₁₀−N₀₁).`

Consequently infinitely many 10 with no 01 need unbounded cumulative compensation in this comparison. This does not require unbounded **instantaneous** input or an extra mechanism called a compensator. One ordinary further pulse per block may suffice. The bound says nothing about a comparison in which the incoming set changes.

## What a finite calculation could establish

When proposing a complete recurring pulse pattern of any period, include the last incoming set or force the first step. For the first copy of the proposed period, check every intermediate input and the resulting increases. Compute the increase M over that entire period. At a prescribed intermediate contact with incoming set P the signed input changes at each recurrence of the period by Dᵢ(P,M). Check that the set entering the next period agrees or is immaterial at the forced first step, and every required positive sign has nonnegative slope, every required silence nonpositive slope. Induction proves the full pattern. Conversely, a wrong slope must eventually contradict the proposed pattern. This is the [earlier sign test](../../papers/one-signal-two-uses.md#a-test-valid-for-any-number-of-sites) applied to the actual period, allowing a separately checked prefix. For a claim only about a selected response, intermediate activity might keep varying. Failure of one proposed full pattern need not defeat the weaker claim.
