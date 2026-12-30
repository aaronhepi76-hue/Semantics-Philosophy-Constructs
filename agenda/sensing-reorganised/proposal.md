# A field with one rule throughout

30 December 2026 · First derivation before running a new machine. [Question and limits](roles.md). The calculations below are known when choosing the finite comparison. They are consequences to check. An exhaustive check cannot supply evidence independent of the rule for why nature should use it.

## Mechanism

There are \(n\) identical sensory sites. A local outside intensity \(x_i\) is low (−1), intermediate (0) or strong (+1). A site emits a pulse \(y_i\) or remains at zero. Its previous pulse can affect every other site for one step. There are no self connections. Initially all pulses and all connection loads \(q_{ij}\) are zero. The load of a connection increases through joint activity. A heavily used connection contributes less to sensitivity.

In each simultaneous step compute the following for every site, using only old pulses \(p\) and loads.

\[
\bar q_i=\frac{\sum_{j\ne i}q_{ij}}{n-1},\qquad
D_i=\sum_{j\ne i}p_j(\bar q_i-q_{ij}),\qquad
y_i=\mathbf{1}\left[x_i+\frac{D_i}{1+\sum_{j\ne i}q_{ij}}>0\right].
\]

The positive and negative totals in the numerator each have magnitude bounded by the row sum. Strong always pulses and low never does. At intermediate intensity only positive net input passes. The mean subtraction and the strict threshold are supplied. They implement a comparison of previous activity against current sensitivity. No label for one particular comparison is supplied.

When \(K=\sum_i y_i\ge 2\), every active site divides one unit of load equally among the other sites active with it.

\[
q_{ij}\leftarrow q_{ij}+\frac{y_i y_j}{K-1}\quad(i\ne j).
\]

Otherwise load does not change. Then replace \(p\) by \(y\). There is no other memory, list of earlier frames, phase signal, grouping algorithm, dedicated report or fitted reader. A simultaneous population total, symmetric initially equivalent connections for every possible pair and joint activation signals are substantial equipment. The field can count simultaneous activity. A single isolated detector cannot do this. The abstract derivation uses ideal arithmetic and slow loads with no decay. The finite experiment uses bounded exact integers.

## Outside process and matched histories

An investigator connects \(g\ge2\) independent generators to disjoint groups of \(m\ge3\) sites each, \(n=mg\). This grouping is an external benchmark. Neither the identities nor \(m,g\) enter the operating equations. Each generator simultaneously lights some of its sites strongly, leaving the rest low. For one specific bit pattern with \(s\) strong sites its probability is

\[
2^{-m}\left[1-\lambda(-1)^s\right],\quad -1<\lambda<1 .
\]

Positive bias favours odd totals, negative favours even totals. This highly artificial law isolates an effect mathematically. An actual finite history will contain each complete frame in exact proportion, for rational bias. Use all combinations across groups. No row is forbidden. Any proper subset of a single group's sites has uniform marginal frequencies, since summing over a missing bit cancels the sign. In particular, the count of every joint pattern on fewer than \(m\) sites is identical across partitions and the three biases. At one time the counts cannot reveal the partition. Ordered sequences can differ. We make no claim about what an examiner with the entire list could infer. The equal-frequency guarantee concerns the completed prescribed multiset. A prefix can be informative. Timing and the grouping law were supplied.

## Prediction for any number of groups

Let \(U\) and \(V\) be the loads on same-generator and different-generator pairs after \(L\) frames. All pairs of each kind have equal loads because the complete multiset is symmetric. Frame order is immaterial for the loads because on these frames the output is forced by the strong and low contacts. The final pulse could depend on order. The next strong or low frame overwrites it.

For a single generator put \(a=1+z,\ b=1-z\). The generating polynomials for its count, its count less one when a specified site fires, and its count less two when two specified sites fire are, with the firing indicators included rather than conditioned on,

\[
A=(a^m-\lambda b^m)/2^m,\quad
B=(a^{m-1}+\lambda b^{m-1})/2^m,\quad
C=(a^{m-2}-\lambda b^{m-2})/2^m .
\]

For a coactive pair \(1/(K-1)=\int_0^1 z^{K-2}\,dz\). The same-generator pair contributes \(CA^{g-1}\) inside this integral, the other \(B^2 A^{g-2}\), before multiplying by \(L\). Thus

\[
\frac{V-U}{L}=\int_0^1 A^{g-2}(B^2-AC)\,dz
=\frac{\lambda}{4^{m-1}}\int_0^1 A^{g-2}(1-z^2)^{m-2}\,dz .
\]

The integral multiplying the bias is positive. Counts of pairwise coincidences alone could not have produced this separation. The amount shared at a coincidence depends on the rest of the field. A calculation of plain joint counts instead gives a tie. This is sensitivity to a higher-order pattern by a rule expressly sensitive to population activity. The calculation does not discover an optimal rule or show a unique mechanism.

## New use after formation

Take an arbitrary new strong or low frame. At the next step let any previously silent site \(i\) receive an intermediate intensity. Its own row is unchanged by the new frame. If \(k\) sites fired there, of which \(h\) were from its own generator, then

\[
D_i=(V-U)\left(h-\frac{m-1}{n-1}k\right).
\]

With positive bias and at most one fresh pulse per generator, \(k\le g\) and \(g(m-1)<mg-1\). So the intermediate contact passes exactly when a member of its group fired. This holds even under a uniform intermediate field with no addressed probe. With a single pulse, the other \(m-1\) members of its group fire and the rest stay quiet, including the original sender. It has no self link. With no bias, none fires. With negative bias and a nonempty set of fresh pulses, the previously silent sites respond on the opposite side of this test. The field has no test of its own reliability. If too many sites are strong the simpler one-per-group reading can fail by dilution, as the equation specifies.

For a more restrictive test let an examiner assign three distinct positions in each group as first, second and third. They have no such roles in the rule. Supply one independent fresh bit per group to the first positions, all others low. At the next step give all second positions intermediate intensity and the rest low. Then do the same for the third positions only. A third site's loads have remained unchanged since formation. Only the second pulses now enter its sum. Positive bias should transmit the original bit through both positions. With negative bias and a proper nonempty subset of first positions active, the two reversals predict a misleadingly correct final result. With all active the first reversal yields none and the second yields none. A zero input stays zero in all conditions.

In particular, a late result alone cannot distinguish a proposed assignment from a repeated wrong assignment. This test supplies the three disjoint masks, which are informed by the outside partition. It must be separated from the uniform field test and from the exhaustive test with all masks independent of the partition. The first role is a short-lived change in what an incoming contact can do. The second is an organisation observed in the field's effects before the final act. A fixed position could serve as a proxy for an individual. There is no claim that the group interpreted a signal or registered a proposition.
