# How many changes of strength would have to be moved?

30 December 2026 · Proposal before the timing experiments. Use the contact 6 variant of [the strict comparison](strict.md), checked here separately from the earlier contact 9 variant in [scope](scope.md). The contacts within a round are fixed. A boundary follows each round. The factor cⱼ at boundary j is positive and at most one. The schedules permute the same list of N factors including any 1s. They then have the **same continuation of ordinary rounds and retentions**. No activation occurs in a gap.

## Proposed account for this variant only

Let Pⱼ be the product of the first j factors. On the intact trajectory, before the first ordinary g pulse the numbers at the start of round j+1 are x=−3Pⱼ/2 and z=−3Pⱼ/2. On the trajectory missing just the original B delivery, before that trajectory's first ordinary g they are x=−Pⱼ/2 and z=−2Pⱼ. At those starts b is zero. The first positive g occurs in round j+1 for the first j satisfying Pⱼ<1/3 or Pⱼ<1/4 respectively. A tie gives silence. Try retentions on both sides of each threshold, including equality separately.

After a first positive g, x enters (0,1) at the next start, z stays positive and b alternates indefinitely. Under a common continuation, two missed trajectories then differ at b indefinitely exactly when their first threshold crossings have opposite parity. Without a crossing by N in either missed trajectory, the product and starting data for the two missed copies still agree there. The crossing, if later, will be simultaneous. Retain the A and neither controls. This reasoning is restricted to the repeated activity. It says nothing about an arbitrary new continuation.

## Conditions for reunion

Say R is the first crossing index at 1/3 on the intact trajectories. Agreement of all intact pulses forces a common R, including the possibility that neither crosses. Write Uⱼ=cⱼ⋯c_N. Let D be the single increase on BC, F the increase on BS and E the intact ordinary gain in [the strict comparison](strict.md). The gains at ordinary rounds j≥2 should be E plus bⱼD minus (1−gⱼ)F. The intact table at reunion should be the common transition table times U₁ plus the sum of those gains with coefficients Uⱼ.

The three gains are linearly independent. With common product and identical pulses this gives three tests for equal intact tables. Check the sum of Uⱼ, the sum over the b-pulsing rounds and the sum over the g-silent rounds, all over j=2,…,N. The preceding pulses should already agree. These are hand predictions. Try to break them with a trajectory on which g starts late.

For N≤3 a persistent difference needs R≤N−1 or the missed crossings are the same or absent. With R=1 and N=3 only round 3 has b positive. With R=2 only round 2 of the ordinary rounds has silent g. Each isolates one of the two unknown suffix products. The total isolates the other. The cases N=1,2 give at most one unknown. Positive suffixes recover all factors by division. Thus four boundaries appear necessary, even if the lists are only required to have the same product.

## Conditions for reunion

Let R be the first crossing index at 1/3 on the intact trajectories. Agreement of all intact pulses forces a common R, including the possibility that neither crosses. Write Uⱼ=cⱼ⋯c_N. Let D be the single increase on BC, F the increase on BS and E the intact ordinary gain in [the strict comparison](strict.md). The gains at ordinary rounds j≥2 should be E plus bⱼD minus (1−gⱼ)F. The intact table at reunion should be the common transition table times U₁ plus the sum of those gains with coefficients Uⱼ.

The three gains are linearly independent. With common product and identical pulses this gives three tests for equal intact tables. Check the sum of Uⱼ, the sum over the b-pulsing rounds and the sum over the g-silent rounds, all over j=2,…,N. The preceding pulses should already agree. These are hand predictions. Try to break them with a trajectory on which g starts late.

For N≤3 a persistent difference needs R≤N−1 or the missed crossings are the same or absent. With R=1 and N=3 only round 3 has b positive. With R=2 only round 2 of the ordinary rounds has silent g. Each isolates one of the two unknown suffix products. The total isolates the other. The cases N=1,2 give at most one unknown. Positive suffixes recover all factors by division. Thus four boundaries appear necessary, even if the lists are only required to have the same product.

## Fewer than three changed boundaries

Could unity factors placed elsewhere shorten the construction? Suppose there are at most two factors below one on each list and the same product below one quarter. With just one factor at i the sum of all losses 1−Uⱼ over the N suffixes is (1−U₁)i. With a then b at i<l the sum is

`b(1−a)i + (1−b)l.`

Divide by 1−U₁. This is strictly between i and l in the second case. Because the intact first crossing R must be one of the changed positions, equality of these sums on both lists excludes any comparison with R first on one and last on the other, or single versus two. If R is last in both, both missed releases occur there too.

It remains to take i=R on both. Let d=l−R. Equality of the full sums requires equal (1−b)d. Starting at R+2 the intact b pulse recurs every other round, so equality of the BC excess requires equal (1−b) floor(d/2) too. Odd and even lengths cannot agree on both. Two odd lengths require identical d, hence identical a,b. With even lengths the missed crossing can only be at R or an even distance after it. No opposite phases persist. Thus at least three genuine reductions seem necessary even when only the products agree. Check all assumptions before relying on this argument. The example with one unity boundary in the earlier proposal would make the bound sharp.

This is a statement about the chosen transition, repeated activity and allowed comparison. A rule comparing only the response at one site need never require the same number of gaps.
