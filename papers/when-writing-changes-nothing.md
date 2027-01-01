# When another write leaves the value unchanged

1 January 2027 · [Question and proposed objections](../agenda/can-a-write-leave-no-change.md) · [The interrupted comparison](which-change-was-entered.md)

Suppose we have every value delivered to an operation and every value left in its memory after each delivery. Have we got a record of what the operation did?

| Delivery | Change offers | First history | Second history | Stored value in both |
| --- | --- | --- | --- | --- |
| 0 | Nothing | No write | No write | Empty |
| 1 | 0 | Write | Write | 0 |
| 0 | 1 | Block | Block | 0 |
| 1 | 0 | Block | Write | 0 |

**In the first history the 0 was written on the second delivery. In the second it was written twice, most recently on the fourth.** There is no difference in the recorded values even in the middle.

There is an obvious objection. What does it mean to say the 0 was written again when nothing changed? We must separate a question about the **specified operation** from one about how we would establish its presence in a machine.

## 1. How many acts can be concealed?

Take t ≥ 1 ordered deliveries from any finite alphabet of at least two symbols. The first sets the comparison and leaves a different store empty. On each change offer the symbol just left to the store. Independently allow or block each offer. An allowed offer traverses the write path and sets the store to its symbol, even if the content is already that symbol. A blocked offer leaves the store alone. No other operation changes it. Every delivery still updates the comparison.

For now a write means the stipulated transmission. We have **supplied** that meaning. Permission, completed transmission, a changed value and uptake by another activity are distinct in the wider inquiry. In this calculation permission at an offer guarantees transmission.

Consider a feasible record of all deliveries and all subsequent stored values, including repeated ones. A later reader receives this record without the permissions. The following rules reconstruct everything the record determines about the set of writes.

- On an unchanged delivery there is no offer and no write.
- If the offer differs from the current content, a new value identifies a write and a preserved value identifies a block.
- If the offer equals the current content, either event is possible. Call this a free position.

Every combination of choices at the free positions leaves all the displayed contents intact. Each choice leads to the very same content for the next comparison, and no other consequence of the choice enters the specified update. A feasible record with m free positions therefore permits **exactly 2^m write histories**. Differing permissions on nonchanges do not add a write history.

The first offer starts from empty. The first free position needs a previous departure from the same symbol, a return to that symbol, then another departure. This requires at least four deliveries. Two free positions cannot occur on consecutive deliveries. After an offer of 0 that agrees with the store, for example, the current delivered symbol differs from 0. An immediate offer would have to be of that different symbol. Consequently

**m ≤ max(0, floor(t/2) − 1).**

This is exact for every alphabet size. Alternate 0 and 1 starting at 0, accept the first 0 and block every offer of 1. All the later offers of 0 are free.

## 2. When was the last write?

If no content ever changed there was no write, since the store started empty. Otherwise let L be the last position where the content changed. That write is certain. The last actual write could have been at L or at **any free position later than L**. Choose just that one later write, or none. No earlier ambiguity can affect which of these is last.

Put M = max(0, floor(t/2) − 1). The largest possible number of answers for one record is M+1, attained by the same alternating example. With eight deliveries, the record empty, 0, 0, 0, 0, 0, 0, 0 under 01010101 permits eight write histories. The last write could be at delivery 2, 4, 6 or 8.

How large an **additional** message would let the recipient settle this? Give the sender the deliveries in order, including unsuccessful opportunities, and access to whether each offer was actually transmitted. The sender can follow the store from empty. Grant the recipient the ordered deliveries and successive contents. Count only possible final messages, for fixed t. A single record permitting M+1 answers requires at least M+1 different messages. For all writes, a single record permitting 2^M answers requires at least 2^M messages.

For the full history the sender can keep one bit at each free position and pad to M bits. For the last write alone there are two sufficient procedures.

1. With numbered deliveries, remember which pair of positions contained the latest write. Pair positions 2 and 3, then 4 and 5, and so on. A final unpaired even position stands alone. Two possible last writes for one record must both offer the final stored symbol. They cannot be adjacent. The pair therefore identifies the position. The empty history can use any message because the recipient already sees whether there was a first write.
2. **Without supplying the sender a position number**, start a count at zero, reset it on every write, and increase it on every free position where there is no write. Leave it alone otherwise. At the end this gives the number of free positions since the most recent write. The recipient can list L followed by the later free positions, and count back that many from the end. The count is at most M. The sender needs access to the offer, the pre-existing content and whether a write occurs. No automatic division of a continuous stream into occasions has been explained.

Both procedures for the last write use at most M+1 message values, taking one when t = 1. Neither result counts the storage for the recipient's record. If histories of arbitrary length are admitted, no fixed finite set of additional messages can always identify the last write. This does not prevent the three-message answer **about the value** in the previous binary problem.

**If the sender sees less.** Suppose it sees only successful writes supplied with their position numbers. The first procedure for the last occasion still works. For all writes keep one bit for each pair (4,5), (6,7) and so on, keeping any final even position on its own. Change that bit on each write in its pair. The recipient knows all forced positions and can remove their contributions. At most one free position remains per pair. Its bit now says whether the write occurred. This also takes M bits. No other write before position 4 needs a bit.

Now remove those numbers and all timing and intervening signals. With deliveries 010101 and stored record empty, 0, 0, 0, 0, 0, writes at 2 and 4 or at 2 and 6 each supply precisely two zeros to that sender. No message computed from those two zeros alone can identify the last occasion. Repeating this input across independent histories would still leave both possible.

Repeating a value has a precise consequence. Remembering what was written, remembering when it was last written and remembering every time it was written can be three different tasks even for someone already given every change in the displayed value.

## 3. Could changing the store settle the matter?

Suppose the store contains 0 and the offer is 0. Substitute 1 for the content. A fixed instruction to write 0 and a fixed instruction to leave the store alone now give different results. Have we established which mechanism acts when the content is 0?

Consider a rival device which transmits on a permitted change **only if the old and offered values differ**. It has exactly the same effect on the content as the first writer for every starting content and every permission, including those we can substitute. If the content already agrees, transmitting and holding have the same result. Otherwise both devices obey the same instruction. Consequently every procedure limited to changing values before that comparison and inspecting contents afterwards gets the same results in both. This remains true if each intervention depends on the previous answers. Induct on the common answers. Assume the hidden transmission has no other accessible consequence in this comparison.

There is a possible distinction of timing. Suppose a device decides whether to transmit and **thereafter** carries out that decision independently of the stored content. Offer 0 while the store holds 0, with permission on. After the decision, but before its effect, substitute 1. If a transmission was committed it will restore 0. If no transmission was committed the 1 will remain. The always-transmitting device and the rival now differ.

This requires an interval in which such a substitution is possible, an unchanged offered value, no second check, and no other process restoring 0. To infer what would happen undisturbed we also need the earlier commitment and completion to be unaffected. An atomic operation need not grant this access. Substitution before the decision cannot do the same job. This is an application of [the earlier selector argument](which-result-reached-the-site.md) to repeated content. The reader has no such access to an Ada by default.

## 4. We have been close to this before

The [occasion records](../experiments/occasions/evidence/messages.csv) separate a fresh zero, a copy of a zero and no delivery. In the rows with F, A and B all zero, the mark stays 0 in all three. The counter immediately after the eighth step is 2 for Fresh and Copy, 1 for Continue. The counter distinguishes a delivery from no delivery but leaves the source of the zero open.

The [renewal records](../experiments/occasions/evidence/renewal.json) contain a particularly useful comparison. Here are the relevant fields, read from the existing results.

| Case | Second delivery, Every | Second delivery, Changes | Held values after the second opportunity |
| --- | --- | --- | --- |
| ordinary, 00 | 0 | Absent | 0 and 0 |
| changed_first_delivery, 00 | 0 | Absent | 0 and 1 |

The source gave two zeros. In the second case the first transfer was changed to 1. Delivering the second zero restored 0. Omitting it left 1. In ordinary_third_high the later high also exposes a difference in the record, two preceding lows against one. The held value alone cannot separate the stronger rival in section 3. **The counter can**, if the rival omits the entire second transmission to this recorder. In the [transfer procedure](../experiments/occasions/evidence/renewal.py) only a transmitted value calls the [recorder](../experiments/occasions/evidence/original/sense.py). On a repeat the call advances the age by one. On a level change it records the previous age, resets the age to zero and counts the new reading as one. For example both procedures end at age one in changed_first_delivery, 00, even though only Every receives the second signal. A different rival can receive the delivery and advance the counter but omit the redundant assignment of the level inside the recorder. The records discussed here cannot rule out that narrower alternative.

There is a related example where a fresh event leaves much less behind. The [cell table](../experiments/private-inlets/evidence/wider.py) accepts a store instruction containing 12 even when the slot already holds 12. It returns to ready with 12 and sends no signal. The [common machine](../experiments/one-machine/evidence/host.py) consumes the message and lets the examiner see an event. Its inbox has changed. A subsequent read of that isolated slot would return 12 either way. This equal-value example is a deduction from the tables. In the [saved movement cases](../experiments/private-inlets/evidence/movement.json) the actual change between the two uses was from 12 to 11. The first destinations agree at 22 and the returns differ at 12 and 11.

## 5. What might a later part actually encounter?

Suppose placing a value at a source also makes it available for one use. Taking it exhausts that use and leaves the visible value intact. A further completed transmission would renew the use. This is a variation of [the earlier single-use construction](one-registration-or-two.md).

Return to 0101. Let one part take the first 0 before the final change. There is no other renewal. On a later contact, another part can now receive 0 in the history with the second transmission. In the other it receives nothing. The available connection, the taking of the earlier use and the ability to distinguish silence from a delivery are essential. Remove the earlier use and a source with capacity for one unconsumed delivery remains available in both. Neither the visible number nor an inscription giving the time was needed to separate the two histories.

What made the renewal occur? If a request alone renews access, the effect can survive a failed transmission. If permission renews access by a separate route, a successful transfer may be unnecessary. If two uses can arise from one placement, the later availability need not mean that there was another placement. Those alternatives have to be separated by the actual construction and access. We supplied a link to completed transmission in the proposal.

**A second use of an operation, a second write and a second observation are three claims.** The rival that suppresses a redundant write may still have compared the fresh offer with the old value. That comparison could already influence an activity. Conversely a store can be set twice by copies of one observation. To ascribe a new observation, we need to establish what the recipient registered on this occasion and how that difference could enter its activity. What remains recoverable afterwards is a further question.

[Finite table checks and archived examples](../tools/ada_trace/check_writes.py). No earlier experiment was rerun and no new operation was added to Ada.
