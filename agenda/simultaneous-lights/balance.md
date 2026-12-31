# Is agreement built into the count of examples?

31 December 2026 · Follow-up after [the picture study](../../experiments/simultaneous-lights/evidence/histories.json) and before checking a formula. The two sides of the local comparisons appeared in the ratio 1 to 2 to 1 for zero, one or two crossings. At n=7,k=6 there were 35 eligible histories, which is not divisible by four. A first argument putting the new target vertices opposite each other on a 2n-cycle failed there. On an odd ring n steps change rows.

A **physical history** here is a set of k directed movements, one for each old and each new light, with both 0 and 1 lit at the end. Do not count a different naming as another history. Let \(P_m(x)\) count matchings on a path with m vertices by number of edges. Its constant is one. For m≥2,
\(P_m=P_{m-1}+xP_{m-2}\), since the last vertex is alone or paired to its neighbour. Thus the coefficient for j edges is \(\binom{m-j}{j}\).

Fix the incoming signs at 0 and 1 in that order, + for increasing place number. Removing these two edges and their four vertices on an even ring leaves two paths on n−2 vertices. On an odd ring the two new targets divide the cycle into arcs of lengths n−1 and n+1. The two gaps in the list of remaining vertices depend on the directions.

| Signs | Number across 01 | Remaining path sizes on an odd ring |
| --- | --- | --- |
| +− | 0 | n, n−4 |
| ++ or −− | 1 | n−1, n−3 |
| −+ | 2 | n−2, n−2 |

Take the coefficient of degree k−2 in the product of the two path polynomials. The recurrence gives, for odd n,
\[
P_{n-1}P_{n-3}-P_{n-2}^2=x^{n-2},\qquad
P_nP_{n-4}-P_{n-1}P_{n-3}=-x^{n-3}(1+x).
\]

For the first difference, \(P_{m+1}P_{m-1}-P_m^2\) starts at x for m=1 and is multiplied by −x at each step. The second, \(P_{r+4}P_r-P_{r+3}P_{r+1}\), starts at \(x(1+x)\) for r=0 and has the same multiplier.

Let H be the coefficient of degree k−2 in \(P_{n-2}^2\). All four sign counts equal H except in two cases on odd rings. At k=n−1 the zero-crossing count is H−1. At k=n there is one shift each way and no opposition. For n=7,k=6 this predicts 8,9,9,9. No probability law is supplied by this enumeration. An actual collection of films need not be distributed this way.

Test the sign counts directly from physical trajectories on all previously enumerated sizes. Also count the paths on the remaining graph for each choice of signs through at least n=32, independently of the closed form. The equality is about physical histories. Count once per picture pair instead, and ambiguity can collapse several histories. Restrict the last picture to one specific triple, and the balance can fail. For example ++,+−,−+,−− should occur 2,2,1,1 times at n=7,k=3 when ending at 012.
