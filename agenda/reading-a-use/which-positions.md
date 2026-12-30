# Why four positions, and which transfers do they establish?

30 December 2026 · Argument before trials. [First proposal](transfer.md) · [Limit of a single interception](limits.md) · [The later recipient](third-site.md)

Use the ordinary field with n sites, d=n−1 and `D_i(F) = |F| T_i − d sum_{j in F} Q_ij` for a subset F of neighbours of i. On intermediate contact i fires when D is strictly positive. Its own previous pulse has no effect on that test. For now allow the investigator to record designated responses of B during a fixed finite contact sequence. Its length and contacts do not depend on past history.

## Which response has to change?

Require that on every history the designated record determine x, the sign bit at A on X. Also require that withholding an actual pulse of A at the immediately following designated B response change **that response** at least once on every history. Different positions can supply the effect on different histories. At each designated position the set of B's other sending neighbours is prescribed, independently of the history. No restriction on how A's pulse is produced is needed for the lower bound. The four positions in the first proposal satisfy both demands.

Under these conditions four is the least possible. The argument counts designated positions, not steps, and uses no limit on the length of the earlier history. It does not price the apparatus or attribute a decoder to B.

## Why even the complete cycles need all four

Let B=X=S. Choose m≥2 recipients including A. For the first mR cycles offer each recipient one activity each cycle. Let every recipient other than A receive on all those cycles. In the first family A receives on just the first (m−2)R cycles. In the second it receives on all mR. On a last cycle let A receive x, the others nothing, and offer no activities. Stop before restoration. Thus all four histories share the same opportunity schedule. They have zero or one use left at A.

The [single-neighbour formula](limits.md#why-one-fixed-response-cannot-do-both-jobs) gives the following numbers at S, with h=1+1/m.

| Family | On A | On each other recipient |
| --- | ---: | ---: |
| First | mR−h | −(m+2)R−h |
| Second | −mR−h | −mR−h |

Consider the other neighbours of S apart from A. They comprise C and the other recipients. A nonempty subset excluding C includes a negative contribution of at least mR in magnitude. Even including A with it leaves a negative sum with margin at least 2R. For a proper subset including C, take its complement among all neighbours. This shows that its contribution with or without A is strictly positive. Such large margins survive any fixed insertion for large enough R, since each contact changes one single-neighbour numerator by at most m. The empty input and input from every neighbour always tie.

In the first family a designated position can therefore vary within the family only if no other neighbour sends. In the second family it can vary only if every other neighbour sends. The other responses within each family have fixed values, even if A's pulse depended on earlier events. In either family one potentially varying position would force A to send there on **both** histories to satisfy the actual-effect requirement. Its intact responses would agree, defeating the distinction. Two positions of each kind are required. The two kinds are disjoint.

## Any reachable history and any choice of sites

For the claim covering arbitrary field histories, including three sites, use a related pair of families. At B demand singleton numerators

* σdR at A with σ either +1 or −1,
* 2dR at each of d−2 other sites,
* −(2(d−2)+σ)dR at the remaining site J.

They sum to zero. If the desired number at i is uᵢ, force Bi exactly `3R − uᵢ/d` times from blank. This yields T_B=3dR and all these numbers. For X=B one can give the remaining A links zero weight, or increase one of them beyond (d−1)Q_AB. For X distinct from B use zero or a sufficiently large weight on AX. Either way the two x values occur at identical B rows within each family.

A nonempty proper subset of B's other neighbours excluding J is now positive with or without A. A proper subset including J is negative, by complementation. The two margins grow without bound. The same counting argument applies. For n=3 there are no such intermediate subsets, and the argument on the empty and full sets of other neighbours applies directly.

The lower bound does not cover a system where other pulses before each read can themselves depend on the history. It also does not cover an earlier unrecorded interception that temporarily changes a connection and only later changes the designated response.

## Changing a whole series at the same receiving site

In the first construction replace the locally arriving bits from A at B by t₁,t₂,t₃,t₄. Keep the real firings, their increases and all other deliveries. Write [P] for one when P is true and zero otherwise. The four new responses are

`((1−t₁)[y+1−x<0], (1−t₂)[w<0], t₃[w+e>0], t₄[w+e+f>0]).`

The ordinary series from A is `(x,1−x,1−x,x)`. Substituting its opposite always yields a **nonempty** record for the opposite answer. For x=1 the alternative first and third reads cannot both be silent, since w+e>y. For x=0 use the second and fourth. This change requires adding some arrivals at B as well as withholding others. It is an investigator's intervention.

Does that always reproduce the **exact** B record from a history with the opposite bit but the same y? It can miss the first position when x=1 and −1≤y<0. The conditional first group was still physically active. Example with two recipients, X=B=S and c=e=f=1. Deliver to both or just to the other recipient and let only the other succeed. Both have y=−½. The intact records are 0001 and 0010. Changing only the arriving series on the first yields 1010, which differs from 0010 although both indicate zero. The [new arrangement](third-site.md) removes even this difference for the complete cycles.
