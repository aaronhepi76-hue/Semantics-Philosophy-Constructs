# One number at each place

31 December 2026 · Proposed general answer before trials. [Question](question.md) · [Restrictions](scope.md)

## Conjecture

On any finite legal two-time graph of the stated kind, **one retained integer per occupied place suffices**, with a uniform schedule, local arithmetic and a gate on each step. This integer is bounded by a polynomial in a supplied upper bound on size. It is unnecessary to send a separate signal indexed by every possible start, to recognise a particular return or to choose a complete movement before admitting earlier contributions individually.

Keep colour out of the gate formation entirely. A root, a direction of travel and a positional or unique identifier are absent from the rule. The two time roles and the fact of meeting are given. The numbers could distinguish some points in some films. The claim concerns what must be supplied and which comparisons must be made.

## Rule

Each place expects contributions of its incident steps to sum to one unit. A place receiving less changes its number so that its contributions tend to increase. A place receiving more changes it the other way. Adjustments at the two ends can oppose one another. Give each step a small remaining contribution even after its earlier number falls below its later one. A link dispensable in one movement might be needed in a different one.

Let K ≥ 1 bound the number of points **at each time**. Let D ≥ 1 bound the degree, taking D = K if needed. Assume D ≤ K. Put

\[
 M=KD,\quad R=8KM,\quad Q=16KDM,\quad T=2KQ^2/D.
\]

M bounds the number of steps. R, Q and T are integer constants shared by all films in this class. The large time bound is a guarantee. It is not a prediction of how many changes will occur.

Start with a number \(p_v=0\) at each place. Do T rounds. On each round a point sends the same p to **all** of its steps. A step from early u to late v reports the same nonnegative integer X to both ends.

\[
 y=p_u-p_v,\qquad X=\max(0,Ry,y+4KQ).
\]

Each point sums the X reports it receives with multiplicity. At an early point put \(w_v=RQ-\sum X\). At a late point put \(w_v=\sum X-RQ\). Update all points together by

\[
 p_v\gets p_v+\operatorname{trunc}\left(\frac{w_v}{2DR}\right).
\]

Truncate towards zero, including negative values. Each application uses the old numbers throughout. At the end, broadcast once more. Enable the step if \(2y>-3KQ\). Only then let the colours contribute across enabled steps. Running the rule requires integer operations only. No global discrepancy, passage history, complete movement or matching solver is used.

## Why changes must stop

The following device belongs to the proof. The apparatus has no reward, request to improve its state or access to the quantity below. Use scaled numbers \(z_v=p_v/Q\), \(s=z_u-z_v\) and
\[
 f(s)=X/(RQ)=\max(0,s,(s+4K)/R).
\]
This function increases weakly, with every slope between zero and one. It is zero below −4K and \(f(0)=1/(2M)\). Write \(F(s)=\int_{-4K}^s f(a)\,da\). This is zero also for s below −4K. For any change h, positive or negative,
\[
 F(s+h)\le F(s)+f(s)h+h^2/2
\]
by the bound on changes of f. Define
\[
 V(z)=\sum_{uv} F(z_u-z_v)-\sum_{\rm early}z_u+\sum_{\rm late}z_v.
\]

Initially each of at most M terms is the area of a triangle of base 4K and height \(1/(2M)\), so \(V(0)\le K\). Use one complete movement in this proof, available by the legal-film assumption. The last two sums subtract exactly the sum of s over that movement. Since F is nonnegative and \(F(s)\ge s^2/2\) for positive s, \(F(s)-s\ge -1/2\). Hence \(V(z)\ge-K/2\) at every time.

Let \(g_v=-w_v/(RQ)\). It is the incident sum of f minus one at an early point and the opposite at a late point. Write \(h_v=\Delta p_v/Q\) for the actual scaled change. Truncation gives \(g_vh_v\le -2D h_v^2\). A zero update satisfies this too. The bound on F gives

\[
 \Delta V\le\sum_v g_vh_v+\tfrac12\sum_{uv}(h_u-h_v)^2
 \le -D\sum_v h_v^2 .
\]

The second inequality uses \((h_u-h_v)^2\le 2(h_u^2+h_v^2)\) and at most D incident steps. Therefore
\[
 \sum_{\text{rounds},v}(\Delta p_v)^2\le 3KQ^2/(2D)<T.
\]

Every changing round contributes at least one in this last sum. As soon as one round makes no change the deterministic rule repeats the same numbers forever. A common time T is sufficient. Also the absolute value of each integer increment is at most its square. No retained p can reach absolute value T. A temporary difference uses less than 2T in absolute value. X is bounded by \(\max(2RT,2T+4KQ)\), with D times this bound for the sums. These constants, a clock up to T and every intermediate signed arithmetic value need only \(O(\log(K+1))\) bits per register. This is a sufficiency claim.

## Why the gate is exact

At rest each absolute discrepancy \(|g_v|\) is less than \(2D/Q\), so
\[
 \rho=\sum_v |g_v| < 4KD/Q=1/(4M).
\]
The following difference is decisive.

**An impossible step.** If an early u cannot use a late v, some set S of early points excluding u reaches exactly its own number of destinations, including v. To see this, delete u and v. A failure of complete assignment gives a deficient set of the surviving early points by Hall's marriage theorem. Restoring v can increase its neighbour count by at most one and the original graph is feasible. Thus the original group is tight and includes v among its reachable places. See also the [direct closure proof](../../reports/count-together/reservation.md). All contributions out of S go to those places. The sum received by those places minus the sum sent by S is at most \(\rho\), since the two groups have equal size. It includes the nonnegative contribution of the disputed step. Consequently
\[
 (s+4K)/R\le f(s)\le\rho<1/(4M),
 \qquad s<-2K.
\]

**A possible step.** First consider only steps with s strictly positive. These contain at least one complete movement. Otherwise some early set A has fewer than \(|A|\) neighbours along the positive steps. These neighbours can receive at most their number plus their own total absolute error. All remaining nonpositive steps together contribute at most \(M f(0)=1/2\). A itself sends at least its size minus its own total error. These bounds are incompatible because \(\rho+1/2<1\). This proves the existence of a positive movement by Hall's theorem.

In any complete movement the sum of s is the sum of early z minus the sum of late z. It is therefore **the same** for every complete movement. On a nonempty film it is positive by the preceding argument. Every individual s is at most \(f(s)\le 1+\rho\), since that contribution belongs to a whole row of nonnegative terms. In a complete movement using a particular possible step, all the other steps together have sum at most \((K-1)(1+\rho)<K\). The step in question must satisfy
\[
 s>-K.
\]
The empty film has no step to test. The announced threshold \(s>-3K/2\) strictly separates the two cases. No claim of a uniquely identified source or of an actual joint movement follows.

## Why this proposal needs adversaries

The difficult part is the individual availability of a step even when one feasible balanced collection could give it zero. A rule using \(X=\max(0,Ry)\) alone could settle on such a collection. The weak contribution below zero is a provision. Look for a film on which its removal changes a final permission. Conversely test whether ignoring repeated identical X reports erases an exclusion. Compare two films that have exactly the same local calculation forever but differ about returns or joint uses. Give the recipient no sign of the true membership of a step. These challenges separate a consequence of the law from a particular implementation of it.
