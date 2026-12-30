# How far does the dependence on several contacts go?

30 December 2026 · A new proposed bound after the [first hand comparison](additional.md) and its small trial. Review before the new tests.

## 1. What the report will contain

Fix a finite field, a fixed marked light in an earlier image and one new exposure. Each fresh contact is bright or dark at a given in-field place. Omission is allowed at any place. Every previously legal movement case H permits any subset of the compatible paths at its k(H)≥1 supplied velocities. The marked path is a possible contribution. Its position at a specified time determines where the independent mark may go. Count even an outside destination separately if desired. A report is the set of possible destinations after combining the cases, plus viability. It does not name the cases. This is a mathematical question about information availability.

For a particular destination u, use only cases permitting u before the new exposure. Define B(u) as the **sum of the sizes of those velocity sets**, counting a velocity separately in each case offering it. For viability use every earlier viable case. Repeated cases may be removed. The bound is on contacts, not on the number of different tests.

**Proposed bound.** If u has been lost on any fresh pattern, some subset of that pattern of size at most B(u) already rules u out. This includes the empty subset for an initially unavailable u. Thus loss can be determined from the single final outputs retained for all fresh patterns of at most this size. With the corresponding bound the same holds for conflict. This gives an upper bound only. It need not be a sensible implementation. Keeping the cases separate can require much smaller tests, and there may be a much simpler decoder.

In one case a new positive may be impossible. That costs one contact. Otherwise a previous light can lose all suppliers to darkness. At most k(H) sites already remove them all. Finally, a case may survive with every possible marked path to u blocked. At most k(H) sites suffice for that loss, since there is just one ray per velocity through the old marked point. When none of these obstacles occurs, the union of a surviving witness for each light and one path to u is allowed. Take the union of a loss witness for every relevant case. Restoring more contacts cannot bring back a lost possibility. For viability omit the marked-path step.

An inclusion-minimal set of size B for one recording alone would not refute a better **decoder** of the answers to smaller tests across different recordings. Seek two preparations that agree on **every** such answer and disagree at the bound.

## 2. A small candidate with ordinary one-site movements

Give a camera two columns and three rows. At −1 it sees one of the following two images. At 0 a letter d denotes a dark measurement. A dot means no measurement.

```text
Earlier A   Earlier B    Later contact
    11          11            d·
    01          01            ·d
    01          11            dd
```

The upper right site q is the source of the mark. Let S be rest, R right, J down-right, K down-left. Permit the four cases SR, SJ, KR, KJ with unused velocities allowed. No movement actually used by a path changes during the movie. The camera is open. No future sample or mark value is accessible at preparation.

Both K cases can always satisfy every fresh pattern. Any earlier left site can leave to the left, any right one to the right. New lights can enter. Every nonstationary destination of q is therefore available unless directly dark. These motions include K to the visible middle left site.

In the two S cases every new position can light. All old right lights can depart. The last left light, when present, can depart under J. The only earlier requirements not guaranteed an exit are therefore as follows.

| Case | Earlier A | Earlier B |
| --- | --- | --- |
| SR | At least one light in the top row | The same, and at least one light in the bottom row |
| SJ | At least one of top left and middle right | The same |

For the stationary destination q, a difference consequently needs both bottom sites dark to destroy SR in B but keep SR in A. It needs both top left and middle right dark to destroy SJ. The upper right must remain available. These are four distinct dark contacts. The mark can move down-left in both films on the named test, but can stay only in A. Other destinations agree. Across all 3⁶ patterns expect exactly six differences, including every choice at middle left and the two choices at upper right that do not block q. No conflict should occur.

Also try **all** velocity pairs from S,R,J,K. The extra SK case is unchanged by the bottom left light. The middle right must stay or move to the bottom left, so on the displayed test SK fails. RJ permits no stationary route. The separation should survive. These grants are still special. For all nine ordinary velocities in pairs we tentatively expect the four-site test still to lose the stationary destination in B. Check separately whether a different mark route or even that route can now differ on a smaller pattern. A smaller witness under the nine-velocity grant would qualify that extension only. Inspect results for outside destinations separately from those for visible ones.

Failure under the four written cases of any claimed equality, or a surviving stationary path in B on the four zeros, defeats the small example. Compare the new receiver with direct generation of sets of paths on this small case. Do not assume equivalence of visibility of an outside landing, admitting a departure, and routing to a projected place.

## 3. Proposed sharp result for any number of cases, alternatives and rows

Let c≥1, k≥2, m≥1. We want c cases initially permitting the marked contribution at rest, each of k velocities. Other cases will permit only nonstationary contributions. We allow larger integer velocities and a larger finite rectangular camera. This changes the velocity grant deliberately.

Number the c cases by i=0,…,c−1 and the m places in each by a=0,…,m−1. Put L=m+c(k−1)+2, N=4(c+1)L. Use the integer square from (0,0) to (N,N) inclusive. At time −1 light the whole corner C=[N/2,N]², including the marked q=(N,N). Choose any subset of the cm additional lights

`p(i,a) = ((i+1)L, (c−i)L−a).`

All other in-frame sites are dark. Denote the chosen a at each i by Wᵢ. Sample any part of the same square at time 0. For each i and r=1,…,k−1 place

`b(i,r,a) = (N−i(k−1)−r, N−1−a).`

The vector v(i,r)=b(i,r,a)−p(i,a) is independent of a. Case i permits S together with these k−1 velocities. All components of every v exceed N/2. Each p(i,a) reaches k possible sites under its own case, itself and the k−1 b(i,r,a). These sets D(i,a) are pairwise disjoint. On moving by a velocity of **another** case, either the horizontal displacement overshoots by at least L−c(k−1) or the vertical one by at least L−m. Every moving path from C exits too. Thus the only obligations in case i that can be destroyed by the new readings are the D(i,a) for a in Wᵢ.

Every new position can light in each such case. In C the stationary path supplies it. Else at least one coordinate is below N/2, so a moving path can enter from outside. Keep the following supplemental cases as part of the fixed grant. For every distinct nonzero v above, and also for w=(−1,0), add the pair {v,u} with u=(N+1,0), using {w,u} for w. The jump u alone can take every earlier light out and bring every required light in. Each supplemental case therefore remains possible regardless of the new sample pattern. These cases keep all nonstationary mark destinations unchanged across all the earlier recordings, even if outside positions are reported individually. They also allow the visible route to q+w unless that point is dark. No supplemental case contains rest.

**Predictions.** A fresh pattern permits the mark to stay exactly if q itself is not dark and some i has no selected D(i,a) contained in the new dark set. Except by blocking q directly it takes at least ck dark readings to extinguish this permission. The output on every pattern with fewer than ck dark readings, regardless of how many lights are also sampled, is the same across the entire family. Select just one D(i,aᵢ) per i as the dark input. Since they are disjoint and avoid q and q+w, the mark loses rest exactly when (a₀,…,a_{c−1}) belongs to the Cartesian product of the Wᵢ. Every such test is legal under every recording.

This would yield **1+(2^m−1)^c** distinct complete response functions at the final output, despite the common answers below the bound. When a Wᵢ is empty the product is empty and rest is always possible unless directly blocked. Otherwise the nonempty product determines every Wᵢ by projection. One new mark, any sampled places, one exposure. An exact deterministic device without access to the earlier pictures must distinguish at least this many preparations. A table identifying the product suffices on this family. No claim about acquisition of these rules, physical processing cost, or a fixed velocity range follows.

Test geometry, disjointness, the surviving cases and the whole set of product challenges for small parameters. Include histories with empty Wᵢ. Check both a sparse dark challenge and a full observation with all remaining sites lit. Repeat after restoring one excluded site. Any new positive alone destroying a case, any compulsory earlier light in C without an exit, any collision of required sets, or any marked destination that reveals an earlier difference below the proposed bound would defeat the argument. Check the smaller unit example independently. The tests cannot verify arbitrary c,k,m. The construction is directed at the cost of discarding separate alternatives, even where retaining them is straightforward.
