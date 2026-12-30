# Two simultaneous responses and one remaining ambiguity

30 December 2026 · Proposed use after the [alternating field](alternation.md). [Checks](alternation-tests.md)

## Geometry

The film leaves a mark linking each place to A or to B. Put the two A places out of use and start the response simultaneously at both B places. With A,B,A,B on a,b,c,d the two A places are the two starts. When the steps point the same way each of the two open paths between starts contains one B. With opposed steps the two B places occupy the same path. Reversing both steps or exchanging the two steps preserves the comparison. Thus the same conclusion holds when the first mark is B. The tags alone do not say which two locations formed the earlier step.

There is an exception to using coverage alone. When the two A sites are adjacent there is only one nonempty path. All of it will be reached, yet the two steps must be opposed. The proposed fixed response needs two conditions. N says the A positions are **nonadjacent**. G says some non-A site is **unvisited**. Only N without G gives agreement. With tags A,B,B,A in film order, reversing the role of the second step interchanges the interpretation. This lasts only for the stated two disjoint steps.

## Propagation

Clear pulses after the film and force AC. Give n−1 contacts with A and B high, all visuals intermediate, others low. Let Δ be the increase in the visual row sum since preparation, and h with a subscript the corresponding increase to a particular helper. The first drive \(2\Delta/D-h_A\) selects just the two B places. At each further step, with ℓ other visual pulses including r neighbours of a potential recipient, its drive is

\[
-1/3+r/2+(\ell+2)\Delta/D-h_A-h_B-e,
\]

where e is the increase on links to those ℓ visuals. Everything is measured before that step.

* At an A place the maximum is \(2/3+4/D-1\le0\). D≥12. Ties are silent.
* At a fresh site the response occurs exactly when r≥1.
* After a visit, the preceding place that let the pulse through is blocked. For a B seed one of the two neighbours was an A place. Thus at most one neighbour can be active. A regular visitor has Δ=1 and \(h_A+h_B\ge 2/3\). Its drive is at most \(1/6+4/D-2/3<0\). A seed has Δ=2 and at least 5/3 on those two links, hence also stays quiet.

This is an induction. Each newly reached site has at most one fresh neighbour because the preceding site cannot return, and the two initial seeds have the same restriction. At most two sites can be newly reached at once. If they meet, count the common site once. Fresh sites cannot appear elsewhere. Every path containing a seed is therefore exhausted within the given contacts.

## Make the two conditions affect a fixed place

Use Δ and h at the end of propagation for the following formulas. The examiner supplies the contacts identically on every film. Each intermediate contact uses the actual preceding pulses. All unmentioned sites are low.

1. Force AR. Then permit the visuals with all helpers except A and R forced high. The drive \(2/3+2\Delta/D-h_A\) selects all the non-A sites since \(h_A\le1/2\) there. Together with six helpers the resulting group P has D−3 members. Each of its pairs gains \(1/(D-4)\).
2. Permit the visuals alone. For an A site the drive is \(-5/3+r/2+1-3/D\), with r its number of non-A neighbours. This is positive exactly at r=2. A non-A site has drive at most \(-5/3+1+(\Delta+1)(1-4/D)-1-h_B\). For a gap Δ=0, for a regular visitor Δ=1 with \(h_B\ge1/3\), for a seed Δ=2 with \(h_B\ge4/3\). In all three cases this bound is negative. Thus both A sites pulse or neither does. Give Y intermediate and Z high. This records N on YZ.
3. Force ABZ. Permit the visuals alone. For a non-A site the drive is \(1/3+3(\Delta+1)/D-h_A-h_B-2/(D-4)\). A gap has positive drive. For a regular visitor the bound is \(-1/3+6/D-2/(D-4)<0\) for D≥12, and a seed also stays quiet. An A site has drive at most \(1/3+6/D-1<0\). The responding set is precisely the gap. Give Y intermediate and W high. This records G on YW. At both registrations Y sees visual links of at most \(1+1/(D-4)\), below its mean of at least two. It therefore responds exactly to a nonempty set.
4. Clear. Force W alone. Give Y intermediate and F high. The drive at Y is
\[
(1+N+G)/D-1/(D-4)-G.
\]
The 1 comes from P. At G=1 the drive is negative. At G=0 the drive is negative when N=0 and positive when N=1. The YF link therefore gains an extra unit exactly on agreement.

The two responses depend on a whole-ring contact and on a supplied comparison with neighbours. Measuring the duration of propagation cannot be taken for sensing a boundary. This is a construction to establish an automatic use under explicit provisions.
