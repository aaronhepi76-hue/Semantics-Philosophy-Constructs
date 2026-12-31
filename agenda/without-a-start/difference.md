# Two different mistakes about a small contribution

31 December 2026 · Before trials of [the integer rule](levels.md). These are consequences to challenge.

## If the small contribution is removed

On the two touching unit squares, one crossing links the earlier point P = (0,0) to the later Q' = (1,0). The squares are x = −1,0 and y = 0,1 on the left, and x = 1,2 and y = −1,0 on the right. Even parity is early. Four lights per picture move. All eight perimeter steps are possible. The crossing is impossible. Use the original constants from the common size and degree bounds. Replace X by \(\max(0,Ry)\). Keep the threshold unchanged.

A reference state for this changed rule has scaled values zero at both points like P on the left, −1/2 at both other left points, zero at both points like Q' on the right and +1/2 at both other right points. Here “like” means of the same time role. Each perimeter step has contribution 1/2, the crossing zero. The row totals are exact. No change would occur at this reference state.

Starting from zero, the actual changed rule can never get farther than 1/2 in any coordinate from this reference state. To see this, let a point's current difference from the reference be d and each neighbour's difference be \(d_j\). The difference in the step contributions equals a slope in [0,1] times the difference between the two endpoint deviations in the prescribed order. Thus before truncation the next discrepancy of that point would be
\[
 d+\frac1{2D}\sum_j \lambda_j(d_j-d),\qquad 0\le\lambda_j\le1.
\]
This lies between the current minimum and maximum deviations. Truncation towards zero leaves the point somewhere between this new value and its old one. The same bound therefore holds on every round. In particular the difference across the crossing always stays at least −1 in scaled units. It never reaches the prescribed closed-gate threshold. A balanced calculation need not settle the desired distinction if we remove the weak contribution. This does not rule out another test of permission with other internal operations.

## If the gate insists on a positive difference

Take a central early point u, a central late point v, four additional early points \(a_i\) and four additional late points \(b_i\). Give the central step uv and the twelve links \(u b_i,a_i v,a_i b_i\). This is an abstract graph of maximum degree five. Every step is possible. There are five movements, one with uv and four sending u and the corresponding a to the opposite destinations.

Run the full rule. Symmetry from zero, including truncation towards zero, keeps the scaled values at u, v, each a and each b respectively equal to \(z,-z,w,-w\). At rest every individual row sum is within \(\delta=2D/Q\) of one. Thus
\[
 f(z+w)\le(1+\delta)/4,\qquad f(2w)\ge 1-\delta-(1+\delta)/4.
\]
For K≥5, D≥5 this means \(z+w<0.26\) and \(2w>0.72\). The second implication uses \(f(0.72)=0.72\) and monotonicity. Consequently z is negative. The central step has a negative difference even at rest. Insisting on a positive difference would exclude a possible movement. Opening every positive difference may give enough steps for a single movement without revealing the other ones.

## A short test of the timing

In the original rule the first difference on every step is zero. Thus even the direct crossing on two rectangles or two squares is initially enabled. Looking only at the first picture, or excusing the procedure from the stated number of opportunities to change, would not test the asserted time bound. We can still measure the first time a wrong gate has the correct value and the **last** time it changes before rest. Those times might differ. No monotonicity of permissions is assumed. The firing of the ordinary changing [receiver on a second use](../../reports/moving-square/README.md#a-second-reading-can-be-about-something-else) has different conditions from these integer readouts.
