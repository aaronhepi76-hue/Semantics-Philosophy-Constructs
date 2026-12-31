# Can the use survive the loss of the message?

31 December 2026 · [The two questions](../agenda/ada-as-a-whole/keeping-a-choice.md) · [Keeping an old message](../agenda/ada-as-a-whole/preserving-an-old-message.md) · [Work with the records](../reports/ada-as-a-whole/Trace.html#keep)

A process is going to receive a report tomorrow. Today it must leave some arrangement that will enable that report to be used. Two circumstances might change the answer we give about what has to be kept.

* Tomorrow's use might remain undecided today.
* In giving the arrangement a further use, we might want to preserve how it used to work.

We can now separate three requirements. Recover what the old process would have **answered**. Recover the **message** it used to get that answer. Recover how that message was actually **produced**. The first can require strictly less than the second. The second can leave the third entirely open.

## 1. What the old records tell us

In [an earlier study](../experiments/late-reading/README.md) two entries were made, first E, then L. A delayed value reached the recipient. By then both entries had an age, the number of ticks since each had arrived. The recipient was already prepared by two earlier examples. It had kept the ages that occurred in both of them, for a particular return duration. Here the recipient is the **combined procedure**. Each episode began with a fresh register. A separate operation called `Repeated.include` intersected the two earlier sets. Later the continuing store supplied the surviving ages for attachment in a new register. A given rule used an entry if its age was among those retained. The procedure prepared an expression for each entry used.

How could we tell whether an entry actually mattered to an expression? The earlier examiner changed each entry separately after the references had been formed and recorded the resulting expressions. Here are six lines from [the file of later activities](../experiments/late-reading/evidence/pairs/later.csv). Count the heading as line one.

| Line | Ages already kept | Age of E | Age of L | Did changing E matter? | Did changing L matter? |
| ---: | --- | ---: | ---: | --- | --- |
| 40 | none | 6 | 5 | no | no |
| 688 | 5, 6 | 6 | 5 | yes | yes |
| 1012 | 5 | 6 | 5 | no | yes |
| 1660 | 6 | 6 | 5 | yes | no |
| 694 | 5, 6 | 6 | 4 | yes | no |
| 696 | 5, 6 | 7 | 5 | no | yes |

Suppose we must leave a message about the ages kept. Afterwards we learn which effect to report. We may then consult one of the two later ages. We have no other access. The earlier set was formed by the actual recipient. **The proposed message and permission to consult just one age belong to our comparison.** The two actual uses were made together.

On these rows the answer about E can be obtained from whether 6 survived and whether E now has age 6. The answer about L needs only whether 5 survived and whether L now has age 5. If we know the use when we form the message, two messages suffice. With either use possible afterwards the first four rows require four different messages. Their later ages are identical and their two answers give every combination. Two bits recording the two memberships suffice. Lines 688, 694 and 696 show why no amount of early retention could replace the later encounter.

What if the target is **which opening sent the delayed value**? In the fixed-item grid itself the delivered bit reveals the source to an examiner who knows the item assignment. Compare lines 3 and 5. The kept ages, later ages and references agree while the delayed bits differ. A stronger objection requires a separate family of histories. The two release manipulations on lines 2 and 15 of the [matched histories](../experiments/late-reading/evidence/pairs/witness.csv) reveal opposite sources under identical accessible histories. The same recorded use of L can be right or wrong about that external relation. Obtaining a better report of the use cannot repair this.

### Does the conclusion survive the other records?

The [Keep tab](../reports/ada-as-a-whole/Trace.html#keep) begins with a rectangle of sixteen archived cases. It crosses those four earlier sets with the four later age pairs (6,5), (6,4), (7,5) and (7,4). The same argument applies. Select **Check all 5,832 archived rows** and the two counts become **15 and 23**. We can derive them independently of the reader.

The gap between openings is one, two or three ticks. The journey from the actual source takes four, five or six. A pair of ages thus has one member in {4,5,6} and the other one to three ticks away, in either direction. The 18 preparations give 15 distinct pairs. There are three repeats entirely within {4,5,6}. Intersect any two pairs. The retained set can be empty, any of the seven single ages from 2 to 8, or any of the fifteen pairs. Ages 1 and 9 each occur in just one pair, so neither can occur alone. Every other age belongs to at least two pairs with different other members. Hence there are **23 sets**.

Every retained set occurs with every one of the 15 later pairs. E's age ranges from 4 through 9 and L's from 1 through 6. If only E matters, intersect each retained set with {4,5,6,7,8,9}. This gives one empty set, five possible singletons from 4 through 8 and nine pairs. Each of the nine is obtained by taking a lower member of 4, 5 or 6 and adding 1, 2 or 3. The only pair containing 9 also contains 6. This makes **15 distinct answers to the question of what to keep**. Reflection about age 5 interchanges the two ranges and gives the same count for L.

Two different projected sets must differ at some possible age. Give the recipient a common later pair containing that age at the relevant opening. The answers conflict. Hence the projected sets cannot share a message. Sending the projection and then consulting the relevant age suffice. When either use is open, the two ranges cover every age. Their projections together distinguish all 23 earlier sets. Sending that set suffices. Even inspecting both ages later cannot reduce these numbers.

**Scope.** This counts different available messages. If every message travels in a fixed number of binary positions the two requirements are four and five bits respectively. They are no estimates of the size of Ada's total memory. The 5,832 rows belong to the original fixed-item grid. We do not count its later extension as an independent replication.

### How the reader checks the archive

The [preparation](../experiments/late-reading/evidence/two_openings.py) copies the retained set before each later series. The [age counters](../experiments/late-reading/evidence/receiver.py) advance until receipt. The reader obtains the two ages by subtracting each opening tick from the first delayed arrival in the archived sensory streams. It compares the original expression list with each of the recorded lists after editing an entry. It also checks agreement with the recorded references. These three readings use different columns, though they share the historical apparatus. The reader does not regenerate a response by applying the membership rule. Equal rows under this projection reduce to 345 distinct comparisons. The line numbers of all contributing records remain available.

## 2. The rule for an arbitrary finite table

The [earlier account of memory](what-must-survive.md) already provides the criterion for common replies. [Continuing access](continuing-access.md) gives the induction for successive inspections, even ones that change the arrangement. [Acting together](acting-together.md) compares the cost of sending before and after the use is known when the earlier participant can still contribute directly to the act. The [earlier verifier](../verifier/README.md) can check whether a single available record permits any common acceptable answer. Its supplementary mark calculation grants an informed recorder access to the answer and the final view. Here the sender can see only the early observation and disappears after sending. The question is how to apply the criteria with restricted later access, then tell when **keeping an old use can cost less than keeping its message**.

Write one row for each permitted case. It gives the early record \(x\), a finite list of late readings \(y\), and one specified answer for each use. The sender sees just \(x\) and leaves one message. The recipient learns one use and receives the message. It may then inspect up to \(b\) entries of \(y\), keeping what it has read and deciding what to consult next from what it has so far obtained. All uses are possible on every row. The readings stay fixed. Neither participant can see row labels, a result supplied to the designer, or any further signal. Both can be programmed freely in advance.

**Which early records could share one message?** Pick a group of them. Gather *every* row for those records. For each use separately, apply the following rule.

1. If all required answers agree, give that answer.
2. If they differ and there is no further inspection, the group fails.
3. Otherwise try a field. Divide the rows by their replies on that field. The field works if every resulting part works with one fewer inspection and that field removed. At least one field must work.

If this succeeds for each use, the sender can give all members of the group the same message and the recipient can follow the procedure for the requested use. Conversely, a working message prescribes an answer or a first field for each use, followed by working procedures in all possible circumstances. Induction proves the rule exact. A failed first field needs only one possible response whose remaining cases cannot be settled. To rule out **all** first choices we need such a response for each.

A group that works continues to work on any subset. Call a group forbidden if it fails and all its proper subsets work. A forbidden singleton means even a complete earlier report fails. Otherwise divide the early records into groups, each containing no forbidden group. The least number of parts is exactly the required number of messages. Any working encoder gives such a division. Conversely label its parts, and supply the procedures above.

Here is a direct calculation. For any remaining set of records, take its first member. In turn consider each allowed part containing that member. Add one to the count for the remaining records. The least of these totals is the required count. For the empty set start at zero. This covers every possible division. The [reader](../tools/ada_trace/README.md) constructs the assignments, procedures and obstructions. Its limit on the size of an irregular table is a limit of the implementation.

When every early record occurs with the same collection of late readings, the calculation simplifies. First check that each record individually admits the required procedures. Compare the complete tables of answers as functions of the late record and the use. Different tables must be distinguished. Identical ones can share any successful procedure of a representative. This is the shorter calculation in section 1. The common collection may contain correlations among the late fields.

## 3. Three ways of protecting earlier work

Suppose one or more uses were required before and more are required now. Keep the early observations, the permitted rows and the inspection rules fixed.

* **Only the old message remains.** A new procedure is possible exactly when each group that already shares a message passes the new test. If a group fails, no further calculation of that message alone can divide it. The test already gives the new reader all its allowed later inspections.
* **The observations are still obtainable and we must be able to recover the old message from the new one.** We may split an old group. We may never join records from different old groups. Within each old group compute the number of messages for the new uses. Add these numbers. This counts possible *combined* records, with the old message recoverable before consulting any later field.
* **We can use the original observations and need only preserve the old services.** Run the new calculation on the entire set with all old and new uses. It may permit a different organisation of the records. This condition allows redesign. It does not promise that an arrangement can carry out such a change on its own.

On the complete grid of ages the old answer table is simply part of the enlarged answer table. Setting aside arbitrary names, the smallest old record can always be recovered from the smallest enlarged one here. Requiring that recovery costs nothing beyond the 23 messages. This does not imply that we can obtain those 23 distinct records from the earlier 15.

For incomplete combinations of early and late records, the second and third requirements can have different costs. Even *every* smallest old rule can make the cost greater.

### A small case where the old division matters

| Early observation | Later reading | Original use | Further use |
| --- | --- | --- | --- |
| A | x | 0 | 0 |
| B | x | 1 | 0 |
| A | y | 0 | 0 |
| C | y | 0 | 1 |

The original use separates A from B at x. It can work with A and C together, or with B and C together. Either division takes two messages. The further use separates A from C at y. If the old message already grouped B and C, the later reading can still distinguish them. Nothing has to change about the message. If it grouped A and C, the division has to change. Keeping that particular old instruction recoverable takes three messages. With only that old instruction and the permitted later reading the change is impossible. [Open the four requirements](../reports/ada-as-a-whole/Trace.html#revision), accept the table, then open Keep.

## 4. Three messages to keep both uses. Four to keep the old instruction too

[Open all 144 requirements](../reports/ada-as-a-whole/Trace.html#twogroups) and select Keep after accepting the table. These are the possibilities stipulated in the proof. No measurements are involved.

Take two independent copies of [the three-sense problem](which-reading-can-wait.md). Label the senses in each group 1, 2 and 3. In each group exactly one position is exempt and can report anything, including the common value. The other two will report that group's common bit. Both bits and both exceptional reports can vary independently. The earlier record is a pair \((i,j)\) of exempt positions, one in each group. All nine pairs are allowed. One later reading in total is permitted. The use will ask for the first group's bit or the second group's bit.

**If the use is known early, two messages suffice.** For the requested group, direct the recipient to position 1 unless it is exempt. In that case direct it to 2. A constant message fails. Any one position could be exempt.

**If the use is learned only later, three suffice.** Send any number missing from the pair \((i,j)\), for instance the first missing number. In whichever group is requested, that number is dependable. The earlier message does not specify either bit. It arranges a further contact.

**Two cannot suffice.** For any one message, the first group's answer must be obtainable by inspecting one particular member of that group. Reading in the other group gives no constraint on the required bit. A position exempt in even one of the assigned cases can give the same reading for either required bit. Therefore at least one first-group position must be absent from the list of possible first exceptions for that message. The same is true for the second group. At most two possibilities remain in each coordinate. One message serves at most four of the nine pairs, so two messages cannot cover them.

Every **pair** of early records can nevertheless share. There is always a position missing in each coordinate of the two records. The two positions may differ, since the use is known by the time of reading. Two records at a time give no sign of a difference that forces separate messages. The obstruction is in having one procedure for a larger family.

**Why recovering any smallest old instruction requires four.** Suppose the old use always requested the first group. A two-message rule must nominate two different positions \(a\) and \(b\) in that group. If \(i=a\), it is forced to recommend \(b\) whatever \(j\) is. If \(i=b\), it is forced to recommend \(a\) whatever \(j\) is. Thus each old message includes cases with every possible second exception. On either old message a new requirement to serve the second group forces a split. Keeping the old message recoverable forbids combining the two old groups. We need at least two plus two. Sending the old instruction together with a two-way instruction for the second group attains four, even if the original sender had made different choices on the third first-group position.

So preserving both old and new **capacities** need not preserve the earlier instruction. Conversely, no change made after the old message is all that remains can restore the lost distinctions without some further access. Three and four names happen to require the same number of fixed-width binary positions. The result concerns distinguishable messages. A difference in bits follows as well for larger families.

### Other reading permissions

Two later inspections still require a position missing in each coordinate for each message. To see this for one requested group, take every report in the other group to be zero, always permitted. It gives a reader no help. If every position could be exempt in the requested group, replies 0 and 1 at two distinct positions would be possible for either common bit. This uses the fact that the reader's second choice is fixed after the first reply. One or repeated inspections do no better. At three inspections the positions can all be read in the requested group. Its majority gives the common bit. No earlier variation is needed.

If the groups instead always have the very same exceptional position, a two-message instruction for either suffices for both. Changing the possible earlier circumstances makes a difference. Giving either agent a clue about the later values changes the proof too.

### How large can the loss become?

For \(k\) independent groups of three and one reading, a message may name a vector of dependable addresses, one per possible use. There are \(3^k\) possible exception vectors. A single address vector serves \(2^k\) of them. Conversely a working message must prescribe such a vector. Let \(M_k\) be the least number of messages. Then

\[
(3/2)^k\ \le M_k\ \le \left\lceil(1+k\ln 3)(3/2)^k\right\rceil .
\]

The lower bound counts the cases one message can cover. For the upper bound each remaining exception vector can use \(2^k\) of the \(3^k\) address vectors. By averaging, some address vector serves at least a fraction \((2/3)^k\) of those still uncovered. Remove those cases and repeat. After the indicated number of steps the number left is at most \(3^k\exp(-1-k\ln 3)<1\). Send a label of a covering vector. The number of fixed binary positions per group thus tends to \(\log_2(3/2)\), about 0.585.

Now **fix one smallest old instruction per group** and require recovery of those \(k\) particular messages together. This is an additional demand beyond protecting just one former instruction. In each group the two nominated positions force both possible recommendations when one or the other is exempt. Choosing those exceptions independently forces all \(2^k\) combinations of the old recommendations even if other cases are coded jointly. Hence \(k\) binary positions are required. This is a statement about what may be retained for specified services. It assigns no objective to the agents.

If we required simultaneous recovery of the outputs of **every possible** smallest old rule, the answer would be \(3^k\). For each group the two valid partitions “position 1 exempt or not” and “position 2 exempt or not” jointly identify all three exceptions. The full tuple suffices and these particular rules already force it. The distinction matters as soon as there is even one group.

If we keep **just one** fixed smallest first-group instruction recoverable while serving all \(k\) uses, the answer is \(2 M_{k-1}\), with \(M_0=1\). Each of its two messages contains a complete slice of the remaining \(k-1\) exception coordinates. On that slice serving the other uses needs at least \(M_{k-1}\) names. A requested bit in another group cannot be determined from the first group. The old message and a code for the remaining groups attain the sum.

## 5. Is there a fixed size of group we can check instead?

No, for general finite tables of exact readings with a fixed positive inspection allowance. In fact **any** prescribed collection of acceptable groups that is closed under taking subsets and includes the empty group can arise. Different uses can impose different such collections on the same early records. This is a construction showing the range of the mathematical problem. The rules will explicitly encode the collection. It cannot show how a recipient discovered a way to group.

Take a finite nonempty set of early records. For each use name its allowed groups. Write \(b\ge1\) for the number of later inspections. Construct binary late columns, one for each use \(u\), each maximal allowed group \(S\) for that use and each index \(j\) from 1 to \(b\). For every early record \(x\) include the following rows.

* A row with all late values and required answers zero.
* For each use \(u\) and index \(j\), a row requiring 1 just for use \(u\). Set 1 exactly in columns \((u,S,j)\) with \(x\) in \(S\). All other columns are zero.

If a group lies in an allowed \(S\), inspect those \(b\) columns for the requested use and this \(S\). Answer 1 if any is high. This works on every included row, including the rows for other uses.

For the converse, follow the reader for the requested use along its all-zero replies. For each member of the group and every index \(j\), the corresponding row requiring 1 must part company with that path. For each \(j\) the path therefore needs at least one column of the requested use and that index. There are just \(b\) inspections. It must take exactly one for each index. The chosen \(S\) for each one must contain the entire group, or a missed member's positive row could give the same replies as the zero row. This forces the prescribed condition. No extra restriction to a fixed reading order was needed.

For an explicit consequence, choose any \(h\ge2\). Let the earlier record consist of one coordinate for each of \(k\) uses. Let each coordinate have \(2h\) possible values, all combinations allowed. For a particular use permit any group with at most \(h\) different values of its corresponding coordinate. Each foreknown use requires two messages. All groups of at most \(h\) early records can share a message for **every** use. Yet a joint message covers at most \(h^k\) of the \((2h)^k\) records. Exactly \(2^k\) messages are needed, attained by dividing each coordinate into two halves.

This rules out a proposed shortcut. Checking all pairs, triples, or groups up to any preset size can miss the full cost of leaving future uses open. Restrictions on a particular sensory law can of course permit stronger shortcuts.

## 6. Consequences and limits

The four-row case, the complete archived grid, and the two groups of three give different answers to the same general question. When the late possibilities are common, a list of answers can suffice to characterise the necessary message. When they differ, preservation of a use can be compatible with several different ways of arranging the next encounter. Increasing the range of uses may favour a different earlier arrangement altogether.

It would be a mistake to conclude that the earlier message alone supplies an explanation of the activity. Different mechanisms can issue it. A route that once mattered can be bypassed on a later occurrence with the same visible result. The [records of the waits](../reports/return-after-time/README.md) show how current state can conceal earlier dependence. Recovering a live response, an old instruction and the history of its use are distinct jobs.

These are deductions from stated requirements and re-readings of archived measurements. The access conditions can be criticised. A new late signal, use-dependent preparation, a different range of possible exceptions or an effect of inspection on what remains can invalidate a calculation. No actual recipient was asked to report its own dependencies. The calculations use familiar ideas of decision trees, partitions and covers. No claim of historical priority is made.
