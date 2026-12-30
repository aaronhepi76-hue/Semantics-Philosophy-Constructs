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
