# Did rough arithmetic create the sign?

31 December 2026 · Analysis prompted by the [negative occurrence](negative.md), after the first count. The original trial concerns specific bounds. This follow-up concerns an explanation of the sign.

The seven-per-side picture is a filled four-by-four with its upper and lower right corners absent. The vertical step in column three, between rows two and three, occurs in one of the twelve complete movements. Its final difference is negative for both rules. Is that an accident of the chosen scale? Try to show that it stays negative under every valid bound (K at least 7 and D at least 4, D at most K).

Take an exactly balanced reference calculation in the proof, with a small unknown amount t on this step. Use reflection in the horizontal midline. Try to solve the seven equations obtained by treating the other steps as having contribution equal to their scaled difference. Require all those steps to be present, individually possible, and their reference differences safely above the small floor. If any fail, the proposed argument is incomplete.

Compare with an actual rest state. On steps where actual and reference contributions differ, the larger contribution has the larger difference by monotonicity. Cut the points according to the excesses of their numbers over their reference values. Every changed amount crossing the cut should act in the same direction. This should bound the discrepancy at each step by the total error of the points. If actual steps on a short alternate path around the central one remain in the region of slope one, that path bounds the difference on the central step as well. Try to force a strict sign under the loosest permitted error. A legal bound with a nonnegative final central difference refutes the stronger statement.

This is a proof attempt and exact arithmetic check, not another survey.
