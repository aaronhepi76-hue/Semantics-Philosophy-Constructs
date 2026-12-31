# One prior change to each route

31 December 2026 · Proposed field before trials · [What has to differ](scope.md) · [Why the local rule could work](range.md) · [The ordinary site](../../papers/what-one-site-can-reveal.md#the-field)

Can the same recipient be affected by its left neighbour only, its right neighbour only, both, or neither? We will give a single later pulse at a place and use the original visual sites as recipients. Eligibility and the movement law are those in the [range argument](range.md). We have already seen the picture counts and ranges on seven through eleven places. The sender may be anywhere, including a place now dark. The desired response is at the other endpoint of each incident gap with both places now lit and one movement across the gap. With no sender the response should be empty.

## Preparation

The same rule of firing and changing connections applies everywhere. Different sites have different connections and different occasions to receive intermediate stimulation. None receives the actual motion, the desired answer, a chosen pair or advance notice of the later sender.

Use seven sets of n sites and two single sites. V sees the pictures and gives the final response. U carries one visit to the next. S receives the later pulse, X repeats it. There is one E site per gap, and two sites P and J at each gap for two different comparisons. H is a common pulse, Z stays quiet. Rotation or reflection permutes corresponding sites. There are d=7n+1 other sites per row.

Write the prepared strength as \(Q_{ij}=M-W_{ij}\), symmetric, for distinct i,j. The signs below describe offsets. A negative offset means a **larger** positive strength. Set all unlisted offsets to zero. Gap e has two endpoint positions. Use the weights w and lower and upper cutoffs l,u in one of these two ways.

* For up to K lights on n≥2K−1 places use the [local weights](range.md) around each gap, l=K and u=3K−3.
* On an odd ring, for any number of lights, use the two colours there, +1 and −1, l=0 and u=2. This reaches across the ring.

Let \(G=1+2\sum_j |w_j|\), where j runs over **places**, and \(I_e(j)\) be 1 for an endpoint, otherwise 0.

| Pair | W |
| --- | --- |
| \(U_i,V_j\) and \(X_i,S_j\) | 1 when i=j, 0 otherwise |
| \(P_e,U_j\) and \(J_e,U_j\) | \(w_j\) about e |
| \(P_e,V_j\) and \(J_e,V_j\) | \(w_j+G I_e(j)\) |
| \(P_e,H\) and \(J_e,H\) | respectively \(-2G-l\) and \(-2G-u\) |
| \(E_e,P_f\) and \(E_e,J_f\) | respectively −1 and +1 when e=f, 0 otherwise |
| \(E_e,S_j\) | \(I_e(j)-1\) |
| \(E_e,V_j\) | \(I_e(j)\) |
| \(X_i,V_j\) | −3 when i=j, 0 otherwise |

For sites i other than Z, put \(\eta_i=1\) at E, −2 at V, zero elsewhere. Choose \(Q_{iZ}=M+\eta_i+\sum_{j\ne i,Z} W_{ij}\), so the prepared row total is \(dM+\eta_i\). Take M large enough that all strengths are positive integers, for instance three plus the greatest sum of absolute offsets in any row before adding Z. Every such table is obtainable from blank by repeatedly forcing just the two ends of each pair as often as its specified strength, then clearing the pulses. No claim of economical preparation or learning is involved. A previously unused site responds to a set of active other sites by adding the indicated offsets and the row correction \(\eta_i/d\) once per arrival.

## Ordinary sequence

Unlisted sites have low input. A forced set receives high input. Everyone in an intermediate set receives the same intermediate intensity. The current pulse set is determined before any strengths change during a visit.

| Visit | Forced | Intermediate | Predicted result in the intermediate set |
| --- | --- | --- | --- |
| 1 | V at the first picture | — | — |
| 2 | V at the second picture and H | U | The first picture |
| 3 | H | P, J | The two comparisons at every gap |
| 4 | all S | E | The gaps that **will be closed** |
| 5 | nothing | — | No pulses. Select the later sender only after this point. |
| 6 | one S or none | — | — |
| 7 | nothing | E, X | The open gaps incident on the sender, and a copy of its position |
| 8 | nothing | V | The corresponding neighbouring recipients |

At visit 3 the two drives for e are
\[
T_e-G(2-B_i-B_{i+1})-l,\qquad T_e-G(2-B_i-B_{i+1})-u.
\]
T adds the two visits with identical spatial weights. Only the check that both places are lit **now** favours the second visit. When a place is missing, even the largest possible T cannot overcome G. With both present, P alone pulses exactly for one crossing. This calculation sets no direction for an individual light.

Let t be the number of active P and J sites together. The drive at E on visit 4 is \((1+t)/d-P_e+J_e\). The fraction is strictly between zero and one. Thus E fires unless P alone fired at its gap. If b of the E sites fire, each of them gains \(a=1/(n+b-1)\) on every link to S. The open ones gain nothing. This change of the table happens before any sender is selected.

At visit 7, with sender s, the drive at E is

\[
I_e(s)-1+(1+c_e)/d-c_e a,
\]

where \(c_e=1\) for a gap closed at visit 4 and 0 otherwise. Since \(2/d<1/(2n-1)\le a\), the drive is positive exactly on open incident gaps. X copies the sender. With no sender there is no drive.

At visit 8 write r for the number of incoming pulses, at most three. Let \(v_j\le2\) count the visual site's earlier visits with company. Those visits changed its total without changing its entries to E or X. Its drive is the number of arriving incident gaps, less three if j was the sender, plus \(r(v_j-2)/d\). One incident gap suffices for a different recipient. The sender cannot respond. Without an incoming gap a different recipient cannot respond, even when the correction vanishes. Equality means silence.

The prepared layout computes a fixed function of the film. The material changes on visit 4 should decide which later signals can get through. We must still test this account against alternatives. For instance a recipient could retain both pictures and calculate the same effect after the source is given.
