# What keeps two positive routes from producing joint silence?

Computational Semantics and Fable Inquiry · 30 December 2026

[Account in words](../reports/automatic-suppression/routes.md) · [Original question](../agenda/automatic-suppression/question.md) · [Calculation before trial](../agenda/automatic-suppression/separate.md) · [Evidence](../experiments/automatic-suppression/README.md)

## Two distinctions

Fix the history before an operation. Let i and j denote whether two routes are admitted on a copy of this state. Let dᵢⱼ be the signed sum received by a single site at a specified last intermediate contact. The site pulses exactly for dᵢⱼ>0. We require silence at 00 and a response to each route by itself, d₁₀,d₀₁>0. Here the indices concern admission. In the [tables of joint results](../reports/automatic-suppression/routes.md) the digits instead specify **preparations** which can affect what each route transmits.

The recipient might have to follow the second route whether the first is active or quiet. Or changing the second might be required to make a difference in either case, with the direction left open. The first condition needs some way to distinguish an unavailable second route from one which was allowed to operate and gave silence, if the first alone must still activate the site when the second route is withheld. In this field, changing one contact from low to intermediate at a site which remains quiet changes neither the active set nor the resulting increases. Identical states under a common future remain identical. Permission to respond is not itself transmitted.

The other requirement can ask for joint silence when each route alone produces a pulse. In that case

`Δ = d₁₁−d₁₀−d₀₁+d₀₀ ≤ −(d₁₀+d₀₁−d₀₀) < 0.`

This necessary bound on the departure from addition becomes sufficient for joint silence with the three other entries fixed. A merely negative Δ need not suffice.

## A class in which this is impossible, for any number of sites

Suppose the last arriving neighbours are the disjoint union of a constant group C, a group A if i=1 and a group B if j=1. Call the resulting set P. Suppose the recipient has m neighbours and all four uses start with the same connections.

With no intervening change, summing fixed contributions gives Δ=0. The same holds for any identical change in all four uses. Now allow arbitrarily many changes which **do depend on the admission**. The recipient adds a total of one equally divided among its active partners W each time it joins a nonempty group. The contribution of any one change to the eventual signed sum on P is

`|P|/m − |P∩W|/|W|.`

An occasion without such a change contributes zero. At each possible change assume W consists of a fixed group T outside A and B plus U⊆A if i=1 and V⊆B if j=1. The recipient joins whenever that set is nonempty. Permit different sets on different occasions and additional admission-independent changes. These are sufficient conditions for **Δ≥0**, even though each route may repeatedly change its own effect at the recipient.

Write t,u,v for the sizes of T,U,V. For t>0 the single-change contribution is

`|P|/m − 1 + |T outside C|/(t+iu+jv).`

The first two terms give zero in Δ. For the reciprocal, direct subtraction gives

`uv(2t+u+v) / [t(t+u)(t+v)(t+u+v)] ≥ 0.`

For t=0 there is no 00 change. With u,v positive the result in Δ is 1−|C|/m. With only u positive it is |B|/m. With only v positive it is |A|/m. Otherwise it is zero. All contributions are nonnegative. Adding them proves the claim. This argument applies to the specified sets whatever process produced them. The groups that occur at the final read and the groups participating earlier both matter.

## A case outside that class

In a [five-site example](../agenda/automatic-suppression/crossed.md) with both routes prepared to respond, after one actual joint block, A and B are singletons X and Y, C at the final read is empty and m=4. Here the letter C in the construction names an extra site which is absent from that read. Just before an earlier change the contributions at R from X and Y are 1/4 each.

* With the first route alone, the partner of R at the earlier change is **Y**. The arrival at the last read is X. Its new contribution is 1/2.
* With the second alone the earlier partner is X. The arrival is Y, again with contribution 1/2.
* In joint use both participate earlier and arrive later. The earlier change subtracts 1/4 from both contributions. The last sum is zero.
* With neither route the last group is empty and the sum zero.

Thus Δ=−1. The earlier partners exchange roles. This violates the restriction U⊆A, V⊆B. Omitting only the earlier increases at R while keeping the two later arrivals makes the last sum 1/2 in the joint case. The four sums then become 0,1/4,1/4,1/2 on this same starting state. The [independent record in eighths](../experiments/automatic-suppression/evidence/crossed_reference.json) gives the two tables.

In an earlier preparation where the first sender was active and the second quiet this mechanism still transmits the first in joint use. It does not solve the other requirement of following the second regardless of the first. The [thirteen-site construction](../agenda/automatic-suppression/context.md) has a separate signal produced whenever the second cue is given. It meets that different requirement. In its preparation 11 both together still yield a pulse. In preparation 10 the second alone is quiet, so the obstruction just proved does not apply there either.

## How can a finite calculation establish continued use?

Two different arguments are used. Both require the stated uninterrupted joint schedule, with the separate uses tested on copies.

In the thirteen-site construction the groups of three cue sites have specified initial totals to each sender. These totals change. For instance A in 11 goes from 10 to 10¼ on the first group of three. Every participating sender adds 1/4 on the relevant cue representative and 1 to its row total. Three times the increase in its mean equals that increase of 1/4. A single further increase between A and R suffices to change how well A can activate R while leaving its response to the cues on the same side of the threshold. With x=1 its last drive on the nth joint use is

`1−2n/3+[n>1]/3.`

On the first occasion this is positive. On the second it ties and afterwards stays negative. When x=0 it is zero. B has corresponding last drive −2n/3 when y=1 and zero otherwise. Thus the change at R on the first use is the only one. From the second use the four joint drives at R, in twelfths and preparation order 00,01,10,11, are −19,17,−2,34. The [preparation table and cue checks](../agenda/automatic-suppression/context.md) establish the first step and the induction. The two sets of results check [41 joint uses](../experiments/automatic-suppression/evidence/context.json) and [20 separately](../experiments/automatic-suppression/evidence/context_reference.json).

In the five-site case a finite certificate suffices. Compare two consecutive complete blocks. If all pulse groups are the same at corresponding positions, all increases are identical. Hence the difference in connection strengths between successive blocks stays constant so long as the pattern repeats. With these pulse groups fixed every signed input at an intermediate contact is linear in the preceding strengths. If every positive input is stationary or increasing and every nonpositive input stationary or decreasing, no first change of pulse is possible on any subsequent repetition. Prove this in order within the block, beginning with a forced contact. The same test applies on the copies at each position. Probe changes are confined to the copies.

The [independent computation](../experiments/automatic-suppression/evidence/crossed_reference.py) checks this condition on the 23rd and 24th joint blocks for all four preparations, all 26 positions per block and all four admission patterns. The joint path is included. Every check passes. The earlier positions were checked directly. Preparation 00 illustrates why one cannot simply assume that every pulse repeated from the beginning. On contact three R first goes quiet at the seventh ordinary boundary use. Its last response remains quiet.

Neither argument extends to using the copies as the next actual state. In both constructions a single real separate use gives a counterexample to the stronger claim. This is a limit on the operations under which two uses coexist.

[See the causes and the switching tests](../reports/automatic-suppression/routes.md) · [Protection under a different family of interruptions](when-a-lost-change-protects.md)
