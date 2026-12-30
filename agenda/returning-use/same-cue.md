# The recipient changes while its cue stays the same

30 December 2026 · Construction before trials · [Problem](limits.md) · [Boundary](boundary.md)

Use [the four-site preparation](../../papers/one-signal-two-uses.md#one-shared-change-and-two-separate-ones) exactly. From blank give `ABC, SC, A, ?S, S?AB`. The first S response is conditional. In its absence test also the preparation replacing SC by a blank. At the last step S is made high as A and B respond to the **previous** S. Compare the intact history and three local controls at this one arrival. Withhold at A only, at B only or at both. No later local withholding occurs on those histories. For each also compare giving the withheld sites low contact then, without blocking the signal.

Repeat the following ten contacts without end.

`C, C?B, C, S?A, BC, SAB, A, S?B, SAB, AC`

Observe B at step 2, A at 4 and B again at 8. Each read has a singleton forced cue and receives the same cue on every repetition on every history. At step 2 B's response strengthens BC, so it can make the next response to C less effective. At 8 the other B response strengthens BS, which makes C more effective at B.

## Derivation

Put x=d_B(C), z=d_B(A), a=d_A(C) at entry to the block, where dᵢ(v)=Tᵢ−3Qᵢᵥ is three times the input from v.

| Who received | x | z | a |
| --- | ---: | ---: | ---: |
| A and B | 1/2 | −1 | 1/2 |
| A only | −1/2 | −1/2 | 1/2 |
| B only | 1/2 | 1/2 | −1/2 |
| Neither | −1/2 | −1/2 | −1/2 |

Write b=[x>0] and u=[a>0]. At the later B read the input numerator on A is z+b+1/2. The earlier BC increase contributed b to z and the forced BC and SAB contributed 1−1/2. The A response increased AS when present, leaving both B inputs unchanged. Write g=[z+b+1/2>0]. The two forced SAB and one BC have zero net effect on x and z together. The two forced SAB and AC have zero net effect on a. Consequently

`x next = x−2b+g,    z next = z+b+g,    a next = a+u.`

With both reached, g=1 at the first read on A since −1+1+1/2>0. Thereafter z≥1, so g stays one. With only B reached it stays one for the same sign reason. With B missed, both b and g stay zero since x is negative and g ties. Thus B at step 2 has a returning effect **10,00,10,00,…** under its local interception. Its second response at 8 always distinguishes these two original histories. A at 4 gives **10 on every round** under its own interception. It remains active under B's interception.

The compensating difference in [the inequality](boundary.md) is exactly one per block, since g occurs only on the history with B reached. There is no assertion that the entire effect on B disappears at the quiet position. Another identifiable consequence continues to operate in the same block.

## What should shift the interruption?

* In the intact history, preserve the first observed B pulse but cancel the associated BC increase. The first g now fails. The next block starts x=1/2, z=−1. The interruption moves from the second to the third. Restore BC before the further read to restore the ordinary timing. Withhold the first C pulse only at the recipient instead. This removes both the response and its change. The subsequent forced C masks the difference in previous pulses between these two interventions.
* Keep both B pulses of the first round, but cancel the first conditional BS increase at 8. The successive block starts are −3/2, −1/2 and 1/2, delaying return to round four. Compare withholding the cue A at B just at step 8 in the **second** block instead. Then x is −1/2 at entry to both blocks two and three. B returns at four either way. In both histories one BS gain is missing and the other one occurs. The forced SAB in block two replaces the previous pulses. The two altered states should now agree completely despite the different interventions.
* On a separate copy after the first step 4, replace the conditional BC and AS increases by BS and AC. All pulses and all row totals so far match. The first g is unaltered, since AB and T_B are unaltered, but x in the next block is 5/2. This exchange also changes A's future input and cannot be used to claim that A is preserved under every examiner's alteration. Undo the exchange before the next block. A time signal or total participation alone could not give both answers at the same position.
* For a matched ordinary pair of histories, at the first observed B contact change the high companion C to S and at the A contact S to C in that block only. The conditional reads have exactly their old singleton cues. The proposed exchange is made by the field itself. This changes the examiner's contacts on an explanatory control. It is not the primary test of identical repetitions.

Even here a counter can describe the ordinary pattern. The stronger test is whether the **actual** earlier response and the specific allocation of the gains help set its timing. It would be wrong to infer time perception or chosen regulation from a successful construction.
