# What has to match when the same contacts affect different histories?

30 December 2026 · After review of [the protection question](protection.md) at c423b58. These are hand deductions before the new comparisons. The original construction and its initial comparisons are unchanged.

## Stronger obstruction

Take H for both reached and M for B alone. In round two at entry x_H+z_H+a_M = −½+1−½=0. For any **same additive change** on the two tables, even if x changes,

`Δ(x_H+z_H+a_M) = (−ΔT_A+ΔT_B−3ΔT_C+3ΔT_S)/2.`

Indeed the three edges subtracted in these numbers are AB, BC and AC, and twice their sum is T_A+T_B+T_C−T_S. B's permanent silence at step 2 from round two on H requires x_H≤0 and z_H≤−½. A larger z_H makes g active and it keeps raising x_H until that response returns. Conversely these two inequalities give b=g=0 indefinitely.

Thus with every total fixed we must have a_M≥½, even if x_H is allowed to change. Since a_H=a_M+2 under the common change, both give a pulse at A. To keep A dependent, a_M must be nonpositive. If only S's total can differ, its change must therefore be at most −⅓, and actual totals change by integers. A decrease of at least one is required. If x is also held, the bound is −⅔. Holding a as well requires at least one even for fractional changes. The [step 9 proposal](protection.md) attains all three integer bounds.

In the case with x held, put s=ΔT_S and t=ΔAB. Then Δz=−3t, Δa=3t+3s/2. For s=−1 we need ½≤t≤⅔. On ordinary reachable tables with BC unchanged, t is a multiple of ½, since the only changes by thirds affect every link identically. Thus t=½. This explains why the B-only history still has positive g while H does not. The difference between H and M was already present in the **signed numbers** at B's second read. H receives half a unit more on AB and half a unit less on BS at the original receipt. The change of contacts makes the earlier difference affect whether B fires. The ordinary numbers at that read differ by 1½ even before the change. A's response at step 4 adds only AS. At step 7 A is forced. With these contacts the new effect at B need not be mediated by that continuing response at A.

## Three additional controls

* To test whether losing a unit at S itself accounts for the change, replace first-round steps 5,6,9,10 by `ABC, BCS, ACS, AB`. The first two groups still add ½ to z in total. Compared with the step-9 proposal the four groups add just one extra CS. Only C gains one relative to the original totals. Check every receipt subset. All later conditional inputs and pulses should agree with the step-9 proposal after the next forced C. This is a separate change of contacts.
* For common contacts that do **not** add the same changes, use `AC?S, A?BS, BS` at 6,8,10 only. From H and M at 6 S sees BC with 1½ and −2. At 8 S sees A with −2 and 2. The three groups should therefore be ACS, AB, BS versus AC, ABS, BS. Relative to the usual histories the two changes are t=½ and t=0. Each preserves every total and x on its own history. A's dependence survives and B stops on H. This adds conditional responses and may change B on the controls that originally missed B. Examine them explicitly.
* A different common first round `C C?B C BS?A SAB SAB A ?B BC AC?S` makes S receive BC at the last step on H and M with inputs 1 and −2. Its two tables should show the same two changes. Examine all four histories and state where the match breaks. Changes to B's step-8 activity in round one are allowed in this comparison.

Also examine the two missed controls on the earlier ordinary substitutions. The six-read change puts an extra unit on S in total when A received but B missed. The late exchange via `A?B, CS` at 8,10 moves one total from A to S when B missed. Claims of equal totals must specify which histories were compared.

**Tests against this account.** Compare every conditional input after round one to the exact recurrence. Check full pattern slopes for all histories, after the initial changes. Compare totals and tables separately to the original for each receipt combination. Check the outcome at B with and without blocking A at step 4. A failure of a claimed matched table, a changed conditional response in a claimed match or a dependence with the wrong direction would contradict the corresponding new prediction. None of these alternatives places a comparison, memory label or desideratum in the field.
