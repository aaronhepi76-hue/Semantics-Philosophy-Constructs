# Which change did Ada register?

1 January 2027 · [The question](../agenda/what-the-missing-values-allow.md) · [The earlier calculation](when-the-next-reading-settles-it.md) · [What it takes to observe an earlier observation](../reports/memory-as-environment/README.md)

There is a way to remove the position we handed to the later operation. Let something that happened earlier determine which occasion will matter.

Suppose a signal can be 0 or 1. Whenever it changes, an operation enters the value **just left**. Another change replaces that entry. If nothing has changed there is no entry. We stop making entries at a boundary. We want the last entry made before that boundary.

After 0, 1, 0 the entry is 1. After 0, 0, 1 it is 0. Which particular transition matters depends on the history. No later instruction names a position. We supplied the comparison, which side of the change to enter, the replacement rule and the boundary. We did not supply the answer for any history.

This is a proposal on paper. The calculation below is about an automatic use of an earlier value. It does not establish that the existing Ada has observed her own observation.

## 1. The first difficulty

A second device could watch only for the appearance of both values. When the last signal arrives, if both have appeared, give the opposite of this last signal. Otherwise give no entry.

**They will agree on every nonempty binary sequence.** Once a change has occurred, consider the final uninterrupted run of the last value. The value immediately before that run has to be the other one. The second device need never have made the individual entries along the way.

If we want to show that the earlier entry mattered, asking whether a later answer was right will never settle this comparison with those provisions intact. Even checking arbitrarily many more of these sequences would leave the two explanations together.

## 2. Hold every delivery fixed

Suppose the comparison can still receive every signal even when the operation that makes an entry is interrupted. Suppressing an entry leaves the previous entry alone. The point of comparison still advances. Start with no entry.

| Deliveries | Enter at 0 → 1 | Enter at 1 → 0 | Last actual entry | Recalculate from deliveries alone |
| --- | --- | --- | --- | --- |
| 010 | No | No | None | 1 |
| 010 | Yes | No | 0 | 1 |
| 010 | No | Yes | 1 | 1 |
| 010 | Yes | Yes | 1 | 1 |

Any later inputs may be held identical. The second line is important. It separates an earlier registration that survived from a fresh calculation even if the later activity already knows that **some** registration took place. It cannot tell which by consulting the deliveries alone.

A record of the interruptions and deliveries would let another device reconstruct these answers without ever consulting the entries. The last two rows also leave the same last entry while differing about the first registration. So the comparison can exclude an explanation using the deliveries alone. It cannot establish a particular causal route. If every permitted input and every surviving effect on an activity are identical, that activity cannot respond differently to the two histories.

The usual distinction between assignment and observation matters here. The gate can be a supplied intervention on the earlier operation. It cannot double as an unacknowledged signal to the later activity. To claim a specific route one would need to follow what survives, compare what reaches the later operation when that route is interrupted, and consider other ways it could reconstruct the same answer. [A separate result on two times of intervention](which-result-reached-the-site.md) shows why looking at only one end can fail.

## 3. How this connects to the starting values

Retain the conditions of [the earlier calculation](when-the-next-reading-settles-it.md). Each delivery is the result of applying one common unknown function k times to an original value. Only the delivery is compared. There are t early deliveries up to the boundary and h ≥ 1 later deliveries after it. No later delivery can replace the entry. They can still restrict what its underlying original could have been.

For the **last successful entry**, return the original value underlying the delivery just left if all compatible histories agree. Return *open* if they disagree. Return *no entry* if nothing was entered. These responses and the distinction between open and no entry are supplied requirements. Neither uncertainty nor failure need be a judgment made by the machine.

With two symbols and k = 2, any change certifies that both deliveries occurred. Its original is then determined. So the tables in sections 1 and 2 also apply to this extended use. With more values, an entry can exist and the original still be unsettled. For example, on three values, k = 6, early 01 leaves an entry of 0. A later 1 leaves its origin open. A later 2 settles its origin as 0. The same entry can serve either continuation.

A change of delivered values requires different originals under the shared function. Equal deliveries do not in general exclude a change of originals. This comparison handles a change in what arrived. It cannot establish that every change outside arrived.

## 4. The same amount of memory can preserve different distinctions

Take two symbols, k = 2, t ≥ 2, h ≥ 1, and let every change make an entry. Consider the minimum message at the boundary.

| Early history | Memory sufficient for the latest reading after the boundary | Memory sufficient for the latest earlier change |
| --- | --- | --- |
| 00 | Only 0 | No entry |
| 11 | Only 1 | No entry |
| 01 | Both | Left 0 |
| 10 | Both | Left 1 |

The table uses t = 2. For longer t repeat the final symbol. Both uses need three messages. For the first use the continuation containing only 1 separates 00 and 11, and a constant continuation matching a constant history separates it from either mixed history. For the second use the three different answers are already determined. Each use groups together two histories the other needs apart.

If either use may be required after the message has been sent, four messages are necessary and sufficient. Every nonempty binary history is constant 0, constant 1, mixed ending in 0 or mixed ending in 1. These are exactly the four combinations. An equally small memory prepared for one use can be inadequate for another.

### What if the operation has to keep going?

A message sufficient at the boundary need not be sufficient **before** it.

If the next early delivery is guaranteed and every change makes an entry, the three messages “only 0”, “only 1”, “both” work before the boundary. Update this set with each delivery. On the final early delivery, the supplied indication that it is final lets the mechanism change what it retains. It now keeps no entry or the opposite of the last value, according to whether both values have appeared. It has three possibilities before and three afterwards, with different meanings. This assumes the change of stage is supplied. A counter to signal the last step is not included.

Three possibilities are also necessary at any cut with at least two early deliveries already received and at least one still to come. Appending only 0 or only 1 distinguishes the constant histories from each other and from the mixed ones.

**If the job includes issuing each write**, the three-state deduction for the final answer no longer suffices. Consider 01 and 10, with 0 still to arrive. At the end both have most recently left 1. On the way, only 01 requires a write on that new 0. The state must distinguish the last symbol since a common next delivery can require a write for one preparation and no write for the other. At the same last symbol, continuing with copies of it makes a previous change matter for the final answer. These two distinctions give four states after at least two deliveries while another is due. Keeping the last symbol and whether any change happened is sufficient even when we require both the writes and the final answer. This holds for uninterrupted entries, with a known boundary.

If instead an unannounced stop may be declared immediately after any delivery, the machine must be ready to give the entry **now** and to keep updating. 01 and 10 differ if we stop now. 00 and 11 differ if we first append 0. Every constant history differs from every mixed history on stopping now. Four states are needed once two deliveries have been received. Keeping the last symbol and whether a change has occurred suffices. A signal available with the last delivery and a stop available only afterwards grant different access.

### If an entry can be missed

Continue to use two values and k = 2. **Count the whole early mechanism, including the comparison.** At each step after the first, the external inputs are the delivered value and a permission bit. Permission lets an entry occur if there is a change. It does not say whether there was a change. Every such input sequence is admitted. The mechanism has to determine whether an entry occurs and retain its effect. The later operation has only the message sent at the boundary and the later deliveries.

At the boundary the last actual entry or no entry still suffices. The three alternatives are achievable once t ≥ 2. The situation before the boundary is different. With three or more early deliveries already received and at least one still to come, **six states are necessary and sufficient**, even with the boundary known in advance.

Keep the last delivered value (two alternatives) and the last actual entry (three). All six occur. For a final delivery 0 use 000, 010 with the second change suppressed, and 010 with the second change entered. These give none, 0 and 1. Exchange 0 and 1 for the other three. Repeating the last delivery extends the examples.

- Two different entries remain different if all further entries are suppressed.
- For the same entry but different last deliveries, send the common entry as the next delivery and enable that comparison. If the common entry is absent, send 0 instead. Only one preparation changes. It enters the opposite symbol. From there suppress any further entries. The two final replies differ.

After just one delivery the two last values are possible with no entry. After two, four combinations occur since a successful entry must still be the opposite of the last delivery. The same argument separates the attainable combinations.

The increase from three to six distinguishes two requirements on a mechanism still at work. It does not imply that the final message has become larger. If the early mechanism has access only to deliveries and no effect of the interruptions, no amount of storage for those deliveries suffices.

### If another part already did the comparison

Count only a recorder that receives the new value and a signal of whether a write **actually succeeded**. Now three states suffice throughout. On a successful write save the opposite of the new value, otherwise keep the previous entry. Start with no entry. From two deliveries on, all three states are necessary. All three are attainable, and a continuation with no writes leaves all three different.

Why doesn't the earlier proof force six states here? Start with 000 or 111 and no entry. Supply 0 and **permission**. These inputs are identical for the two whole mechanisms. Only the second makes an entry. The two downstream recorders therefore receive **different** signals of success. Their subsequent inputs already tell them apart. We have moved the comparison outside the part whose memory we are counting.

This also illustrates a limit on the interpretation. A signal announcing a successful write can let a later part reproduce the content without reading the written value. The success signal itself already transmits a consequence of what happened. What remains unsettled is whether the stored entry was ever consulted.

## 5. More than two values

Return to uninterrupted entries. Assume at first that every length through n divides k. Let S be the set of early deliveries so far and s its size. A message is minimal if it groups together exactly the histories requiring equal replies on all permitted common continuations.

**At the boundary** all constant histories can share one no-entry message. Among histories having an entry, s ≥ 2. Those for which n−s > h all have the open reply. They share one further message if any such histories exist. Each remaining history needs its set S and the symbol just left. For every such S any of its s values can be the last one left. List all members once ending with the desired departure and another symbol, then repeat the final symbol to the required length.

Two different completable sets are separated by completing one while omitting a symbol missing from the other, as in [the earlier calculation](when-the-next-reading-settles-it.md). Two different departures on the same set are separated by completing that set. Thus the minimum is

**1 + [t ≥ 2 and 2+h < n] + Σ s C(n,s)**,

with s from max(2,n−h) through min(n,t). Brackets count one if true and zero otherwise.

**Before the boundary**, let u ≥ 1 more early deliveries be certain to arrive. Let b be the latest delivery so far and p the last symbol left so far, if any. For each history use the first applicable row.

| History so far | Exactly what must remain distinguishable |
| --- | --- |
| Constant | The one symbol b, with the fact it was constant |
| Mixed, n−s > u+h | One common open response |
| Other mixed histories, n = 2 | One common mixed history |
| Other mixed histories, n−s > h+1 | S alone |
| Other mixed histories, n−s = h+1 | S and b |
| Remaining mixed histories | S, b and p |

Here is the proof. A constant history followed by u copies of its own symbol still has no entry, distinguishing it from any other constant and every mixed history. An incompletable mixed history must stay open. For other mixed histories, a continuation of u+h deliveries can still complete the set. Different sets are separated by completing one and leaving the other incomplete. The location of the boundary cannot remove the fact that some change occurred.

On a common set, if those u deliveries themselves change at least once, the final departure is determined by them. If all u deliveries equal y, the final departure is b when y differs from b, and p when y equals b. To make this difference matter the full record must still be completable.

- When n−s > h+1, no constant early continuation can make it completable.
- When n−s = h+1, the constant must be outside S. It differs from b and therefore exposes b alone. Use that value and supply the other missing symbols later.
- When n−s ≤ h, every constant can be followed by a completion. For n ≥ 3, two different b's are separated using a y different from both. For fixed b use y=b to expose p. For n = 2 the answer on mixed histories is always the opposite of y, so neither older value is needed.

If some length through n fails to divide k, no origin can be forced. At the boundary distinguish only whether a change occurred. Before it, constant histories still have to retain their value and mixed histories all agree. Empty groups in these descriptions count for nothing. These are exact requirements at a cut. They do not prescribe a particular representation or include the cost of determining when the cut is reached.

[Check the finite cases](../tools/ada_trace/check_coverage.py). The proof covers the other sizes. The gate count in section 4 concerns the binary case only.
