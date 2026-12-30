# How many different tables can survive when every count is zero?

30 December 2026 · Companion hand result to [the present table comparison](current-table.md)

Fix m≥2 and the positive complete cycles. Give each recipient one opportunity every cycle. All counts are zero at each boundary. Nevertheless, which recipients responded together leaves pair strengths. With k cycles let G be the sum of the receipt increases E(U) on pairs in the set of all recipients and the common C. In these histories the final table and G determine each other at known k. Every difference in G occurs between histories with identical further responses throughout the complete-cycle family.

## Size of the surviving record

There are d=m(m+1)/2 pairs. Put L equal to the least common multiple of 1 through m. Each coordinate lies on the grid 0,1/L,…,k, so there are at most (Lk+1)ᵈ tables. For each singleton receipt, E is a unit on that recipient's link to C. For each receipt with two members there is exactly one recipient pair with value 1/2, distinct for each pair. Hence these d vectors are independent. Choose their nonnegative multiplicities summing to at most k, filling unused cycles with empty receipt. This gives at least C(k+d,d) distinct tables. In particular the number grows as kᵈ up to constants depending only on m. This is a count of ordinary physical distinctions. A single value suffices for replacements predicting just the future complete cycles at zero counts.

A sharper consequence of the earlier [one-site result](../../papers/what-one-site-can-reveal.md) needs careful interpretation. At each fixed k the S to C connection is independent of all receipt choices. Thus a nonzero difference in final tables cannot be a constant shift on every pair. These states are reached from blank by ordinary low, intermediate and high contacts. With independent future levels at all sites, for each pair of distinct tables there is an ordinary continuation separating the responses at any one specified site. This is an examiner's choice of contacts for that pair. It supplies no procedure at the site for recovering a table and no single procedure promised to recover all the distinctions at once.

## What is actually lost?

At two recipients the counts of the three nonempty receipt groups are recoverable. Twice the entry AB of G gives the count of AB receipts. Subtract their contributions to AC and BC to get the numbers of A alone and B alone. With k fixed the number of empty cycles follows. Order can still be lost.

At three recipients write the recipient labels as 1,2,3. The vectors obey

`3E(123)+E(1)+E(2)+E(3) = 2E(12)+2E(13)+2E(23).`

Both sides have a unit on every recipient pair and two on each link to C. Three triples and each singleton once are indistinguishable in the final field from each pair twice. The group sizes and who was active together have changed, despite equality of the complete state. The lost distinction cannot reappear from the state alone.

This is the shortest change to the **multiset** of receipts at m=3. The six singleton and pair vectors are independent in dimension six, so every relation including the seventh nonempty vector is a multiple of this one. Its singleton coefficients are one, forcing integral multiples for differences of integer counts. Each side requires at least six cycles. The two equal sides have the same length, hence adding the empty receipt to the alphabet creates no shorter case at fixed k. This argument does not settle the first ambiguity at larger m.

## A lower bound independent of recipient count

Use G to form an m by m matrix H with the same recipient pair entries and with Hᵢᵢ equal to GᵢC. Every nonempty receipt U adds its binary column v times its transpose divided by |U|. Thus the trace counts the nonempty groups, and summing row i gives the number of times i took part. Equal histories with different numbers of empty cycles are impossible at known k.

For at most three nonempty groups the multiset is determined regardless of m. If some site participates once, find every member of that one group by the positive entries in its row. Subtract the contribution of the group and repeat. Ignore sites with zero participations. With at most two groups remaining and all positive participations at least two the groups are identical. With three, every participating site is either in all of them or misses exactly one. Two sites missing one group each miss the same group precisely when Hᵢᵢ+Hⱼⱼ−2Hᵢⱼ=0. This expression is a sum of the squared differences of their membership indicators, each divided by the corresponding group size. The classes of sites missing the same group specify the omitted sites in each group up to order. Fill with all-participating groups if fewer than three classes occur.

For at least six recipients, the four triples 123,145,246,356 and the four triples 124,135,236,456 have identical pair frequencies. Each recipient takes part twice and each listed pair occurs once on either side. Thus four cycles already suffice, and the lower bound is attained. This is an example of the classical Pasch configuration trade on triples. Thus even when all group sizes are known, G can lose this distinction. Here all final counts agree because we offer one activity per site per cycle. [Changing the opportunities](different-grants.md) can separate the counts even at the same G. This argument leaves m=4 and m=5 to examine separately.
