# A chain does not need a length to preserve every marked choice

31 December 2026 · Proposed answer before trials. [The question](topology-question.md) · [Scope](scope.md)

## Statement

Let G be a finite graph of possible movements between early and late points. Every point is to be used exactly once. A legal movement is any selection with exactly one incident selected edge at each vertex. Mark any set of edges, including their endpoints. We want all the patterns of presence and absence on those marked edges that can occur together.

Keep the underlying space of lines up to stretching and inserting or removing unmarked points of degree two. Keep each marked edge as one particular edge. Keep the early or late role of each branch, end, isolated vertex and marked point. Then **the resulting arrangement determines every joint pattern on the marked edges**. The numbers of unmarked degree-two points along the lines need not be given. Positions, distances, bends and compass orientation are unnecessary once we have this much information about the potential contacts.

There are two qualifications. If the query concerns whether two positions were adjacent to begin with, the distinction between one edge and a longer line must be retained. If an earlier colour can vary inside a removed chain, its contribution cannot in general be recovered without an additional record. Designate the steps or values to be tested before making the reduction.

## Proof

A point of degree two requires exactly one of its adjacent steps to be selected. Along a chain with only such interior points, consecutive bits of selection alternate. The two incidences at the **ends of that chain** therefore have equal bits when the chain contains an odd number of edges, and complementary bits when it contains an even number. Endpoints on opposite sides of the early and late division give odd length. Endpoints on the same side give even length. No separate parity bit is needed when the roles survive.

Keep separate incidences on parallel chains and on a line returning to the same retained point. At every retained point require the sum of incident bits to equal one. An isolated point makes this impossible. A marked edge has the same bit at both ends. Require each unmarked chain's endpoint relation as given above. A connected part without any retained vertex is a circle of even length. It always has exactly two choices.

Every complete movement satisfies the reduced conditions. Conversely every solution extends uniquely down every chain using alternation. The two choices on each unmarked circle can then be made independently. Thus the solution sets on marked edges agree, and even the multiplicity of completions is determined if the unmarked circles are counted. A returning chain uses two incidences at its one retained point. Its opposite bits jointly consume one place there.

Two arrangements with the same reduced description need not have the same duration, transient activity, gains or sensitivity to interruption. A history in which a light can disappear can violate the vertex condition on which the reduction depends. A different permitted step length changes the initial graph. If the graph is still finite and bipartite with every point used once, the same reduction applies. This is a calculation by the investigator.

## A general region

Split the edges between a region and the rest, meeting only at a set B of common vertices. A complete internal record can be defined by which subsets U of B can be served inside while every strictly internal point is covered once. Retain marked choices jointly with these subsets, or put the marked edges outside. The rest must serve exactly the complement of U. Restriction followed by union proves this is sufficient. A line is a special case with two exposed ends.

In unrestricted bipartite contexts a separate private leaf on each boundary point outside U, and no other external requirement, isolates one entry. This establishes necessity for deciding feasibility in that class of tests. A promise that all tested films are legal, an inability to attach those leaves on a specific grid or a restricted set of observables could invalidate this necessity argument. The purpose of a later mechanism is not automatically to make this entire table. Nothing in the proof requires a table as a data structure.

## Joint tests

A square-lattice example has rows written as follows. Lowercase means earlier, uppercase later. Horizontal and vertical neighbours are eligible.

```
A a B b
c C d D
E e F f
```

Select the three marks cA, bB, dC in that order. In source order abcdef, target strings ADEBCF, CBADEF, BDACEF and ABECFD are proposed witnesses for 000, 110, 101 and 011 respectively. Check them directly. These four possibilities make all four patterns possible on every pair. Yet 111 leaves earlier a with none of A,B,C. Thus accepting a proposed joint pattern whenever each of its pairs passes can give a false positive. This does not deny that the complete list of permitted named links plus the one-to-one rule recovers the set of complete movements.

A still smaller illustration for colours is the cycle around the outside of a three-by-three square. Number the places in order 0 through 7. Odd positions are early. Make 1 and 5 red. Each even position can receive red or blue. Red at 2 and 4 would require opposite rotations. Red at 2 and 6 can occur together. This separates the set at each position from joint use.
