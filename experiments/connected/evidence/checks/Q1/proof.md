# Q1 r1 — what survives saving only the connected pieces

This is a hand derivation. I take the pieces to be (a,x) and (y,d) in A,B order. The visible replies are (a,s) and (d,t), with s = ux and t = (1−v)y. A later occupied slot always tells the receiver to keep the row named by its bit. Its source may be x or d. An empty slot leaves the table alone. The output 1 means forced equality, 0 means forced inequality, and open means that both outcomes occur. An empty table means contradiction for every comparison.

## How to reproduce the tables

Hold a,d fixed. Each two-digit entry below denotes xy. The number in parentheses counts the switch settings that produce the entry. During calibration the receiver retains presence only. The two deliveries include a,d, so their four possible values contribute four copies of each row of this table.

| s t | Common switches | Independent switches |
|---|---|---|
| 00 | 00(2), 01(1), 10(1) | 00(4), 01(2), 10(2), 11(1) |
| 01 | 01(1), 11(1) | 01(2), 11(1) |
| 10 | 10(1), 11(1) | 10(2), 11(1) |
| 11 | empty | 11(1) |

With a common switch, u = 0 gives (0,y) and u = 1 gives (x,0). With independent switches the two coordinates can separately be passed or suppressed. These choices prove every inclusion and exclusion in the table. There are 32 and 64 runs counting settings, or 28 and 36 labelled demonstrations after repeated settings with identical deliveries are collapsed. These counts imply no probabilities.

Treat the two rows and the two columns as separate vertices. The only change on filling in all pairs in each connected component is the addition of 11 to common 00. This happens before the later slot. Recomputing components after first filtering the original pairs would be a different procedure.

For a nonempty table, equality of f(a,x) and g(y,d) is forced if it holds along every edge. This requires a common bit on all vertices of each component. Forced inequality reduces to the same test with g complemented. Hence filling the missing pairs preserves every immediate equality report. With a later row 1 at common 00 the original table leaves only 10, while the filled table leaves 10 and 11. The former forces x ≠ y and the latter leaves it open. Row 0 leaves 00 and 01 in both. No other entry changes on filling.

## All independent Boolean functions

There are 16 choices of f on four pieces and 16 of g. At fixed a,d only two values from each function are used, so each of the 16 reduced comparisons on the four vertices occurs 16 times among the 256. For a connected support touching k vertices there are two choices of the common bit and 2^(4−k) choices on unused vertices for each forced outcome. All nonempty supports here are connected.

| Remaining support | Forced 0 | Forced 1 | Open | Contradiction |
|---|---:|---:|---:|---:|
| Three or four edges | 32 | 32 | 192 | 0 |
| Two edges along one row or column | 64 | 64 | 128 | 0 |
| One edge | 128 | 128 | 0 | 0 |
| Empty | 0 | 0 | 0 | 256 |

When the actual pair uses a missing vertex, half of each forced class is wrong, by toggling the function on that vertex alone. When both vertices remain in the same component, no forced answer is wrong, even if the actual edge is missing. A contradiction is counted separately. Moving from one edge to a two-edge row loses 128 forced answers per affected run. On the properly calibrated common supply, the truthful slot makes this difference in 4 runs and the misattached slot in 8. The independent supply with its own calibration makes no such difference. With common calibration on independent runs the corresponding counts are 12 and 18.

In the following tables C and I denote common and independent switches. The first letter gives the run and the second the calibration. E retains exact pairs and F fills components. An asterisk covers both. The slot column gives its actual source. Each run contributes 256 comparisons to this first table. “Wrong” counts false forced answers among the forced columns, combined across both outcomes. Each outcome accounts for half.

| Run/calibration | Saved | Slot | 0 | 1 | Open | Contradiction | Wrong |
|---|---|---|---:|---:|---:|---:|---:|
| CC | * | empty | 1536 | 1536 | 5120 | 0 | 0 |
| CC | E | x | 2816 | 2816 | 2560 | 0 | 0 |
| CC | F | x | 2560 | 2560 | 3072 | 0 | 0 |
| CC | E | d | 2816 | 2816 | 1536 | 1024 | 1408 |
| CC | F | d | 2304 | 2304 | 2560 | 1024 | 1024 |
| II | * | empty | 3200 | 3200 | 9984 | 0 | 0 |
| II | * | x | 5120 | 5120 | 6144 | 0 | 0 |
| II | * | d | 4480 | 4480 | 5376 | 2048 | 1920 |
| IC | * | empty | 2688 | 2688 | 9984 | 1024 | 0 |
| IC | E | x | 5376 | 5376 | 4608 | 1024 | 512 |
| IC | F | x | 4608 | 4608 | 6144 | 1024 | 0 |
| IC | E | d | 5376 | 5376 | 3072 | 2560 | 2944 |
| IC | F | d | 4224 | 4224 | 5376 | 2560 | 1920 |

For example, CC with the misattached bit and exact pairs has 12 two-edge rows, 16 singletons and 4 empty results. Of these, 2 rows and 10 singletons omit an actual vertex. Hence 2×64 + 10×128 = 1408 wrong forced answers. To reproduce all rows, take each actual xy in the first table with its multiplicity, use the saved calibration column for that st, fill it if specified, and keep the indicated row if occupied. For d as the source use two copies with d = 0 and two with d = 1. Apply the support counts above. Dividing the full comparison counts by 16 gives the counts for unrestricted unary functions of x and y alone.

## The single comparison x = y

Here a run contributes one answer. The last two columns give false answers within the first two counts. A two-edge row or column always leaves this comparison open. A singleton gives precisely the equality of its two coordinates.

| Run/calibration | Saved | Slot | 0 | 1 | Open | Contradiction | Wrong 0 | Wrong 1 |
|---|---|---|---:|---:|---:|---:|---:|---:|
| CC | * | empty | 0 | 0 | 32 | 0 | 0 | 0 |
| CC | E | x | 8 | 4 | 20 | 0 | 0 | 0 |
| CC | F | x | 4 | 4 | 24 | 0 | 0 | 0 |
| CC | E | d | 12 | 4 | 12 | 4 | 6 | 2 |
| CC | F | d | 4 | 4 | 20 | 4 | 2 | 2 |
| II | * | empty | 0 | 4 | 60 | 0 | 0 | 0 |
| II | * | x | 8 | 8 | 48 | 0 | 0 | 0 |
| II | * | d | 6 | 8 | 42 | 8 | 2 | 4 |
| IC | * | empty | 0 | 0 | 60 | 4 | 0 | 0 |
| IC | E | x | 20 | 4 | 36 | 4 | 4 | 0 |
| IC | F | x | 8 | 4 | 48 | 4 | 0 | 0 |
| IC | E | d | 24 | 6 | 24 | 10 | 12 | 4 |
| IC | F | d | 6 | 6 | 42 | 10 | 2 | 4 |

For CC with exact pairs and d in the slot, st = 00 with d = 1 forces 0 on eight runs. Four of these have actual xy = 00 and are wrong. The st = 01 runs force 0 if d = 0 and 1 if d = 1, with two wrong of each kind. The st = 10 runs contradict d = 0 and otherwise stay open. Filling only removes the eight forced 0 reports at st = 00. For counts by distinct labelled demonstration, set every nonzero multiplicity in the first table to one. For example the CC misattachment then gives (10,4,10,4) with six wrong on exact pairs and (4,4,16,4) with four wrong on filled pairs.

## Separating cases and limits

In lexicographic old,new order, the first possible wrong attachment is old 00, new 01. Here x = y = 0, d = 1, and both gated replies are zero for either common switch. Treating d as x leaves just 10 in the exact table, falsely forcing inequality. The filled table stays open on x = y but still falsely forces inequality for x compared with the constant 0. Old 00, new 11 with u = v = 0 gives st = 01. Both tables then take d = 1 to force equality, though x = 0 and y = 1. Old 01, new 00 with u = v = 1 gives st = 10, so d = 0 causes contradiction.

Independent runs calibrated as common give four immediate contradictions at st = 11. At st = 00 the true 11 edge occurs on four runs, one for each a,d with (u,v) = (0,1). Both endpoints survive in the common component, so this omission creates no immediate wrong forced answer. A truthful x = 1 now leaves just 10 in the exact common table and wrongly forces inequality on all four. Filling conceals this particular calibration error and still cannot admit st = 11.

The strongest objection to a general claim for exact storage is that its extra conclusions require the calibration to cover the run and the slot to refer to the stated row. The tables show both failures. A slot carrying d can equal x by coincidence, and when they differ, the resulting transcript can still match an honest run on different pieces. Neither false attachment nor a change of switch law is always detectable from a single transcript. These calculations assume complete demonstrations, Boolean functions chosen separately on the two pieces, and one later row restriction. They establish no advantage over other encodings preserving the same distinctions, no inference of a switch law, and no autonomous choice of a question or goal. The counts are derived by hand, with no program run.
