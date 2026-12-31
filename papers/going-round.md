# Which movements can go together?

31 December 2026 · [Interactive examples](../reports/moving-square/Loops.html) · [Report](../reports/moving-square/README.md) · [Study, plans and records](../experiments/motion-topology/README.md) · [First grid failure](first-grid-failure.md)

## Two kinds of line

Suppose that the first picture contains a red light among some blue ones. The next picture tells us where the lights are, but no longer gives their colours. Every light moved one place horizontally or vertically. No light stopped, entered or disappeared. Two lights can exchange places. They cannot finish on the same one. We grant that at least one complete movement fits both pictures.

Draw a line from each earlier light to every place it could reach in one step. We now have a different space from the space of illuminated squares in either picture. A line can exist here even though no complete movement could use it. Asking which of its lines can occur together introduces a physical assumption. Every point must be served exactly once.

Now draw lines between the *sites* of a machine. Some of these lines could keep a later colour from getting through. A path always present in this machine may never have been available in the movement of the lights. An impossible movement may even have an active path inside the machine. The argument requires us to keep these two arrangements separate.

## How much geometry can be removed?

Mark the particular steps of interest in the first space. Keep those steps and their ends. Also keep all branches, ends, isolated points and any other marked places. Keep whether each of these points was early or late. Regard the intervening unmarked lines as continuous. A line can bend, be stretched or contain more unmarked points of degree two without changing this description. Keep parallel lines distinct. Keep any loop coming back to its starting point.

**The description determines exactly which marked steps can be used together, which can be absent together, and even the number of complete movements giving each such pattern.** For the count, include how many circles have no retained point anywhere on them.

Write 1 if a step is used and 0 otherwise. At a point with two choices exactly one step is used. Thus the bits have to alternate along every unmarked chain.

| Roles at the two ends | Length in steps | Bits where the chain meets its ends |
| --- | --- | --- |
| One early and one late | Odd | Equal |
| Both early or both late | Even | Opposite |

At a retained point the bits on all incident ends must sum to one. Each marked step has the same bit at both ends. A line coming back to the very same point contributes two bits there. An isolated point makes the sum impossible.

Each complete movement gives a solution to these conditions. Conversely, once the end bits are given, the interior of every chain can be filled in exactly one way, by alternation. A component with no retained point is an even circle with two independent choices. This proves the claim including multiplicities. The [check at three points per time](../experiments/motion-topology/evidence/census.json) compared the two ways of counting on all 19,683 graphs with marks. The proof is for any finite size.

The conditions matter. On a ten-place ring let earlier positions be 1,3,5,7. If the later positions are 0,2,4,6 the step 3 to 4 is impossible. If they are 2,4,6,8 it is compulsory. In either case imagine an interval with that one step marked. On one interval the first end is late, on the other early. The shape alone leaves out the distinction.

Conversely, in the second film mark the pair of points 3 and 4 and then mark 3 and 6 instead. Each time there are two interior marks in the same order with the same time roles. Only the first pair were neighbours. Mark the actual step if it matters which two points were adjacent. An unmarked colour inside an omitted chain is another obvious loss. The description also omits the spatial direction of a step and the time required for a particular signal to traverse the chain.

There is a more general way to ask what a region must retain. Split the *steps* into an inside and an outside. Some points can meet steps on both sides. For each subset of these boundary points, ask whether the inside can use exactly those points while serving all its entirely internal points. Retain marked choices jointly with that possibility. The outside must then serve exactly the complementary boundary points. This is sufficient by taking the union of the two partial movements. In a class of unrestricted contexts, a private extra leaf attached at each point of the complement singles out that entry. On one fixed camera many such tests may be impossible. Nothing implies a perceiver has to store a full table.

## What binds two uncertainties?

A useful special case occurs when no step is part of two different simple loops. Here two rules, applied by local relays until nothing changes, separate **all** the possibilities.

1. A point left with one option needs that step. Block the competitors at the other end.
2. If following a step through points with exactly two options takes us back to the start, the loop needs the starting point. Block its other routes out.

For the second rule, the two bits where a returning line meets the start add to one. The rule applies even when there was never a single compulsory step on the loop. Every elimination by either rule preserves every legal movement. This last assertion holds even where loops overlap.

In the special case, what remains must consist of isolated pairs and disjoint cycles. At rest an end with only one step belongs to an isolated pair, by rule 1. Consider a connected remainder with every degree at least two. Each of its blocks is either a single bridge or a simple cycle. An additional route outside a cycle between two different points of it would put one of its edges on a second cycle. The blocks and their points of attachment form a tree. If there is more than one block, an end block cannot be a bridge, since it would have a point of degree one. It has to be a cycle with a single attachment. Rule 2 would still change something there. Thus a connected remainder with minimum degree two is one cycle.

Every isolated pair must move together. Every remaining cycle has two possible movements. Changing one used step on the cycle changes the whole movement around it. Either movement can be combined with either movement of every other cycle. With c cycles there are precisely \(2^c\) complete possibilities, even if some look alike in colour.

There is another proof of this last structure. Start with a complete movement only in the argument. The steps in exactly one of this and any second movement form disjoint alternating cycles. Conversely each such cycle can be reversed. Two cycles alternating with respect to one fixed movement cannot meet without sharing its selected step at the meeting point. In the special case this is impossible. Thus all its alternating cycles can be changed independently. The field below receives no starting movement.

## Individual and joint availability

Consider a three-by-four grid. Lowercase points are early and uppercase points late.

```
A a B b
c C d D
E e F f
```

Inspect just the three steps c to A, b to B and d to C. Each pair admits every combination of use and non-use. Yet all three together would leave a with no destination at all. [The exact enumeration](../experiments/motion-topology/evidence/pictures.json) gives eleven movements, none with those three steps and none using only the third of the three. Even complete pairwise comparisons of these marks leave out a joint restriction.

The statement concerns what we have kept. If every individual named link is retained, along with the requirement to use each point once and no further conditions, the entire movement family can be reconstructed. A pair of independent colour lists leaves out the identities of the contributors. On a two-by-four ladder, put one early point in each column, alternating rows. Give them red, blue, red, blue in one film and blue, red, red, blue in another. Light the other four positions later. Either colour is then possible at every later position in both films. In the first film the first two columns can both receive red. In the second, column one needs the red from column two, forcing the blue from column one into column two. There is no way for both to receive red.

## What a place can do with a return

A line being part of a loop in a diagram does not establish that anything can come back. We prepared a field with the same [rule of change](../experiments/motion-topology/evidence/field.py) as in the earlier studies. When b sites fire together, b at least two, every connection among them gains \(1/(b-1)\). Each firing row gains one in total. A single pulse gains nothing. At an intermediate contact a site fires if the sum, over the preceding active neighbours, of its row average minus the load to that neighbour is positive.

The designer prepares the potential neighbourhood, a time for each role, and separate relays for each possible starting point and step. At each point the field can register the condition that exactly a particular two steps remain. An active relay reaching such a point can activate its continuation. At a branch the corresponding turn is absent. A signal coming back on another step at the original point can contribute to blocking other connections there. We have put into the apparatus a way to keep different starts separate. We have not put in which loops are present in either picture. The prepared turns and relays allow many different results.

The [construction](../agenda/moving-square/relay.md) specifies the offsets and visits for these operations. A row that fired with a companion can be recalled by a pulse from a site it has never fired with. Separate contact groups ensure that a new relay uses an available turn and an earlier relay, while a previously activated one can still act. The last block inhibits a particular delivery of an earlier colour. The [load comparison](../experiments/motion-topology/evidence/compare_groups.json) reconstructs physical entries, including changes during interventions, without deciding memberships from a matching.

On the two touching unit squares four different oriented returns reach the same block, two at the early end and two at the late one. Every one sufficed alone. Losing just one had no effect on the colour. Losing all four allowed red through alongside blue. In a filled two-by-three rectangle, two passages reach a **different** branch. They have no such effect. Diverting just one into the read for the original branch incorrectly stopped red there. An unrelated forced input did exactly the same. To distinguish adding an input from exchanging two channels, we [repeated the comparison](../experiments/motion-topology/evidence/origins.json) with one and zero as the two read weights, then zero and one. We kept the final turn, operation of arrival and number of lit positions fixed between two films, and controlled the other three returns. The exchange passed red in one film and stopped it in the other. The association of each channel with a start was supplied. The first steps also differ. Forty prior visits were held fixed **within** each film. Across films the last of these visits contained 27 and 49 pulses respectively.

A [separating test](../experiments/motion-topology/evidence/rival.json) grew out of this limitation. On those two films, read a particular initial block for a missing endpoint instead of each selected relay. This change can reproduce every pulse and the final loads after the temporary changes are undone. On the same 403-site board, light only the two endpoints of the central step. Both selected relays are now silent, while the substituted initial blocks fire. Red goes through only with the original selection. Comparing just the first two films could not establish that the wiring had to use a return. A local contact and a return matter in different ways.

The same 278 sites saw all 45 possible pairs of occupied pictures **in one parity component** of the two squares, including the empty pair. Only positions with an even coordinate sum can be early there. There were 219 colourings. The earlier positions and later brightness were the only varying picture contacts. Every single-round read agreed with the complete movement comparison. The comparison concerns individual deliveries. The field never receives a request for a joint pattern.

We then assigned separate early and late points to **every** position. There are two independent parts of the movement graph because a unit step reverses spatial parity. Reflection about the midpoint of the crossing interchanges the parts. The combined camera therefore has 45² pairs of pictures and 219² colourings. Banning direct swaps changes the number of coloured inputs from 47,961 to 36,405. The correspondence being tested permits swaps. A single physical field still shares helper sites and row averages across these parts. [The complete first-read comparison](../experiments/motion-topology/evidence/camera.json) checked all 47,961 colourings using parallel sign tests. Repeating with 432 unreachable relays removed reduced the number of sites from 982 to 550. All the active pulse groups coincided. This agreement about signs does not imply equality of drives on a later contact.

## When even one link is too many

Two filled two-by-three rectangles meet at a corner contact. Every point has at least two routes. Each loop runs through at least two branch points. There is no return of the required kind and no compulsory single end. Yet each rectangle needs all three of its own destinations. No movement can use the only connection between them. A colour passed through it in the actual field calculation.

This is the [smallest physical arrangement](first-grid-failure.md) of this kind on the ordinary axial lattice. On an abstract graph four earlier points suffice for a failure, with two disjoint four-step cycles and two disjoint extra links pointing the same way. Placing all the required adjacencies on the square grid first permits failure at six earlier points. Requiring a bad survivor that is itself on a cycle takes seven. The issue extends to arbitrarily large arrangements. There are [pairs of perimeters](../agenda/moving-square/cases.md) where removing a single point anywhere leaves the network connected. The two links between them can both be unusable, or can be used only together. The early and late roles at the far attachments decide which.

The mathematics of compatible movements, propagation within the physical field and interpretation by the investigator have thus come apart in a directly inspectable way. The movement argument can be exact while the constructed machine passes an impossible colour. A different mechanism could have used the same pictures successfully. The failure locates a limitation of the operations supplied here. It establishes no belief, surprise or criticism in the recipient.
