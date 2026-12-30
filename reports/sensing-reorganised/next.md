# Which earlier contact can still affect a moving thing?

30 December 2026 · [Main result](README.md) · [The earlier order problem](../which-arrival/README.md) · [Moving lights](../../experiments/moving-lights/README.md)

**I would pursue a small test of relative order next.** There is already a counterexample on paper. Running the current rule again to see whether it loses this difference would add little. The next machine should have to do something the present one demonstrably cannot.

## A distinction the present field loses

There are four possible positions, 1 to 4. Two things occupy two of them. At each step exactly one thing stays in place. The other moves to a previously empty position. The outside process continues both individuals and rules out replacement. Those are strong assumptions. The field sees only which sites are occupied, with strong input there and low input elsewhere. No position tells it who moved.

Write 13 for positions 1 and 3 occupied. Compare these histories.

| Step | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| X | 12 | 13 | 23 | 12 | 14 | 12 |
| Y | 12 | 13 | 14 | 12 | 23 | 12 |
| Where the thing originally at 1 is in X, known to the examiner | 1 | 1 | 2 | 2 | 4 | 2 |
| Where the thing originally at 1 is in Y, known to the examiner | 1 | 1 | 1 | 1 | 3 | 1 |

The two histories start and end with the same positions occupied. Each visits 12 three times and 13, 14, 23 once each. Each contains five changes. In X the things exchange places. In Y they return to their original places.

**Why this is a decisive negative case.** Start the field in the very same state in both histories. This includes any prior differences it might have recorded between the two things. Strong and low contacts fix the pulses. Each pair adds one to its connection, independent of the previous loads. Addition in a different order gives the same final load on every connection. The final pulses are also identical. A common continuation can never distinguish X from Y inside this field. In particular, this remains true if we put independently variable marks on the two original occupants *before* the six frames, allow any common initial processing of those marks, and then allow any identical contacts at the end. No extra memory outside the field can be consulted in this proof.

The outside observer could follow the successive moves. The machine had distinguishing inputs while they occurred. The loss is therefore caused by the way this machine retains their effects. It is different from a completely hidden exchange that never reaches a sense. Adding more copies of the same complete erased state would leave the loss intact.

## The first rival worth ruling out

In X position 2 changes occupancy four times, in Y twice. A counter of changes there could distinguish this particular pair without following either thing. There is a compact way to remove that convenience.

Take the two rows as patterns in letters, substituting a, b, c, d for the numbers 1, 2, 3, 4. In the first pattern the counts of occupancy changes exceed those of the second by two at b, fall short by two at c and agree elsewhere. In each history use its own pattern three times, with a fixed at 1 and the other letters assigned successively to (2,3,4), (3,4,2), (4,2,3). Between blocks go from the end pair of the preceding block to the starting pair of the next. These moves keep position 1 occupied and are the same in both histories. Return from the last pair 14 to 12.

Now the differences of two cancel separately at each position. Each site has the same occupancy counts and number of changes in both histories, and the two full multisets of simultaneous inputs are equal. The numbers of single-site transitions of each kind also match, since initial and final occupancies agree. The first pattern exchanges the individuals three times relative to the second. The common transitions preserve the occupant at 1. The final distinction survives for the examiner. This control still permits rules that depend on the exact local order or on transitions between specific pairs.

## What to try after auditing this question

1. **Start with the previous two-inlet comparison.** In [Which earlier arrival?](../which-arrival/README.md) two complete separate lists could be identical and the relative order still matter. A common receiver there was given the full order. Here concurrent pairs are given but the field loses their order. These are different obstructions. Establish what difference must cross from one contact to another before it disappears. A given order and the ability to preserve a consequence of it are distinct.
2. **Fix the scope of the new claim.** Begin with a minimal alternative in which a recent receipt can change a connection at the *next* contact as well as on coincidence. Compare an unordered sum, an order-sensitive update and an examiner that explicitly moves a stored mark with each occupancy change. The last is an upper bound with the assignment rule supplied. Do not count it as discovery. Audit where the update gets its timing, which positions it can compare and whether the rule itself already says where a property goes.
3. **Make a mark matter.** Vary two earlier properties independently, including cases where both agree. After a common ending let a new contact at one of the two occupied positions affect an ordinary operation. Require a pre-existing difference in what that operation can receive or transmit. Test whether exchanging the earlier properties exchanges which contribution affects the same physical ending, and repeat with either destination. The investigator will know the true path. No order label, target answer or question goes to the receiver.
4. **Try to defeat the proposed route.** Include both patterns, renamed positions and the repeated control. Hold the current pulses fixed, remove and restore the proposed old contribution before the new contact, and look for a cheaper description that gives all the effects. An order-sensitive signal that merely says which row occurred would fall short of differential use of the two earlier properties. A single bit can in principle represent the final permutation of two known things. Such a bit alone does not explain how the system obtains it or binds it to those properties.
5. **Keep a genuinely ambiguous alternative.** Permit instantaneous hidden replacement with the very same accessible contacts. Any claimed reliable assignment in both versions would imply access beyond the stated inputs or a faulty test. In the visible-movement case, reversing a path should change the result only where it changes the relevant assignment. Interchange of names alone should not affect it.

This is a proposal, with the impossibility for the present field derived by hand. No moving version of the field has been run. The next comparison belongs with the existing relative-order question. A long GPU survey would become useful only once there were competing mechanisms and a family of histories large enough to distinguish their failure conditions.
