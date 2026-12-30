# When can the effect of a single arrival return?

30 December 2026 · [Report](../reports/returning-use/README.md) · [Arguments before trials](../agenda/returning-use/boundary.md) · [Evidence](../experiments/returning-use/README.md)

## Claim and domain

One delivery of a pulse at two recipients in the ordinary field can have a **continuing** effect at one and an **intermittently recurring** effect at the other, under indefinitely repeated identical external contacts. The intermittent effect can be one-directional. It can occur with a fixed set of incoming signals. There is a restriction if only a single response varies in each repetition.

Use the [ordinary rule](one-signal-two-uses.md) with n≥2 sites, previous pulses and nonnegative symmetric connections Q initially zero. Put Tᵢ equal to the row sum. For the set P of previous pulses excluding i, write

`dᵢ(P) = |P| Tᵢ − (n−1) sum of Qᵢⱼ over j in P.`

At intermediate contact a positive value alone elicits a response. High always elicits a response and low never does. All responses are calculated before any change. A responding group of size g≥2 adds 1/(g−1) to each pair in that group. Other connections do not change. Below, `C?B` means high at C, intermediate at B and low elsewhere. Nothing in this notation presents a question to the field.

Contrast one history with a copy missing one delivery of a conditional sender's pulse at a specified recipient. Keep all external contacts identical. For the same site and position in each repeated block, 10 denotes a response only with the original delivery, 01 the reverse. Both are effects on that response. Write agreement for either 00 or 11. Call the effect one-directional if only one of 10 and 01 occurs. Compare the companion response against its **own** missing delivery.

## Obstruction for any number of sites

Suppose the incoming set for the specified response is fixed and, between consecutive occurrences of it, every contribution to its signed number is fixed except the increment that depends on whether this response occurred. More precisely assume

`x next = x + b + c [x>0]`

with the **same constants** b and c across both histories and all rounds, x being the signed number just before the response. Fixed incoming signals and a block in which only this one response can vary suffice for this form. The increases for every other step are fixed, and the two possible increases for this step are fixed. The signed number is linear in the connections.

Under these assumptions one-directional effects separated by agreement cannot recur infinitely often.

* For c≥0 the map is increasing, so each history is monotone from its first step under this map. Start at a 10. To reach 00 the higher number must have fallen and can never become positive again. To reach 11 the lower must have risen and can never return to silence. Order is preserved.
* For c<0 write h=−c. Before the next opportunity the difference of the two numbers is Δ₀−h(N₁₀−N₀₁), with Δ₀ the initial difference and N the counts to date. A 10 requires this expression strictly positive. In the absence of a 01 there can be at most max(0,⌈Δ₀/h⌉) such responses. Exchange the histories for the opposite direction. In particular infinitely many of either orientation require infinitely many of the other.

More generally allow the remaining displacement b to differ between histories and rounds. A further 10 requires

`Δ₀ + sum of (bₜ − b′ₜ) > h(N₁₀−N₀₁).`

Thus if the response itself subtracts a fixed h>0, infinitely many 10 with no 01 require an unbounded cumulative difference in the **other** displacements. There need be no unbounded instantaneous difference at the chosen read. A different incoming set at that read falls outside this inference.

## A construction attaining the compensation

From blank give `ABC, SC, A, ?S, S?AB`. The first conditional S response occurs because its connection to A is zero while T_S=1. The two recipients then respond to S, each with T=1 and zero connection to S. Repeat

`C, C?B, C, S?A, BC, SAB, A, S?B, SAB, AC.`

Let x,z be B's numbers for C,A respectively and a be A's number for C at entry. Put b=[x>0], u=[a>0] and g=[z+b+½>0], the three conditional responses in chronological order. Adding the pair increments gives

`x next=x−2b+g,   z next=z+b+g,   a next=a+u.`

For example, the forced BC and two forced SAB steps contribute −2+1+1=0 to x. To z these give 1−½−½=0, with only the first two of those terms before g. For a the forced SAB twice and AC contribute 1+1−2=0. The [full derivation](../agenda/returning-use/same-cue.md) also covers the two singly reached histories.

When both receive, (x,z,a) starts at (½,−1,½). Thus g=1 immediately, then z≥1 ensures g=1 forever. The two possible x are ½ and −½ in alternation. When only A receives the triple starts at (−½,−½,½), so b=g=0 forever. Every two rounds the extra two g responses exactly make up for the one extra b reducing x by two. The difference of the two x values stays bounded. A has positive a forever if reached and −½ forever if missed. Thus its own dependence persists.

This calculation explains why exchanging BS and AC for AB and CS after round one matters. x stays at −½, but z falls from 1 to −2. Now both b and g remain zero. This conclusion applies to the prescribed future. It says nothing about recovery on other contacts.

## Two independent qualifications

* In the [five-site field](../agenda/returning-use/changed-cue.md), the original delivery opportunity is itself repeated. The sender at that opportunity becomes silent after the first round. With B reached the conditional C response is c=[z>0] for z=C's number for D. The B response is b=1−c, since B's number for DS is permanently positive and that for DSC permanently negative. Now z next=z−c+b from z=0. This changes B's senders every round. When B missed the original delivery, z starts nonpositive and B's number for DS is zero. Both responses stay silent. The two selected effects have the same pattern as above.
* The [six reads](../agenda/returning-use/one-number.md) use just one changing number for one recipient's entire set of responses. Its successive initial values ½,1,0,½ give the repeating first response 110. With the original delivery missing, −½ returns to itself. This involves several varying responses within the block. The obstruction counts variable contributions to the displacement, not dimensions of a description.

## Why a finite check can settle an infinite repetition

For each proposed repeating pattern check the entire prefix and one period, including every conditional position. Let M be the total increase of the table during that period. Its first contact here is forced, so its input pulse set is immaterial. For every intermediate position with incoming P the signed number after another copy of the period would be its previous value plus dᵢ(P) evaluated on M. Require a nonnegative increment for every positive value and a nonpositive increment for every zero or negative value.

These tests suffice. By induction through the next copy each preceding pulse set after the first step agrees, every required sign remains valid and each increase recurs. At the next period boundary the table has gained M again. Iterating proves the result. Conversely a slope of the opposite sign eventually violates the assumed full pattern. This converse concerns the proposed **complete** pattern. Some selected responses can repeat even while others change.

Here are verified pairs (first block of a certificate, blocks per period). In five sites certificates start after the first possible interception even where no interception was made. They need not mark earliest beginnings of repetition of a selected response.

| Construction | Both reached | Only A | Only B | Neither | Initial sender silent |
| --- | --- | --- | --- | --- | --- |
| Fixed incoming signals | 1,2 | 1,1 | 1,2 | 1,1 | 1,1 |
| Changing senders | 3,2 | 2,1 | 9,2 | 4,1 | 2,1 |
| Six reads | 1,3 | 1,3 | 1,1 | 1,1 | 1,1 |

The [certificates](../experiments/returning-use/evidence/period.json) contain the increases and sign calculations. Exact repetition of the **pulses** is compatible with unlimited growth of the connections. Elapsed time, finite capacity and variable environments are separate questions. The construction establishes possibilities and a conditional restriction. It establishes no general inevitability of suppression.

## What a stronger preservation requirement costs

The following is a subsequent result, prompted by review of the first comparisons. Consider the entry to round two in the four-site fixed-sender construction. With H denoting both reached and M only B reached, the sum x_H+z_H+a_M is −½+1−½=0.

Give both tables the **same additive alteration** preserving every total. This sum remains zero. Its change under an arbitrary common alteration is

`(−ΔT_A + ΔT_B − 3ΔT_C + 3ΔT_S)/2`,

since the sum of the three affected connections AB, BC and AC is (T_A+T_B+T_C−T_S)/2. B on H can stay quiet at its first position in every subsequent round exactly if x_H≤0 and z_H≤−½. Otherwise it responds at once or the successive g responses lift x_H into positive territory. Thus keeping those totals and silencing B on H force a_M≥½. Since a_H=a_M+2, A's response no longer needs the original delivery to A. The strength of this result is also its limitation. It concerns a common additive change applied outside the field and the fixed subsequent opportunities.

Under **common contacts** the alteration itself can depend on the earlier history. For i and j denoting A and B originally reached, the gains in the first ordinary round in order AB, AC, AS, BC, BS, CS are (1,1,1+i,1+j,1+j,0). Holding the totals and x fixed on each history requires a difference of the form

`(t,−t,0,0,−t,t).`

Subtract the two formulas for x to obtain equal BC. Keeping the A and S totals and the B and C totals then forces equal AS. The other four entries follow from any one of them and the row sums. Nonnegative gains require 0≤t≤1. Since differences between gains are multiples of ½, t can be just 0, ½ or 1. The entries become x, z−3t and a+3t. A must stay silent when originally missed, forcing t=0 then. B on H must stay silent, requiring t≥½ there. A alone originally reached allows any of the three values. This gives six assignments which satisfy the boundary conditions. Their realisation by common ordinary contacts is a separate requirement.

### Two ways to meet the requirement

For the [eighteen contacts](../agenda/returning-use/joint-effect.md) the first three conditional positions add BS and BC when j=1, and AS when i=1. Before S at 8, T_S=1+[i+j>0]+i+j and CS=1. The number for C therefore reaches positive territory only on H. CS gains ij. At 10 A sees 1+2i−3(1+ij)/2 on B, positive only for A alone. At 12 A receives S and responds precisely when i=0. Thus AC has gained 1−ij. At 14 A responds only for ij=1, increasing AB. B at 16 sees ½−ij and contributes BS only for ij=0. The forced AS, AB and BC complete exactly the changes for t=ij.

For the [eleven contacts](../agenda/returning-use/joint-effect.md#a-less-selective-change-with-fewer-altered-opportunities), the conditional S responses at 6 and 11 occur respectively on i and 1−i, with B responding at 9 precisely on j. The only alteration of the ordinary round's groups, ignoring order, is the substitution of ACS and AB for AC and SAB when i=1. Hence t=i/2.

Both results use fixed sequences after the initial receipt. Both are followed by a forced C. All subsequent conditional pulses follow by the original recurrence. The two constructions disagree in some signed quantities. Neither matches the original signed a on H. Neither requires the field to assign a name to a joint event.

For an equal-length comparison in the longer construction, change the singleton at step 7 to S and the singleton at step 9 to C. S at step 8 always ties. A at 10 now responds on i, and at 12 on 1−i. Thus AC increases once in every history. A at 14 stays silent and B at 16 always responds. The resulting gains are the ordinary ones on **every** history. The last pulses are BC in both long versions. The [further interventions](../reports/returning-use/together.md) separate the changes contributing to B's silence from those needed only to meet the other requirements.

### Fractional edits and ordinary totals

Suppose the common alteration is allowed to be an arbitrary fractional addition or subtraction, leaving every resulting strength nonnegative. If only S's total changes by s, retaining a_M≤0 and imposing x_H≤0 and z_H≤−½ require 3s/2≤−½. If x_H stays at −½ the bound becomes 3s/2≤−1. Requiring both x_H and a_M unchanged gives 3s/2≤−1½. The first two bounds can also be attained as formal redistributions on the original round-one tables.

| Additional requirements | Change to (AB,AC,AS,BC,BS,CS), divided by six | s | New (x_H,z_H,a_M) |
| --- | --- | --- | --- |
| No other numbers fixed | (3,−1,−2,−1,−2,2) | −⅓ | (0,−½,0) |
| Keep x fixed | (3,−1,−2,0,−3,1) | −⅔ | (−½,−½,0) |
| Keep x and a fixed | (3,0,−3,0,−3,0) | −1 | (−½,−½,−½) |

Each line is checked by adding the indicated entries to the row sums. In each case A on H is two units above the listed a_M. The first two fractional losses cannot arise as differences of totals reached by ordinary contacts from the same starting state. The third is realised by omitting high S at step 9 as [described in the report](../reports/returning-use/protected.md).
