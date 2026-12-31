# What can be recovered from one direction bit?

31 December 2026 · [Plain account](../reports/relative-turn/README.md) · [Evidence](../experiments/directions/README.md) · [Earlier statement](../agenda/relative-turn/order.md) · [Extension to roles](../agenda/relative-turn/roles.md)

## Three claims which need separate arguments

Take any finite connected part of the square lattice. Each site has a time role, earlier or later, alternating along contacts. These are simple unit horizontal and vertical contacts. The position of a site is absent from the input. Each contact receives a kind, given by a fixed grouping of the four directions **from earlier to later**. All sites use the same grouping. Extra labels on sites and contacts, when present, must enter their reports. No site has an independent name, ordering of contacts, relation between local directions or distinguished start.

Use the same deterministic calculation at each site and at each contact. Equal incoming messages are counted separately. Keep the original connected network for communication, provide a common upper bound N on the number of sites and allow storage and a shared schedule depending on that bound. A negative statement also covers separate directed messages and retained states on contacts if operations commute with relabellings preserving the grants. It excludes arbitrary ways of telling apart otherwise equal copies. No observer outside the apparatus selects a particular copy to report from.

Ask separately whether such operations suffice on **every** permitted input for each of the following purposes.

1. At every site reconstruct the entire labelled contact graph up to renaming.
2. Distinguish all structural roles. Two sites have the same role if a permutation preserving every supplied relation carries one to the other. Similarly for contacts. Roles concern the input graph, without the drawing.
3. In inputs where some set of steps uses every site exactly once, determine whether some such set uses exactly one of two identically marked contacts. Marks are additional input. The two sites on each used contact are paired. A complete pairing is a movement.

These purposes differ. For instance, a site could receive a diagram of the entire graph and still fail to locate its own role in that diagram. In these preparations the three questions have the same classification.

| Fixed grouping of headings | Number of partitions | Universal recovery for each purpose |
| --- | --- | --- |
| All together | 1 | No |
| One against three | 4 | No |
| Two opposite pairs | 1 | No |
| Two adjacent pairs | 2 | Yes |
| One pair and two single directions | 6 | Yes |
| All four separate | 1 | Yes |

Up to renaming signals these are all fifteen partitions. The negative examples include every unit contact among their occupied sites. The positive arguments allow missing contacts if all actual contacts are available for communication and the graph stays connected. No assertion of priority over the literature on graph reconstruction or distributed computation is intended.

## First find which sites still look alike

Start with the time role and any site labels. Replace the record at a site by its old record and the list, allowing repeats and ignoring order, of a contact kind together with the preceding record of the neighbour across it. The same record can be sent out on all contacts. An implementation can order the records, giving a common number to equal ones. One literal method is to let the least remaining record spread over the entire graph for N rounds, number all its occurrences alike and repeat up to N times. This orders an alphabet of **reports**. It never breaks a tie between places.

Each refinement can only split classes of equal records. After a refinement with no split there can never be a split. N refinements suffice. Within a final class i the count \(d_{ijr}\) of contacts of kind r to class j is common to its members. Forward whole rows of this table for N more rounds, merging duplicate rows but never merging the repeated reports inside a row. Every place now has the table. It knows its own class. It has received no count of the population of a distant class.

## The bit gives a change, without giving a position

Take east as increasing x and south as increasing y. Assign the same signal to east and south and the other to west and north. Read the two values as +1 and −1. These are the changes of \(h=x+y\). Reverse the change on traversals from later to earlier. This information is entirely in the supplied bit and time role.

A record of depth N determines which signed sequences occur along walks of length at most N starting there. Each next term is among the reports present and a walk can continue from that neighbour. Returning to the same site needs no special test. The greatest sum attainable along such a walk, allowing a walk of length zero, is exactly the maximum height of the component minus the height of the start. Summing differences proves the upper bound. A path to a highest point proves attainability. Hence all sites of a final class have the same height. Neither a height origin nor a highest point is supplied.

Imagine ordering each class by increasing x. There are no ties within a class at fixed h. Across a single relation ijr, direct the steps alike from class i. A height increase changes x by zero or one. A decrease changes x by zero or minus one. Thus the endpoints of two steps from distinct ordered sites can coincide but cannot occur in the opposite order. This restriction comes from the unit grid.

The reflected adjacent grouping uses \(x-y\) instead. The same argument works if three signals give the change in y, with both horizontal directions grouped. Sites of a given class then have the same y and time role. Their x coordinates differ by at least two because checkerboard parity alternates with time role. Even if one moves east and the other west they cannot pass each other in one contact. Rotate the picture for the other opposite pair. If the only merged pair is adjacent, regroup the two singletons into the other adjacent pair for the height argument, retaining the full labels for refinement and reconstruction. Four separate directions also give such a change. In all these cases the supplied kinds refine a usable height change.

## The entire relation is forced by two counts

Write \(n_i\) for the size of class i. For one nonempty relation ijr write all the sites of i in their imagined order, each repeated \(d_{ijr}\) times. Write the corresponding list for j with each site repeated \(d_{jir}\) times. Both lists have the same length, since
\[
 n_i d_{ijr}=n_j d_{jir}.
\]
There is only one incidence relation with the required order. Sort actual pairs first by their i end and then by their j end. The second column is nondecreasing also, since order cannot reverse. So the two lists must pair position by position. Crucially, one common order serves **every** relation touching a class. In the abstract reconstruction, use ordinal numbers instead of x coordinates.

Why should the table give the sizes? Connectedness determines all ratios by the displayed equations. Suppose the actual counts share a divisor d greater than one. Split every class, in its imagined order, into d equal consecutive parts. On any relation the extended lists have the same lengths in corresponding parts. Every step stays within the corresponding parts, leaving no path between the first and second parts. This contradicts connectedness. The sizes therefore have greatest common divisor one. Taking the least positive integer solution yields the actual sizes, including one for a graph of one site. One can propagate rational ratios, clear denominators and divide by the common divisor. The apparatus has all the inputs needed by this computation.

This proves the first claim for the positive rows. It also proves the third there, since all movements of the resulting graph could be listed and their marked contacts counted. [A separate calculation](a-turn-without-a-name.md) obtains the two-mark condition without that list or that graph table.

## How much does a site know about its own place?

The positive cases have a further property. On one relation at most two directions give a particular kind. The positive counts at the two ends are therefore one or two. They cannot both be two. The first two positions in the repeated lists would give the same pair twice, impossible in a simple graph. Neighbouring class sizes are thus equal or in ratio two. Along paths all ratios are powers of two. Normalisation by the common divisor implies that the smallest class has size one and all the others have size a power of two.

In each class of size \(2^q\), write its indices in increasing order starting at zero as words of exactly q binary digits. The singleton has the empty word. In a given relation between equal sizes, equal words are joined. Between different sizes each word on the smaller side is joined to the two words obtained by appending a digit. For example, 0 is joined to 00 and 01, and 1 to 10 and 11.

Now take a list of positions in a word, counting from the beginning. In **every** class flip those digits wherever they exist. All equalities and all the relations just described are preserved. This single permutation of the whole graph can send any chosen word in a class to any other by flipping exactly the positions where they differ. It can send one contact of a relation to any other by doing this with the longer of the two words. Conversely a symmetry of the labelled graph preserves every local report, by induction. So the classes are exactly the structural roles, and endpoint classes and kind determine a contact's structural role.

Each site can use any representative of its own class in the reconstructed graph for a calculation concerning that single role. It need not know which physical copy it is. Two sites independently taking arbitrary representatives need not thereby select the right relationship between them. This result gives no common arbitrary addressing of ties. It is a local route to a distinction considered in [the earlier work on structural roles](without-a-dictionary.md#how-a-particular-connection-can-be-made).

## A direct failure for each other grouping

Use the [68-site drawing](../agenda/relative-turn/fixed.md). One circuit of length 32 and two of length 16 are connected by two short paths. A leaf forces the midpoint of each path to pair with it. That excludes all steps from a circuit to its path. Each circuit can independently use either of its two alternating sets.

Place two alike marks on the short circuits, one apiece, in A. In B mark the two corresponding contacts on the single long circuit, 16 steps apart. The occupied sites and their time roles stay **identical**. In A exactly one use is possible in four of the eight movements. In B the marks lie in the same alternating set so their uses must agree. Both and neither are possible in each drawing.

Why could this difference remain inaccessible? Imagine a marked and an unmarked 16-cycle, joined at their starts by a path with a leaf at the midpoint. Give each point of this small diagram a different type for the proof. Lay the marked circuits on the marked cycle by index modulo 16 and similarly for the unmarked circuits. Lay each joining path along the one path, from marked to unmarked, and each leaf at the leaf. The types are withheld from the recipient.

Every type occurs twice in each film. At each occurrence every incident step and adjacent type correspond one to one to those of the small diagram. Time role, marking, horizontal and vertical axes and even the distinction between straight continuation and right angle at a meeting are preserved. This follows from the run lengths in the drawing. At the attachment, the first horizontal step is opposite the connector in every case. Exchanging the two arms at the midpoint is harmless. With no signs distinguishing the two sides, corresponding meetings transmit alike, including when the arriving contact matters. Induct over successive updates including all retained states. For each directed type the corresponding messages and changes are equal for all time.

Thus the mixed condition cannot be made common and correct on both inputs. Neither can the graph including marks be reconstructed, since reconstruction would suffice to count the movements. Forgetting the axes entirely cannot help.

The [north-only drawing](../agenda/relative-turn/north.md) replaces the periods 16 and 32 by 38 and 76 with more widely separated attachment points. On a circuit indexed from zero the north steps from earlier to later have indices 1, 15, 20 and 34 modulo 38, whether on the long or the short circuit. Both connecting paths have high signals only on the first and last steps. Again the correspondence preserves all supplied data. Here **no** unsigned angles are supplied. Use index 1 for the marks. [All four marked steps point north](../agenda/relative-turn/north-fix.md). The alternating counts and the induction are the same. The original low-signal trial also works, although its description of one absolute direction needed correcting. Rotating this construction covers each single direction against the other three. [Coordinates, incidence checks and movements](../experiments/directions/evidence/witness.py) · [Recheck of the north placement](../experiments/directions/evidence/alternate.json)

A difference between two films does not by itself prove a failure of role recovery **inside one film**. In each negative example remove the circuit marks, or mark both leaf contacts alike. Project all circuits onto a single common period. The path can be viewed from either direction. Every short-circuit start and every corresponding long-circuit start still have equal histories. The corresponding first circuit contacts also agree. Yet the sole simple cycle through each such site or contact has length 16 versus 32, or 38 versus 76. No incidence-preserving permutation can change the length of that cycle. This proves the remaining negative role claims. [Fifteen partitions](../experiments/directions/evidence/kinds.json)

## When could one movement be transmitted?

This is a different question. Supply a final separate operation at each contact. After the calculation, let an identical new signal pass on precisely the contacts of one movement. No identity tags, port order, turns or extra marks may appear during the calculation. The aim here is a test of possible automatic effects. We do not presume a desire to select a movement at this level.

The following criterion also holds off the grid, for any finite connected simple bipartite graph with the counted reports, site and contact labels, bound and storage above.

**Retain a relation between two final classes only if its count at each end is one. A pattern of this kind can be produced on a given input exactly when these retained relations can pair all the classes once.**

By induction on the updates, each site in a class receives like reports with the same multiplicities. All directed occurrences of a given relation with the same source class have identical states and messages. Even retaining separate states on contacts cannot break those ties. So a contact output must use entire relations. A relation with count greater than one at either end cannot be used. The used relations must therefore pair the classes. Conversely all sites have the same class table and can determine the same first such pairing under the common order. The final contact can test membership from the broadcast pairing, the endpoint classes and its kind. This produces one use at every point. Without the last operation, one broadcast from a site cannot itself pass differently on two wires. [A four-point example](../agenda/relative-turn/contact-output.md#the-last-operation)

With the positive height grants the retained relations are exactly those between equal-sized classes. Elsewhere this shortcut can fail. In a square with a two-step arm extending from each early corner in opposite horizontal directions, keep the direction signal constant. The leaves force the outer arm steps. The two late square corners can be exchanged without moving the early ones. There are two movements. Neither is invariant. Although all classes have size two, the square relation has two contacts at each end.

Inside the positive cases the criterion can also be expressed geometrically. A movement must be unchanged as a set under every graph symmetry. The digit flips suffice to check this, since they already carry any contact to every other of its relation. Hence invariance under these flips is necessary and sufficient here.

On a single square with opposite earlier corners, the adjacent-pair bit distinguishes the two earlier places while the later two remain interchangeable. The two movements are exchanged. Neither can be singled out. Supplying a mark that breaks the symmetry can enable a transmission, without supplying any evidence that this is the true external movement. The order used for the pairing is also a provision of the designer.

## Limits

The result concerns incidence and labelled structural roles. It does not determine compass coordinates, material boundaries or which movement actually happened. Even a single high contact might be east or south. A pair of disconnected identical squares gives each place the reports of one. Wraparound, arbitrary non-unit jumps, uncertain time roles, projecting three-dimensional motion onto the grid or independently reversing the direction convention at different sites can invalidate steps of the proof. The table calculation can use substantial memory and time. This is a sufficiency and impossibility comparison for specified operations. [A smaller calculation for the marked effect](a-turn-without-a-name.md) illustrates why no claim of necessary storage for that effect follows.
