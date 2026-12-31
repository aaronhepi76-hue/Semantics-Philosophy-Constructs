# An earlier colour can affect a later place

31 December 2026 · Proposed mechanism before trials. [Distinctions](scope.md) · [Radius of the needed information](radius.md) · [Ordinary rule](../../experiments/return-order/evidence/field.py)

## The claim

Give each early position that is lit one of two colours. The next picture supplies brightness only. The colours are independently variable. Had we changed an earlier colour while keeping both sets of occupied places fixed, which later places would have responded differently?

The conjecture is that there is one preparation and schedule by role for each ring size under which each later position responds to exactly the colours still possible there. Both colours can arrive if the pictures admit either source. Even if they agree, we can test either earlier contact through separate colour changes. All positions operate together. This is a claim about effects under a supplied law of motion. Nobody knows on the basis of the pictures alone whether two moving things were present or stationary lamps changed.

## Which possibilities have to be kept?

A potential connection e joins an earlier position i and a later position j one step away. Each e has two competitors. One of them uses the same earlier position, the other the same later position. Write \(e\sim f\) for competition. The designer supplies this **potential** neighbourhood. A site need not traverse a path, count the lights or choose a heading.

Imagine first the following two sets, just for explaining the rule. Initially block every connection with an unoccupied end. Call the resulting set \(B_0\). Repeatedly form

\[
 F_r=\{e\notin B_{r-1}: f\in B_{r-1}\ \text{for some }f\sim e\},\qquad
 B_r=B_{r-1}\cup\{e:f\in F_r\ \text{for some }f\sim e\}.
\]

An available step in F is the only remaining one at an end. It is compulsory since the end is occupied and the film legal. Every competitor can then be blocked. Inductively no compulsory step is ever blocked and no possible step is lost.

An occupied path of 2h vertices has \(2h-1\) candidate steps in order. The first and last are compulsory. Blocking their competitors leaves the middle to obey the same argument. After r rounds all even-numbered steps within 2r steps of either end are blocked. The odd ones are exactly the possible steps. The last required block occurs in round \(\lfloor h/2\rfloor\), or initially for h=1. On a full cycle no step is blocked. Each remains possible in one of the two coverings. This does not give permission to combine arbitrary steps from different coverings.

Let \(m=n\) on odd rings and \(m=n/2\) on even rings. The longest incomplete path has at most \(2m-2\) vertices. Use \(R=\lfloor(m-1)/2\rfloor\) rounds regardless of the pictures. This limit is attained by a single occupied path of length \(2m-2\) vertices. Extra rounds on legal films should preserve the same two sets while the actual strengths continue changing.

## Implementing both sets in an ordinary changing field

Use two colour sites \(S_{ic}\) per earlier position, one later input \(X_j\) per position, two sites \(B_e,F_e\) per candidate step, two delivery sites \(D_{ec}\) per step and two receiving sites \(Y_{jc}\) per later position. There are 2n candidate steps. Five further sites are called g, h, a, t and L. Thus the total is \(13n+5\). The capital letters distinguish the roles we prepared. In particular the two times, colour channels, geometry and available paths are grants. No pulse from a later test is needed to tell the field which colour to deliver.

Every site has the same update as before. Let d be the number of other sites. A high contact forces a pulse, low forces silence, intermediate permits a pulse precisely when
\[
 \sum_{\ell\in P}(W_{j\ell}+r_j/d-g_{j\ell})>0.
\]
Here P contains the sites other than j that just pulsed, r is the total gain in j's row and g with indices is the gain on a connection. A group of size b≥2 adds \(1/(b-1)\) per shared connection, gaining one per row. An isolated pulse gains nothing. W is the initial row mean minus the initial connection strength. Every occurrence of a sign test is the same operation.

Give the following symmetric W. All unspecified offsets between active roles are zero.

| Connection | Offset |
| --- | --- |
| \(B_{ij}\) to a | 2 |
| \(B_{ij}\) to each \(S_{ic}\) and to \(X_j\) | −1 |
| \(F_e\) to \(B_e\) | −2 |
| \(F_e\) to \(B_f\) where \(e\sim f\) | 1 |
| \(D_{ij,c}\) to \(S_{ic}\) | 1 |
| \(D_{ij,c}\) to \(B_{ij}\) | −1 |
| \(Y_{jc}\) to \(D_{ij,c}\) | 1 |

Balance each active row's sum of offsets at the never stimulated site L. Take starting strengths \(K-W\), zero on the diagonal, with K larger than every absolute offset plus R+2. The initial strengths are nonnegative and symmetric. The mean at L is irrelevant to participation. The same table may be prepared by one pair firing at a time since every strength is an integer if K is. Begin with no pulses. The preparation is ours.

## A fixed series of contacts

At each visit everything unmentioned is low. The same instructions apply to every position and candidate step in a given role. An instruction to allow means intermediate, with the ordinary test above.

| Visit | Forced | Allowed |
| --- | --- | --- |
| First picture | g and the appropriate S for every lit place | None |
| Separate | t | None |
| Second picture | a and the X at occupied later positions | All S |
| First blocks | g | All B |
| First half of each round | h | All F |
| Second half of each round | g | All B |
| Separate | t | None |
| Read together | None | All B and S |
| Deliver | None | All D |
| Receive | None | All Y |

Only the two round rows repeat, R times. The late separating visit can be preceded by a complete clearing of the pulses without changing the account. Occupancy or colour is never resupplied after its own picture.

### The earlier contribution

At the second picture a site S has input from t alone. Its link to t has no gain. Its row gained one at the first picture if and only if it fired with g then. Thus the old colour returns exactly at the corresponding S. This is a supplied time for recall, with the value determined by the previous activity. Each B is new at the first blocking visit. Its drive is two minus the number of occupied ends of its potential connection, \(2-\#\{\text{occupied ends}\}\). The two S possibilities contribute at most once. Only a missing end makes B fire. Every firing B gains a row unit because g is present.

### Why the changes keep working

B and F never fire together. Moreover F is never active with g and B is never active with h. All relevant intergroup gains are therefore zero on the round visits. For a fresh F, the drive is the number of blocked competitors less twice the indicator that its own B fired. Thus F records exactly the compulsory case. An F that previously fired still has an available step, and its positive row increase cannot prevent it firing again.

At a fresh B, the drive from F is the number of compulsory competitors less twice the indicator for its own F. If its own F is active, no competitor is compulsory. If its own F is absent, only activity at a competitor can give it the first positive drive. A previously active B cannot have its own F active. It receives at least h and has a strictly positive contribution from its earlier row gain. Thus every B that once fired continues on the allotted visits. The recurrence in the first argument is an exact consequence. It does not depend on making the initial offsets grow with the duration to dominate later gains.

### Use after a common interruption

At the read, t alone makes each B or S with a positive row gain pulse. Neither kind of site ever fired with t. All others in those roles have zero input. The S pulses carry the original colours and the B pulses mark blocked possibilities. No X or F is consulted now. A fresh D receives one from its earlier colour and loses one if its B is present. It fires exactly for an available step carrying that colour. A fresh Y receives a positive input just when at least one of its D sites is active.

This gives a use of an earlier mark. The rule grants a site for each candidate path and a fixed route for testing its effect. Which paths are blocked by other paths is determined during the activity. A late computation with the original pictures could give exactly the same results. A shared direction per occupied path also suffices as a mathematical description of all its steps. The claim about use therefore calls for [interventions](tests.md).
