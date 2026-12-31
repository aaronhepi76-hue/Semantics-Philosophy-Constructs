# What kept firing after the last picture?

31 December 2026 · [Reader](../reports/simultaneous-lights/Lights.html) · [Study](../experiments/simultaneous-lights/README.md) · [Program](../experiments/simultaneous-lights/evidence/twelve.py) · [Proposed argument](../agenda/simultaneous-lights/indefinite.md) · [Amendments before the continuation](../agenda/simultaneous-lights/hold-controls.md)

## An effect outside the intended input

A field was prepared to carry a later signal from one visual position to particular neighbours after **three** lights moved. Give it just **two** lights, omit the later signal, and permit visual activity to continue. The pulse pattern after the usual finishing point depends on the film and on the size of the ring. A change at one visit can prevent another change several visits later. For some histories activity persists indefinitely while the internal state continues to change.

Here is the precise claim. Use the [specified preparation and sequence](../agenda/simultaneous-lights/same-sites.md), with n≥7 positions, twelve additional sites, no sender at visit 23, and exact unbounded arithmetic. The two lit positions A become B by unit steps on the ring, with neither losses nor collisions. After visit 28 give intermediate stimulation to all visual sites, low to all others. No further input varies.

| Two-light film | Visual sites firing at 28 | Subsequent activity |
| --- | --- | --- |
| Endings separate | None | Silent |
| Two neighbours exchanged | Both | Silent from 29 |
| Arrivals at neighbours from the two outsides | Both | Silent by 31 |
| Neighbours shift together, n≤15 | Both | Silent from 31 |
| Neighbours shift together, n≥16 | Just the place lit in both pictures | Alternation of that place with its two neighbours, indefinitely |

A pattern can thus outlast the pictures under fixed stimulation. It does not determine a signed direction. For example 01→12 and 12→01 give exactly the same visual pulses from 28 on for n≥16.

## The comparison made by a site

A forced site fires or stays silent as stipulated. For intermediate stimulation, let \(P\) be the sites that fired at the previous visit, excluding the site i itself. Put \(d=n+11\) and \(t=1/d\). Let \(Q_{ij}\) denote a symmetric connection strength. The site fires just when

\[
 D_i=|P|\,t\sum_{j\ne i}Q_{ij}-\sum_{j\in P}Q_{ij}>0.
\]

At the start a visual row has mean K. Express its starting strength as \(K-W_{ij}\). A previous group of m≥2 simultaneous pulses adds \(1/(m-1)\) on each internal connection and exactly one to each participating row sum. There is no change for an isolated pulse. If the total increase in the row is r and the increase on the link to j is \(g_{ij}\), the drive becomes

\[
 D_i=\sum_{j\in P}(W_{ij}+rt-g_{ij}).
\]

This identity explains the two directions of influence. A meeting with j weakens j's next individual effect by \(1/(m-1)-t\), while it strengthens the effect of every absent partner by t. If the whole field fires together the first difference is zero. No separate rule for facilitation or suppression is invoked.

The visual offsets used below are 4 to each neighbour and −16 to every other visual position. To a,b,g,h they are \(t,t,-t,-2t\). To R,U they are \(-11t/2,-7t\). The remaining offsets and all helper contacts are fixed by the [preparation](../agenda/simultaneous-lights/same-sites.md). The distances are supplied. They were never inferred from a film.

## Why the size changes what happens

Write \(v=1/(n-2)\). The two forced pairs at 1 and 2 fire with a and b respectively. The complementary sets fire with g and h at 4 and 6. Indeed, at 4 or 6 the corresponding a or b connection costs 1/2 for members and zero otherwise, against at most \(4t<1/2\). Each visual row now has two units of increase. A member of a complementary set paid v on its link to the accompanying helper.

**First recall.** At 8 a previous g gives drive \(t-v[i\notin A]\) at i, where brackets denote an indicator. It recalls A together with the forced a. At 9 two neighbours in A respond to one another. Their shared increase is at most two halves from A and one half from B, or v from its complement instead of that last half. Their link to a has gained one. These costs leave a positive drive. A single distant visual arrival defeats the near offset. For a separate pair, at most one common neighbour can fire, making no change. The earlier a marks still exclude exactly A at 12 under the same sign comparison. Thus each visual row has three units plus a possible extra unit from firing with a neighbour at 9.

**Second recall.** At 14 the h signal gives

\[
 D_i=\big(1+[i\text{ gained a unit at 9}]\big)t-v[i\notin B].
\]

Consequently every member of B fires. An extra place fires if and only if it belonged to an adjacent A, lies outside B and

\[
 2t-v=\frac{n-15}{(n+11)(n-2)}>0.
\]

For 01→12 the drive at 0 is zero at n=15 and 1/378 at n=16. At the first size the two places in B can respond to each other at 15. In the second size they have company.

**Effects of the extra places.** If only B returned at 14, an adjacent B gives two responses at 15. Even an exchange, with three units on their common link and one unit on the b link, leaves a positive drive from the row mean and offset to b. For separated B at most one site responds. With extras there are just two cases. A shifting pair gives three consecutive places and the centre alone responds. If the old neighbours moved apart, four consecutive places respond at 14 and none at 15. In each case anyone seeing a distant arrival is inhibited. At the centre of the triple the two offsets of four easily cover the earlier costs. No pair is written at 15.

If there were s extra places the shared increments at 14 and 18 are \(1/(2+s)\) and \(1/(n-2-s)\). The latter group excludes B and all the extras. At 18 the b charge on an extra place is at least 1/4, exceeding the possible \(6t\le6/27\). Ordinary B members also have a b charge from visit 2. The remaining positions have none. This explains why an extra row unit at 14 replaces one at 18 rather than adding to their joint total.

**Last response.** With no sender R alone leaves h silent at 24. U cannot drive a visual site at 25. Its cost is \(7t\) against at most six row units. At 26 any M or N arrival inhibits all visual sites. In their absence all tie. At 28 a site has gained \(4+e\) units, where e counts pairs written at 9 and 15 that included the site. The arriving R,h,U therefore give

\[
 D_i=(3e-5/2)t-g_{ih}.
\]

For a member of B, \(g_{ih}=0\). For other positions the charge is at least v and \(e\le1\). An adjacent ending gets one unit each at 15, except for a shift at n≥16. In that case the repeated place alone has its earlier unit at 9. Separated endings have neither a pair at 15 nor a member of an adjacent old pair that could be retained. This gives the second column of the table.

## Beyond the last visit

Silence gives zero drive. If two adjacent places just fired, only these can respond. Their shared connection cost is compared to four plus the respective increases in row means.

* In an exchange the link has gained five units and each row seven. Since \(7t<1\), both fall silent at 29.
* For arrivals from outside the gain is \(3+2v\) and the rows have gained six each. The pair responds once, then again only if \(7t>2v\), that is, for n≥8. At 31 even the larger possible \(8t\) cannot overcome the fifth unit.
* For a small-ring shift the link has gained three and the rows six and seven. Both members fire at 29 and 30. Even \(9t<1\), so neither responds at 31.

For a large-ring shift call the repeated position i, the old-only position o and the new-only position u. At 28 the single pulse at i changes nothing. The increases on oi and ui are respectively

\[
 1/2+1/2+1+1/3=7/3,\qquad 1/2+1/3=5/6.
\]

Both neighbours fire. They now gain one unit on ou. The next response is i alone, with two near arrivals. Every other visual site either receives a distant pulse or, for a side place, receives the distant pulse from the opposite side. At the next return to i the only change since visit 28 is exactly one unit on ou. Each additional such unit raises each side's drive from i by t and lowers its drive from the other side by \(1-t\). All other rows are unchanged. This proves the indefinite recurrence of the pulses by induction. **Every two visits the underlying state is different.**

The same conclusions hold for the [reachable rounded offsets](../agenda/simultaneous-lights/preparation.md). With \(L=\mathrm{lcm}(1,\ldots,d-2)\) the row means are exact. Each ordinary tested entry changes by at most \(1/(2L)\). Even the sum of d errors is less than \(1/d^2\) for d≥18, using \(L\ge(d-2)(d-3)(d-4)(d-5)/6\). Away from n=15 the decisive \(2t-v\) is larger than \(1/d^2\) in magnitude. The h offset is already on the grid at 15. The other visual decisions above have larger nonzero margins or an empty set of arrivals. From 29 the visual offsets themselves are exact integers. This is a comparison of two specified preparations. No bound on arbitrary perturbations of a zero tie follows.

## The timing of an intervention

Take 01→12 on sixteen places. The three outcomes at 28 are the actual visual pulse sets.

| Change to the pair formed at 9 | At 14 | At 15 | At 28 |
| --- | --- | --- | --- |
| Keep it throughout | 012 | 1 | 1 |
| Prevent the increase, keeping the pulses | 12 | 12 | 12 |
| Subtract only the unit added at 9 just before 28 | 012 | 1 | Empty |

Subtracting the unit does not restore the missed opportunity for another pair to form. It leaves the subsequent increase at 14 intact. The remaining gain on 01 is 4/3. On an exchange at seven positions this distinction changes the result. At 27 the gain is four. Subtract one and both sites still fire at 28 with drive 1/36. Instead restore the visit-8 gain of 3/2 and the drive becomes −2/9. Both stay quiet.

On the sixteen-position shift, replace the unit on 01 at visit 9 by a unit each on 0L and 1L. The intervening pulses through 34 are unchanged. Keep just 0L and the extra place fires at 14, the pair cannot write at 15, and nothing fires at 28. Keep just 1L and both later places fire at 15 and 28. Thus the change in 0’s total can prevent a pair, and that in 1’s total enables the surviving response when it does. The original choice of partner is dispensable for these pulses under these [particular edits](../experiments/simultaneous-lights/evidence/row_effects.json).

The table at the later visit records consequences of its own earlier use. The comparison isolating only the increase is an investigator intervention. A separate comparison permits just one of the pair to fire at 9, which also prevents the increase.

Give helper p an opportunity on 32 on a separate copy. Its offset to every visual site is one. It has never fired with a visual site during the film, so a single delivery suffices. Under the original conditions, a pulse reaches p at this time exactly after a shift of neighbours at n≥16. Restoring the prepared p row does not remove the effect. The late site's own learning is unnecessary.

Three controls limit the reading. One pulse imposed in the blank preparation can start the alternation. A pair imposed there can make p respond on 32, then die out. After an arrival from outside, suppressing one site just once can also leave activity present at the read. Conversely, freezing connections after 28 can keep a pair active that would otherwise be extinguished. Continued writing matters for excluding other films, even where recurrence on the selected film survives freezing.

## Scope of the discovery

The [checks](../experiments/simultaneous-lights/README.md) include every legal two-light history through n=19 in the continuation study and comparisons at larger sizes. The indefinite result uses the sign argument, not the length of those observations. No saturation, decay, lapse of the common stimulation or noise is assumed. Persistence under those changes remains open.

The designer gave the stimulus sequence, ring, offsets, available changes, equal treatment of positions and the late read. What was unintended was the activity with a different number of lights and no sender. The field automatically produced and used the intervening changes. Its late response has many possible causes beyond this family. For two neighbouring endings even a counts-of-overlap rule gives the same classification. Returning activity alone cannot show that two directions were separately established or an enduring object was perceived.
