# Using a delivered signal while preserving all subsequent responses

30 December 2026 · [Illustrated account](../reports/reading-a-use/README.md) · [Programs and records](../experiments/reading-a-use/README.md) · [Question](../agenda/reading-a-use/question.md)

## Problem and scope

Consider the [ordinary synchronous field](what-one-site-can-reveal.md#the-field) with n sites. Its state is the previous set of pulses and the nonnegative symmetric pair strengths Q. Let d=n−1, Tᵢ the sum of row i, and F the set of previously active neighbours of i. High and low contacts force the site active or quiet. The intermediate response is positive exactly when

`Dᵢ(F)=|F|Tᵢ−d sum_{j in F} Qᵢⱼ > 0.`

A simultaneous active set of size h≥2 adds 1/(h−1) on each contained pair. Nothing else changes the strengths. A missed delivery changes only F at one receiver and one time. The earlier active set and the increments it made remain intact. The ordinary calculations then continue from the changed response.

Insert a fixed word before the first contact in an ordinary continuation. Require that this first contact force all intensities high or low in a pattern common to the copies. Thereafter every ordinary contact is allowed. Compare the pulses after the insertion to those of the **same earlier history without the insertion**. A diagnostic omission during the word gives a third copy. The later response of interest occurs inside the word. Earlier readouts and the actual strengths are unavailable to the device arranging the word.

If the added amount is the same M on every pair, each Dᵢ(F) changes by `|F|dM−d|F|M=0` for any common pulse set. After the first forced replacement the same responses and identical subsequent increments follow indefinitely. This argument applies on each copy separately. It does not require exactly the same strengths as without the insertion. For the complete reachable field the [ordinary description theorem](what-one-site-can-reveal.md#theorem-1-the-exact-ordinary-description) gives the converse after pulse replacement.

## Exact preservation and the first signal

If strengths must be unchanged, every inserted active set has size at most one. With singleton inputs the entire effect depends on which ordered pairs have positive singleton signs. At the usual cut in [positive complete cycles](what-the-recipients-retain.md), let m=n−2≥2 and rᵢ be the number of successes still possible at each recipient without new receipts. The cue S at A gives `D_A(S)=r_A−1/m`. Hence A alone can indicate zero versus positive with no joint increase.

[The matched histories](../agenda/reading-a-use/no-change.md) have identical opportunity lists, arbitrarily different remaining counts and no other site whose response to A alone can be positive. This defeats any guarantee that a further site in an insertion preserving exact strengths can receive that distinction on all histories. Even with a known positive number K of cycles, the sharp distinction obtainable from these insertions as a function of r_A **alone** is zero versus positive. The proof at each K uses overlapping pairs of count values at different success counts. It does not say all histories with positive counts are indistinguishable.

## What four responses establish

For arbitrary ordinary states reachable from blank, n≥3, let A's response to X be the desired sign bit. Require the record of B at fixed positions to give the bit, and on each history at least one of those responses to change immediately upon interception of the actual A delivery there. A differs from both X and B. X and B may coincide. The [four-position construction](../agenda/reading-a-use/transfer.md) achieves these two properties and subsequent preservation. It includes an exact treatment of ties using the grid of reachable strengths. The groups in its fixed completion are counted before the responses. For each group of h active sites contributing once, h−2 further copies make that group's contribution exactly one on every included pair. Lift the lower integer totals by forced pairs to the maximum. Whenever the contributing group multiplicities are known, this procedure needs no feedback from an actual response.

If the neighbours other than A sending to B at each designated position are prescribed independently of history, [four positions are necessary](../agenda/reading-a-use/which-positions.md). Arbitrarily strong opposite signs on A at B can be prepared with either requested bit at each sign. In those families a partial nonempty set of the other neighbours has the same response with or without A. The positive family requires two positions with no other neighbours active. In the negative family it takes two with every other neighbour active. Requiring both a distinction and a real A arrival making a difference rules out using just one position within either family. This proof counts opportunities singled out for the record. It allows any length of preparation.

Every correct record of the first design for one answer differs in at least two positions from every correct record for the other. One local cut there changes at most one response. In a [three-position comparison](../agenda/reading-a-use/one-cut.md) an **earlier** omitted pulse is instead allowed to change coactivity. One real omission suffices to reverse the answer read by the investigator, sometimes by losing a fixed pulse that carries no count information itself. These different grants explain why counting positions alone is inadequate.

## One delayed response changed by a real delivery

**Proposition.** For m≥2 recipients in the positive complete cycles with r_J=0, there is a fixed word giving one designated intermediate response at J equal to `[r_A=0]`. On each permitted history there is an actual marked A transmission to S whose local omission reverses that response. The two copies have S alone as the immediate cue to J. Both copies preserve all ordinary subsequent responses under the specified restart. A fixed blocking rule at the four marked positions suffices independently of the history.

**Derivation.** Put x=`[r_A>0]` and let P be the initial positive sign of S on A. In this construction all relevant singleton inputs at A and S start at integers less 1/m. Neither ties. Use the [specified sequence and group accounting](../agenda/reading-a-use/small-actual.md). At the opening, m opportunities give mx joint increases on AJ. In the four intervening parts, u counts variable SJ increases on two occasions when J is forced high. On the other two occasions J can copy S under an intermediate contact, contributing v increases to JC. Their copied responses are reliable because their inputs on S remain at least `1−1/m` and `2−1/m`, respectively.

The other contributions at J have been balanced before the designated contact. Its input from S there is

`mx+v−mu−1/m.`

Intact, `u=x, v=1−x`. Blocking every marked A arrival at S gives `u=v=1−P`. The input becomes

`mx+(1−m)(1−P)−1/m,`

positive exactly on x=1. On either sign at S, only one of the two marked arrivals actually present can change a response. For P=1 this is the activation from A alone at I or II. For P=0 it is the suppression from A completing all neighbours at III or IV. The other marked A pulse can be withheld without changing its response. The pulse sets and gains under the pair of omissions therefore agree with those under just the effective omission. The diagnostic reception records themselves do differ.

At the intact read the terms mx and mu cancel, so v alone predicts the answer. The effective omissions at II and IV leave v fixed and change u. With every marked delivery blocked, the resulting bit x is still sufficient to distinguish the two conditions. It reverses their interpretation. In particular this is no demonstration of lost distinguishability or of a unique route. At m=2, x=1, P=0, subtracting one opening AJ gain changes the intact and altered inputs from (−½,+½) to (−1½,−½). This intervention eliminates the reversal by changing just the altered reply.

After the designated test the counts (u,v) are either (x,0) or (1+x,1). Two further contacts testing J, with fixed intervening contacts, supply the missing pair of gains only in the former case. Every version now has (1+x,1). Firing at the final repair can still differ at this point. The subsequent forced step removes that difference. The remaining complementary AJ and SJ contacts give the same total contributing groups on every history. Fixed completion gives the proposition.

The [separate relay](../agenda/reading-a-use/actual.md) needs m≥3 and gives a related result without using J as an earlier intermediate relay. The [shorter comparison](../agenda/reading-a-use/shorter.md) suffices if a replacement that adds missing pulses is allowed. It can fail even when every actual A arrival at S is blocked. In neither construction does the field itself select the intervention.

## A limit on delayed availability

If a missed pulse has already been followed by equal pulse sets, some differing strength must be able to affect a subsequent ordinary sign for the altered history to remain detectable in a pulse. For a nonempty proper F, one step changes Dᵢ(F) by at most d−1. A uniform guarantee within any fixed finite number of steps fails on the unrestricted complete histories. One can make **all** of these inputs arbitrarily far from zero at once. The [argument with cycle types](../agenda/reading-a-use/large-margins.md) chooses positive multiplicities so none of finitely many linear parts vanishes, then scales them. Once the pulses coincide, no subsequent sign within the given horizon can depend on the different gains. This is compatible with a later difference. In the [496-cycle example](../agenda/reading-a-use/longer.md) the first possible difference after resynchronisation is at contact 64.

This obstruction assumes ordinary additive change without autonomous decay, and an interval measured in contacts. It does not exclude a process with continuously different pulses, a specified bounded state at a recipient, or a longer continuation. The supplied complete cycles and the proposed [count classification](../agenda/reading-a-count/scope.md) leave open quite different questions from the [placement of elapsed intervals](../agenda/return-after-time/scope.md).
