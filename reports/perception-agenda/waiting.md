# When two readings are waiting

[Theory](README.md) · [Agenda](programme.md) · [Earlier records](open.md)

## Why count what is waiting?

If a receiver has to be ready during an activity, it may have to preserve distinctions that can be discarded for a verdict at the end. Here is a deduction in the missing-reading problem. No new recipient has been run.

The first channel delivers one entry on every occasion. The second loses exactly one without marking the gap. Both keep order. An entry is inactive at 0 and active at 2 or 3. High means 3. Allow at most one matched pair to disagree about activity. No other correlation of strengths is promised. We want the possibilities for **whether the first contact was high at the occasion of the first delivered 3 on the second channel**. An answer can be yes alone, no alone or both possible. A history with no admissible completion is considered separately.

The third draft suggested that when the lengths so far differed by just one, it might suffice to keep one waiting reading alongside the status of the alternatives. This fails. A channel that has already lost a delivery can have two entries waiting when its delivered count is only one ahead.

## Why one waiting reading can be too few

Take five occasions. So far the first channel has delivered **0 3 0**. The second has finished with **3 0 u v**. Each of the last two entries, u and v, can be 0 or 2. Use the same order of arrivals in the four histories.

| Omission from the second channel | What partners its first 3 and following 0? | Disagreements already used | Was the partner of 3 high? |
| --- | --- | --- | --- |
| Occasion 1 | 3 then 0 | None | Yes |
| Occasion 2 | 0 then 0 | One | No |
| Occasion 3 or later | 0 then 3 | Two | Excluded |

Both surviving possibilities still have to compare u and v with **future first-channel entries**. A first mismatch there eliminates the no possibility but leaves yes. This is why an activity indication that comes later can affect an earlier attachment.

Suppose the process forgets u. Let 0 arrive next on the first channel. With u equal to 0 both answers remain possible. With u equal to 2 only yes remains. Neither prefix is impossible. Forgetting v fails too. Let the first channel match u, then give 0. The difference now depends on v. All four waiting patterns must be distinguished if an answer can be required after either arrival. Retaining one specially encoded value with four possibilities is one way to distinguish them. There is no requirement for two physical storage locations.

## A change in the use changes the requirement

Lengthen the waiting part to any positive number t of zeros and twos. Use t + 3 occasions. The first channel has delivered 0 3 0, the second 3 0 followed by all t waiting readings. At that boundary the same two branches survive. All earlier values, lengths and schedules are fixed apart from the waiting readings. No other access to those readings remains. Compare the information needed **at this boundary** for this family only.

**If the current possibilities must be available after each new first-channel delivery**, every pair of different waiting patterns can be separated. Match one pattern up to and including the first point at which the two differ. Both answers remain possible in one history and only yes in the other. Stop the comparison there. Each prefix can still be completed. In fact the rest can be chosen separately if needed. This requires all 2^t patterns to be distinguishable. Saving the ordered activity indications suffices by direct comparison.

**If the only use is at the end and a compatible history is guaranteed**, a single distinction suffices for that same waiting part. Remember whether the number of active entries among the t readings is even or odd. Compare it with the same distinction for the t later arrivals on the first channel. The two **activity patterns** may differ in at most one place. A 2 and a 3 count alike here. Equal parity therefore means no difference. Both answers remain possible. Opposite parity means one difference. Only yes remains. One fixed message could not suffice. Hold all the later arrivals at zero and compare a waiting part of all zeros with one containing a single 2. Both histories are allowed and the final answers differ.

**If the terminal use must also detect impossible records**, every different waiting pattern again needs to be distinguished. Supply one whole pattern on the first channel. For itself both possibilities remain. For a different pattern either only yes remains or it is impossible. For t of at least two the parity shortcut would confuse two differences with none. At t equal to one all three requirements take two messages.

This is a statement of what a use could require. No biological limit, learning objective or preference for making smaller records is implied. The uncertainty about the original occasion can remain while the work of keeping that uncertainty applicable changes sharply.

## One way of continuing the comparisons

Here is a constructive upper bound for arbitrary interleavings under the stated law, including the stricter version permitting no mismatch. The total length and channel lengths are known. Only the first delivered high of the second channel is of interest.

1. Each time a first-channel entry arrives, allow it to have lost its second-channel partner if that loss has not yet been assigned. On this branch skip this first entry. On the other branch keep it for matching. Disallow an unused loss after the final first entry. Every second-channel entry is kept for matching. Mark its first 3.
2. Within each alternative, take waiting entries from the front in delivery order within each channel until one queue is empty. Record whether the loss has been assigned, how many activity discrepancies have been used and, if the marked entry has been paired, whether its partner was high. Reject an excess discrepancy. Keep a still unpaired marked entry in its place.
3. Eliminate a branch if the remaining lengths could not exhaust its queues using exactly one loss. For the rest, every outstanding comparison can be completed in activity agreement. Each waiting entry can have an unseen partner with matching activity. An unspent loss must concern a first entry still to arrive and can be placed there. New matched entries can agree. This argument uses the freedom to choose undelivered values.
4. For the first high already received, take the union of the possibilities on all remaining branches. If its first-channel partner has yet to arrive, either 2 or 3 could accompany it. No surviving branch means conflict. Before any such high there is no application yet.

Every legal completion takes one of the branches, according to the true position of the gap. Conversely the completion argument gives a witness for every retained branch and high result. Two branches with the same queues, loss and discrepancy status, and target status admit the same updates. Merging them is safe for this use. To record several comparisons jointly, their results must stay together within each branch.

If the counts received so far are equal, a branch has either nothing waiting or one second-channel entry waiting. In general subtract the number of losses already assigned, zero or one, from the number of first entries received. The magnitude of the difference from the number of second deliveries is exactly the number of entries still waiting in that branch. With a lead of at most one on either side it can reach two. When arrivals are arbitrarily far apart this argument gives no fixed bound. A later return to equal lengths cannot undo a demand that came during a long delay.

## A caution about impossible continuations

When detection of impossibility is excluded, two records can agree wherever both can still be used and it need not be safe to put all such agreements together. Here is a hand check under the strict activity law.

Let the second channel finish first with one of three strings, 0030, 2230 or 0032. No first-channel entry has arrived. The first high is third. Up to two first-channel deliveries that high's partner is unseen and can be 2 or 3 on every compatible prefix. By the third first-channel delivery, 0030 and 0032 each require at least two zeros among the first three positions. The middle string 2230 requires at least two active entries. It has no common feasible continuation that far with either neighbour.

Yet giving 0 0 3 2 0 on the first channel separates the two outer strings. With 0030 the missing entry can be third or fourth, giving either high result. With 0032 it must be fifth, giving yes. Thus agreement on common permitted cases is not transitive here. Prove that a proposed single record and updating rule work across all the cases to be combined. Separate pairwise reassurances are insufficient.

## What happens if a whole channel finishes first?

The previous draft asked whether a fixed number of messages could suffice, independently of the number of occasions. The answer changes when the two contacts can disagree even once. This can be settled by deduction.

Fix n occasions, n at least four. The second stream finishes before the first begins to arrive. Its first delivered value is 3. Count positions from 1. One second-channel entry is missing. Retain just one message about this stream. No return to the source, time of arrival or other record is accessible. After the first stream arrives the reader has it in full, the message and n. Any fixed rule for each length is allowed. For now the only use is to report all possible answers about the partner of the first 3 at the end, with at least one compatible assignment guaranteed. Count the alternatives the message must distinguish at this boundary. Ignore the work and temporary space used to prepare or read it.

### If activity always agrees

Four possible messages suffice. Keep two facts about the second sequence. Was the number of active entries odd? Was the length of the initial uninterrupted run of active entries odd?

Compare with the corresponding two facts about the complete first sequence. If the first entry there is inactive, it must have been skipped. The second entry supplies the answer. If the first entry is active and the two totals of active entries have the same parity, an inactive entry was skipped. The first entry then supplies the answer.

Otherwise the first entry is active and an active entry was skipped. The initial run either shortened by one or stayed the same length. Shortening means that the omission can be anywhere within the initial run, including position 1. This run must have had at least two entries, since the second stream starts active. Both possible partners must be considered. An unchanged run leaves only position 1 as partner. Parity distinguishes these two cases. The actual high indications in the first sequence settle the permitted answers. This proves sufficiency without claiming four is the least number.

### Allow just one disagreement

Here a fixed number fails. Consider four occasions. Give the same first stream **3 0 2 0** after either **3 2 0** or **3 0 2** has been delivered on the second. With either second sequence the third occasion could have been missed. The 3s then coincide and one activity indication disagrees. So yes is always possible. For no, only a missing first occasion will do. It makes the first 3 on the second channel accompany a 0, using the one allowed disagreement. The remaining two entries must now match in activity. They do with 3 2 0. They fail with 3 0 2.

For each position i from 2 through n−1, take a second sequence starting with 3, with 2 at i and zeros everywhere else. To distinguish it from any other in the family, give a first sequence starting with 3, with 2 at i+1 and zeros elsewhere.

- An omission at i+1 permits yes with **every** second sequence. Every comparison meets the promise.
- An omission at 1 permits no **only** with the sequence having 2 at i. The initial disagreement uses the entire allowance. All other omissions give the first 3 as partner if feasible.

Thus every two of the n−2 sequences need different messages. All have the same number of active entries. The uncertainty is over where an indication occurred. Even a perfect answer about one partner at the end can depend on its position far away.

### How far does that need go?

There is also a ceiling. Replace every positive level on the second channel by an active indication, retaining the known fact that it starts with 3. There is no further use for its levels. For any first activity pattern, at most n² second patterns could fit. Choose one of n omissions and either change no indication or reverse one of the n−1 that remain. For any second pattern, at most 2n² first patterns could fit. Undo at most one disagreement and insert one of two activities into one of n positions. These are upper bounds which count some patterns more than once.

Make a list of the second patterns in any fixed order. Give each a number different from those of all earlier patterns that could fit **any one common first pattern** with it. At most 2n⁴ numbers are forbidden at each step. So 2n⁴ + 1 numbers suffice. The reader lists the second patterns compatible with its first pattern and finds the unique one with the received number. It can then recover the permitted omissions and answer. This is a possibly enormous supplied table. It asserts nothing about the actual form of a recipient's memory.

### Why the timing of use matters

Keep the allowance of one disagreement. If a verdict must be available after each further first-channel reading, the earlier waiting proof already forces at least 2^(n−3) messages even **before** the first stream begins. Let the second sequence be 3 0 followed by n−3 variable activities. Now give the common first prefix 0 3 0. Identical messages remain identical after this prefix. The same first difference as before would require different answers. The bound also applies to a terminal reader required to detect impossible records, by supplying the whole distinguishing continuation. Saving the complete second activity pattern always suffices for these demands.

So a guarantee about the contacts, the time of use and the need to register failure each change what can be discarded. A fixed number, a number between n−2 and 2n⁴ + 1, and at least 2^(n−3) are quite different allowances as n grows. These are counts of possible messages. They say nothing about an aim to save space. Crucially, the large table could reconstruct a relation late. Even a sharp limit on what can be discarded does not establish that the recipient organised the readings early.
