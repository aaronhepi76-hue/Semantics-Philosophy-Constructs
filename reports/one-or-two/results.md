# Which claims survived?

29 December 2026 · [Start](README.md) · [Plan](../../agenda/one-or-two.md) · [Programs and records](../../experiments/one-or-two/README.md)

## What was worked out when?

The question was narrowed at aaa7d2a. The [argument](theory.md), [proof for a line](stretches.md) and [receiver](mechanism.md) were specified at 16e2f70. Review exposed an intervention that could reinsert an erased amount and cases where a device missing all spread from a short to a long application could pass. The revised controls are at 32c196d. The further correction at a708c31 predicts that either single interruption of the joint monitor can still leave a working detector.

The first outside calculations, late reconstruction and individual interventions are at c04084c. We then specified [additional checks](../../agenda/one-or-two.md) at fc961ba. These included the full examination of internal orders on the seven-input case and the wider comparison between two different mechanisms. The further results are at 25cc567. The temporary replay copy needed a correction to the location of its earlier inputs. The saved results did not have to change.

## 1. Could the proposed requirements come apart in actual histories?

[Order calculation](../../experiments/one-or-two/evidence/orders.py) · [Orders and witnesses](../../experiments/one-or-two/evidence/orders.json)

With one prospective connection we used four terminal sites and a fifth site. Two directed reports were fixed. Each of the other eight unordered pairs could be absent or report in either direction. For the primary pulses the check orders each release and passage separately between the rises of its two sites. There are 630 such orders with separate rises and 8 with the two middle sites sharing a rise. Each extra report can be inserted between its endpoint rises if they are in that order. With free delays, reports can be delivered afterwards. The comparison uses no arrival time.

Of 6,561 backgrounds, 2,656 allow a history. For each requirement, count each such background once.

| Requirement | Impossible | Possible either way | Forced |
| --- | ---: | ---: | ---: |
| One change at entrance and exit | 2,304 | 352 | 0 |
| Entrance closed by the time the exit opened | 1,888 | 352 | 416 |
| Incoming passage before outgoing release | 416 | 1,824 | 416 |
| Left rose before Right | 416 | 352 | 1,888 |

The different columns matter. A receiver that blocks only on impossibility cannot distinguish the last two requirements by this test. In the record **fixed_ends_with_L_to_R**, even the same rise order allows either succession and an overlap of the two journeys.

For two connections we fixed three primary arrows on six sites and varied the remaining twelve unordered pairs. The primary actions admit 34,650 orders with both pairs split, 330 with just the first joined, 330 with just the second joined and one with both joined. Of 531,441 backgrounds, 96,832 are consistent. For each of those we asked separately about the short uses and their conjunction **in a single compatible history**.

| Assumption | Both singles possible, combination impossible | Combination possible |
| --- | ---: | ---: |
| Each pair shares a rise | 204 | 1,024 |
| Each entrance closes by opening | 204 | 4,096 |
| Each incoming passage precedes the next release | 4,608 | 62,528 |

The remaining backgrounds defeat one or both singles. The direct order check agreed with the predicted consistency in every case, and with 21,248 possibility or necessity comparisons in the first table and 871,488 possibility comparisons in the second family. The two 204s admit a simple explanation. To defeat the long closing condition alone requires Y₂ to reach X₁. A forward path X₁ to Y₁ would then defeat connection 2 via Y₁ → X₂. A forward path X₂ to Y₂ would defeat connection 1 via the same primary arrow. Hence neither forward path can exist when both singles survive this joint failure. Neither single is then defeated by requiring a shared change either.

**Matched directions.** Ordinary and separate controls can supply the same two reports. The common-control case stipulates the same change at both sites. A split, one dropping switch and a misdirected inlet can supply the same three reports including the return. The latter two change the grants. The comparisons do not establish how many independently enduring things produced the activity.

## 2. What did the receiver apply?

[Actual moves and comparisons](../../experiments/one-or-two/evidence/uses.json) · [Device](../../experiments/one-or-two/evidence/circuit.py) · [Interventions](../../experiments/one-or-two/evidence/uses.py)

The entries in **one** test the previously installed 1. An additional path through N from entrance to exit stopped only the shared-change receiver. Reversing that path stopped the shared-change and closing receivers. A return from Right through Left stopped all three. Their taps still compared 2 with 1. For each path through N, either leg alone left the use open.

In **bypass**, allow a second path to carry an amount as well. When both routes are wired, the shared-change receiver takes the other path and the closing receiver takes the candidate. Both compare 2 with 1. Holding the other transfer distinguishes them. Cutting both leaves no operand. The preference for the candidate when available was given to this control. It is not a conclusion about Ada’s own preferences.

In **old_and_new**, install 1 and add the direct return before supplying the 3. The previous relay continues to compare with 1. The new relay has already suspended that read, despite no competing amount. After 3 crosses, the old relay inhibits both. The new one compares with 3. Merely favouring a present opposing amount fails in the gap.

For two connections the **installed** record takes 1 from its source to the tap and on to both end stores. The 3 arrives at the final store on a separate line. Either extra report alone permits both. The second report completes the mark’s way from Y₂ via N to X₁. With that mark already present, but its final blocking step held back, 2 still compares equal to the average. After that step 2 is below 3. The shorter first comparison remains above 1. The stored amounts have not changed.

**Controls on attribution**

- With the incoming gates disconnected and no new transfers, interrupt the block at the read. The old 1 enters again without any write. Deleting just that copy prevents this. On the intact device, after changing the occupied 1 to 3, lifting the block changes count and sum from one and three to two and six. The comparison says below both times. Starting with a 3 instead also exposes the old 3 first and distinguishes a later edit to 1. See **isolated**.
- The actual earlier contrast was observed on 48 calls across the two destinations, four level settings, two stages and three samples. Replacing only its registration in 144 cases left the amounts and blocks intact. This shows the direction on these assignments. No reverse change by a reasoning process was tried.
- A mark directed at only the first short use stops the long application once its effect spreads. Holding just the extension leaves equality at the last site. Releasing it leaves only 3. For the other direction of spread, only 1 is available during the hold and neither afterwards. This was tested for each requirement. In the succession case X₂ → L prevents the long use while the outside ends alone need not be reversed. Inspect **extension**.
- In **remote**, hold Y₂ → A and B → X₁. Change A → B to B → A. The final use changes from just 3 to both amounts, even though no report incident to a primary site changed. Removing any one of the three legs instead also permits both. A response to the middle arrow alone would not do this.

## 3. Did the effect have time to reach the use?

[Schedules](../../experiments/one-or-two/evidence/timing.json) · [Counting procedure](../../experiments/one-or-two/evidence/timing.py)

In the two-connection closing example there are three primary arrivals, two further arrivals via N and two strengths. For all 5,040 delivery orders with transfers completed after each delivery the first read at rest was above and the second below. For all 5,040 with internal transfers postponed and prioritised in reverse order the same held. Let the block arrive before either amount. The 1 is still installed at the last site but it cannot be used there.

The follow-up allowed any pending delivery or enabled internal transfer next. States were combined only with identical remaining inputs, occupied cells and contents, gates, marks and blocks. Other options of the device were fixed and inactive. A sample here leaves no trace in the working state. Repeating it with no intervening change gives the same response.

The calculation found **3,900 states and one terminal state**. It counted 619,386,443,424 complete orders by adding the numbers of histories leading into each state. An independent count of the two disjoint sets of prerequisites gives 1,902,386 orders of the thirteen primary operations, 12 orders of the other six and 27,132 ways to place the six among nineteen. Their product agrees. These are orders of operations in a finite model. No probability is assigned to any of them.

| After all seven deliveries | No comparison at the last site | Above | Equal | Below |
| --- | ---: | ---: | ---: | ---: |
| Mark from Y₂ still missing at X₁ | 192 | 64 | 32 | 96 |
| Mark there, read still open | 96 | 32 | 16 | 48 |
| Block reached read | 128 | 0 | 0 | 64 |

These are counts of distinct states. The final comparison can be below even without the block if only the 3 got there. The completed histories agree. An earlier observation need never have done so.

## 4. When is it too late to reconstruct?

[Independent late procedure](../../experiments/one-or-two/evidence/reconstruct.py) · [Late readings](../../experiments/one-or-two/evidence/reconstruct.json) · [Comparison at use](../../experiments/one-or-two/evidence/checked.json) · [Small backgrounds](../../experiments/one-or-two/evidence/wide.json)

A second procedure starts afresh. It tries imposing each entire proposed stretch on the reports it can still access. It can test the equality of two rises by replacing the pair with one rise. For closing it can put X strictly before Y. The weak requirement permits equality, but a common rise can be separated in that order while preserving every strict report. For pulse succession the procedure gives each release and passage its own place in the order.

On the 128 subsets of the seven deliveries, each of the three local receivers agreed at rest with the corresponding recalculation. We also generated all consistent backgrounds on five and six sites by taking subsets of rise orders containing the primary reports. The [wider run](../../experiments/one-or-two/evidence/wide.py) compared the actual eligible origins, amounts, counts, totals and signs on 588,960 local numerical tests, including tests that had no operands. It applies one schedule to each background. No disagreement appeared on this scope. The independent comparison of procedures is stronger than merely replaying saved results, but it does not exclude further mechanisms.

Take the two-connection preparation with the return through N. The following are interventions **after** propagation and before the sample. A local read can use only its installed amounts and blocks. The rival has the earlier source strengths but needs the directional reports again.

| Access changed at the read | Local amounts | Late reconstruction |
| --- | --- | --- |
| All ordinary inputs available | 3 | 3 |
| Hide only N → X₁ | 3 | 1 and 3 |
| Hide all arrows | 3 | None |
| Restore arrows, lift just the local block | 1 and 3 | 3 |

The local read does not call the transfer procedure to restore an edited block. All changes of access in this table are examiner controls. The local mechanism retained the effect before the test. This is also a difference in the access supplied to the two constructions.

An inconsistent background gave a real limit. Three unrelated arrows in a circuit elsewhere leave the local numerical use of 1 intact. The whole-diagram check permits no history. The claim of agreement requires a consistent background. Nothing in a particular working comparison certifies the global coherence of the input.

## 5. What disappears if only the surviving stretches are kept?

[Order calculations](../../experiments/one-or-two/evidence/patterns.json) · [Tests on the local circuit](../../experiments/one-or-two/evidence/checked.py) · [Interruption of the extra use](../../experiments/one-or-two/evidence/uses.json)

For one, two, three and four connections we enumerated 2, 8, 64 and 1,024 subsets of the additional arrows for each corresponding construction in the proof. These are constructed families. They are not every possible background. Under each rule they gave 2, 5, 14 and 42 different complete records of currently possible uninterrupted stretches, matching the [general count](stretches.md). For closing and sharing with six connections we also obtained 1,024 different answers about the separated pairs with all uninterrupted permissions fixed.

**A smallest example.** Keep the first and third connections and omit the second from the demand. With only Y₃ → X₁ added, 17 of the 40,320 strict rise orders on eight sites satisfy that joint demand and all the reports. With Y₁ → X₃ added as well, none do. All six uninterrupted answers agree between the two cases. At end 1, the local comparison uses 1. At end 3, it uses the mean of 3 and 1. The further operation copies the first and third starting amounts, both 1, into its own stores in both cases. It reads them jointly in the first case and reads neither in the second.

We also fixed Y₂ → X₁ and varied the other two reports independently. The four cases keep all uninterrupted answers fixed. In order of neither extra, Y₁ → X₃ only, Y₃ → X₁ only and both, there are 55, 8, 17 and 0 strict rise orders satisfying the joint demand. These are counts of orders of distinct rises. Strict orders suffice to test possibility of closing on disjoint pairs. Allowing ties need not preserve the counts.

In the last case, interrupting either one of the joint monitor’s two internal passages left the detector at that same index active. Only interrupting both removed both indications. With a longer path through N we held just the reported leg N → X₁ in the extra monitor. Its local amounts could then be used together. Letting the signals pass stopped the joint use without changing any ordinary comparison. These are manipulations of an internal mechanism on copies. They leave the outside inconsistency of the proposed conjunction intact.

For three connections we tried all 128 subsets of the seven other possible Y-to-X directions, with the two interior primary ones fixed. On 96 records one or both singles of interest failed. On 24 the pair worked. On 8 both worked separately but the pair failed. Five different tables of uninterrupted permissions occurred both with and without this joint permission. The local and late answers agreed on the whole family.

**One future use.** With three earlier A sites and three B sites all 512 sets of A-to-B reports allowed the same comparison of 2 with 1. A later contact on either side alone also left it intact. For each of the three conditions, the nine alternative pairs of later reports produced 512 different response patterns. We branched from copies of each earlier preparation. In the circuit we tried both delivery orders of each pair. See **delayed** in [checked.json](../../experiments/one-or-two/evidence/checked.json). For succession the new contacts extend from R and back to L, for the other two from Y₁ and back to X₁.

This last requirement concerns what has to be distinguishable by **the receiver plus the records or world it can still reach**. We explicitly gave the device separate paths with enough capacity. The result does not say that Ada has to keep a copy of every event, that any one comparison distinguishes 512 histories or that discarding an internal record ends all future enquiry.

## 6. What the review changed

[Direct tests of the corrections](../../experiments/one-or-two/evidence/repairs.py) · [Saved cases](../../experiments/one-or-two/evidence/repairs.json) · [Additional conditions](../../agenda/one-or-two.md)

The first report at 13747cb treated a contribution of 1 at the third site as if it were the entire input there. In fact the other contribution, 3, is also read. It also transposed the counts for the two single additions in the four-case comparison. Counting the permitted next rises independently gives 8 orders for only Y₁ → X₃ and 17 for only Y₃ → X₁ with Y₂ → X₁ fixed. Both errors were in the prose. The displayed access edits in section 4 were first recorded as eligible origins. The new calculation checks the amounts and numerical calls too.

**The two identical 1s concealed a rival.** A joint operation doubling just the first 1 agreed with the actual operation across all 128 original backgrounds. The amounts were equal throughout those tests. Varying them independently gives a separation. For 1 and 3 the joint comparison is equal and the duplicate gives above. Holding the third copy before it reaches the extra consumer prevents the actual read even though the original local comparisons go ahead. Releasing it restores that read. In the blocked case both unequal amounts can still be present.

**Another arrangement can do without the extra paths.** Give a late operation access to the ordinary marks and both individual permissions. For these two closing connections the use fails if either short use fails or if both Y₁ can reach X₃ and Y₃ can reach X₁. It matched all 128 settled cases. Holding the last leg only in the extra monitor allowed the original joint consumer to use both amounts while the ordinary-mark rival still refused. This distinction between the mechanisms prompted the further test in section 7.

**The earlier contacts were still doing work.** On all nine single-arrow prefixes for each requirement, removing the earlier A-to-B gate before the later pair of reports prevented the block, even with the old propagated mark still held. Removing just the mark while leaving the gate allowed the propagation to recur. Removing that gate after the block arrived left the block in place. This receiver can retain a condition in an open path or in an already produced effect. Which suffices depends on the future operation.

## 7. Could the combination be specified only later?

[Further proof](retaining.md) · [Procedure](../../experiments/one-or-two/evidence/table.py) · [Saved tests](../../experiments/one-or-two/evidence/table.json)

The rival in section 6 suggested a stronger account. Its two crossing marks already say which way each connection could restrict the other. Could a later operation apply such directions to any selection **without a separate device for that selection**? The additional deduction and proposed checks are at 45e004d. The review introduced three further tests at c4a13e0 before this trial.

**What was supplied.** A fixed line of proposed connections, the primary reports, a choice of one requirement and a rule for preparing and reading a table. We still supply the subset to be used. This reader was built separately. The original local receiver continues to have its special monitor.

**What the reader actually used.** Only the resulting rows and the selected numbers go to the later read. It repeatedly removes a selected number if no remaining number points to it. With nothing left, the use is possible. If removal stops with some left, those that remain include a circuit. An outside calculation imposes the same demands afresh on the original sites, including separate release and passage events for succession.

| Family | Consistent backgrounds | Selections per background | Comparisons per requirement |
| --- | ---: | ---: | ---: |
| Three connections, added directions from exits to entrances | 128 of 128 | 8 | 1,024 |
| Four connections, optional local directions and short returns | 553 of 648 | 16 | 8,848 |

All 29,616 comparisons across the three requirements agreed with the outside calculation. Empty selections are included. The 95 inconsistent backgrounds were excluded. **All the succession selections worked on these two families**. Those results alone could not distinguish a device which always allowed succession.

**Two failures of inadequate tests**

- Apply the sharing rule within each single connection, but use only directions from exits to entrances between different connections. This wrong procedure also agreed on all 9,872 sharing tests above. Now put X₃ before X₁ and add Y₁ before Y₃. If each entrance and exit shared a rise, the third rise would have to precede the first and the first precede the third. The separate uses survive, the combination fails and the shortcut misses it. Every uninterrupted answer remained fixed. The shortcut also failed with only X₁ → Y₃ and X₃ → Y₁ added.
- With four connections and a return from R through L, succession of all four fails. Every smaller selection works. Now add X₃ → Y₃. This supplies precisely the step between the second and fourth uses. Requiring just 1, 2 and 4 now completes the circuit. Each pair still works. Missing the shared pulse between successive connections wrongly lets the three through. With three connections and R → L, the full triple alone fails.

**How many differences can be hidden?** Using odd positions on lines of 5, 7, 9 and 11 connections we obtained 2, 8, 64 and 1,024 distinct records of the selected pair permissions for succession. At each fixed length the uninterrupted answers were identical. This is the [further construction](retaining.md), checked against independent reconstruction on all uninterrupted stretches and all odd pairs. Section 5 gives the corresponding check on the two other requirements.

**A second change of demand.** For each requirement the single-connection table had just one setting across the 512 earlier histories. The larger table of paths between sites had 512. Updating the latter without reading the old reports preserved all 512 later patterns. We compared every entry with a fresh search after each of 30,984 insertions, including repeated preparations, separate continuations and controls. Connecting two three-site chains in sequence added all nine new paths across them. Reporting an already implied direction changed nothing. The reverse was rejected as inconsistent.

These examples test the procedures and particular deductions. The claims about the information required for any finite size depend on the proof. They concern the distinction between possible and impossible under the supplied requirements. They leave the numerical contents, independent origins, timing and formation of new candidates open.

## What this does and does not explain

The diagram calculation is ours. The local receiver actually passes marks and amounts, blocks particular uses and compares the available values. A numerical comparison has been demonstrated under supplied assignments. There is no measurement of the number of individuals by Ada, no demonstration that she acquired the rule, and no explanation of why a hypothesis should occur to her. Calling these organisations perceptual remains a working proposal. Earlier work on [the subject of a reading](../about-an-opening/README.md) still limits the stronger claim.

The last procedure answers a question the first result left open. A later operation can be supplied with a new combination of known connections without a separate detector for that combination. Every connection still had a place in the original list. [Where the list came from](README.md) remains a different problem.
