# Can the right assignment be recovered without following either thing?

30 December 2026 · A deduction made while reviewing [the proposed movement comparison](next.md). It changes the proposed test before building another receiver.

**Yes, under a specific restriction.** Let two things occupy two distinct positions among any number of positions. At every move exactly one stays where it was. The other moves to a previously empty position. There is no replacement. The system receives occupied positions, never names. First suppose we end with the same two positions occupied as at the beginning. We want to distinguish whether the occupants exchanged places.

A way of working it out needs very little from each position. Count how often that position was occupied at three consecutive samples. Count overlapping triples. Include the comparison across the end of the path, using the first frame *after* the start once more after the final frame. The final frame already repeats the starting positions. Add the counts for the positions.

**Subtract this total from the number of moves. An odd remainder means the occupants exchanged places. An even remainder means both returned.** Only odd or even matters. The rule works however many times the two move and however many positions they can visit. It needs the stated conditions, including which observations follow which and where the episode closes.

## Why it works

For each move there is exactly one position shared between the frames on either side of that move. Call it the stationary position for that move. Consider two successive moves.

* If the same position is stationary both times, it is occupied in all three frames. The same individual stayed put in both moves.
* If the stationary position changes, the stationary individual changes. The two stationary positions occur together in the middle frame and contain different occupants.

There are only two individuals. Every interior change of stationary position therefore switches which one is stationary. The parity of the number of these switches tells us whether the last stationary individual was the first one.

One more comparison is needed. The last stationary position and the first stationary position can themselves be the same or different. In the common endpoint pair, the original occupant of the last stationary position was the first stationary individual if those positions agree, the other one if they differ. Consequently the final occupants are exchanged exactly when the number of interior switches **plus** this last position difference is odd. This last comparison is about positions. Assuming the same person at the same place across the closure would beg the question.

Each of the cyclic comparisons contributes either one three-frame occupancy somewhere or one change of stationary position. There are as many such comparisons as moves. This gives the subtraction rule.

## A worked case

In the first of our two short paths, the positions occupied at each step are

```text
12   13   23   12   14   12
```

The five stationary positions are 1, 3, 2, 1, 1. Counting the last-to-first comparison too, there are two agreements and three switches. The occupants exchange. In the second path

```text
12   13   14   12   23   12
```

the stationary positions are 1, 1, 1, 2, 2. Three agreements and two switches. The occupants return.

**The move count matters.** Take 12, 23, 13, 12 once and then consider going around that same circuit twice. Neither path has a three-frame occupancy, even across the closure. One circuit exchanges the occupants, two restore them. A single bit that changes on each move can retain whether the number is odd.

A device could leave two original properties at their original places, count these agreements and moves and use a switch at the end. Correct use of a property at that endpoint cannot tell us whether the device kept moving a property along with its bearer. The counting rule, access to successive local frames, knowledge of closure and a way of applying the result would be provisions.

## Even every one-step pair count can be insufficient

Here are two longer paths.

```text
P   12   24   14   34   13   23   12   13   14   12
Q   12   24   12   14   34   14   13   23   13   12
```

An independent way to check the endpoints is to follow the occupant originally at 1. In P its positions are 1, 4, 4, 4, 1, 2, 2, 3, 4, 2. In Q they are 1, 4, 1, 1, 3, 1, 1, 2, 1, 1. Both paths obey the rule. P exchanges and Q returns.

They use the same complete set of frames with the same multiplicities. Now count every time an occupied site on the left of a step is followed by an occupied site on the right. Include comparisons of a site with itself. For **both** histories the counts are

| Earlier site | Later 1 | Later 2 | Later 3 | Later 4 |
| --- | ---: | ---: | ---: | ---: |
| 1 | 3 | 3 | 3 | 3 |
| 2 | 3 | 2 | 1 | 2 |
| 3 | 3 | 2 | 2 | 1 |
| 4 | 3 | 1 | 2 | 2 |

The endpoints match, so each site's earlier and later occupancy totals also match. Thus all four combinations of occupied and unoccupied agree in frequency for every earlier-site and later-site pair. The closing comparison from the last to the first *subsequent* frame is identical if included. The present field plus any number of sums of fixed functions of **one earlier binary contact and one next binary contact** has the same remaining information for these paths once the current contacts are the same. This assumes no retained information about their order beyond those sums. Adding unvisited positions preserves the counterexample for any number of positions at least four.

**When the comparison applies.** It is after the last transition has entered the sums. At the preceding step the occupied positions differ. One can append 13 then 12 to both histories if the receiver retains the immediately preceding frame too. This adds the same transitions and takes one occupant out and back, preserving the opposite assignments. A richer state can still distinguish the earlier paths.

The counts of cyclic three-frame occupancy, summed across sites, are 4 and 3 in the original paths. Subtract from nine moves. Five switches give an exchange and six give a return. That is a precise separation between two forms of memory for this task.

## What the argument leaves open

It would be a mistake to conclude that three successive moments are absolutely necessary. Give positions a fixed order. Keep a bit, initially zero. At each step change it exactly if the position that stayed lies strictly between the departing and arriving positions in the chosen order. This is precisely when the occupants reverse their order. The bit tells which of the two original ranks now occupies each current rank, even before the end. It uses a richer joint comparison of two complete frames. Changing the arbitrary ranking consistently cannot change the physical assignment.

Nor is closure needed for every version of the local calculation. In a nonempty open path, remember which starting position was stationary on the first move and which current position was stationary on the last. Compare the interior switches only. Even means the occupant of that last stationary position came from the first stationary position. Odd means it came from the other start. This gives another way of applying an old property without taking it through every intermediate position.

The endpoints carry additional information in this open version. The paths 12, 13, 23, 24 and 12, 13, 34, 24 have the same length, first move, final frame and zero three-frame counts. Yet the occupant originally at 1 finishes at 2 and 4 respectively. The latest stationary positions differ.

The stated calculation need no longer work if two things move at once, if they can be silently replaced, or if an interval of no movement is treated as a move. In the last case a repeated frame can have two occupied positions in common with the next. A more permissive world would need a new argument. For three or more moving individuals a switch in who stayed no longer identifies the next individual by elimination.

## Check planned before adding the calculation to this package

The examples and the parity argument came from examination of the proposed next test, including an earlier finite enumeration. This is a check of a known mathematical result, with no independent discovery claim. Enumerate every path on four positions starting at 12 through nine moves. Compare direct following with the rank and open calculations on every prefix, and with cyclic local counts at every nonempty return to 12. Check the complete earlier-to-later binary tables in P and Q, their different assignments and the original short and repeated examples. A single legal counterexample refutes the relevant formulation. No new sensing rule or moving receiver is tested here.

## Outcome of the mathematical check

[Independent arithmetic](../../experiments/sensing-reorganised/evidence/order.py) · [Counts and paths](../../experiments/sensing-reorganised/evidence/order.json)

The computations agree on all 349,524 nonempty paths of lengths one through nine beginning at 12 on four positions. Of the 58,140 returning to 12, 28,900 exchange the occupants. This is a finite check of the scope of the argument. The proof covers arbitrary path length under its conditions. The examples P and Q agree on all 16 binary transition tables. In particular, the fact that each table separately loses the assignment is compatible with a joint comparison of consecutive frames retaining it.
