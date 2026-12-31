# Can a message change its use while it is still in use?

31 December 2026 · [Work through the replies](../reports/ada-as-a-whole/Trace.html#replies) · [The question and possible objections](../agenda/ada-as-a-whole/which-reply.md) · [The preceding result](through-a-change.md)

Yes. There is something smaller than a message to attend to.

A reader gets a message and a later reading. It needs the combination to act. One message in the instructions we built is number 15. Look at what that message has to do when the later reading is 4.

| When | Is 15 in use? | Can 4 follow 15? | Required reply if it does |
| --- | --- | --- | --- |
| At first | Yes | Yes | Neither edit changes the expression. |
| During the revision | Yes | No | No demand. |
| Afterwards | Yes | Yes | Editing L alone changes it. |

At the middle step, two earlier situations still send 15. Neither admits 4. The reader can change that particular reply while continuing to serve both situations. Every earlier situation that admits 4 is still being served somewhere.

We found this by going back through our own instructions for reading a set of records. This paper is about what **our reader** can be made to do. The historical Ada did not have these instructions. The older records were kept fixed. No new trial was made.

## 1. Which changes are possible?

A **case** is whatever the sender can still distinguish before the later reading. The sender assigns that case to a **slot**, one of a fixed set of possible messages. The reader gets the slot and the later reading, and has a definite reply to give whenever that pair can occur. It knows nothing else about the case.

Change just the sender or just the reader between completed uses. There are no messages still in transit. All admitted cases and all their permitted later readings must be served after each step. We can change any entries in one part at once. Cases can come back. No third party can carry information between the two parts.

Here is a necessary condition. **If the required reply for a slot and reading changes, the combination must have gone out of use in between.**

* Changing only the reader cannot alter a required answer to a combination still in use. The same case with the same later reading still requires the same answer.
* Changing only the sender cannot give the same combination a different required answer in one step either. The one reader has to work before and after the change.

Consequently a different required answer cannot succeed the old one without an intervening assignment where that combination is unused. Conversely, when it is unused we can change that entry of a freely editable reader at once. This last permission is local. A proposed new case might still disagree at some **other** reading. An implementation in which editing one answer necessarily changes others might lack even that permission.

We count a combination once if it was required at the start and at any later stage requires a different answer. It still counts if the change proves temporary. New demands in previously unused places, writing an uncalled instruction and dropping a demand without ever replacing it do not count. This is a count of the old uses that must admit a different reply. It says nothing about how long a revision takes.

## 2. Why two differences may require three

A short example makes the obstruction visible. X, Y, G and H are possible later marks. A dash means that mark cannot follow the case. Ignore the letter names of the old groups when numbering slots.

| Case | X | Y | G | H | Old slot | Required final group |
| --- | --- | --- | --- | --- | --- | --- |
| A | 0 | – | 0 | – | 1 | AD |
| B | – | 0 | – | 0 | 1 | CB |
| C | 1 | – | 0 | – | 2 | CB |
| D | – | 1 | – | 0 | 2 | AD |
| E | – | – | 1 | 1 | 3 | EF |
| F | – | – | 1 | 1 | 4 | EF |

Give each final group a distinct slot. Comparing only the ends, put CB in 1, AD in 2 and EF in 4. Only X in 1 and X in 2 change. Each of CB and AD disagrees with every old slot somewhere. Hence two are necessary.

Could we get there changing only two old replies in all? Putting CB or AD into slot 3 or 4 already changes both G and H in that slot. The other group needs another change. So, with two changes, CB and AD must finish in 1 and 2 and no old reply in 3 or 4 can change.

Now try to move the first of A, B, C and D. It cannot go to 3 or 4 because of G or H. It cannot go to the opposite slot because one of the four still needs the opposite answer on X or Y there. Even if both moved simultaneously the reader would have to serve both sides of that move. Every one of the four is stuck.

Three suffice.

| Sender step | Earlier cases in slots 1, 2, 3, 4 after the step | Old reply first needed differently |
| --- | --- | --- |
| Move E to F. | AB · CD · empty · EF | None |
| Move A to the slot E left. | B · CD · A · EF | G in 3 |
| Move C to B. | CB · D · A · EF | X in 1 |
| Move A to D. | CB · AD · empty · EF | X in 2 |

Before each move, give the destination the replies it will need. At each changed entry the old demand has already gone. Slot 3 disappears from the final assignment. Looking only at what the two completed procedures have to do would miss its contribution.

This difference has no fixed additive limit across finite examples. Take n separate copies. Give every case 3n further possible marks, the same marks in every copy, on which it must answer with its copy number. Use four original slots per copy and require the three groups per copy shown above. The first move of a case into any slot originally belonging to another copy would itself charge 3n combinations, even if that slot had been emptied. Without such a move the separate bounds add. The two ends can therefore be made to differ in exactly 2n places at minimum, while the least for a whole revision is 3n. The earlier four-step route in each copy attains the latter. This family allows the number of later marks and the reply alphabet to grow.

## 3. The question about the actual records

The [age study](when-the-records-arrive.md) has 5,832 [saved comparisons](../experiments/late-reading/evidence/pairs/later.csv). There are two entries, E and L. Would altering the immediate value of E change an expression? What if we altered L instead? The edits are separate. The references remain fixed.

Our reader sees E's age first. Only one of four messages survives, grouping ages 4 or 8, 5 or 9, 6 alone, 7 alone. Next it sees the set of ages kept from earlier examples. There are 23 such sets. This makes 92 situations at the sender. A second message must carry what is needed to meet L's age and whichever edit the final reader is asked about. The reader must be prepared for both edits, so we count the **pair** of answers at an age as one reply.

We began with 23 second messages and hence 23 physical slots available throughout. Only 126 of the 138 combinations of slot and L age were needed. Keep each slot's identity fixed. Require, at the end, the **particular division into 22 groups** used to show sufficiency in the age study. Each group gets one distinct slot. We are free to decide which unless otherwise stated.

This last detail matters. There is a [different way of serving everything with 22 groups](why-split-a-group.md) that needs no changed old reply at all. It splits old 4 alone. The division considered here splits 4, 8, 9, 12, 15 and 16. It is worthwhile distinguishing these two routes precisely because both do the full job.

| What is fixed | Fewest combinations ever required to answer differently |
| --- | --- |
| Compare only the two ends. Choose slots freely. | 2 |
| Preserve every use through the change. Choose slots freely. | 3 |
| Preserve every use. At most two physical slots may have changed old replies. | 4 |
| Preserve every use. Fix either of the two assignments with only two differences at the end. | 4 |

The last two constraints are different. The route in the last row can use changes in three physical slots. None of these numbers is an aim supplied to Ada.

## 4. Which cases prevent the first move?

Write six symbols in L age order, 1 to 6. Use 0 for neither edit, 1 for L, 2 for E and 3 for both. A dash has no answer to preserve. Two requirements fit if the symbols agree everywhere that both have an answer. For example, 000–00 and –000–0 fit together. The first provides a demand at age 5 and the second at age 4.

Here are the old and intended requirements. They can be checked directly by collecting the replies in each group. The same number in the first and third columns does not imply any connection. The last column compares the third column against **all** of the first.

| Old slot | Old replies | Final group | Final replies | Old slots compatible without change |
| --- | --- | --- | --- | --- |
| 1 | 000232 | 1 | 001010 | 13 |
| 2 | 000322 | 2 | 010110 | 18 |
| 3 | 223200 | 3 | 001001 | 14 |
| 4 | 000223 | 4 | 322000 | 22 |
| 5 | ––3222 | 5 | 000010 | None |
| 6 | 222201 | 6 | 010000 | 17 |
| 7 | 232200 | 7 | 000101 | 11 |
| 8 | –22320 | 8 | 223200 | 3 |
| 9 | 000011 | 9 | 232200 | 7 |
| 10 | 001100 | 10 | 000232 | 1 |
| 11 | 000101 | 11 | ––3222 | 5 |
| 12 | –22230 | 12 | 000023 | 19 |
| 13 | 001010 | 13 | 000322 | 2 |
| 14 | 001001 | 14 | 222201 | 6 |
| 15 | 000000 | 15 | 000011 | 9 |
| 16 | 000110 | 16 | 222310 | 21 |
| 17 | 010000 | 17 | 222200 | 20 |
| 18 | 010110 | 18 | 001100 | 10 |
| 19 | –000–3 | 19 | 000100 | None |
| 20 | 222–00 | 20 | ––232– | 8 |
| 21 | 222–10 | 21 | ––223– | 12 |
| 22 | 322–00 | 22 | ––2223 | 23 |
| 23 | ––222– | | | |

Final groups 5 and 19 each disagree with every old slot. Given just two affected slots, each must carry one of these final groups. The other twenty groups have unique, distinct compatible slots. Consequently only 4, 15 and 16 remain for 5 and 19.

* Put either in 4, and three old replies change there at ages 4, 5 and 6. At least one must change in another slot.
* Put 5 in 16 and 19 in 15. Only age 4 differs in each. Reverse those two destinations and only age 5 differs in each.

This proves the exact two-difference result for the ends alone. Can we actually make either change if all affected combinations must be in 15 and 16? Four cases rule that out.

| Old slot | First message gives E age | Ages kept | L replies | Must finish in group | One line in later.csv |
| --- | --- | --- | --- | --- | --- |
| 15 | 4 or 8 | None | 000–00 | 19 | 38 |
| 15 | 5 or 9 | None | –000–0 | 5 | 39 |
| 16 | 4 or 8 | 5 | 000–10 | 5 | 362 |
| 16 | 5 or 9 | 1 and 4 | –001–0 | 19 | 4107 |

Try moving one before any of the other three leaves. Compare its row with every slot outside 15 and 16 in the preceding table. It would require a different reply somewhere on that slot. Even if every occupant of that slot had already left, that new answer would still count.

As for moving to the opposite slot, the first and third cases disagree at 5. The second and fourth disagree at 4. The required common reader rules out simultaneous exchanges as well. None can be the first to leave. They must nevertheless split. This rules out changing only two combinations, and rules out every passage confined to 15 and 16 however many of their replies we are allowed to change.

## 5. Three changes with every affected message continuously in use

Here is a way through with three. Use the compatible assignments above with one exception. Put group 12 in 4 instead of 19. Put group 5 in 19 and group 19 in 15. Slot 16 will be unused at the end.

1. Move one case from 9 to 19 first. E age is 6, the kept set is 2 and 5, and the replies are ––001–. See lines 4462, 4456 and 4450. It can already live with the sole earlier occupant of 19, which requires –000–3. This first move will let 19 stay in service.
2. Of the two cases in 4, send –––223 to 23. Leave 000–23 in 4.
3. Move the original occupant of 19 to 4. Age 4 can now have reply 0 there. The case that left 4 had required 2. The new arrival in 19 can stay there.
4. In order take the original cases of 8, 9, 12, 15 and 16. Within a group take them in the order of the [published contexts](../tools/ada_trace/age-check.js). Send each to the assigned slot for its final group if it is not there already. Before each move, write just the replies its destination needs for that arrival. Check that all the earlier occupants can still be served.

The [reader](../reports/ada-as-a-whole/Trace.html#replies) lists every operation, including the nine preparations of a reader and 28 moves of a sender. All three affected slots stay occupied. These are the only first different uses.

| Step | Slot | L age | Earlier reply | Required now |
| --- | --- | --- | --- | --- |
| 6 | 4 | 4 | E | Neither |
| 17 | 19 | 6 | Both | Neither |
| 33 | 15 | 4 | Neither | L |

Step 32 illustrates the opening table. Two cases still send 15, both with replies 000–00. Preparing the new response for 4 is possible. It first matters on the next move. Lines 39 and 4107 show the old and new demands. The assignment changed which situations can send 15. Nothing had to stop the channel from carrying 15.

There is also the [first constructed route](through-a-change.md#two-destinations-with-22-messages) to this division. Put 5 in 4, 19 in 15 and leave 12 in 19. Its only changes to old requirements are ages 4, 5 and 6 in slot 4, and age 4 in slot 15. This attains the bound of four when at most two slots can be affected. Its 50 checked steps include 28 sender moves and 22 reader preparations. Of these preparations, 13 leave the written instructions unchanged, five add entries, two drop entries and two replace at least one specified reply. Only the demands of actual cases enter our proof.

## 6. Why fixing either of the two closest ends costs four

Suppose a passage to either end with two differences could be made with three. Two changes are committed in 15 and 16, either at age 4 in both or at age 5 in both. If a third also occurred there, the four cases would still be trapped. So we can allow just **one** different reply elsewhere.

Look again at the four cases in section 4. An exit would require exactly one disagreement in a destination outside 15 and 16. Comparing the rows gives only the following seven candidate slots. Each contains a particular earlier case that requires the contested age there.

| Candidate slot | L age needed for an exit | Earlier case that blocks it | Line for this age |
| --- | --- | --- | --- |
| 9 | 6 | 000–11 | 697 |
| 10 | 3 | 001–00 | 128 |
| 11 | 6 | 000–01 | 751 |
| 13 | 3 | 001–10 | 2396 |
| 17 | 2 | 010–00 | 2186 |
| 18 | 2 | 010–10 | 4454 |
| 19 | 6 | –000–3 | 5833 |

Pick any one as the sole extra slot. Could its blocking case move away first? Compare its six symbols with every *other* old slot. In every other slot outside 15 and 16 it needs at least one changed reply. Even in 15 and 16 it needs a change outside ages 4 and 5. There is no room for that change. It therefore cannot leave, and the reader cannot serve both requirements there. This deals with all seven possible exits, including simultaneous replacements.

Four do suffice. Use the twenty compatible assignments. First clear slot 4 by the two transfers to 19 and 23. Move the earlier situations from 8 and 12 to their final slots. When processing 15, send those going to 16 temporarily to 4. Send the others to their destinations. Move the original cases of 16 and then those of 9 to their destinations. Finally move the temporary occupants of 4 to 16. Prepare a reply before each move wherever necessary, as before. When only age 4 differs at the end, the temporary visits change ages 4 and 6 in slot 4. When only age 5 differs at the end they change ages 5 and 6 there. Both passages can be inspected in Trace.

An end that looks closer can therefore require **more** of the old uses to be changed on the way there. Merely comparing the two completed designs would have given us the opposite advice.

## 7. What this tells us about a possible reasoning machine

We began by asking how many different readings had to survive. Then we had to ask what could be made of them together, and when. We now also need to know which demands are still being made of a process while we attempt to change it.

For a later investigator this provides a concrete way to challenge an explanation of a revision. Point to the old use, the proposed new use, the process which would have to give a different reply, and the first occasion on which it could have been released from the old demand. If there is no such occasion, something in that account has to give. Perhaps the recipient had another input. Perhaps both roles changed together. Perhaps one activity really did lapse. The argument does not choose among those explanations.

The [construction](../tools/ada_trace/replies.js) checks proposed routes, the four earlier cases and the seven possible exits. A [separate check](../tools/ada_trace/checks.js) follows the assignments against the archived rows. These are investigator operations. Neither the recipient's own invention of a change, a neural role for suppression, nor the discovery of a mistaken conception follows from them. We have found a condition on implementing a revision once somebody has proposed it.
