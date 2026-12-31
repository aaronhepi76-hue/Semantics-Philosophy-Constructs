# What changed when we built a reasoning tool?

31 December 2026 · [Open Trace](Trace.html) · [The theory of Ada](README.md) · [How to check the tool](../../tools/ada_trace/README.md)

Suppose somebody tells us that Ada acted differently because she made a comparison. Where would we look for the comparison?

In one of our cases we can point to a number in the original record. It is calculated from the very state Ada was in. It distinguishes two rows that require different responses. I gave the recipient credit for that comparison in an early edition of this reader. **In both rows the procedure had skipped it.**

That mistake matters more than a numerical slip. It shows how a tool for organising claims can help us put an explanation into the machine which only the investigator ever constructed.

This note describes what the reader does, where it went wrong and what its development suggests we should look for in an account of reasoning. Nothing here depends on a new run of Ada.

## What came from the other tool?

The supplied Rayloom Fable Kit separates changing a requirement from changing the readings, keeps cases in an offline catalogue and lets missing evidence reopen a comparison. Its examples also distinguish checking all cases together from checking each separately. Those are useful ideas for this inquiry. We studied the supplied guide, its reasoning and memory descriptions, and the report about recall. We did not run its software. We wrote a separate reader for Fable, starting from the existing [receiver verifier](../../verifier/README.md).

Trace works with a limited set of questions. What was available at a particular stage? Could one rule of the stated kind give every required result? Could the rules be distributed amongst parts in this way? Which readings are required by an assertion? Can one reader consult them before the opportunity disappears? The investigator supplies the questions, the coding of the records and the allowed changes.

## 1. The direction of an explanation

In [the rail](Trace.html#rail), choose First destination as the result. Give the proposed rule only Second destination. It works on the six cases. That answer survives every comparison between those rows. The rail has to make the first movement before the second destination becomes available.

The earliest calculation, revision `192370a`, knew about equality and difference. It could make exactly this mistake about explanation. From `50b93f1` the reader distinguished the proposed inputs from what was available at the named stage. A rule may fit and be too late. A different question about reconstructing the earlier destination from a later one is perfectly legitimate.

## 2. The range of an objection

In [the camera comparison](Trace.html#camera) try spacing alone. Use the five-row extract. The only entry four pixels away in that extract shows a usable change. Now challenge that result with the excluded cases. Adding (506,457) already defeats it. The earlier positive case is (510,458). Across all 95 addresses, (504,455) and (506,457) also form a defeating pair. The latter two were omitted from the small extract.

The underlying physical recordings have remained unchanged. We varied which records a proposed explanation had to cover. The flag for a usable change is itself calculated in the source. On this selection all four sites are available. A difference in the six strengths is usable after darkness under the stated future contacts exactly when the six changes are not all equal. Reconstructing the flag from these changes verifies that definition on the rows. The [proof relating the definition to future behaviour](../../papers/where-the-picture-can-matter.md) does different work.

## 3. One rule for every occasion

In the [private switches](Trace.html#switches), each part has to make the same setting whenever its own local reading recurs. The two settings are compared physically. The detector points right when they differ. From `b82610c` the tool can either construct settings or exhibit a collection of contradictory requirements. It combines instructions in pairs, cancelling a repeated binary setting because two identical contributions do not change whether the total is odd.

When right is required for two high inputs, the four demands together contain each individual setting twice. The total number of highs must therefore be even across the four cases. The instructions demand an odd total. No assignment works. Remove any row and the contradiction disappears. When the second part can also receive the first mark there are four assignments on the four cases. One pooled reader has just one response table.

The later challenge tool, `85b85db`, distinguishes two failures. In the same example, require right exactly for **unequal** readings. Begin with only the two unequal cases. Some settings satisfying them cannot extend to the other two cases. Yet two complete assignments work. A failed attempt does not refute the proposal that some rule of that kind exists. In the both-high case the separate contradiction refutes the whole proposed family.

## 4. What depended on this measurement?

The interactive edition `092208b` connected each step of an argument to the readings used. Take [the shuffled films](Trace.html#arrival). Select Trace. Withhold the recorded restoration. This removes a premise of the restoration comparison. The earlier receipt, response and exchange comparisons have their own premises.

A distinction emerged in the audit. Suppose a comparison checks only that the restored value equals the original. The sequence `0,1,0` has those endpoints. So does `0,0,0`. To claim that a difference was **reversed**, we must also check that something changed in between. In [the return to the partner](Trace.html#return), withhold the return that followed the altered outward delivery. The corresponding step now reopens. Endpoint agreement can still be read in the other cells.

These checks are conjunctions of explicitly listed relations. A green match establishes that the listed entries have the stated values or relationships. Even a true conjunction can be a poor test of the surrounding prose. The tool does not derive a causal interpretation of a change from equality signs.

## 5. Three ways a blank can matter

In `13e4da9` we gave missing entries explicit alternatives. In the [rail case](Trace.html#rail), hide both empty references. Keep the offered list as the result we are trying to reconstruct, using only the reference. The two blanks would have to distinguish the offers `[4,7]` and `[]` from each other and from the two singletons. Positions 4 and 7 are already needed for the singletons.

| What we allow each missing entry to be | Fillings admitting a table | Why |
| --- | ---: | --- |
| Any of seven positions or no reference | 30 of 64 | Six spare codes for the first blank, then five for the second |
| 4, 7 or no reference | 0 of 9 | Only three different arguments for four different answers |
| Exactly what the supplied selector would faithfully deliver | 0 of 1 | The same empty reference must occur twice |

These are counts of assignments to the two blanks. They have no probabilities attached. Under the middle assumption every pair of rows considered on its own can be accommodated. There is no common assignment for all rows.

Change the requested result to the **first destination**. The figures become 36 of 64, 1 of 9 and 1 of 1. Now the two cases both require a hold. A reading sufficient for an act can fail to tell us why the act was appropriate. An earlier shortcut silently changed the target back to the offered list when hiding the two values. A recheck now preserves the target.

There is also a distinction between the following statements.

* A filling exists on which some rule works.
* Whichever filling is correct, some rule works on it.
* The same rule works whichever filling is correct.

On [the partners](Trace.html#partners), open Gaps and try the example with A's final bit available and one act hidden. The two bits in the paired histories differ from each other. Either possible act fits a table. No one table gives two different answers at the same bit. We have deliberately set aside the known rule connecting that bit to the response in order to study the table alone. This is a change in grant. We have not discovered doubt in the original measurement.

## 6. What was actually present?

Revision `db9f56c` repaired several consequential errors. Four are worth retaining.

**A calculated entry can describe an operation that never ran.** Consider only Shuffled B and Smooth A of [the arrival record](Trace.html#arrival). Try the examiner's value for South as the input, with Sites firing as result. The two values are 0 and 15. The firing patterns differ. In the first case an incoming pulse promoted intermediate light to high. In the second case light was already high. On the [scalar path](../../experiments/ada-detail/evidence/witness.py) a high value fires without reaching the comparison in [the firing rule](../../experiments/sensing-reorganised/evidence/field.py). The [archive preparation](../../experiments/ada-detail/evidence/one_place.py) calculated the number separately. This is a claim about that particular procedure. An implementation calculating every branch and discarding an unused result would have a different history.

**One missing reading can have several copies.** Try the two-address question in [the camera records](Trace.html#camera). The two spacing cells both name the same entry `/four/spacing`. Let the two hidden entries vary independently between 1 and 4, and two of four assignments would separate the answers. Make them a single reading and neither assignment works. The independent hypothetical question is legitimate if explicitly granted. It is a mistake to read it as the range of possible completions of one common entry.

**Removing an operation at one stage can be quite different from removing it throughout.** In [the writing case](Trace.html#write), select only SW strength. Include and exclude the final two rows. Preventing further writes after priming leaves the preparation intact. Preventing all writes gives a different result. A zero South–West strength can lead to a later response in the first case and to silence in the second.

**A transmitted message can change in transit.** Compare [the six additional records](Trace.html#packet). Two transmissions of 4 can arrive as 4 and 7 after an intervention. The same receipt of 7 can also be obtained by editing the earlier offer. And the same reference to 4 can be used twice while the contents at 4 are altered between uses. The address, the value at that address and the history of getting there can vary separately.

## 7. A reading which can wait until it is too late

Open [Which reading can wait?](Trace.html#access) and choose Plan. Revision `5565b3b` asked whether a reader could distinguish the kind of intervention on the following earlier records. The reader is designed by an investigator who has the list of requirements. During use the reader is denied the identity and label of the row. It gets to inspect individual values in the selected columns.

| Investigator's instruction | Entry sent | First value read | Second value read |
| --- | ---: | ---: | ---: |
| Ordinary, including the restoration | 4 | 12 | 12 |
| Edit the message before receipt | 4 | 18 | 18 |
| Edit the offer before sending | 7 | 18 | 18 |
| Change slot 4 before either use | 4 | 11 | 11 |
| Change slot 4 between uses | 4 | 12 | 11 |

Dropping any column leaves a collision. In order, the critical pairs are the two message or offer changes, the two slot changes, and the ordinary case versus the change between uses. No fixed two columns suffice.

First read the first value. If it is 11, the early slot change is settled. If it is 12, read the second value. If it is 18, look back at what was sent. The **same procedure** makes at most two consultations.

Now suppose the sent reference will be lost if we do not consult it first. Starting with either of the releases, an answer of 18 leaves the two message or offer changes indistinguishable without the sent reference. Starting with that reference, an answer of 4 leaves two possible second choices. Reading the first value leaves the ordinary and between cases tied. Reading the second leaves the two slot edits tied. There is no two-consultation plan. Three in forward order work.

**Then we found the limit in the archive itself.** The [fuller record](../../experiments/private-inlets/evidence/movement.json) has a second ordinary preparation. It gives `7,18,18`. An edit to slot 4 in that preparation also gives `7,18,18`, because the rail now uses slot 7. The earlier offer change gives this very triple. Conversely a change of offer in the other direction reproduces `4,12,12`. Restoring those cases breaks even a three-consultation plan. The order result holds on the original selection. It does not diagnose edit timing across the whole archive.

What is required for the two-reading result? The earlier message has to be available after a release, in at least one branch. The rail does not have the investigator's log of what was sent. It cannot perform the same discrimination from its own received packet in the two cases where 7 arrived. Both the plan and the objection are about **our opportunity to reconstruct**.

## 8. What the tool has taught us so far

The aim was to keep track of evidence. A question about how to use it arose in the course of making the tool. **Could the information needed before a later value exists consist in determining how to get the value when it does exist?** That led to [an exact answer for one family with any number of senses](../../papers/which-reading-can-wait.md). In that family changing course after a reading cannot improve the bound. In the restricted rail case it makes all the difference.

These two answers separate a possibility suggested by a mechanism from a necessity proved across a class. They also show why the event of consulting a record belongs inside some accounts of reasoning. Assuming simultaneous access can supply the very ability that wanted explaining.

I supplied the alternatives, the tests of adequacy and the proposed readings. The reader worked out consequences, constructed private settings and conditional plans, located contradictions, and identified which observations those contradictions depend on. We then found which questions and assumptions to change. The tool's ability to find an objection to a specified proposal gives it a role in **our** criticism. The production of the proposal and the recognition that a different problem mattered have not been attributed to it.

## 9. Can the answer survive the loss of the earlier instruction?

In [Keep](Trace.html#keep) the roles of the reader and sender can be assigned separately. We began with a problem about distinguishing five preparations on a rail. Arranging those entries in time forced us to consider how much of an earlier contact might have to survive, then whether the use itself could remain open.

The [two-opening records](../../experiments/late-reading/README.md) supplied a severe check. Editing E and editing L can have four combinations of effect on identical later ages. A known use can require fewer distinctions than an open one. The larger grid changes the small counts 2 and 4 to 15 and 23. We kept all the line numbers and read which expressions actually changed. Generating the answers anew from the proposed membership explanation would have made agreement inevitable.

There was a further mistake available to the investigator. We could take one instruction that worked for E, find it failed for L and conclude the old message needed to grow. Select [alternative earlier rules](Trace.html#revision). On those four explicit requirements one earlier instruction does have to be divided. A different earlier instruction just as small already does both jobs with different later procedures. To find a case where the difference is unavoidable we had to require a failure of **every** smallest old rule. The [two groups of three](Trace.html#twogroups) supply just such a case. In each example accept the proposed table and choose Keep.

The tool now compares the smallest and largest costs for recovering any one of those old instructions, as well as what happens if a particular old instruction is supplied. This gives us a way of investigating the effects of *which* earlier organisation was retained, even when all the organisations gave the same original answers. The [proof](../../papers/keeping-the-use.md) explains the rule and what could defeat it.

## 10. Which procedure did we just save?

Take [the retained ages](Trace.html#uses). In Records leave just the first four lines selected. Ask whether changing E mattered to the expression. In all four E has age 6. Reading the set of ages kept suffices. If it contains 6, changing E mattered. The procedure can stop there.

Restore the other twelve. Look at two lines in the [original table](../../experiments/late-reading/evidence/pairs/later.csv).

| Line | Ages kept | Age of E | Age of L | Did changing E matter? |
| --- | --- | --- | --- | --- |
| 688 | 5 and 6 | 6 | 5 | Yes |
| 696 | 5 and 6 | 7 | 5 | No |

The old stopping point fails on line 696. **Even if a second reading was always permitted**, the procedure on the first four had already stopped. A new procedure can read the ages kept **and** the age of E before answering. With only one reading even a redesign fails. The two lines above defeat reading the ages kept alone. Lines 40 and 688 defeat either of the other readings alone. Their two later ages agree.

The early reader asked only whether all the visible columns together would suffice after restoring the rows. It could answer yes through all these changes. We had changed the means by which the answer could be obtained while we were supposedly checking whether the original means still worked.

Now **Plan** keeps the number of readings and the time each field disappears fixed. It distinguishes a new procedure from preserving every decision and stopping point already shown. Only a previously unseen reply can open a new branch of the latter procedure. **Keep** asks a separate question about the number of messages required if we may redesign the means of carrying the information. In this example that number stays at four for both possible uses with one later reading. The early discrimination was already necessary because the original four records demanded four different pairs of results under identical later ages.

This suggests a requirement on our explanations of reasoning. If we say that an earlier procedure withstood an objection, we must be able to say **what continued unchanged**. The old answer may be reproducible, a new procedure may fit the old limits, or the actual sequence of earlier decisions may still work. Each claim admits a different objection. The tool can work out these differences once we specify what must continue. We had to notice why this mattered.

One more check exposed a mistake. Hide the recorded age of **L** on line 696. The two rows still defeat the original stopping point. A procedure using only the ages kept and the age of **E** still works. The reader initially gave up on both questions as soon as it saw a gap in any selected field. Now it can follow a procedure using only the visible entries on each path. To test a proposed impossibility it can even give the reader the identity of the row if it ever consults a hidden cell. A failure that survives this extra help is conclusive for the stated comparison. An inconclusive check is reported as such.

The distinction here is easy to get wrong in practice. **What information the proof depends on can be narrower than what the problem allows the recipient to use.**

## 11. Could the earlier reader ever have made that message?

The earlier calculation started with a list of all the facts available before the use. It let one person see the whole list. In calling them “earlier” we had silently allowed that person to consult every entry together. The order in which those entries came within reach had disappeared.

In **Keep**, assign at least two columns as earlier. The reader can now take one of these columns first and ask what a second process could do **without seeing it again**. For [the two groups of senses](Trace.html#twogroups) the smallest first record has two possible messages and the smallest second record has three. Trying every division of the first input shows that with two first messages the second process actually needs four. The [seven-row table](Trace.html#seven) shows the same kind of conflict with one fully readable final bit. [The argument](../../papers/one-process-two-records.md) specifies when such failures are impossible.

Then we asked whether this was confined to tables made up to illustrate the problem. For that question we kept the earlier records fixed and gave the **examiner** a succession of restricted views of them. [The order of access](Trace.html#ages) gives a choice among all six orders of three inputs. One order gives separate counts of three and eleven. It requires 37 at the second step when we insist on three at the first.

A first calculation already gave a working arrangement with 22 messages for one division. When we put the cases in a fixed order for the reader, the same way of constructing messages gave **23**. We knew it could be improved. Would the reader detect that for itself without being told 22? A separate part tried to produce 23 cases, each demanding a different message from all the others. It could not. The reader refused to certify the result. This failure alone would not have established a better alternative. But 22 such cases could be found. Keep those cases apart and try placing the remaining ones with them. The construction succeeded. The record contains both a working division and 22 cases, each pair of which must be kept apart. [The proof and its limits](../../papers/when-the-records-arrive.md#4-the-cases-in-between) explain why we can stop there.

We supplied a question about a minimum and arranged that a proposed answer had to face two ways of being wrong. A response could be impossible to use. Or it could work while the claim that so many messages were necessary was false. One failed search gave us a reason to reconsider what we were trying. The change in the search came from the investigator. The revised program now carries out that specific change itself. It will stop short of certifying an answer if its two demonstrations fail to meet.

This is a small instance of an important difference. **The tool can now carry out a particular check that we had to add while using it.** Giving it the completed method does not explain how anyone recognised the inadequacy of the previous method. To investigate reasoning we should keep the failed attempt, the objection which exposed its limitation, the change to the procedure and the independent check on the new result apart. That is a more specific requirement than preserving a record of the successful answer.

## 12. What would have to change in the old rule?

The 23-message rule was worth keeping for another reason. It gave an exact answer to a question we had yet to separate from that of recovering the old instruction. Suppose the earlier observations are gone. What changes to the rule are still possible **using only the old message**?

In this particular case any two whole messages we might want to combine provoke an objection. There are 253 pairs. Each objection can be traced to a final age where the two replies differ. The reader can show you any pair, with its original rows. That would have settled the matter if the old messages were all we could work with.

[Look inside message 4](Trace.html#regroup). It has just two possible origins in the middle process. At the only ages where the two can be compared, they agree. Nothing in the earlier job required telling them apart. Yet we need to do just that to put one with 19 and the other with 23. If only one old group may be split this is the only change that works. Every required reply is preserved.

This gave us three separate calculations for [tables of our own](Trace.html#repair). What can be made from the previous message? With renewed access to the earlier input, which old groups must split? If an additional signal can be kept alongside the old message, how many different values must it permit?

We now have [a case](Trace.html#words) where every smallest revision has to split two old groups, but there is no one old group which every revision has to split. In [another](Trace.html#changes), allowing one group to split requires a signal with three possible values. With two groups allowed to split, a signal with two values suffices. The [deductions](../../papers/why-split-a-group.md) give both cases in general form. The tool checks the proposals separately and together. It will show how to perform the conversion for the different possibilities.

In checking the original record we also found that we had been trusting the association between a comparison and the lines said to supply it. Getting all the counts right would not by itself detect two misplaced references. The reader now checks every reference against the original lines. You can inspect both preparations, the arrivals, the delay and the two edits that make a particular objection possible.

The direction of the change is worth recording. We began by asking the tool to find reasons why two things needed to be kept apart. The most informative occasion came when it could give us every one of those reasons and the conclusion we might have drawn from them was false. **An objection has a range of application. A record of what it defeats needs to preserve that range.** In this instance the difference is between making any change to an old grouping and being allowed only to join whole old groups. The idea of reconsidering that restriction came from outside the tool.

One more mistake exposed a question about cooperation. [Keep the first three rows of the six](Trace.html#repair). The calculation gave two working divisions. The display hid a possibility whenever one of them could leave every old group intact. We corrected the display. Now look at what the reader has to do in each division.

* If A goes with B, their message requires a late reading. On Right the answer is 1.
* If A goes with C, their message can always give 0. It has no need to read the mark.

In both cases we called the message containing A “1”. Giving the first sender the second reader would get B wrong. The tool now supplies the particular later procedure for every displayed conversion, checked against all its rows. Can a sender and a reader ever have to change together if they are to keep all their uses throughout a change? That question is distinct from whether each completed arrangement works.

## 13. Can the change actually be carried out?

That last mismatch of message 1 had a simple answer. Let B keep the label of AB. Prepare the other reader, which was answering for C, for A on Left as well. Now move A across. The old and new divisions can be reached with two labels. We would have been mistaken to treat the name “1” as indispensable.

To ask the stronger question we had to let **all** the names vary and permit every intermediate group that could serve the activity. The [three rows and two columns](Trace.html#rectangle) then exposed a real obstruction. A spare message can be needed while the procedure changes. On the [archived comparisons](Trace.html#regroup), keeping the old replies to 4 in place while preparing 19 and 23 sufficed. The [general argument](../../papers/through-a-change.md) gives the upper limit and a matching example. You can also [change how the groups overlap](Trace.html#passage).

Another problem turned up in allowing one reply to lapse. In [the first example](Trace.html#repair) without row 4, our reader found a working procedure with C and D together. Putting row 4 back now required opposite answers from them on Centre. If we allowed the reader to start the search again, a procedure with two messages still worked. That would quietly have replaced what we were trying to check.

Trace now keeps the particular two assignments fixed in one check. In another, it plans the change under an obligation to return to the full activity. The difference is practical. A demonstration that the earlier use could have survived a change can say very little about whether the change actually made left the means to restore it.

So the next time a piece of evidence appears to criticise an arrangement, I would record precisely what we are trying to preserve. What result, what way of obtaining it, what ability to recover that procedure, and which ongoing uses during any change? Even before considering who raised the difficulty, these four questions can give us different answers.

A final check turned that caution back on the tool. The 22-message instruction we displayed to show that 22 would suffice was different from the 22-message repair we obtained by splitting only group 4. Lines 357 and 2752 stay together in one and come apart in the other. We had checked each endpoint, and a route only to the one-group repair. Now [both routes](../../papers/through-a-change.md#two-destinations-with-22-messages) are explicit. Both can use 23 slots throughout. Neither consists of the other with its messages renamed.

## 14. What, exactly, changed?

I called the fifty steps in that second route fifty changes. Thirteen of them prepared a reader which already said exactly what it was being prepared to say. Of the remaining nine reader preparations, five filled gaps, two removed entries and two replaced earlier replies. The other 28 steps moved earlier situations from one message to another.

But even an accurate inventory of alterations to the written instructions would have left out the distinction we needed. Was the old reply ever called for? Was the new one? At what point could the old use have been allowed to end?

This returned us to the earlier mistake of attributing a skipped comparison to Ada. Here we had to distinguish a printed instruction, a case that actually requires it under a specified arrangement, and what the historical mechanism actually did. The [new view](Trace.html#replies) puts the demanded replies beside the written ones. Follow 15 when the later age is 4. Look at steps 32 and 33 on the first route in that view.

The point is surprisingly exact. If we revise two parts separately while keeping every service, a particular combination must sometimes fall out of use, even though every one of the messages whose replies change can remain in use. We had first found a way that let one of them go silent. A single earlier transfer from 9 to 19 made that silence unnecessary. [The proof](../../papers/which-reply-changes.md) distinguishes the two demands.

I would now ask a further question of any proposed account of reasoning. When somebody says a new way of proceeding replaced an earlier one, **what was free to change at the time**? A good answer might locate an occasion at which a particular old demand had ceased, or a way of keeping two procedures apart while both were needed. A failed attempt might expose a missing condition on the account. The calculation cannot tell us who would have thought to look there. The idea of making that comparison is still ours.

## 15. The tool made the very mistake it described

Select slot 4 at age 5 in the route that changes four replies in two slots. In an earlier edition you would have been shown lines 1727 and 4456. Both are genuine, and both concern the right slot and the right step. Both are for **age 4**. The records you asked for are lines 3780 and 4450.

We had used the step and the slot to recover a comparison. That pair is enough to find the operation. It fails to identify the comparison whenever the same operation first changes two replies. In the calculations the distinction was there. At the point of calling it back the reader had lost it. Three links were affected. [The revised view](Trace.html#replies) shows both comparisons together, highlights the requested age and opens its two records. We now check the lines behind all fifteen choices.

This tells me what to look for in the next explanation. A record can be preserved in full and remain usable in one activity while a different activity consistently fetches the wrong one. To describe which distinction has survived we must follow the later act of retrieving it. Here there is a decisive check. Keep the operation and the slot fixed, change only the requested age and follow which two lines are recovered. It is our error in building the reader. It is no observation of Ada making a similar mistake.

## 16. Turn the reader on itself

[Try this lookup](Trace.html#lookup). We used the same comparison that helped us distinguish what two linked Adas could do. This time its subject is the tool we just built. It asks which earlier records a subsequent operation can recover. The [question](../../agenda/ada-as-a-whole/asking-trace.md) states what we already knew.

There are four proposed routes in the chapter on [changing a reply](../../papers/which-reply-changes.md). Each time a formerly used slot and age first need a different reply, make one entry. This gives fifteen. The first route contributes three and each other route contributes four. Give the reader any selection of four details. Which route? Which step? Which physical slot? Which later age? Keep the intended result and the original line numbers out of those four details.

Now ask three things separately.

1. Which earlier situation did the sender move? An earlier situation consists of a group of E ages and a set of retained ages.
2. What were the original and the newly required replies? Each says which of the two edits matters.
3. Which pair of lines did we select to exhibit the two demands?

The rows, the permissions and the three requests are ours. Trace compares all 105 pairs of entries. It points to any two that look the same under the selected details but require different results. It can also tell us every set of details that works and would cease to work if we removed any member.

| Request | Sets that work with nothing removable on these fifteen entries |
| --- | --- |
| Which situation moved? | Route and step. Or route, slot and age. |
| Which replies? | Step and age. Or route, slot and age. |
| Which two lines? | Route, step and age. Or route, slot and age. |

To see the difference, leave out just **the age**. We can still identify the situation moved on every one of the fifteen entries. Some refer to the same move. Three pairs of requests for lines now fail. The number of the step is enough within a route to name the situation moved, since a sender step on these routes moves only one situation. That is precisely why my old test was too weak.

Next leave out just **the route**. The reply comparison now succeeds throughout. Yet the reader cannot always tell which early situation was moved.

| What we have left out | Step | Slot | L age | Original → new | E age in the incoming example | Lines |
| --- | --- | --- | --- | --- | --- | --- |
| First fixed assignment | 12 | 4 | 6 | Both → neither | 9 | 3775 → 55 |
| Second fixed assignment | 12 | 4 | 6 | Both → neither | 8 | 3775 → 49 |

At this age the first arriving situation uses the initial E group 5 or 9, the second uses 4 or 8. Both kept sets are empty. E age 9 and E age 8 are what the selected **examples** show. The sender has the corresponding groups. Even if we allowed any of the 128 matching incoming lines for each situation, the two sets have none in common.

Why should the result depend on our choice of which line to display? In this example it does not. For each request take all the lines for any original case requiring the reply at the stated slot and age. Separately take all lines for the incoming situation at that age. At first different use it is the sole case to require the new reply there. The previous occupants still there have no demand at that age. For every pair of requests whose selected comparisons differ, the earlier sets or the incoming sets are disjoint. This was checked for all pairs. Even choosing the representatives afresh cannot give such a pair a common correct comparison.

There are 101 pairs with unequal selected lines. The other four pairs can acquire different line numbers if we select representatives independently. For instance both requests 6 and 9 show 3775 → 55. The old line in one could be 1717 instead. The two minimal sets of fields for the lines still work. Each distinguishes the requests themselves, before any representatives are selected. We fix a selection per request. Guessing a fresh unreported choice every time is a different task.

**What if we retain the situation and the two answers together?** In the first route, step 17 moves the situation with E age 5 or 9 and nothing kept into slot 19. In the second route, step 32 moves exactly that situation into slot 4. In both comparisons L age is 6. The required reply changes from both to neither. Even the incoming line is the same, 55. The earlier requirement in 19 can come only from 5833. In 4 it can come from 3775 or 1717. There is no common earlier line. Try **Inspect any matching line** under [the lookup](Trace.html#lookup).

Here is the difference. On these requests, any selection of the four original fields sufficient for both the moved situation and the change of response also suffices to find the comparison. We can read this off the three rows of the table. But if we pass on **only the two results** and discard the fields from which we obtained them, the recipient can lose that possibility. Even keeping the age and the incoming line does not always save it. The act of reporting a correct result can remove the distinction a later criticism would require.

The result that step and age happen to suffice for the two replies is specific to this numbering and these routes. In contrast, a route, slot and age identify a first different demand by construction. Neither observation says that every reasoning process needs such a numbering scheme.

**What did we learn from an actual mistake?** We could retrieve the action we had asked about. We could calculate the correct number of changed replies. The very same program could then present the wrong grounds for a particular comparison. We had failed to preserve a distinction in the procedure for calling it back. Merely adding more examples to the archive would not have repaired that procedure.

For a future account of reasoning I would therefore separate the continuing ability to do something, the ability to distinguish its result, and the ability to return to the particular earlier material that a criticism concerns. A subsequent process may be excellent at one and unable to perform another. A machine might also reconstruct what it needs by some other route, or make a fresh observation. Nothing here establishes a general need for a log.

The tool has no conjecture about its failure. We noticed the discrepancy, proposed the three requests and interpreted the comparisons. It checked the consequences of the requests, including a distinction we had missed when designing the earlier check. This is the present division of labour.
