# What does an existing receiver actually use?

We kept the [programme's original conditions](../perception-agenda/programme.md). A is complete. B loses exactly one report without a mark. Their activities agree. Both orders and the common boundaries are available. The comparison is whether A exceeded 2 on the occasion of a particular B reading of 3. A recipient should have an independently specified use, including some consequence of conflict or uncertainty. Adding a new outlet tailored to these examples would evade the problem.

## The closest case

The [paired receiver](../../experiments/continuity/evidence/Before-a-common-change.txt) already has an ordinary use. At one address it holds the first value until the other arrives. A delivered zero occupies a place. A vacant place waits. On completion it compares each positive value with its own earlier mean and registers whether **both are below**. A reading with no earlier contributions cannot be below. A first positive at one address **can** be below if it inherits earlier amounts from other addresses.

The old work supplies complete non-overlapping pairs at each address. In its [saved records](../../experiments/continuity/evidence/common.json) the order of arrival across addresses matters. Keep the orders within A and B fixed. Completing changes at addresses 3, 1, 0, 2 gives no joint fall. Completing them at 1, 3, 0, 2 gives a joint fall at 2. In the latter case each value of 2 meets two inherited contributions totalling 5. It falls below 2.5 even though the address was empty. Leaving arrival order out of a diagram would hide an influence.

For the following deductions use the ordinary combining rule, with its replacement option off. Start with one blank address. Present A (quality 0) then B (quality 1) in turn, ending with the spare A. This fixes the interleaving for comparison. The receiver has no ordinary end signal to resolve a waiting value. We are asking what its written operations would do outside the old guarantee. These are hand deductions. The old study did not run these loss cases.

| A | B | Required by the programme | Receiver with checks enabled |
| --- | --- | --- | --- |
| 203 | 03 | Yes | First pair fails |
| 330 | 30 | Yes | Second pair fails |
| 320 | 30 | Open | Second pair fails |
| 220 | 30 | No | Second pair fails |
| 203 | 00 | Conflict | First pair fails |
| 000 | 00 | Nothing to compare | Last A waits |

Here each digit is one reading. A failed check interrupts execution. It supplies no ordinary act of resolving conflict. Changing the interleaving cannot correct these mismatches. A second arrival to an already occupied place also fails a check. Otherwise completed pairs are always by delivered rank. Even with correct pairing, a B value of 3 cannot be below an earlier mean of values at most 3. Its ordinary use is genuinely different.

## Every local check can pass

Give A **3 2 3** and deliver B **3 2**. On the second pair the receiver records two falls. The last A waits. There are two revealing possible outside histories.

- Full B was **3 2 2**. Lose the last reading. The two falls did occur together on occasion 2.
- Full B was **3 3 2**. Lose the first. At 2, A fell while B was unchanged. At 3, B fell while A rose above its earlier mean of 2.5. There was no joint fall.

Allow enough delay for identical arrivals. The local act is real. What it says about an outside occasion depends on a relation the original study supplied.

There is a reason this can escape detection. Under the original one-loss law, if any complete assignment works and the first k pairs agree in activity by rank, **some assignment preserves all k pairs**. If the loss was put among them, move it to position k + 1. The first k activities still match by hypothesis and the rest still match as before. So a passed sequence can be possible throughout and false of the actual history.

## Exactly when can a distinction disappear?

The original question has three occasions. **At this known length, whenever the calls finish successfully, the full ending state still determines both delivered records.** We can reconstruct them as follows. Each contact has had two updates. Its positive readings contributed to a count and a sum. A final zero moves a live amount to the separate store. A later positive can take it back.

- With no positive contribution both readings were zero. With just one, the sum gives its value. It is in the separate store if the positive came first, in the local store if it came last.
- With two positives, a sum of 4 or 6 fixes both. For 5 the last sign distinguishes 23 from 32. The spare A still waits in its place.

This uses the alphabet 0, 2, 3. Shorter successful records need at most one completed pair and a spare A. The failures in the table concern the procedure and its missing use. They do not show that the materials for later reconstruction were erased.

**Four occasions suffice to lose a settled answer.** Keep B = 230. Compare A = 2300 with A = 3200. The missing B must be at position 3 or 4, so B's 3 goes with A's second value. One answer is yes, the other no. After two pairs A's sign distinguishes the orders. B has risen in both. The third pair of zeros transfers each count of 2 and total of 5 into its separate store and replaces both signs with quiet. The same A zero waits. Every joint indication has been false.

A reader given only the whole ending state and all those joint indications has lost the answer. A reader given the earlier separate signs could still distinguish the histories. With this start, alphabet, ordinary rule and one loss, four is the first length that permits this failure.

## Can the same thing happen with no quiet reading?

Yes. Fix the B record and one particular 3 in it. Compare two A records.

| A | B | Possible A partners of the first 3 in B | A also high |
| --- | --- | --- | --- |
| 2 3 3 2 2 2 | 2 3 3 3 2 | Second or third, both 3 | Yes |
| 3 2 2 3 2 2 | 2 3 3 3 2 | Second or third, both 2 | No |

All readings are active. Every loss position works. B's first 3 is its second delivery. With exactly one loss it must pair with A's second or third delivery.

Trace all five completed pairs. The first gives no joint fall. B rises above its previous mean on pairs 2, 3 and 4, masking any difference in A's sign. Both fall on pair 5. At that point A has count 5 and total 12, B count 5 and total 13. The stores for released amounts are empty, both signs are below and the joint indication is on. The same final 2 waits on A. This exhausts the continuing state in the [procedure](../../experiments/continuity/evidence/paired.py). The joint indications returned after every single arrival agree too. Even the sign of a joint fall halfway through each pair agrees, since B has never been below before the last update.

**No later use of that entire state and those joint indications alone can give both correct answers.** Give the same future inputs and the states continue to agree. The earlier separate signs did differ. An earlier user of those signs, or a reader with the raw records, escapes this argument. Why six? For all-positive records of length at least three, the waiting A fixes the last value. The last completed A sign and total fix the penultimate one. A fall ends in 2, a rise in 3 and an equal sign requires constant values. Every loss position is possible. Opposite settled answers at the same B position require **two** A entries to change from 3 to 2. Equal totals require two others to change from 2 to 3. All four must precede the two fixed endings. Thus six is the first length for this stronger failure with a fixed B, only 2s and 3s, and opposite settled answers. Losing the distinction between open and settled happens earlier. Try A = 3222 or 2322 with B = 232. The partners of B's 3 are both 2 in the first and 3 or 2 in the second. The completed totals are 7 and 7 in both histories. Each ends with two falls and a waiting 2. Before then B has never fallen, so the joint responses agree throughout.

[Other explanations](rivals.md) · [Start](README.md)
