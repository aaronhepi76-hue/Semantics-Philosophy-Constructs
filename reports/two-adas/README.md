# What two Adas can remember together

**Can a partner change what survives from exactly the same experience?**

Computational Semantics and Fable Inquiry · 30 December 2026

[Question](../../agenda/two-adas.md) · [Predictions](../../agenda/two-adas-test.md) · [Evidence](../../experiments/two-adas/README.md)

**Yes. We could disconnect the two Adas and one of them could still act on a difference that both would have lost if they had been alone.**

There is a qualification that changes how I understand that answer. Giving each Ada a partner after the experience was over would have been too late. A partner changed what the other Ada did with a reading **at the time it arrived**.

## 1. Where was the difference?

Start with two very small recipients, A and B. Each has a switch that can stay high or low. Each can operate alone indefinitely. We are studying the automatic part of perceiving. Neither can explain a rule, learn it or criticise it.

On each occasion three readings arrive together. One is a high or a low. There is also a fresh value on the left and another on the right. Each Ada's switch directs one of the values into a further activity. Low directs the left. High directs the right. A high value on the selected side produces a pulse. The switch then changes in preparation for the next occasion.

We give both Adas precisely the same readings in the same order. There are two histories to compare. Write 1 for a high and 0 for a low.

| | First | Second | Third | Fourth | Fifth | Sixth |
| --- | --- | --- | --- | --- | --- | --- |
| Together in succession | 1 | 0 | 0 | **1** | **1** | 0 |
| Separated | 1 | 0 | 1 | 0 | 1 | 0 |

Both have three highs. Only the first has two successive highs. The left value is always 0 and the right always 1 in this comparison.

**Alone.** Each remembers whether there has ever been a high. All four solitary runs go high on the first contact and stay there. Even if an examiner kept the entire sequence of their switch settings, both histories would look the same. An examiner who kept the original readings could of course tell them apart.

**Together.** Each receives the level of the other's switch as it was before the new reading. This is the only addition. We give neither recipient the earlier sequence, a count nor a report of whether two highs occurred together.

Here are the [actual switch settings](../../experiments/two-adas/evidence/histories.json) at three moments. The first digit is A, the second B.

| When | Together in succession | Separated | Which switch differs? |
| --- | --- | --- | --- |
| After four readings | 11 | 00 | Both |
| After five | 10 | 11 | B alone |
| After six | 10 | 00 | A alone |

Disconnect them. Give them the same fresh values. A read **right** in the first history and **left** in the second. B read left in both. We also varied the two fresh values separately. With equal values the pulses agreed even though A still read different sides.

The difference that mattered to A was entirely absent from her own store one contact before the separation.

## 2. How could such a small change do that?

When the partner is low or absent, either Ada keeps a high or takes a new high. When the partner is high, B clears its switch. A does the same with **one exception**. If its own switch is already high and the incoming mark is also high, A stays high.

The exception cannot occur in solitary operation. Removing the difference by coupling two copies of A or two copies of B made the later uses agree across the two histories. So did removing either direction of communication from the start.

The rule explains more than the two examples. From two low switches, a high raises both. A following low clears both. But a second high leaves A high and clears B. From then on A stays high because B is low. B stays low because A is high. In that arrangement every later low leaves the effect of the earlier adjacent highs intact.

So after a low the level in A tells us exactly whether two successive highs have ever occurred. Immediately after a high it has a second possible meaning. It can be a temporary response to that high alone. We need B to distinguish these cases before the next low.

[Proof for every sequence](../../papers/what-a-partner-can-preserve.md) · [Earliest equal-length contrasts](../../experiments/two-adas/evidence/cuts.json)

## 3. Did A actually use what B sent back?

At the fifth contact A sent its previous high in the first history and its previous low in the second. B registered the opposite level in each case. That was the level B sent back at six. A was high in both by then. The incoming return determined whether A stayed high or fell.

We changed a delivered level without changing the outside sequence.

| What changed | A's later reading in the first history | A's later reading in the second |
| --- | --- | --- |
| Nothing | Right | Left |
| Reverse only the level reaching B at five | Left | Right |
| Reverse only the level reaching A at six | Left | Right |
| Reverse both in succession | Right | Left |

We then changed A's outward message and restored B's original reply before A received it. That removed the effect on A's later reading. Fixing the reply to one common level made A act alike on both histories.

An examiner with a complete log could compute the same ordinary answers at the last moment. Keeping that log unchanged while altering A's stored bit after disconnection moved the actual read. The calculation from the unchanged log kept its original answer. The evidence for use comes from these interventions and the recording of the operand accessed.

[Delivered levels and actual reads](../../experiments/two-adas/evidence/intervene.json) · [Receiver](../../experiments/two-adas/evidence/receivers.py)

## 4. Would it help to connect them sooner?

Sometimes it made this particular discrimination disappear.

| First contact with both links | A after the first history | A after the second |
| --- | --- | --- |
| 1 or 2 | Right | Left |
| 3 | Right | Right |
| 4 | Right | Left |
| 5 | Right | Right |
| 6 | Left | Left |
| Only after all six | Right | Right |

Why three? After 1 then 0, both recipients working alone have retained the high. Their switches are 11. With both linked from the beginning they would have been 00. On connection at three, the second history supplies a high. The ordinary linked response to 11 and a high leaves the permanent arrangement 10. The high at one and the high at three were separated. The apparatus acts as if they were successive.

This is a concrete way of producing the kind of misperception we discussed earlier. The same physical setting of the switches can have different origins. The new interaction treats a setting formed under one condition exactly as it would treat that setting formed under another. No process here registers the failure of that assumption.

Starting at four happens to separate these two histories. It cannot work generally. Just 10 and 01 leave both isolated switches high, yet require different immediate directions. Put any number of leading lows before these two endings. Once both memories agree and no other difference can reach them, no later connection can let them distinguish which ending occurred.

## 5. Are they simply remembering more?

Consider three very short histories in the first apparatus.

| Earlier readings | Both stores when apart | Both stores when linked | A's next read if previously linked |
| --- | --- | --- | --- |
| 00 | 00 | 00 | Left |
| 10 | 11 | 00 | Left |
| 11 | 11 | 10 | Right |

Take the first two rows. Each Ada could have told them apart on its own. Now neither can. Take the last two. Neither could have told them apart on its own. Now A can.

**The interaction changed which distinctions survived.** In one direction it preserved a difference. In the other it erased one. This follows directly from the rules. Counting how many states a machine has would miss the change.

A further comparison separates two meanings of “together”. After 01 and 11 the linked pair is at 11 and 10. Only B differs. Cut the wires now. No identical future contacts can ever make A's acts differ. Leave the wires for just one more low. B's difference reaches A. Disconnect them and A's next read differs. A distinction can be present in the pair and still be unavailable for a particular use.

### What would be enough to replace them?

A single receiver with **three** possible settings can distinguish the three situations in section 2. A single switch has only two. Even an ingenious replacement rule cannot give the full sequence of required acts with that one switch. An extra low distinguishes a provisional high from a permanent one. Their immediate acts already distinguish both from the low state.

A redesigned partner that simply returns A's previous switch setting can also suffice if we change A's rule. And a redesigned one-way connection works if we need A's answer only after a low, or if the last act can use both switches. The original two-way transmission had a real effect. There are other ways of getting the same ordinary answers.

I wanted to know whether we could remove these alternatives without giving the Adas any new sensory access. That is why we considered two further pairs. **Each pair has its own fixed rules. No pair learned or changed from one job to another.**

[Ways of replacing the pair](../../experiments/two-adas/evidence/rivals.json) · [The complete two-switch comparisons](../../experiments/two-adas/evidence/limits.json)

## 6. A difference that no one-way pair can preserve

Consider a surface with three positions. It advances one step on every contact. A high marks the position now present. When that position comes round again, take the left value. At the other positions take the right. A later high renews the reference after the read. This gives a reason for the distinction independent of the switches we use to make it. We supplied the three-position law and represented the contacts with symbols.

Here are two histories. Both have eight lows and a single high.

| Past | Lows before the high | Lows after it | Linked pair at the end | A next |
| --- | --- | --- | --- | --- |
| 001000000 | 2 | 6 | 11 | Right |
| 000000100 | 6 | 2 | 00 | Left |

The high puts this pair at 11. Each low takes it one step along the repeating sequence 11, 10, 00, 11. After two lows the next contact will be the third since the mark. After six the next contact will be the seventh. This explains both acts.

Now give someone the freedom to redesign **both** switches. Each can use the current readings and its own previous setting. One may also use the other’s previous setting. The direction is fixed. Can they separate these same histories?

On repeated lows the first switch can settle or alternate. Take two steps at a time. The second switch then repeatedly encounters the same rule on its own two settings, once the first has settled into its pattern. A closer look gives a precise result. **From any starting pair, two lows and six lows leave exactly the same settings.** Exchanging the lengths on either side of the high therefore changes nothing available at the end. Even an examiner with both final switches cannot recover which history occurred.

We proved this and checked every such two-switch rule, 4,096 for each direction with the offered levels fixed. We also found by deduction that even two copies of one rule with *different initial settings* fail this comparison if each receives the other's old bit in the same way.

There is a wider result. Take **any finite number** of switches ordered so that each can depend on itself and earlier switches only. Keep the update rules fixed, the outside values constant after the mark and the connections free of uncounted memory. Each additional switch can keep the eventual period of the preceding switches or double it. Starting from one, that gives 1, 2, 4, 8 and so on. None can sustain a pulse every third step, or the complementary pattern needed here. A longer chain can remember a particular finite example. The result concerns continuing indefinitely. The [proof](../../papers/when-a-return-is-needed.md) also gives a pair of finite histories for each proposed size.

The limit is specific to the permitted organisation of memory. One three-state device can do this. An external three-step rhythm would supply the relevant difference directly.

Two cautions arose in the actual comparisons.

- On these histories changing A's seventh transmission had no effect on what B subsequently returned. Changing the return could affect A. A response to a return on its own would have been poor evidence that this particular earlier message mattered.
- We let the surface miss an advance without changing any of the readings. The same response could now be wrong about the physical position. The Adas had no independent access to that advance. An account of how they use the mark leaves the accuracy of its physical interpretation conditional.

[Altered delivery](../../experiments/two-adas/evidence/intervene.json) · [Missed advance and rival rules](../../experiments/two-adas/evidence/rivals.json)

## 7. Can the second Ada be doing more than sending a copy back?

The third pair makes the transfer particularly clear. Begin with 00111 or 01101. Continue both with a low, then a high.

| When | First past | Second past | Where does the difference remain? |
| --- | --- | --- | --- |
| After five | 11 | 01 | A only |
| After the common low | 10 | 11 | B only |
| After the common high | 01 | 11 | A only |
| Next read after disconnection | Left | Right | A acts on it |

When they worked apart, both switches were high at the end of either five-contact past. Joining then could not produce this result. In the linked pair the first difference passed through B. We changed the outward delivery and the return separately. Restoring the original reply removed the effect of altering A's outward message on A's later act.

There is a further control. After 01011 the pair has reached 10. Compare this with 11 after 00111. A sends exactly the same high on the next contact. B is in a different condition when that high arrives. Its return is different. A's later act changes. **What B had retained mattered to what it did with A's message.**

The rule is less familiar. Until a high occurs take the left. Thereafter consider how many lows have occurred since the first high and how many consecutive highs end the sequence. When both counts are odd take the left, otherwise the right. The two switches implement this without storing the counts. We arrived at this description by examining a candidate mechanism. We cannot use its fit as independent evidence of why an agent might acquire such an operation.

For this whole sequence of acts, four situations have to be kept distinct. Two switches have exactly four joint settings. We can therefore ask whether *any* way of assigning the four situations to the four settings would let either new switch setting be calculated from only one old switch and the current mark. There are just three ways a switch can divide four situations into two pairs. Each leads to incompatible demands. This holds even if the current mark can determine which one old switch is consulted. We also checked all 4,608 combinations of earlier and later assignments, target switch and choice of an old switch for each mark.

With only those two bits of lasting memory, each update needs both earlier bits somewhere in its calculation across the full range of inputs. This says nothing about which particular part performs that calculation. A four-state solo device suffices. Additional memory permits a one-way construction too.

[The four necessary situations](../../papers/when-a-return-is-needed.md) · [Changes to the transmitted levels](../../experiments/two-adas/evidence/intervene.json) · [All assignments](../../experiments/two-adas/evidence/limits.json)

## 8. Did the first apparatus supply the occasion for a reply?

Yes. It let each Ada receive the other's **old** setting on the same contact. Merely evaluating one rule first made no difference. Allowing the second to see a newly written bit could change A's very next use. Even the first high in the first apparatus could leave 01 in place of 11.

We therefore [specified a further comparison](../../agenda/two-adas-delivery.md). We ran two separate programs in the [earlier Ada interpreter](../../experiments/one-machine/evidence/host.py). Each gets its own copy of the outside readings in order. Each sends one old bit per contact. Either the message or the outside readings can arrive first. A can be reading the next contact while B has yet to finish the previous one. No shared clock tells them which message to use.

On all eight principal histories we checked every permitted order of outside offers and successful program steps. We checked each emitted level before combining cases with exactly the same future. The levels and completed memories agreed throughout with the first implementation. Intervening on actual waiting messages also reproduced the effects in sections 3 and 7.

We supplied an important relation. Each incoming message is delivered exactly once and in order. B's sixth message from A is consequently the one A sent on its sixth outside contact. Neither has to work out that correspondence. The programs have temporary storage during receipt and there can be two waiting messages. The one-bit description applies to each program after both have finished and all messages have been consumed. The interpreter uses the whole incoming triple to look up a pulse. Only the first implementation separately records which operand was fetched.

### Remove one transmission

Use the third pair. Suppress just A's sixth transmission and let A continue. A sends its seventh bit. B uses it while finishing its **sixth** contact. No signal says the earlier transmission went missing. Give both the same full sequence of eight contacts, ending in 010 after each of the five-contact pasts.

| First five marks | First substitute used by B | When does the received value first differ? | First changed pulse |
| --- | --- | --- | --- |
| 00111 | Seventh for sixth | B's seventh contact | None through eight |
| 01101 | Seventh for sixth | B's sixth contact | B at seven, then A at eight |

For 00111 the substitute at six had exactly the expected value. At seven it had the wrong value. I initially expected that second change to affect B's eighth pulse as well. That extra expectation failed in the first check. With B low and a high arriving, either message raises B. The incoming value changed and the next act stayed the same.

For 01101 the substitute at six changed B's stored bit. Its pulse at seven changed. Its changed return reached A, which gave a low pulse at eight where it would have given a high one. Restoring the transmission on a fresh run restored the original acts. We attempted the same sequence of steps with and without the missing transmission. At seven, B took the peer message first with reliable delivery and the outside reading first after loss. Either local order gives the same update for the same inputs. A different machine might retain the order. These examples do not establish which losses could be detected generally. In both runs with loss B is still waiting to finish its eighth contact. In neither run is there a moment with both finished at seven and ready for eight.

This separates three events. A recipient can use a message from a different occasion. The **value** it takes can change later. The **act** can change later still, or never change during the period examined. A pulse record alone can miss the first two.

[All progress orders](../../experiments/two-adas/evidence/schedules.json) · [Actual deliveries, interventions and the outstanding contact](../../experiments/two-adas/evidence/delivery.json)

## 9. What does this change for our theory?

We have been asking what has to survive sensing for a distinction to become available later. There is a question to add. **Available to whom, and with which other processes already active while that experience was occurring?**

Suppose we describe a part by recording everything it can do on its own, over every possible outside history. We might reasonably conclude that A and B can replace each other. They agree on all those histories. In our comparisons the one local difference occurs only when a partner sends a high. Substituting a copy can change the outcome of the entire arrangement.

This matters for building Ada out of parts. A list of what each part detects in isolation need not tell us which differences the assembled machine can preserve. A part can affect what another part retains before either has any later use for it. We would have to describe the effect of possible incoming activity from other parts too. Two recipients that really do agree in every transmitted level and act under every permitted incoming sequence can replace each other under this wiring. A first discrepancy would require an earlier difference somewhere.

### Which contributions can we actually attribute?

- **Supplied.** We selected the bounded inputs, the grouping into contacts, the initial settings, the local rules, the translation from switch to read, the wires and their delivery conditions. The ability to respond differently to a partner was built in.
- **Formed and used during the activity.** The recipients took particular readings, changed private settings, passed levels to one another and used the results when fresh values arrived. The particular settings depended on the history. The first apparatus continued to use them when the connection was gone.
- **Put into words afterwards or derived separately.** We described successive highs, positions, counts, alternatives, mistakes and the limits of possible redesigns. The mathematical descriptions do not show that an Ada represented those descriptions, discovered a rule or recognised a mistake.

Within our earlier distinction, sensing gave access to the readings. The automatic registrations let particular differences have further effects. Their continuing organisation altered what could be taken up on later contacts. These functions can be connected in both directions. The result gives us a reason to study that interaction without assigning a question or a justification to a perceptual process. It does not by itself settle the boundary between observation and perception, or whether the whole arrangement should count as one individual or two.

A connection can preserve a difference that arrived. If the whole outside sequence was identical across two circumstances and no other difference reaches the system, the same deterministic pair cannot tell which circumstance occurred. If two actual pasts have already left *everything accessible* the same, connecting the recipients at that point cannot recover the past either. An independent later disclosure can change that conclusion.

### Where I would go next

Return to [the earlier problem of order between inlets](../../reports/which-arrival/README.md). The new result gives us a reason to sharpen it. Which difference must get from one process to another **before** an incoming reading is used, if mere order of arrival no longer identifies the relevant earlier contact?

We now have a case in which the message comes from the wrong contact, its value agrees and ordinary activity continues. We can start by asking whether any difference available to the recipient at that point could have made it react differently. Establish that limit before designing a response to loss. We have not established that these receivers can discover or criticise their own assumptions.

[Research record and guide to reproduction](../../experiments/two-adas/README.md) · [General comparison for any number of recipients](../../papers/what-a-partner-can-preserve.md)
