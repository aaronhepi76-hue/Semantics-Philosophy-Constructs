# Does the same activity still reach its recipient?

Before trials · [Question](question.md) at e0bd0ac · [The original field](../../experiments/memory-of-contacts/evidence/field.py). These hand examples test a different aspect from the [extension to permitted futures](intervals.md).

## Change receipt while matching the sender

Use three sites. Prepare 12 twice, 23 four times, then in A give four all-low contacts and in B four forced 13s. Clear in both. This leaves x=Q12−Q13 at +2 in A and −2 in B. At 2 define y=Q23−Q21. Both start at y=2. Only the edge opposite 2 differs. Give the same intervening gap in A and B, with common factor c. Try 1/4, 1/2, 3/4 and 1 as well as the immediate neighbours of 1/2. No other gaps in this comparison.

A receipt T consists of three frames in order.

1. Force 3 alone.
2. Let 1 respond alone. Its drive is x/2.
3. Let 2 respond with 3 high. If 1 sent, the drive is y/2. Otherwise it is zero. A response writes a further unit at 23.

Now repeat forever the same ordinary sequence

`T, 12, 13, 12, 13, T, 23.`

All pairs outside T are forced. At both opportunities x remains +2c versus −2c. The sender always emits in A and never in B at both opportunities. Between receipts the two forced 12s reduce y by two, while the intervening 13s restore x. In block k≥1 the proposed values just before the first T are

`y in A = 2c + (k−1)[c>1/2],      y in B = 2c − (k−1).`

The first receipt always responds in A and adds one. The second uses the initial y minus one. In A it responds exactly when c>1/2. B never receives 1 at all. The final 23 adds one to y and the recurrence closes. Thus an activity which transmits a distinction at one point can repeatedly fail to transmit it at another in **the same running arrangement** even when the incoming pulses still carry the very same distinction. A rule making all strengths smaller in the same proportion should suffice to create this difference. In the limit c=0, which is outside the claim, even the original x contrast has gone.

## Does the first use change the second?

On the first block, at c=3/4, keep the first pulse at 2 but drop the high 3 at that instant. This does not change what has reached 2. It prevents the increase at 23. The next 12 overwrites the changed pulse set. The second y in A now becomes −1/2 instead of +1/2. The second receipt should fail. Restoring the increase before the next 12 should restore it. Compare removing only the increase on a copy, preserving the pulse set. At the second T supply a solitary 1 in both instead of waiting for it to respond. The difference in y can still make the two sites 2 react differently to identical present inputs. Also give neither the pulse. A response on these examples without the stated arrival, loss of a claimed equality at 1, or absence of an effect on the later write would threaten the corresponding interpretation. Do not infer that any single omission is always decisive, especially after the earlier rises in A.

## Controls against different explanations

* Remove the opportunity for any response-dependent write. Use T with no high 3 at its last step, then just one 12,13 pair between receipts (one each), then 23 as usual. Each block adds exactly one to each edge. The two uses of the **arrival** vary in the same way as before, but the first response never changes a connection. The observed pulses at the two receipts alone do not prove dependence on an earlier increase. Keep the matched single omission in the original construction as the more specific comparison.
* Keep the same history length. Study whether clearing the old pulses produces the same answer as simply waiting and where a single contact changes it. High 3 at the start of T overwrites the gap mask. In a separate control, retain P={3} with x>0. Compare reading at 1 immediately after a gap, inserting an all-low step, forcing 3 alone or forcing 13 (same cue to 1 but adding a unit). An absent first pulse after clearing proves nothing about contraction.
* Replace the initial gap by no change of Q and all subsequent increases by 1/c, as explained in [the question](question.md). Check complete masks and proportional tables throughout. The physical cause of the interval effect cannot be identified from those masks, even with choices about which ordinary contacts to deliver.
* A detector that simply reads whether c exceeded a threshold could implement the reported contrast if the history had already been classified elsewhere. Our claims instead concern the route in this construction. We prescribe the opportunities, the histories and the gap law. The active groups make the actual changes before the next read. The threshold for c and the interpretation of a use are the investigator's.

## Where to try to refute it

Check at least 30 repetitions and both histories on each side of each boundary, including the tie and no change. Derive all incoming drives and changes directly from the strengths, with the recurrence used only for comparison. Test the first, second and a late interruption. Record when an apparently available arrival could not have made a difference had it been delivered, especially in B after several repetitions. Do not mix this trial with the case in which another gap is permitted.
