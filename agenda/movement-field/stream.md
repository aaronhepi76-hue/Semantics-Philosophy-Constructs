# How long can the two sites keep alternating?

31 December 2026 · Continuation of the [four-picture proposal](alternation.md). [Challenges](stream-tests.md)

Already seen on rings of size 5 to 12. Four distinct positions allow A,B,A,B after cue B. Four dark pictures also allow it. In 0,1,1,2 the fourth position is left without a companion. The subsequent two-wave activity was designed for a particular four-picture input. This question concerns the earlier action **during the film**, before any of the later contacts. In particular it is not a prediction of accurate motion comparisons on long films.

Keep the preparation, including the two BR exposures. At each opportunity A and B are intermediate. All else is low except for at most one visual receiving high. A dark picture is different from giving all sites low intensity. Begin with B alone and call A the intended companion on odd opportunities and B on even opportunities. Reverse these names in the assignment of times, without changing their links, if the initial pulse is A. The prediction concerns exactly one intended helper at each opportunity. It includes no reset and no decay.

## Conditional record

As long as the intended sequence persists, let \(N_h\) count past **lit** pictures accompanied by h and let \(M_h(i)\) count their occurrences at i. The investigator computes these numbers. The field does not receive them. The AB link remains zero. Each lit contact adds one unit to the active helper's row and its link to the lit position. Darkness adds nothing.

| h | Starting row sum | Initial visual strength | \(L_h\) | \(U_h\) |
| --- | --- | --- | --- | --- |
| A | \(2n\) | \(4/3\) | \((2n-28)/3\) | \((8n-28)/3\) |
| B | \(n+2\) | 1 | −5 | n−3 |

With D=n+7, L is the row sum minus D times the initial visual strength. U uses twice the row sum. Immediately after a lit opportunity i with companion h, count that opportunity too. For g the other companion, the next responses stay in sequence exactly when

\[
L_h+N_h-D M_h(i)\ \le 0,\qquad
U_g+2N_g-D M_g(i)\ > 0.
\]

The left sides are the drives times D. The previous companion sees the one visual pulse. The other site sees both pulses. After darkness a single companion was active, so its own drive is zero and its partner has positive drive. This proves by induction an if-and-only-if condition on the film up to the **first** lost alternation. On a finite film check every lit contact with a successor, even if all remaining pictures are dark. On a continuing film check every lit contact. Failure of the first inequality alone gives two companions. Failure of the second alone gives none. Both failing would give just the previous companion again. The expressions cease to describe the new state once alternation has failed.

## A finite test for indefinite repetition

Choose a period of the picture stream that also preserves parity, doubling an odd period as needed. Count \(a_h\) lit pictures with h and \(b_h(i)\) such pictures at i in one period. After a possible finite prelude in which alternation survives, check one full period, including both the transition **into** the period and the test immediately after its last picture. See the [boundary checks](transition.md). Include the prelude's increments in these first checks.

Each repetition changes the self expression at a given lit phase by \(a_h-D b_h(i)\) and the other expression by \(2a_g-D b_g(i)\). Therefore exact alternation continues forever if and only if all initial tests pass, every self change is nonpositive and every other change is nonnegative. A wrong sign forces a finite failure. When both roles visit i, each must visit it at least a fraction \(1/D\) and at most \(2/D\) of its own lit pictures. These frequency conditions alone cannot repair a bad first period.

This calculation separates the immediate change from an accumulated effect. A large number of exposures with one companion elsewhere can raise its entire row mean enough for it to fire a second time at a new place. Too many earlier encounters with the other companion at the same place can instead suppress that other site.
