# How quickly could a change in light matter elsewhere?

31 December 2026 · Proposal and construction derived before trials. [Question](question.md) · [What one copy already does](scope.md)

## The proposed field

Use one [four-site Ada](../../reports/ada-parts/README.md) per pixel. Call her four sites N, E, S and W in clockwise order. Each looks s pixels in its direction, with s a positive integer. Use a common grid and clock, no wraparound, darkness beyond the image and no input wire from beyond the field. Each optical reading is low, intermediate or high. Low forces silence. High forces a pulse. On an intermediate reading a site fires if the old internal rule gives a positive drive **or** it receives a pulse from the adjoining Ada facing it. For example, E here can receive W from the Ada one pixel east. Each wire carries the preceding tick's pulse. All outputs form before any writes. This wire rule is new and supplied. The uncoupled field has exactly the earlier internal rule.

For a site with m other sites active on the last tick, its drive has sign

    m × (sum of the three strengths) − 3 × (sum of strengths to those m).

All six strengths start at zero. When k sites fire together, k at least two, add 1/(k−1) to each active pair. Multiplying all strengths by six makes the calculation exact with integers. The directed optical offsets and the facing wires are built in. No site receives an object label, motion, coordinate, frame number or the answer to any comparison.

## An upper bound specific to this wiring

Suppose a difference in one pixel first enters at tick zero with an otherwise identical state. Count grid distance as horizontal plus vertical steps. **After t further ticks the greatest possible distance from that pixel of any changed state is at most s + floor(t/2).** For differences at several times or places take the union of the separate bounds. Common activity and the nonlinear rule do not invalidate this statement.

Trace a differing state backwards. A differing new pulse requires an optical difference at that site, a local previous difference or a difference in the previous pulse of its one facing neighbour. A changed strength requires a changed previous strength or a changed pulse in the same Ada on that tick. A strength cannot influence a different outgoing pulse in that same update. Follow any such chain forward again. Two consecutive wire crossings without an intervening local tick can only go back across the same edge. Delete these reversals in pairs when counting net travel. Each remaining straight or turning continuation to a new edge costs at least one intervening local tick. At first contact, the sole site that can change directly in a given Ada faces back toward the pixel. A first crossing without a local tick thus goes **inward**. It starts from distance s and can lead only to distance s−1. If the initial crossing survives pair deletion, the most that can follow is one new unit per two remaining ticks. Otherwise any outward start costs a local tick and a crossing. This proves the bound, including for the initial tick. A stored change with no intervening new pulse cannot cross a wire.

The claim concerns possible causal dependence at a stated time. Outside this range even an unlimited number of additional Adas cannot affect this response through this wiring. Inside the range almost all differences might still die out.

## A construction reaching the bound for s = 1

Use a large enough ordinary rectangle, with row y=0 away from its edges. Place a source below x=0 and a recipient at (d,0) for any integer d ≥ 1. Use a margin exceeding the bound on all sides, or verify the margins separately. All unspecified pixels are low.

1. Prime with two frames. Row −1 is high in both. Row 0 repeats high, high, low, low in the first and the complement in the second. Each interior row-zero Ada fires NE once and NW once. These are its only strengths, both one.
2. Show a dark frame and one frame with just the pixel (0,1) high. Use this order in A and the reverse in B. Only A ends with S pulsing at row-zero centre 0. No row-zero strengths have changed.
3. For visits j=0 through 2d−1 show row 0 intermediate. At the last visit alone also light (d,1) high. No trace of the original two frames is read again.
4. Disconnect all wires and give darkness. Give a fresh high only at (d,1), then intermediate only at (d−1,0). Compare W at the recipient.

Before the final visit only E and W may fire on row zero. No active site off this row can affect those two sites except through a local N or S, both held low. At j=0 the unlinked S makes both E and W at x=0 fire in A. Every other row-zero site stays silent. At each positive i, W cannot first fire before visit 2i−1 and E cannot first fire before visit 2i. The only earlier possible influence is from the west. W receives E of its western neighbour. E would need a prior pulse from another local site or W from farther east. At first W arrival the recipient has still only the priming strengths. E responds to that W on the next visit because its strength to W is zero and its strength to N is one. This attains both times by induction up to the final visit. B stays quiet on the row until the common final high.

The recipient fires WS in A and S alone in B. The first difference in light was d+1 steps away, 2d+1 ticks before this change. The bound is attained. The last high writes WS only in A. After darkness and a fresh S the drive at W is 2−3 in A and 1−0 in B. Predict **silence in A and a pulse in B**, with identical direct readings at every site of this recipient throughout. The pulse caused by the earlier difference prevented a subsequent pulse. A quiet cell need not be unaffected.

Cut every wire across a separating vertical line between the two centres during reception and predict no difference on the row at the recipient. With zero fixed strengths a signal can only shuttle along its initial edge, and even the launch here fails. With strengths frozen immediately after priming, transmission still reaches d but no later difference survives darkness. Allow writing only on the last visit after priming and the later difference returns. Move the end one visit earlier and W has not yet arrived. The primer, choice of the last visit, fresh probe and measurement location are all supplied.

This family is a test of long-range dependence. No shape has to move. A successful result will give no evidence by itself of distinguishing motion from stationary light.
