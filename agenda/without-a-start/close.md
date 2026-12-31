# Can an exclusion be used at once?

31 December 2026 · Stronger proposal before trials. [First construction](levels.md) · [Conditions](scope.md)

We initially aimed to open precisely the usable steps at a fixed late read. There is a stronger claim. **No step that is usable in any complete movement is ever excluded, even transiently.** A variant can close steps permanently and omit their subsequent contributions while preserving the same final result. This does not license an early positive assertion for a surviving step.

## A shorter argument for the first rule

Take the quantity V in the [integer construction](levels.md). At every time it is at most K. Fix any possible step e and any complete movement containing e in the proof. On that movement each term \(F(s)-s\) is at least −1/2. Every step off the movement contributes a nonnegative term \(F(s)\). Consequently if \(s_e\le0\),
\[
  -s_e-(K-1)/2\le V\le K,\qquad s_e>-3K/2.
\]
The same conclusion is automatic for positive differences. This holds **before every read**. It does not require the row sums to be close. It makes the argument about the positive movement at rest in the first proof optional. It is also possible to remove the step at the time of a nonpositive gate decision, since deleting its nonnegative F term cannot increase V. We will use that fact to simplify the mechanism.

## A permanent version with a simpler contribution

Use exactly the [same grants](scope.md), with K bounding each time role, and D bounding degree, \(1\le D\le K\). Use a **new** set of integer constants for this version,
\[
 M=KD,\qquad Q=8M^2,\qquad c=4M,\qquad T=2KQ^2/D.
\]
Each point starts with p = 0 and each step open. On each round every point broadcasts p. Each still open step uv forms \(y=p_u-p_v\), early first.

* If \(y\le-KQ\), close the step permanently.
* Let each remaining step report \(X=\max(c,y)\) to both ends. Each closed step sends zero.
* At a point add all the X reports. At an early point take Q minus that sum. At a late point take that sum minus Q. Divide the result by \(2D\), drop any fractional part towards zero, and add this signed change to p. All points change together.

The gate is what remains open. No test of all the steps is made during these operations. Each open step continues to make at least a small contribution. A different step may be changing even while its own number is stationary. Every site is given the same number T of rounds. The permission of a step can only change once. There is one extra retained bit per step in this version. There is no input specifying a complete movement, an origin, a group to consider or a critical route. The incidence of each step at its ends is provided.

## Proof of safety and completion

Let \(z_v=p_v/Q,\ s=z_u-z_v,\ \alpha=c/Q=1/(2M)\). While a step remains open its scaled report is \(f(s)=\max(\alpha,s)\). Extend f to the left of −K by joining linearly from 0 at −K−1 to \(\alpha\) at −K. Use zero still farther left. This extension belongs to the proof. A closed step never sends it. The slopes are between zero and one. Take \(F(s)=\int_{-K-1}^s f(t)\,dt\).

Use
\[
 V=\sum_{\text{live }uv}F(z_u-z_v)-\sum_{\rm early}z_u+\sum_{\rm late}z_v
\]
immediately before or after a round's closures. Initially \(V\le M\alpha(K+1/2)=K/2+1/4\). Assume no usable step has been lost so far. For any originally possible step, take a complete movement containing that step. All its steps are still present by the induction hypothesis. Again \(F\ge0\), \(F(s)-s\ge-1/2\), so along this movement
\[
 -s_e\le V+(K-1)/2\le K-1/4.
\]
Thus no possible step can be closed. This proves safety even if every qualifying step is closed together. Deletion subtracts only nonnegative terms from V, and does not change the vertex sums.

For the changes of p after closing, let g be the incident sum of scaled contributions minus one on the early side, and the opposite on the late side. With \(h=\Delta p/Q\) exactly the [same elementary bound](levels.md#why-changes-must-stop) gives
\[
 \Delta V\le\sum_v g_vh_v+\tfrac12\sum_{\rm live}(h_u-h_v)^2\le-D\sum_v h_v^2.
\]
The extension of f ensures this inequality even for a step whose new difference falls below the threshold during this update, before deletion next round. Thus the induction on the upper bound holds throughout. Any complete movement gives the lower bound of −K/2. Summing,
\[
 \sum_{\rm rounds,v}(\Delta p_v)^2\le (K+1/4)Q^2/D<T.
\]
The very first round with no change to any p, even if it closed a step before that update, has reached a state which repeats. Closures were computed on the unchanged numbers and the remaining steps still have the same differences. This round occurs by T. The same argument bounds each integer by T in absolute value. Temporary sums use at most \(D\max(4M,2T)\). With the constants above, the necessary bits grow logarithmically in K per register.

At rest each row's absolute scaled discrepancy is strictly less than \(2D/Q\) by truncation. The sum over both time roles is strictly less than \(4KD/Q=\alpha\). If an impossible step survives, take the [reserving group](levels.md#why-the-gate-is-exact) of early points in the original graph excluding the source but needing its destination. All live contributions out of this group still go to its original destinations. Those destinations receive the entire amount plus at least the contribution of the impossible step. It is at least \(\alpha\). That contradicts the strict discrepancy bound. Thus **every impossible step has closed**. Dark films are vacuous.

## What the proof does not supply

The common read bound is very conservative. Seeing no local change on one round need not be enough. If a step closes, its exclusion is safe under the assumptions. If it stays open early, one cannot yet conclude that some movement uses it. The step need not carry either proposition as a judgment. The calendar of the calculation belongs to the designer.

The fixed number of contacts, tolerance, positive minimum, exact arithmetic, all-to-all coincidence at one local meeting and exclusion threshold are provided. Keeping the pictures stable during the calculation matters. No claim is made about a step that is once again allowed after externally replacing one of the two pictures, or a position that can be left vacant. In particular permanence within one calculation is different from carrying a prohibition across later films. The two examples about [unbounded waiting](time.md) remain relevant.
