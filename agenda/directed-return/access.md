# A retained difference that can take arbitrarily long to affect even one pulse

31 December 2026 · Proposed argument and constructive answer · [Question after review](scope.md) · [The earlier field](../../papers/what-kept-firing.md). We know the alternating states and the updates that produce them. No new contacts in this proposal have been tried.

## What is to be reached?

Let a pair of neighbours shift by one place. Write o,i for the first picture and i,u for the second, in order along the shift. Permit the original visual sites to continue responding under steady stimulation on a ring of n≥16 positions. The field is unchanged. Let k count the number of times its two sides o,u have fired together **after visit 28**. The visible pulses at the cut are either i alone or the two sides together. Since 28 the only table change is k more units on the connection ou. We know neither the count nor the phase in the proposed procedure. The marks of the film have not been removed.

Subsequently supply any ordinary high, low or intermediate inputs to the helpers, keeping L quiet. At each visit all visual positions have the same intensity as one another. We supply the continuation identically across films. Earlier roles of the helpers and the ring are given. There is no signal indicating which position changed, when one should appear or what the result should be.

A first separation is one of the sides firing and the other staying quiet. A stronger event is u as the only visual pulse. A still different claim is that its selection changes what happens at a specific other position. A common fixed helper cannot name an absolute side under reflection-symmetric contacts.

**Conjecture.** For fixed n let H be the smallest number of subsequent visits that can leave u as the only visual response. The following leading term should be sharp even if the count and phase can be used to choose a procedure.

\[
 H=\frac{4k}{n+9}+O_n(1).
\]

In words, at fixed size the discrepancy from that expression stays within a constant independent of the delay. There is also a single procedure which produces the event after any delay with essentially this same number of visits, without being told the count or the phase. A uniform bound on the visits would therefore be impossible even while the information remains effective eventually. H is a restriction on access in a specified arrangement. No site is trying to attain it.

## Why no bounded procedure can work

Put \(d=n+11\), \(t=1/d\), and \(F_{sj}=\mu_s-Q_{sj}\) for every other site j in side s's row. These differences sum to zero. A site at intermediate intensity fires if the sum of the terms for active arrivals, excluding self, is strictly positive. At visit 28, before any steady returns, \(F_{sj}\ge -21\). The most negative starting visual offset is −16, the link to L compensates the negative total, and a side has gained at most five units. This loose bound includes the reachable rounded preparation.

After k returns every entry in a side's row **except the one to its opposite** is at least \(kt-21\). Suppose all these entries on both sides are strictly positive. A nonempty set of arrivals omitting the opposite side gives a positive sum. Any proper set containing that side gives a negative sum, since its nonempty complement consists of positive terms. Empty and full arrival sets give a tie.

While this condition persists, the two sides cannot first differ in firing. Their inputs are identical, and the two sides fired together or neither fired on the preceding visit. If neither fired, both see the same arrivals. If both fired, each sees the other. A first separation requires that at least one of those positive entries has first reached zero or become negative.

How fast can such an entry decline while both sides still respond alike?

* Each time a side writes, so does its opposite. To decrease a third entry both sides must fire with at least one more site. The largest possible decrease is \(A=1/2-t\).
* If all visual positions are forced high, the decrease is at most \(B=1/(n-1)-t\), since at least n sites fire. Here \(2B\le A\).
* An intermediate response of both sides while all the entries in question are positive requires **neither side active on the preceding visit**. Each such writing visit therefore costs another visit of no writing at those sides, with at most one exception at the beginning. This restriction applies until the first nonpositive entry is created, including the visit creating it.

Thus h visits through the first such entry can decrease it by at most \((h+1)A/2\). The first unequal response takes at least one further visit, so even the first separation requires

\[
 H\ \ge\ \frac{4(k-21d)}{d-2}.
\]

A negative right hand side imposes no useful restriction. No supposition about the signals chosen for other sites entered this argument.

For the two opposite films the earlier differences at 28 are confined to entries touching o or u. This last statement needs the film law. Every position outside the triple meets the same other outside positions, and i has the same history of light. The helper responses before 28 do not change under reflection. Deleting both side rows and columns leaves the same table for the two histories. Each retained site has the same sum of its links to the two sides, even when the individual links differ. This also follows directly by listing the coactive groups of the film. Consequently before a first separation no other position can exhibit the difference between the two films in its pulse. It receives either both sides or neither. The same argument, together with reflection, excludes a first one-sided pulse one place beyond the sides. The unchanged starting geometric links at a fixed position need not be equal to each side.

## One way the difference could still be used

Give a single extra steady visit if the cut might be at 28. Now k≥1, perhaps increased by one. Repeat these two visits indefinitely.

1. Force a alone. Keep all other sites low.
2. Force a again. All visual sites receive intermediate input. All other helpers are low.

The first visit resets the pulses, preserving the table. A reference to the first picture through a is supplied. No changing instruction is needed.

At contact 2 the drive of a visual site is exactly its current \(F_{sa}\). Write \(\epsilon\) for the common error in the prepared offset to a, zero in the ideal table. At these sizes \(|\epsilon|<t^2\). Write z for any place outside the triple. At 28 the row gains for i,o,u,z were 5,5,4,4 respectively. Sites i and o had gained one each on their links to a.

| Position | Initial drive from a |
| --- | --- |
| i | \(6t-1+\epsilon\) |
| o | \((k+6)t-1+\epsilon\) |
| u | \((k+5)t+\epsilon\) |
| z | \(5t+\epsilon\) |

If m visual sites respond with a, each responding site's drive from a falls by \(1/m-t>0\). The others are unchanged. Once quiet a site stays quiet on these contacts. If m=0, a alone changes nothing. The centre is already quiet. All z decline together. While z are active with u there are at least n−2 visual responses. The common decrease is then at most

\[
 1/(n-2)-t=13t/(n-2)<t.
\]

At the last decrease for z, u survives because its initial advantage over z was \(kt\ge t\). Its advantage over o is \(1-t\). If o is still active, both remaining positions decline by \(1/2-t\) until o falls silent. Thus u survives every other position. When o first becomes silent u has at most \(1-t\) remaining, even if o was silent from the start. One solitary visual response with a subtracts exactly \(1-t\). **There is exactly one block in which u is the only visual pulse. Then all visual responses stop.** With k=0 and without the preparatory visit u and z would have equal drives throughout.

For k≥d−1 the initial drive at o is at least the one at z. There are n−1 active visual sites at first. Let

\[
 J=\left\lceil\frac{5t+\epsilon}{1/(n-1)-t}\right\rceil,\qquad
 B'=\max\left(0,\left\lceil\frac{(k+6)t-1+\epsilon-J(1/(n-1)-t)}{1/2-t}\right\rceil\right).
\]

Exactly J blocks give the large group and B′ more give just o and u together. Then the solitary response occurs. This takes \(2(J+B'+1)=4k/(d-2)+O_n(1)\) visits, apart from the optional first steady visit. For fixed n the smaller values of k are a finite family. This proves the proposed upper bound if the calculation holds. The examiner can predict the time. Nobody has to signal it to the field.

## Limits

The different marks on the links to a and the earlier means do work here. The large common increase on ou raises both row means, deferring the expression of the difference. Clearing the pulses while leaving the table cannot prevent this use when k≥1. The changed connection between the sides need never be delivered as a pulse during these two visits. Vary k independently of the still different earlier marks. If the original responses survive without the gains at the sides, that would defeat the claim of their necessity.

The position of the new light can be selected without identifying an individual or determining which of two moving things supplied a later contact. Whether any subsequent process uses that isolation is a separate claim.
