# O1, revision 1. When the earlier value arrives

## Grants and claim

Let X and Y be fixed labelled sets of positive finite sizes p and q. Regard their vertices as distinct even if their names coincide. Every nonempty subset R of X × Y is allowed. The sender knows R alone. The reader receives its deterministic message, arbitrary Boolean functions f and g, and the delivery permitted at use. There is no other information about R. With no delivery, the test ranges over R. With x delivered it ranges over the row R(x) = {y with (x,y) in R}. Equality on every pair forces true, inequality on every pair forces false, and both outcomes make the answer open. Only D requires a distinct answer for an empty row.

Write S(n,k) for the number of partitions of n labelled objects into k nonempty unlabelled blocks. The exact minimum numbers of different messages are

| Condition | Minimum | p = q = 2 |
| --- | --- | --- |
| A. No delivery | ∑ from k = 1 to min(p,q) of k! S(p+1,k+1) S(q+1,k+1) | 11 |
| B. At each pair either silence or accurate x is allowed | 2^(pq) − 1 | 15 |
| C. Accurate x guaranteed before use | (2^q − 1)^p | 9 |
| D. Any x may be queried, with inconsistency distinguished | 2^(pq) − 1 | 15 |

In the lower bounds, two relations using one message must give the same answers on every input to the reader allowed for both. This leaves freedom on x absent from one relation in B and C. In D even those inputs have prescribed answers.

## No delivery

Draw one undirected edge from x to y per pair of R. Keep isolated vertices. The labels given by f on X and g on Y agree on every edge exactly when they are constant within each connected component. To test forced false, repeat that check with all Y labels reversed. If neither check passes, the answer is open. The component partition therefore suffices.

Different partitions have two vertices together in one and apart in the other. In the latter partition label the component of the first vertex 1 and all other vertices 0. The resulting f and g force true there. In the former partition a path between the two vertices must cross unequal labels, so true is no longer forced. This gives a permitted separating test in A and also on the no-delivery branch of B.

Each component is either a lone vertex or contains both kinds of vertex. All such partitions with at least one mixed component are realised by putting all possible edges inside each mixed component. To count partitions with k mixed components, add one marker to X and partition the enlarged set into k+1 blocks. The marker's block records the isolated X vertices, each of which will stand alone in the graph. The other k blocks are the X parts of the mixed components. Do the same independently on Y and match the k blocks on each side by one of k! bijections. Removing the markers and separating all isolated vertices reverses the construction uniquely. The sum in A follows.

## Delivered rows

For a present x, set f constantly 0 and take g equal to 1 only at a chosen y. The answer is forced true exactly when y is absent from R(x). If y is present the answer is forced false for the singleton {y} and open otherwise. Thus every pair of different nonempty rows at a common x can be distinguished.

In B, the possibility of no delivery at any pair ensures that equal messages already give identical component partitions. In particular the same X vertices are isolated, so the sets of present rows agree. Any remaining difference occurs at a common present x and the row test separates it. Sending R itself attains the resulting bound of one message per nonempty relation.

In C, restrict the lower bound to relations with all p rows present. There are (2^q − 1)^p of them, and every two differ at a common present x. For the upper bound replace every empty row by a fixed nonempty subset of Y and transmit the resulting p rows. The delivered x always selects a row left unchanged. This matches the lower bound without charging for any forbidden input.

In D, a difference between an empty and a present row is detected by asking for that x. Differences between present rows are detected by the row test. Again sending R suffices.

## Hand checks and scope

For two values on either side, A distinguishes four single edges, four two-edge graphs sharing an endpoint, two perfect matchings, and one connected partition shared by the four three-edge graphs and the full graph. This gives 11. B and D distinguish all 4 + 6 + 4 + 1 = 15 nonempty graphs. C has three choices of nonempty subset on each of two rows, giving 9.

The strongest objection to a lower bound based on all relations in C is that a missing row can never be queried there. For example, {(1,a)} and {(1,a),(2,b)} can share a message in C. Their only common delivery is 1, on which their rows coincide. In B the same pair is separated without delivery by f constantly 0 and g equal to 1 only at b. In D the query 2 separates them. Conversely, the full two-by-two graph and the graph missing only (2,b) agree on every A test but differ after delivery of 2. As a further boundary check, when q = 1 the C minimum is 1 even for many earlier values, while A, B and D still distinguish every nonempty set of present rows.

These are exact counts for unrestricted messages and readers under the stated grants. They do not establish what representation a particular machine formed or used, or what would suffice if a query were known when sending, deliveries had other restrictions, or information survived elsewhere. The derivation and small cases are by hand. No implementation was tested.
