# Can the ability to change depend on just one group?

31 December 2026 · [The attempt to break Trace](../reports/breaking-trace/README.md) · [Original six cases](through-a-change.md) · [The new table](../reports/breaking-trace/checks/eight.txt)

Three messages are in use. Two would suffice. Can we change over without needing a fourth along the way?

We already knew that temporarily setting aside one requirement could make this possible. In the earlier example two cases that had to be kept apart could then be combined. That suggested looking for the offending pair.

**There need be no offending pair.** We can keep all fifteen pairs usable throughout. We can even keep *every* smallest final arrangement unchanged. Just one group of three gains the ability to work together. It is needed only in passing.

There is a further difference. We can obtain the change while keeping every obligation in force, by preventing one signal from interfering with another. This is a deduction about supplied tables. No Ada was run.

## 1. What is being changed?

A sender can tell which of six cases has occurred. A reader has to give a different answer for each. It cannot see the case directly. It receives a message, then may take **one** late reading. Which reading it takes can depend on the message. Two options are very simple. P tells the digit of the case, R the letter. A third, W, sometimes has more than one possible value.

| Case at the sender | P | R | Possible W | Old message | Required answer |
| --- | --- | --- | --- | --- | --- |
| A1 | 1 | A | 0 or 2 | A | a |
| A2 | 2 | A | 0 or 2 | A | b |
| B1 | 1 | B | 0 | B | c |
| B2 | 2 | B | 1 | B | d |
| C1 | 1 | C | 0 | C | e |
| C2 | 2 | C | 0 | C | f |

There are eight rows when we spell out the alternatives. The answer must work whichever allowed value arrives. R happens to repeat the original message. Consulting it costs the one reading even after the sender changes. The reader has no separate copy of the old message.

Initially the sender uses A, B, C as shown. The reader takes P and gets every answer right. The designer may change the reader for one message between services. Before moving a case, prepare the destination to deal with its old occupants *and* the arriving case. The sender can then move that case. Nothing is in transit. The source can keep its old reader.

These are the [conditions for changes one at a time](through-a-change.md). The count concerns distinguishable messages, including temporary ones. It does not count the parts needed to build a reader. A simultaneous change of both sender and reader would be a different problem.

## 2. Why three messages leave us stuck

Any two different cases work together. If they have different letters, take R. If they have the same letter, take P.

Now try to add A1 to B1 and B2.

- P gives 1 for both A1 and B1.
- R gives B for both B1 and B2.
- W can give 0 for both A1 and B1.

Every pair can be separated, but **no one permitted reading separates the three**. We choose which reading to take before seeing the reply.

In fact the only usable triples are those with one case of each letter. P has only two values. R works exactly for those triples. For W to serve three distinct answers, each of its three values must be reserved for a different case. Either A case can take two values. Without any A the value 2 is missing. No group of four works.

Every first move with three messages would put a third case alongside two with the same letter. Every such move fails. The old arrangement is stuck. Yet there are four different divisions into two working groups. Give each group one case of each letter. Assign the first case of A to one group. Either B and either C can accompany it. The three remaining cases form the other group.

## 3. What exactly does the extra place buy?

Here are two ways to reach **the very same destination**, down to the names of the messages. A number above a column names a message the sender can send. A dash means it is unused.

| All eight demands | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Start | A1 A2 | B1 B2 | C1 C2 | – |
| Move A1 | A2 | B1 B2 | C1 C2 | A1 |
| Move B1 | A2 B1 | B2 | C1 C2 | A1 |
| Move A1 | A2 B1 | A1 B2 | C1 C2 | – |
| Move C1 | A2 B1 C1 | A1 B2 | C2 | – |
| Move C2 | A2 B1 C1 | A1 B2 C2 | – | – |

Four are necessary and this route shows that four suffice. Trace's own example with four goes to a different valid destination. The route above was drawn afterwards for a controlled comparison.

Now temporarily set aside just the requirement to handle A1 with W equal to 0. We still require A1 with W equal to 2.

| One temporary release | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Start | A1 A2 | B1 B2 | C1 C2 |
| Move A1 | A2 | **A1 B1 B2** | C1 C2 |
| Move B1 | A2 B1 | A1 B2 | C1 C2 |
| Move C1 | A2 B1 C1 | A1 B2 | C2 |
| Move C2 | A2 B1 C1 | A1 B2 C2 | – |

Prepare message 2 to use W. Its three replies 2, 0 and 1 now distinguish A1, B1 and B2. Prepare message 1 to take R and move B1. Message 2 can now also take R. **As soon as that reader is in place, the requirement can return.** The temporary release was needed only while that three-case reader was in service.

Why does nothing else change? W can now handle A1, B2 and one case with a fixed zero. That last case can be B1, C1 or C2. Both triples with C already worked by R. Only A1 B1 B2 is new. Its complement A2 C1 C2 still fails. Thus it cannot occur in *any* two-message solution.

The independent [check of all 64 subsets](../reports/breaking-trace/checks/crosscheck.py) agrees. One of the 64 changes from needing two messages to needing one. The other 63 counts, including the count for the entire table, are identical.

## 4. Can we keep every requirement?

Yes, in a related construction. Start with the seven rows that still work during the release. Call the listed W value the undisturbed reading. For each row an additional pulse can arrive or stay away. Keep all fourteen cases throughout. Keep their required answers fixed. The pulse can independently occur for any case. The reader cannot inspect it separately.

When allowed to interfere, the pulse makes W read zero. When prevented from affecting W, the undisturbed reading gets through. P and R are unchanged. These are proposed laws of delivery, supplied by us.

| Permissions | Required rows | Nonempty groups that work | Messages needed during change | At the end |
| --- | ---: | ---: | ---: | ---: |
| Interference possible | 14 | 29 | 4 | 2 |
| Ignore W entirely | 14 | 29 | 4 | 2 |
| Prevent interference with W | 14 | 30 | 3 | 2 |
| Interference possible, allow two readings | 14 | 63 | 3 | 1 |

With interference, every case can produce zero. W cannot serve two distinct answers. Ignoring it costs nothing here. With the interference prevented, W can serve the one extra triple. The target answers and the number of services required have stayed fixed. Protecting W could be confined to the interval when that triple needs it. With two readings the letter and digit identify the case outright. The starting arrangement still takes three messages.

The distinction matters for suppression. Denying an optional reading can never enlarge the set of possible exact procedures under otherwise identical conditions. Preventing another signal from changing what reaches the reader can. The two operations act at different places.

The possibility of taking P and R together also explains why the one-reading condition matters. It belongs to the construction. It isn't a claim about how many readings a real nervous system takes.

## 5. Could a smaller table have shown this?

For this particular combination of conditions, eight rows are necessary. Assume three occupied starting messages with no legal first move among them. Every pair can share a message. Each early case requires its own distinct fixed answer. The reader can select at most one late field per message. One row is set aside, every early case remains in play and **just one group** becomes able to share a message. That change permits a first move.

No starting message can have a single case. It could take another, since every pair works. So there are at least six early cases. With at most seven rows to begin with we must have exactly six cases, three original pairs and only one row per case after the release.

Suppose r can now move into the pair p, q. Let s be the original partner of r. Some permitted field now has three different values on p, q and r. Consider its single value on s.

- If it differs from those on p and q, the group p, q, s works too.
- If it equals the value on p, then r, s, q works. If it equals the value on q, then r, s, p works.

Each additional triple contains an old pair and a third case. Each would have permitted a first move. Both the proposed triple and at least one other were previously forbidden. This contradicts the requirement that just one group change. The result does not cover a reader that can take two measurements or a task in which several cases require the same reply.

## 6. How large can the hidden difference be?

For **any whole number k of at least two**, we can keep the ability of every group of size k or smaller fixed. All smallest final divisions also stay fixed. Just one group of size k + 1 changes. It still makes the difference between needing four messages during the change and needing three.

Here is a paper construction. We allow the number of possible late fields to grow. We do not ask the released Trace program to handle arbitrarily large tables. This time an early case can require different replies on different continuations.

Start with three groups A, B and C, each with k cases. A group works if it is contained in one original group, or if it leaves out **at least one case from each** original group. Thus every group of size at most k works. None of the original groups can accept another case. The whole needs at least two messages. Two suffice by splitting each original group into two nonempty parts and combining one part from each.

Temporarily add just the group consisting of A1 with the whole of B. Call this group S. All its proper subsets already worked. Its complement contains all of C and some of A, so cannot work. No two-message division is gained.

Move A1 to B. Then move B1 into A. Each of those two messages now lacks at least one A and at least one B. Distribute C between them, giving each at least one C. At every step both messages lack at least one C as well. The third message holds only cases of C until empty. The exceptional group is needed for just the first exchange. With the initial requirements in force throughout, park A1 on a fourth message, move B1 to A and then bring A1 into B. The rest is identical. The failed first move proves the lower bound.

### Can one released row really do this?

Yes. Adapt the [construction for arbitrary groups](keeping-the-use.md). Give each original group a binary field. Give a field also to each group formed by omitting exactly one case from each of A, B and C. Add one field for S. Every allowed group is contained in one of the groups so named.

For each early case give a row with all fields zero and required reply zero. Give it a second row requiring one, with ones just on the fields naming groups it belongs to. A reader with one inspection can serve a group precisely when one of the named groups contains it. On the zero rows it has to give zero. Every positive row in its group must then give one on the chosen field.

Now add **one extra positive row for A1**. Copy the ordinary positive row for A1 except set the field for S to zero. Every ordinary field keeps working as before. The special field can serve only subsets of B, which already worked. Set this one row aside and it can serve S. This realises exactly the change just proved. There are 6k + 1 rows including the extra row and k³ + 4 late fields. The arrangement is deliberately supplied. It demonstrates a possibility and the inadequacy of a proposed test.

### What if the number of fields is fixed?

There is a useful limit. With m positive choices of late field and one reading, any failing group contains a failing subgroup of at most **2m** early cases. For each field, find two rows with that same reading which require different answers. Such a pair must exist, or that field would work. Collect the early cases from those pairs. The same conflicts defeat all m choices on the collected cases.

The bound can be attained. Take m disjoint pairs and one row per case. Give the members of every pair opposite replies. For each field let its own pair share one value. Give each remaining case its own distinct value in that field, distinct from the shared value. The whole fails. Remove any case and the field for its pair works. The construction allows the number of values per field to grow.

Thus tests up to some fixed group size can cover the question **for a specified limit on the available readings**. There is no one such size for all these architectures. Finding every conflict, organising the working groups and getting from one arrangement to another are separate problems. [Why that matters for the size of the search](../reports/breaking-trace/aelyxune.md)

## 7. What would this look like from inside?

We can see both tables. A recipient using the three original messages can keep taking P and be entirely unaffected by what happens to W. For it to register anything about this capacity, a difference would have to reach a further operation.

Suppose an earlier registration leaves the protection in force. Now let B2 occur and let the pulse arrive. W reads 1 with protection, 0 without it. Nothing about B2's required answer has changed. If the receiver already has an occasion on which it can rely on this particular undisturbed value and the pulse being present, that contact distinguishes the two preparations. If the pulse is free to stay away, a 1 is compatible with either preparation. If B1 can replace B2, even a 0 can occur with protection.

This comparison is conditional. We gave the investigator the two laws and the histories. We have yet to explain how the relevant contrast would become available to the particular recipient. A device that simply protects the signal when necessary could still do so without registering anything about an earlier act. [What remains to explain](../reports/breaking-trace/return.md)
