# What must be different about being used together?

A second account before trials · 30 December 2026 · [Question](question.md) · [Ordinary five-site example](../../reports/coexisting-uses/five.md) · [Current placement of a signal](destination.md)

## Two comparisons we should keep apart

In each starting history vary x and y independently. Each is 0 or 1. They are labels for what occurred during the preparation. No site receives either label. There are four starting histories.

In each one test the two uses separately, together and with neither admitted, on copies of the **same** state before a use. The copies differ only in the admission explicitly specified for each construction. An individual use of the first route should transmit x and of the second should transmit y to the very same receiver. When neither is admitted the recipient should stay silent. No restarting from the old preparation to demonstrate that something survived. Make the first joint operation produce a pulse for either or both, so the effect of varying y is invisible there at x=1. Now repeat the identical joint operation. Did this very activity change the situation?

* We could recover a positive effect of the second route for either x. Then the recipient produces y throughout the four histories.
* A different effect is **reversal**. At x=0, increasing y produces a pulse. At x=1, increasing y instead prevents one. This gives a difference in both cases without a fixed response to y.

Compare the consequences of a change of history, withholding or offering a route now, withholding a pulse from the recipient after the sender writes, and preventing an earlier write. These four changes need not be equivalent. Even perfect agreement with y across histories could come from a stored property of those histories, with no need for that route now.

## Limits independent of preparation

**Silence.** If in history 10 the only physical difference between admitting both and the first alone is allowing a site which stays quiet to try, then no activity of this field can use that difference. The active set is identical. All changes and hence the complete state are identical. A common continuation preserves identity by induction. To make the joint response zero with the separate response one, some additional difference must reach the process. Even an arbitrarily long delay fails without that difference.

**Addition.** In 11 write dᵢⱼ for the signed drive on the decisive read, i and j here indicating whether the first and second routes are admitted. If d₀₀ ≤ 0 and d₁₀,d₀₁ > 0, a joint silence requires

`Δ = d₁₁ − d₁₀ − d₀₁ + d₀₀ ≤ −(d₁₀ + d₀₁ − d₀₀) < 0.`

This is only a bookkeeping identity. The explanation must be in what can make the left side negative. On a common row with disjoint sources simply added to a fixed background, Δ = 0. A change common to all four rows before this read still leaves Δ zero. This holds no matter what an earlier history made the strengths. Together these two limits defeat both proposed changes in the original five-site exercise while both original transmissions still work.

**What if the recipient's own connections change in the meantime?** Let m be its number of neighbours. Write P for the neighbours active just before the decisive read. On each earlier occasion the recipient wrote with some nonempty set W of neighbours. The contribution of that occasion to this drive is

`|P|/m − |P∩W|/|W|.`

If there is no such write take zero. Thus a reduction requires a larger fraction of that earlier change to fall within P than the fraction of neighbours in P. Repeating disjoint stages cannot do it.

Here is a wider obstruction for arbitrary numbers of sites and intervening writes. Suppose the arrivals are a common group C, plus group A when i=1 and B when j=1, with all three disjoint. On each earlier occasion of possible change, suppose the other partners of the recipient similarly consist of a fixed group T outside A and B, plus U contained in A for i=1 and V contained in B for j=1. These groups may vary with the occasion. The recipient co-writes whenever this set is nonempty. A common fixed write, even one that overlaps A and B, is also allowed on any other occasion. Then every occasion adds a **nonnegative** amount to Δ.

* For nonempty T, the contribution is `|P|/m − 1 + |T outside C|/(|T|+i|U|+j|V|)`. The first two terms cancel in Δ. With positive t=|T| and u=|U|, v=|V|, the mixed difference of the reciprocal is `uv(2t+u+v) / [t(t+u)(t+v)(t+u+v)]`.
* For empty T and both additions nonempty, the mixed difference is 1−|C|/m because there is no 00 write. If only U is nonempty it is |B|/m, if only V it is |A|/m, and if neither, zero.

So even with overlapping and repeated participation of the receiver, joint suppression under the required positive separate uses is impossible in this class. Possible ways outside it include a signal already used by both routes, additional activity conditioned on context or a participant that makes a change when admitted in one capacity and later arrives in another. Leaving the class is not sufficient. Check Δ itself and reconstruct it from the separate contributions.

## Two proposed ways beyond this limit

[An indication that a route is available](context.md) can accompany even a silent sender. It might let the recipient answer according to the second sender while still responding to the first when that one is offered separately.

[Earlier activity of the same two sites](crossed.md) can change how the recipient responds to their later pulses. This case seeks a reversal of effect without any third arrival at the final read. It grants a long common sequence of specified contacts. The issue is what earlier activity contributes even with that sequence given.

See the [separate qualification for the picture study](correction.md). There a sender can interfere with reception of a signal that remains intact at its source. It plays a positive role elsewhere. That example alone does not demonstrate the two positive transmissions into one recipient studied here.
