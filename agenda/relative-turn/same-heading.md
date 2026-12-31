# A stronger comparison that keeps the direction at the marks the same

31 December 2026 · Hand construction after the equal-heading objection, before trials. [First fixed pair](fixed.md) · [Why equal headings matter](equal.md)

The original pair gave opposite directions to the two marks. We can remove even that difference while preserving the entire failure with unsigned turns. The new pair can also place the nearest distinguishing report arbitrarily far away. All four candidate marks point **south** in the same time order.

Take any integer scale a≥1. Multiply all run lengths in the following **loops** by a. Include every unit contact along each run. In the central loop start at (0,0), run the first row to (8a,4a), then follow the second row back.

```
E4  S2  E2  N2  E2  S4
W4  S2  W2  N2  W2  N4
```

The two S2 descents here are in the **same** direction. On both long horizontal sides the path steps downward and then back up. On the left, start at (−6,0) and follow the next row. On the right, start at (8a+6,4a) and follow its horizontal reflection.

```
W4  S2  E2  S2  E2  N4
E4  S2  W2  S2  W2  N4
```

Connect each outer start by a horizontal interval of length six to the nearest end of the middle halves. Do **not** scale these intervals. At each interval midpoint put a leaf one unit below it. The leaf forces the midpoint. Two consecutive intermediate points on each side are forced to match. Thus no contact joining a loop and its interval can occur. The discrete geometry has no extra contacts. In the centre the downward excursions are separated from the other side by at least 2a, and from the short end sides by at least 2a. Every pair of disjoint runs on a loop is separated by at least two. The midpoint leaves have no further neighbours.

Use even sum earlier. On both outer loops in A or on the two halves of the middle loop in B, mark the step at index \(4a+2\lfloor a/2\rfloor\), counting the starting horizontal step as zero. It is always an early-to-late south step of the first S2 run. The same unsigned projection by index as in the first fixed pair works verbatim with period 16a, and with the midpoint and each branch of its connector projected to the corresponding role from marked loop to unmarked loop. The first horizontal step is opposite the attachment in each case. At the midpoint, exchanging the arms is allowed. The counts of neither, one and both are again 2,4,2 and 4,0,4.

For even a the run extends a steps back from the marked source and a−1 steps forward from its destination. Thus any prescribed finite radius around a mark can lie in a straight segment with identical directed steps on the two films. After removal of the marks and impossible contacts, a marked source has just one unmarked direction along the vertical segment until it reaches its first bend. No walking procedure limited to that radius around the two marks can always give the mixed answer. The comparison does not hide every difference at every place once a signed convention is provided.

Check the two films at a=1,2,4. Use direct checks of incidence, local projections and movement counts. Run the actual rank and omission calculation on a=1 at least. Check the first differing source report and what happens after replacing that comparison result. Investigate how far equal reports persist as a grows. The initial marks alone, even with the absolute heading attached, cannot distinguish the two conditions.
