# Cases chosen before trials

31 December 2026 · [Return argument](return.md) · [Proposed checks](tests.md)

All grid diagrams use unit horizontal and vertical steps. Use **every** contact of that kind among the displayed early and late points. No other points are lit. The constructions specify two pictures. The resulting adjacency and the availability of steps must be checked separately.

## Two distant changes, same final picture

Odd coordinate sum means early. Light the four points of the central unit square with x = −1,0 and y = 1,2. Mark the step from P = (0,1) to Q = (−1,1). Add (−2,1). Give only P the earlier red colour.

Make two outer parts using local coordinates. Map (x,y) to (2+x,y) on the right and (−4−x,y) on the left. Each part contains A = (−1,1) and the full path at unit spacing through the successive corners B = (0,0), (0,−2), (3,−2), (3,1), C = (1,1). There are two preparations of the earlier picture.

* E adds (0,1).
* FG adds (−1,0) and (1,0).

A terminal cycle has length twelve in either case. In E it closes through E and has A adjacent to E. In FG it closes through G and has A joined to B via F. Check for unintended contacts. Exchange the two preparations. The entire later picture, numbers of points, branches, terminal loops, and neighbours at P and Q should agree. No point has one choice.

| Right | Left | Length from P to right loop | Length from Q to left loop | P to Q | Red at right A | Number of complete movements |
| --- | --- | --- | --- | --- | --- | --- |
| E | FG | 2 | 4 | Excluded | Yes, compulsory | 4 |
| FG | E | 3 | 3 | Optional | No | 8 |

Each terminal loop consumes its own attachment point in either case. Even lengths then consume P and Q externally. Odd lengths leave both available to the central square. The two unconsumed vertices in the first case have a single way to meet. In the second there are two ways to cover the square. Increasing each approach by an even number of steps preserves these answers and moves the changed early lights farther from the central step. Translate the outer parts farther out and fill both gaps along y = 1.

## Loops whose steps overlap

This time **even** coordinate sum means early. Use all lattice points along each of two perimeters, including the corners. The left one is the rectangle with x from −w to 0, y from 0 to d. The right one follows these corners and closes back at the first.

```
(1,0) (2,0) (2,d) (1,d) (1,d+2) (1+W,d+2) (1+W,−2) (1,−2)
```

Take w,d ≥ 2, W ≥ 3. The two links between the loops should occur exactly at y = 0,d. Mark (0,0) to (1,0). Compare (d,w,W) = (2,3,4) and (3,2,3). The perimeters have lengths ten and twenty-two in each film. Removing any one point leaves a connected graph. Neither of the two [proposed rules](return.md) can begin. Every point has at least two neighbours and neither loop touches the rest at just one place.

If d is even, both extra links leave the left part from an early point. Both parts have equal early and late counts internally. No extra link can be used. All four separate rotations of the two loops remain. If d is odd, the two extra steps have opposite temporal orientations. Using both removes one early and one late point on each loop. On a cycle the paths left after removing such a pair have even numbers of vertices. There is one additional movement. Using only one link is impossible. The underlying continuous networks look alike even with the near link marked. The roles of the remote branches differ.

### The size of a reason to exclude a step

Use the [earlier group proof](../../reports/count-together/reservation.md). With k early and k late occupants, a group S of early points reserving exactly its own number of destinations can exclude an outside early point u from one of those destinations v. Equally, the complementary late points must be served by the complementary early points. They reach all of them by legality. Thus there is also a tight group of late points excluding v and needing u among its possible suppliers. If an exclusion has to be explained by one of these two kinds of group, the smaller can always be chosen with size at most floor(k/2).

For even d the construction can require this many. Every nonempty proper subset of early points of one perimeter reaches strictly more than its own number of neighbours on that same perimeter. To see this, follow any alternating ordering of that cycle. The successors of the selected points give one neighbour each, and at a boundary of the selection a predecessor gives one more. The same holds with the two roles exchanged. A tight set therefore contains entire sides of perimeters or none of them. For the marked exclusion the only possible early witness is the entire right early part. The only late witness is the entire left late part. Their sizes are d+W+5 and d+w. Set d=2, w=floor(k/2)−2 and W=ceil(k/2)−7 for every k≥20. This concerns the size of a group in one form of explanation. It gives no comparable lower bound on a receiver's memory.

## A further pressure test

With odd sum early, fill rows 0,1,3,4 and columns 0 to 9. Move early (3,4) and (7,4) to (3,2) and (7,2). The upper two rows should consume all their own points, forbidding the step (3,2) to (3,1). Test whether even deleting those two endpoints leaves every point with at least two choices. Now move only earlier (7,0) to (7,4). The step should become possible. Try the two cross-row steps (3,2) to (3,1) and (7,2) to (7,3), horizontal pairings between columns 3 and 7 where needed and vertical pairings elsewhere. Check the two movement counts independently if convenient. This is a stronger failure of the idea of only looking for points with one option after committing to a step.
