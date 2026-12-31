# Why split a group that has never given a wrong answer?

31 December 2026 · [Inspect the two cases](../reports/ada-as-a-whole/Trace.html#regroup) · [The question](../agenda/ada-as-a-whole/a-repair.md) · [The order of access](when-the-records-arrive.md)

Here is a difficulty we encountered while building Trace. A rule had 23 possible messages. We could point to a particular mistake that would result from combining **any two** of them. And yet the work could be done with 22.

The point matters beyond counting messages. Suppose a later process is allowed to reconsider the way an earlier one organised things. **Having every answer the earlier process could give may still leave it unable to make a particular change to that organisation.** It matters when the change can be made and what is available then.

## 1. Six rows are enough to see why

Read the first column. Leave a message. Only then do we learn which mark occurred. The last reader sees the message and the mark. It must give the answer in the last column.

| Earlier case | Old message | Later mark | Answer |
| --- | --- | --- | --- |
| A | P | Left | 0 |
| B | P | Right | 1 |
| C | Q | Right | 0 |
| C | Q | Centre | 1 |
| D | R | Left | 1 |
| D | R | Centre | 0 |

A and B can share P. The later mark tells them apart. We can make no further merger.

* P and Q disagree on Right.
* P and R disagree on Left.
* Q and R disagree on Centre.

So how could we possibly use two messages?

Look at what gave us the first two disagreements. It was **B** that disagreed with C and **A** that disagreed with D. Nothing prevents A from going with C, or B with D.

| New message | Earlier cases | Left | Right | Centre |
| --- | --- | --- | --- | --- |
| First | A, C | 0 | 0 | 1 |
| Second | B, D | 1 | 1 | 0 |

Two suffice. One cannot work because of C and D on Centre. If the only thing left is P, Q or R, one cannot produce a satisfactory two-valued message **before the mark arrives**. If the earlier cases are still accessible, one can. Waiting for the mark or transmitting part of the past by a different route would change the question.

[Open these six rows](../reports/ada-as-a-whole/Trace.html#repair), accept the table and select **Keep**. The cases are stipulations. No claim about Ada depends on treating them as observations.

## 2. What happened in the records

In the [earlier study](../reports/late-reading/README.md), two immediate entries E and L could affect the expression produced after a delayed reading. An investigator changed each immediate value in turn while holding the selected references fixed. We can consult the original outcome and both alterations. The [previous paper](when-the-records-arrive.md) describes the separate task we gave our reader.

First the reader gets the age of E. It sends one of four messages, indicating 4 or 8, 5 or 9, 6 alone or 7 alone. Next, the process receiving this message sees a set S of ages held from earlier examples. It sends one further message. The final reader is given that second message, the age of L and which edit effect to report. We must be able to report either effect. These permissions and this order belong to **our examination of the records**.

There are four possible first messages and 23 possible sets S. All 92 combinations occur. A first calculation already gave a way of using just 22 second messages. When the tool adopted a fixed order for dealing with ties it produced 23. We keep that particular rule so we can ask precisely what would be required to change it. Each of the 92 situations uses the first message in the old list that gives the right replies at every possible L age for that situation.

In this table, 0 means neither edit changed the expression. E means only the edit of E did. EL means both edits mattered separately. A dash marks a last reading that does not occur in that row. It makes no demand on the reader.

| Situation or group | L age 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 4a. E is 4 or 8, S is {6, 8} | 0 | 0 | 0 | – | E | EL |
| 4b. E is 7, S is {6, 7} | – | – | – | E | E | EL |
| Old 19 | – | 0 | 0 | 0 | – | EL |
| Old 23 | – | – | E | E | E | – |
| 19 after admitting 4a | 0 | 0 | 0 | 0 | E | EL |
| 23 after admitting 4b | – | – | E | E | E | EL |

The first two situations exhaust old message 4. Compare them at 5 and 6, the only L ages they share. They agree. Message 4 has done exactly what was wanted of it.

Now compare 4b with 19 at age 4. The former requires E, the latter 0. Compare 4a with 23 at age 3. The former requires 0, the latter E. The whole of 4 cannot go to either destination.

But 4a fits 19 everywhere they overlap, and 4b fits 23 everywhere they overlap. Make those two changes. No other situation moves. All the replies we add were previously unconstrained for the group receiving them. This gives the same two edit effects for every one of the 5,832 rows.

To inspect the two disagreements directly, see lines **1727 and 5817**, then **3764 and 754** in [later.csv](../experiments/late-reading/evidence/pairs/later.csv), counting the heading. [Trace](../reports/ada-as-a-whole/Trace.html#regroup) also shows the two [earlier examples](../experiments/late-reading/evidence/pairs/starts.csv) behind each retained set, the two arrivals, the delayed signal and the three expressions.

## 3. Which statements can we prove?

**We cannot make the change from the old message alone.** For each of the 253 pairs of old messages there is a shared L age at which some situation in one group requires a different reply from some situation in the other. This concerns the replies actually required. Arbitrary replies the old program might have supplied at impossible ages do not enter the comparison. Any conversion of 23 values into 22 must identify at least two of the old values. Their shared last reading will defeat it, even if we can replace the entire final reader.

**If we are allowed to split only one group, the change above is forced**, apart from renaming messages and replies no record needs. Leave any 22 old groups whole. Because of the pairwise disagreements, they must all remain distinct. Check each situation in the remaining group against the 22 destinations. At least one situation fits nowhere in every proposed dissolution except that of 4. Its two situations each fit just one destination. The [reader](../reports/ada-as-a-whole/Trace.html#regroup) supplies the list for any proposed group. This check suffices because situations from one released group already agree on every shared reading. They cannot introduce a fresh disagreement with one another. We assume one fully available final age. Several possible late inspections with a limit on which can be made together would require a separate check of the procedure.

**If we can start again, 22 are necessary and sufficient.** A [different check](../reports/ada-as-a-whole/Trace.html#ages) exhibits 22 individual situations that disagree in pairs. For each pair one can find a shared final reading with two different replies. None can share a message with any of the other 21, whatever reorganisation we make. That is the lower bound. The working change above meets it. The other rule exhibited under The order of access meets it too. That assignment splits six old groups. Lines 357 and 2752 stay together in our one-group repair but separate under that other rule. [Check the two routes](through-a-change.md#two-destinations-with-22-messages).

Notice the change in the argument. With the old 23 groups, the situation used to make one objection can be different from the one used to make the next. With the 22 individual situations we have fixed the situations **before making any of the comparisons**. Confusing these arguments would have turned a limitation of our old arrangement into a claim about all possible arrangements.

**One extra bit suffices for conversion, in the presence of the old message.** No conversion from that message alone works. If the message is 4, record also whether 8 occurred in S. That distinguishes 4a from 4b. Everywhere else the bit can be ignored. The process producing the bit must still have access to S or an equivalent distinction. The bit is for the converter. The final reader still gets only the replacement message and its usual late inputs. Both 22 and 23 values fit in five binary places. This example concerns the number of distinct values a channel permits.

For checking, [the generator](../tools/ada_trace/age_proof.py) preserves the old list. [The checker](../tools/ada_trace/age-check.js) derives the relevant situations from the records, assigns them in list order, checks all old pairs, tries each single dissolution and checks the revised answers. Displayed labels start at one. Downloaded array positions start at zero. These statements concern that particular assignment, including the order of its rules.

## 4. What the tool had to learn to distinguish

Take any finite table in which a sender knows an earlier case, leaves one message and then loses access. The permitted late readings and required replies are fixed. We allow a new deterministic reader under the same permissions. Suppose we supply a working old division and require the fewest possible new labels.

1. Can a process receiving **only the old label** achieve that size?
2. If a sender can still see the earlier cases, how many old groups have to split? Is any particular one forced to split?
3. If a converter can also receive a further signal about the early case, how many different values must that signal permit?

For a fixed new division, count how many new labels occur inside each old group. The number of counts greater than one answers the splitting question for that division. The **largest count** is exactly the number of additional signal values required to generate that new label from the old one. Necessity follows because one old label with that many destinations must distinguish them. Sufficiency follows by numbering the destinations separately inside each old group and sending the number. The converter knows which list to use. The sender of this signal may depend on the entire early case, including whatever determined the old label. The new label must be settled before the late observation.

So the two quantities concern the same changes. They can give different advice about what is possible. [Keep](../reports/ada-as-a-whole/Trace.html#table) will now take an old message column. It checks the separate question of recovering the old message from the new one, then checks the reverse direction, and shows what must be available to make the change. In the small cases it displays exactly which combinations of the two costs occur among the smallest new divisions. No cost is a goal for Ada.

## 5. Must a particular group come apart?

Here the difference can be arbitrarily large. The sender sees a word of p bits and a position in that word. Every word and position is possible. Later, the same position is supplied again with a fresh bit. The reader must report the bit at that position if the fresh bit is 0 and reverse it if the fresh bit is 1. The return of the position is stipulated. Each possible earlier case still needs the late input.

The old message is the whole word. **No two of the \(2^p\) old labels can be combined.** Pick a position where the words differ and let that be the position supplied at both times. For the same fresh bit the two answers differ.

The sender with the earlier position still available can instead send the bit at that position. Two values suffice and are required. What if we use some other two-valued arrangement?

At a fixed position the two possible bits there require different messages. With just two messages, each bit therefore gets exactly one. It is free to be called either 0 or 1, provided the other gets the opposite name. Do this at every position. There is one word whose bit at every position is the one assigned name 0 there. Only that word can always give 0. Likewise its bitwise opposite is the only word that can always give 1. Every other word must use both messages across positions.

Thus **every** smallest new rule splits exactly \(2^p-2\) old groups, yet **no particular** old group must split. Any chosen word can be the one that always gives 0. For p at least two a single additional bit with the old label is sufficient and necessary. For p equal to one no split is required.

[Try the two-position case](../reports/ada-as-a-whole/Trace.html#words) in Keep. There are two smallest divisions if renaming messages does not count. The division preserving 00 and 11 splits 01 and 10. The other does the reverse. In this construction the late reader can consult the position again. Taking that right away would change the proof.

## 6. Can we make both changes at once?

[In this example](../reports/ada-as-a-whole/Trace.html#changes) there are seven early cases. One late mark is provided for each pair in the following list. A mark is possible only for its two cases and requires opposite replies, 0 for the first and 1 for the second. So a pair in the list must be kept apart. Any group with no such pair can be read without conflict.

| Pairs kept apart | Consequence |
| --- | --- |
| XY, XZ, YZ | X, Y and Z need three messages. Call them 1, 2 and 3. |
| UY, UZ | With only three messages U has to use 1. |
| VX, VZ | V has to use 2. |
| WX | W may use 2 or 3. |
| DZ | D may use 1 or 2. |
| WD | W and D cannot use the same message. |

The four old groups were X alone, Y with D, Z alone, and **A** containing U, V and W. These groups work. Every pair of old groups has a conflict.

To get down to three messages we must split A because U and V are now necessarily distinct. If that is the only split, D must stay with Y at 2. W must then use 3. The three members of A go to **three** destinations.

If we split Y from D as well, we can put D at 1 and W at 2. No old group then needs more than **two** destinations. Two are necessary since U and V must remain apart. The least number of groups split is one. The least number of signal values is two. **No rule with three messages reaches both limits.** The reader can give you the converters in both cases.

The conflict can be as wide as we please. Give k cases mutually distinct messages, for k at least three. Give U and V only positions 1 and 2 respectively by forbidding each other position for each of them. For each j from 3 through k introduce a case that may use only 2 or j. Keep U, V and all those cases together in the extra old group A. Put D in old group 2 and restrict D to 1 or 2 in a k-message rule. Forbid D from sharing with any of the new cases indexed by j. All restrictions can be made by the same kind of pair marks, using conflicts with the k initial cases to forbid positions. If only A splits, it now needs k destinations. If D can move, two destinations per affected group still suffice.

## 7. Where this leaves the question about reasoning

A failed answer would be one reason to reconsider a way of grouping things. Here we had every answer right. It was a claim about **what could be changed** that we needed to examine. A method of criticism limited to joining whole old groups could have given a sound objection to every change it knew how to propose.

We supplied the constraint, the permission to go back to the earlier cases and the idea of trying a different division. Trace can now locate the cases that would have to be distinguished and, in small tables, construct alternative procedures. The original recipient has not thereby done any of that. Nor had the first tool proposed the change to its own method.

The implication for a theory of reasoning is conditional and practical. If an activity is to include reconsideration of a particular grouping, ask **what would distinguish the members that might need to be treated differently, and at what point could that distinction still be made?** It may survive in another part, in the way the grouping was produced, or in a possible new observation. It need never be a permanent copy of the original input. Without any such difference or a change of permissions, some revisions are unavailable even to a process that can reproduce the whole previous performance.
