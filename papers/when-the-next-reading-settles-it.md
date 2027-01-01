# When does another reading settle an earlier one?

1 January 2027 · [Question and objections](../agenda/what-the-missing-values-allow.md) · [Which order survives?](which-order-survives.md) · [When the operation picks the occasion](which-change-was-entered.md)

Suppose we first receive 0. With two symbols and the same rule applied twice, the starting value could have been 0 or 1. The identity rule would allow the first. A rule that always gives 0 would allow the second.

Then we receive 1. This rules out both constant rules if the operation has stayed the same. Either remaining rule leaves a value where it began after two applications. So that **earlier** 0 must have started as 0. We did not return to the first thing. The second contact restricted what could have happened on the first.

What allowed the later reading to do that? And if this works, why have a memory at all?

## 1. The conditions

- There are n distinct values with n ≥ 2. Each occasion starts with one of them. Every sequence of starts is permitted.
- On each occasion the **same unknown function** on these values is applied k times, with k a known positive integer. No further state or input enters. Every such function is admitted. The ending value is delivered faithfully.
- An outside specification calls for the initial value for one occasion if every compatible history agrees about it, and the reply *open* otherwise. There is always at least one compatible history, because the identity function is allowed.
- The deliveries and which one is of interest are unambiguous for now. Nothing in this problem addresses how the occasions were separated or how the rule was obtained.

This specification can be met by automatic operations. The request for an explanation and the criticism of its assumptions belong to us.

## 2. The criterion

**A start is determined exactly when every value has been delivered somewhere in the record and every integer from 1 through n divides k.** If so, every start is its own delivery. If either condition fails, *each position considered on its own* is unsettled. There can still be restrictions on combinations of positions.

**Missing value.** Suppose z never appears. For any position with delivery y, choose the rule that takes z to y and fixes every other value. Give this position the start z. Give all the others their own deliveries as starts. It fits the record, as does the identity. They disagree on that position. These alternatives may use different candidate rules for different positions.

**No missing value.** All n outputs have been reached. The image of the iterated function lies inside the image of the original function. This original function must be onto and, on this finite set, a permutation. Its cycles have lengths from 1 through n. If every such length divides k, following any cycle for k steps brings every value back.

**A length that does not divide k.** Take any delivered value y. Place it on a cycle of such a length and fix all remaining values. The k-step operation is invertible and moves y. Choosing the inverse image for each delivery gives the entire record again, this time with a different start at that position. This works for any record and for any proposed position, whether or not all values appeared.

With three symbols, using the rule twice no longer suffices even if we have seen all three. A cycle of three is the obstruction. Six applications suffice once all three have been seen. With four symbols the first such number of applications is twelve.

There is no general deadline by which a missing value must arrive. If only one value is missing, the next contact could be the one that settles everything. And if a cycle obstructs the deduction, arbitrarily many further deliveries of this same type cannot dispose of that rival. New access to intermediate states, constraints on starts or another way of using the rule can change the argument.

## 3. What has to cross a break?

There are t ≥ 1 early deliveries. At the break, one message from this part of the history passes to a later operation. Then h ≥ 1 further deliveries arrive. The later operation can use all h of them. It has no other information about the earlier part. The two lengths are given. We count different *possible messages*. We do not count bits, cells, work done, storage throughout the operation or how a device is wired.

Two early histories can have one message precisely when every permitted continuation, including any permitted later selection, requires the same reply. If they disagree on one continuation a shared message would force an error there. In the other direction one can always send the name of the group with identical future replies and use those replies. This is the reasoning behind [earlier work on retaining a use](keeping-the-use.md).

For two symbols and two applications let three deliveries precede the break, then one follow. The last two columns use the very same histories.

| Before | After | Start of the latest | Start of the first |
| --- | --- | --- | --- |
| 000 | 1 | 1 | 0 |
| 111 | 1 | Open | Open |
| 010 | 1 | 1 | 0 |
| 100 | 1 | 1 | 1 |

The last two histories agree on the very last early reading as well. Both have already delivered both symbols. Whatever comes next, they agree about its start. They disagree about the first one.

| Required automatic use | Least possible number of messages | Sufficient information in this example |
| --- | --- | --- |
| The latest delivery | 3 | Only 0 seen, only 1 seen, both seen |
| One early position known in advance | 4 | Which values appeared and which was at that position |
| Any one of the early positions selected only at the end | 8 | Which ordered three deliveries occurred |

The third use requires eight distinguishable messages even though only **one** value will be returned. It does not require eight storage locations. Three binary digits suffice.

## 4. Exact answer for any n, t and h

If some cycle length fails to divide k, the only required response is open. One constant message suffices for all three uses. For the rest of this section assume every length divides k.

Let S contain the distinct early deliveries and let s be its size. It is possible for the later deliveries to complete the set if and only if n−s ≤ h. Call such a set completable. All other histories may share one message, since the reply must stay open however the later deliveries go. Count this message by U = 1 if 1+h < n, and U = 0 otherwise. Nonempty constant early histories are permitted.

Write C(n,s) for the number of subsets of size s. Write P(t,s) for the number of ordered strings of length t on a given set of s symbols using every one at least once. For instance P(3,2) = 6. For each chosen set, excluding strings that miss at least one symbol by inclusion and exclusion gives P(t,s) = Σ over j from 0 to s of (−1)^(s−j) C(s,j) j^t.

In the following sums s ranges from max(1,n−h) through min(t,n). A sum over no sizes is zero.

| Use | Exact number of messages |
| --- | --- |
| Latest | U + Σ C(n,s) |
| One fixed early position | U + Σ s C(n,s) |
| Any early position selected later | U + Σ P(t,s) C(n,s) |

To see **why different sets have to remain separate**, take distinct completable sets S and T. If necessary interchange their names so there is a symbol a in S missing from T. Deliver every symbol outside S, then fill any remaining places with a symbol other than a. There is such a symbol even for n=2. This completes S and leaves T incomplete. A completable and an incompletable history differ on any continuation completing the former.

For **the same completable set**, choose any continuation completing it. A known earlier position can carry any of the s values in S. Each is achievable by placing it there and filling the other positions with all other members at least once. Different values require different replies. If the position may instead be specified later, any two different early sequences differ somewhere. Asking for that position after the very same completion distinguishes them.

Conversely the messages in the table suffice. Use the later deliveries with S to determine completeness. If complete, return the latest delivery, the saved value, or the selected entry of the saved sequence as appropriate. For the last use, the sequence itself gives S.

For t ≥ n and h ≥ n−1 this gives 2^n−1, n·2^(n−1) and n^t. Count the middle number by picking the marked value first and letting every other value be present or absent. Beyond this range, if h stays at least n−1 and t increases, the first two counts stay fixed while the third keeps growing. If t+h < n then all three counts are one.

[The finite check](../tools/ada_trace/check_coverage.py) independently lists candidate functions, finds every possible starting value for each delivery in a given set, and compares the required replies across common continuations. It checks the actual grouping of histories in both directions. Two different groupings can have the same size.

## 5. What has been assumed about memory?

An early message that allows recovery of one value could be produced without recording an observation of it. We allowed the later operation to be told which earlier position mattered. And a delivery can be different from the act of registering it. The table cannot by itself show that an earlier registration occurred.

Let the rule vary independently across occasions and constant rules can fit every record with arbitrary starts. Let a different rule apply at each step but keep these step rules shared between occasions. One step can then be an arbitrary permutation and the others can be the identity. Again the deduction can fail. A common operation and its precise form are doing real work.

The remaining task is to remove the position supplied by the examiner. [A change can select an earlier occasion](which-change-was-entered.md) automatically. There we can also separate what could be reconstructed from what was actually entered.
