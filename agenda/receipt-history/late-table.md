# When the table is shown only after the history

30 December 2026 · Additional hand theory after [the table comparison](current-table.md) and initial checks. No new experiment yet.

The table at the end can help answer a question about the past. It does not follow that an examiner, reading one cycle at a time, can get by with just the additional information counted at the end. The examiner may need to know the current counts **during** the preceding activity.

## Access conditions

Consider one varying recipient, all others always absent. Use positive complete cycles. Known cycle position and horizon K. After each cycle a deterministic recorder gets just the receipt bit and the number of complete opportunities. It cannot consult the table, successful responses or a separate copy of the history during these updates. Only at K does it see the entire terminal field and a legal request to withhold at most p actual receipts. It must predict all subsequent labelled pulses of complete cycles after the withholding. Width means the greatest number of distinct recorder states at **any one boundary**, with the time index provided free. This is a mathematical replacement for an investigator.

For each fixed p≥1 I obtain a sharp order of growth. This recorder needs order **K^(p+1)** states, even on histories with every receipt present. The [bound with the table at every boundary](current-table.md) was of order K^p. Providing the terminal table only at the end therefore does not save even one power of K compared with [never providing it](omissions.md). The terminal table is still valuable to a decoder. The distinction is access during construction. For p=0 the terminal table by itself suffices and one recorder value always works.

## Proof

The no-table construction supplies the upper bound. To see why the lost factor cannot in general be recovered, take K=3n+1 at first, n≥p. Use the first 2n positions for preparation. Every cycle has a receipt. Realise any count r between p and n and any p-element list L of rise positions in the first n cycles. Use one opportunity everywhere except on L and the last r−p positions, giving none there. Every count path is nondecreasing. The table at fixed time on these all-received histories depends only on the count. The different lists at the same r cannot be put in one recorder state. A suffix with one opportunity at every step preserves both lists and the same table. There is a common legal request separating the lists.

There are H=C(n,p) lists. Classify a list as shared above if, for some r, its prepared history is in the same recorder state as a prepared history of a **smaller count**, possibly with a different list.

* If at least H/2 lists never occur above a smaller count this way, the recorder at time 2n already needs at least (H/2)(n−p+1) states. Each such prepared history must realise a minimum count in its recorder state and cannot share with another minimum of different list.
* Otherwise choose one shared state and a pair of histories for each of at least H/2 lists L. Let R be the larger count, r the smaller. Give both histories in each pair a single common cycle with one receipt and R−p+1 opportunities. Now their counts are p and h=max(0,p−(R−r)). The high history still has list L. The low history has h<p surviving rises. Choose a common h for at least H/(2p) of the chosen pairs. The cycle used to reach these counts may have differed **between** pairs. It was the same within each pair.
* Give n further all-received cycles. Give one opportunity at each except on one freely chosen position T. At T give none. The resulting counts are p+1 and h+1. On the high history the recorded first p rises are still L. On the low history the last rise, number h+1, is T. The two histories within each pair necessarily have the same recorder state since the earlier merger and common inputs. Compare these paired states across all choices of (L,T). Different L require different states, by the two high histories, which at the end have a common table. For the same L, two different T require different states by the two low histories, which likewise have a common table. Thus at least nH/(2p) states are needed at the end.

This establishes the lower bound at one of the two boundaries. For arbitrary K use n=floor((K−1)/3) and fill the remaining positions with receipts and one opportunity each. Distinctions on the same count persist. The constants need not be uniform in p. No argument relied on a recorder reporting or storing its current count as a separate variable.

## What might defeat this argument?

Look for a failure of the common terminal table at a separating step, a query using more than p actual positions, a hidden assumption that different counts alone must be stored separately or a way the recorder could distinguish the two members of a merged pair. The counting argument requires only deterministic updating without other inputs. If a record of every actual response is available, the histories in a merged pair can have different inputs during the supposedly common suffix. If the recorder is supplied with the count on each step, the smaller upper bound already applies. These are changes to the problem.

The low and high calculations within a merged pair can end at different tables. The need for different recorder states is deduced using **two high histories or two low histories**. Confusing those comparisons makes the argument look circular. Extension to a growing budget or multiple recipients needs separate reasoning. No conclusion about the unaided field follows.

## After checking the last transition

At cb40f33 the table was given to the decoder after the recorder's last update. To allow its arrival even on the final update, choose n=floor((K−2)/3) and reserve at least one final cycle with one receipt and one opportunity. Count states before this last cycle. All separating comparisons still have the same terminal table and final update inputs. This repairs the timing ambiguity without changing the order.

One useful extension on fully received prefixes is immediate. With t cycles complete and at least one left, preserve the count and rise list at one selected recipient by offering one activity there on the next receipt. Offer t+1 at all the others. This clears them regardless of their previous counts. Give everyone a receipt and one opportunity in any remaining padding. Thus even with other counts different, two prefixes with an equal count and different first min(p,r) rise lists at the selected site cannot share a recorder state. Their final tables would agree and one common omission request would separate them.

See [several recipients](many-records.md) for the additional argument needed to count states when more than one site varies.
