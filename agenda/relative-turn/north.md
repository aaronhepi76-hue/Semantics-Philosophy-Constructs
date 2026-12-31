# One heading against all three others

31 December 2026 · [Question](singleton.md). This candidate came from a hand construction before any search for loops. An independent coordinate check is needed. The earlier search for an example is unnecessary if this example holds. No minimality claim is proposed.

East increases x, south increases y, even coordinate sum is earlier. Every spatially adjacent pair at unit axial distance counts. For the one-bit input give a high signal just on a step from earlier to later pointing north. A traversal along an indexed path consequently has a high bit at a north move of even index or a south move of odd index when it starts earlier. Number from zero.

Let F(V) be E3 V E V E V E V E3 with V a single vertical move in each occurrence. Trace these paths, returning to the given starts.

```
Middle from (0,0)
S3 W12 S W4 N W12 N3 E3 S F(N) S E4 N F(S) N E3

Left from (−32,0)
S3 W12 S W3 N3 E12 N E3

Right from (6,0)
S3 E12 S E3 N3 W12 N W3
```

Join (0,0) to (6,0) by N2 E6 S2 and (−26,0) to (−32,0) by N2 W6 S2. Attach a single leaf north of each connector midpoint. Include all intermediate unit points. The middle has length 76, with its second attachment at step 38. The small loops have length 38. There are 172 sites including the connectors and leaves.

Only four indices per 38 steps should have the high bit, 1, 15, 20 and 34. For instance, in the middle the extra north moves on the upper staircase start at odd indices and the extra south moves start at even indices. At each connector only the first and last steps are high. The leaf is earlier than its midpoint and its bit is low. For inducedness check that nonadjacent parts do not meet. The long lower run stays at y at least 3 apart from its two end walls. The upper path is at y at most 1, with the staircases separated from the walls and from the bent ends of the connectors. The two short loops lie outside the long one. A complete coordinate check will be decisive.

Mark step zero of each short loop in A, and steps zero and 38 of the long loop in B. All four marks point south and have the same low bit. Project the marked circuits onto one 38-step circuit, the unmarked circuits onto another. Project both connectors from marked to unmarked, reversing the indexing when needed. This preserves all contact kinds, time roles and multiplicities. It need not preserve turns, which are withheld in this comparison. Each type has two copies. Thus every available local history has the same population, including on the marked steps.

A forced leaf leaves four internal points to be paired off on each arm of each connector. No loop uses any of these connectors. The alternating choices again give counts of 2,4,2 or 4,0,4. If the example holds, rotations and exchange of the two bit values cover all one-versus-three partitions. Along with the two equal-size partitions this exhausts nonconstant binary functions of an axial heading. The classification concerns a fixed identical partition of headings on the original contacts, with marks and time roles given separately. An apparatus that also recognises the axes, knows the directions of other incident steps relative to that signal, or counts absent dark locations has extra information.
