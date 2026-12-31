# A possible step that always ends with a negative difference

31 December 2026 · [How this case was found](../agenda/without-a-start/negative.md) · [The two local rules](one-number.md) · [Recorded numbers and movements](../experiments/local-permissions/evidence/sign.json)

## The picture

Take the following occupied points. The earlier ones are circles, the later ones squares. The vertical step from A to B is the one to follow. The picture on the right is the only one of the twelve complete movements that uses it. Line segments show the pairs.

```
 ○  □  ○          ○  □──○
                  │
 □  ○  B  ○       □  ○  B  ○
                     │  │  │
 ○  □  A  □       ○  □  A  □
                  │
 □  ○  □          □  ○──□
```

Every step between adjacent points in the left picture is possible. The [check](../experiments/local-permissions/evidence/sign.py) lists all twelve movements and verifies the twenty steps. Thus no step can close under the [permanent rule](../agenda/without-a-start/close.md) or fail the actual test of the [first rule](../agenda/without-a-start/levels.md).

In both rules each earlier place has a number and each later place has a number. The rule uses their difference. **For every permitted size and degree bound, the final earlier number at A is smaller than the later number at B.** A positive-difference test would miss this possible step. The effect persists however far one increases the bounds or the associated arithmetic precision.

## An independent set of numbers

Write scaled numbers \(z=p/Q\) at the places. For a step from u to v write \(s=z_u-z_v\) and let f(s) be the scaled contribution from the relevant rule. Both f are nondecreasing. Write \(\alpha=1/(2KD)\). For either rule \(f(0)=\alpha\), and \(f(s)=s\) whenever \(s\ge 2\alpha\). For the first this follows by comparing s with \((s+4K)/(8K^2D)\). For the permanent rule every step stays open on this picture. At rest the sum of all absolute discrepancies of the incident totals from one is strictly below \(\alpha\).

Here are reference numbers. Divide every entry by 106. Use the displayed sign at earlier points and the **opposite** sign at later points. So the reference difference on each step is the sum of its two displayed entries divided by 106.

```
 55   −11    61
  7    23    −5    37
  7    23    −5    37
 55   −11    61
```

In the proof only, take the positive part of each reference difference as its contribution. Every place receives exactly one. This can be checked directly by addition. For example the neighbours of A have displayed values 23, −5, 37 and 61. With its own −5 these give 18, −10, 32 and 56. Keeping the three positives gives 106. The reference difference is \(s^*_{AB}=-10/106\). The smallest of **all other** reference differences is \(12/106\).

Now apply the actual function f to the reference differences. Here \(K\ge7,\ D\ge4\), so \(\alpha\le1/56\). All steps other than AB are in the region where f(s)=s. At AB the contribution is between zero and \(\alpha\). This gives a sum of absolute discrepancies of at most \(2\alpha\) on the reference numbers. These numbers are ours. They never enter the local mechanism.

## A bound for any one step

The following fact needs neither a grid nor the particular arithmetic. For a fixed graph, take two assignments of numbers to the points. Suppose each step uses a nondecreasing function of the earlier number minus the later number, the same function for that step on the two assignments. The function can differ from step to step. If the two sums of absolute discrepancies from the same target totals are r and r′, then **the two contributions on any particular step differ by at most \((r+r')/2\)**.

To see this, give each point the excess of its first number over its second. If the contribution on a step increased, its earlier endpoint has a larger excess than its later one. If it decreased, the later endpoint has the larger excess. Take any threshold strictly between the excesses on a step with a changed contribution. Gather the points above this threshold. Add the changes of the incident totals on the earlier points of this group and subtract them on the later points. Changes on internal steps cancel. Every step crossing the boundary contributes a nonnegative amount to the difference, equal to the absolute change on that step. Therefore the chosen change is bounded by this sum. The complementary group gives the negative of that sum. Together their absolute point changes are at least twice the chosen change, and are at most \(r+r'\).

In particular, two exactly balanced assignments with the same functions must give identical contributions. Their numbers need not be identical. In the case at hand every step contribution differs from its reference under f by strictly less than \(3\alpha/2\le3/112\).

## The sign cannot go away

All steps except AB have actual contributions greater than \(12/106-3/112>2/56\). By monotonicity and the region of slope one their actual **differences** must equal their contributions. Thus on each of these steps the scaled difference is within \(3/112\) of its reference.

Use the other three sides of the square immediately to the right of AB. Go from A to its right neighbour, back along the next step to the point above, and then left to B. The three differences with signs +, −, + sum to the difference on AB. The reference differences obey the same identity. Hence
\[
 s_{AB} < -10/106+ 3(3/112)=-83/5936 <0 .
\]

At the smallest grants the two observed differences in units of Q were −1,434/12,544 and −704/6,272. The argument covers all permitted grants. It also shows why finding one collection of balanced contributions cannot be substituted for recovering every individual permission. The reference using only positive parts is perfectly balanced, yet assigns nothing to a possible step. A different balance can use that step. None of these amounts is a measure of evidential support.

The shape was selected **after** the first survey. The [follow-up argument](../agenda/without-a-start/rounding.md) was prompted by that occurrence. Its conclusion is conditional on these rules. There is no claim that every architecture must have a negative quantity here.
