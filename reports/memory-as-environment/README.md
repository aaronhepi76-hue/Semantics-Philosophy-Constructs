# Can Ada observe an earlier observation of her own?

31 December 2026 · Computational Semantics and Fable Inquiry

[Where the question changed](../../agenda/memory-as-environment.md) · [Earlier evidence](records.md) · [Seven deductions about access](../../papers/reading-a-surviving-effect.md) · [Previous account of Ada](../ada-as-a-whole/README.md)

**Yes, in a limited and quite literal sense.** A change left by an earlier observation can become something a later activity senses. With the right connection, that activity can register something about the earlier observation. We have examples of the first in Ada. The second is a proposal on paper. I would stop short of saying an existing Ada recognised a previous observation as her own.

The difference becomes clear if we let the first observation be wrong.

## 1. Which of these could be true together?

In an [earlier machine](records.md#1-a-wrong-registration-can-be-remembered-accurately) the actual setting at R was zero. Ada was waiting for R. A copy of a one from P arrived. She entered one against R and used it.

Now consider three possible observations made later.

- R is zero.
- One was entered against R.
- The one came from P.

All three can be true. Reinspect R and we may get the first. Inspect the entry before it changes and we may get the second. Neither contact by itself need reveal the third.

**Ada could be right about what she observed and wrong about the thing she observed.** This matters because any proposed explanation that always substitutes another inspection of the thing for access to the earlier observation will miss the difference.

Even the second claim asks more than “there is a one in this place now.” If the place was overwritten after the event, the present inscription can disagree with the original entry. We need to say what connects this reading to that earlier act. The existing machine made the entry. The three subsequent observations are ours to consider.

## 2. In what sense can memory be an environment?

Something that happened yesterday can alter what Ada does today in at least two ways.

1. It can change **how a process responds** when the next thing arrives.
2. It can change **what reaches a process** when it makes contact again.

One physical change can do both. I use *environment of an activity* for sources that can supply it with contacts. At the boundary of the whole machine an internal cell remains internal. Relative to a process with limited access to that cell, its contents can form part of what there is to encounter.

Take the [rail](records.md#2-a-surviving-internal-difference-can-supply-another-contact). A cell held 12. On the outward movement the apparatus added ten and moved to 22. On return it normally went to 12. The examiner changed the cell to 11 **after departure**. The motor received no message when the change was made. At the return the apparatus read the cell and went to 11.

This gives us more than a changed destination. We can locate the source, the occasion of access and the receiving operation. We can inspect how the new value travelled. A different machine could update a prepared destination whenever the cell was changed. It could make all the same trips. Without the route we could not tell whether it consulted *this cell* again on return.

Here is what I would look for before attributing a fresh contact.

- Identify the receiving activity by what it already does and how it takes inputs. Find the particular access in question.
- Hold its prior preparation and other inputs fixed where possible. Vary what survives at the proposed source. Does the delivery change?
- Hold the source fixed and interrupt or redirect that access. Follow where the difference goes, including any other route that could supply it.

These are strong ways to establish the distinction. Some devices couple their parts too closely for the changes to be made separately. In those cases the claim can remain undecided. We cannot establish it just by drawing a line through a description of one machine. Contact need not be deliberate, surprising, repeatable or accompanied by a report.

## 3. At what point is an observation itself the subject?

Consider a particular passage of a piece through Ada. Did its mark reach a detector? Did it get entered against this piece? What did that entry say? Did a subsequent action depend on it? Who made the entry? These are questions for the investigator. Their answers can differ.

My conjecture is that a later automatic registration can concern an earlier observation when we can account for the following connections.

1. **Locate the earlier observation independently.** Show what difference came to hold for which subject on that occasion. Show how that registration could enter the earlier activity. Distinguish a signal arriving, a registration being made and an action succeeding.
2. **Find the new registration.** What surviving difference reaches the later activity? What does it register before the subsequent result? What connects it to this particular earlier act or opportunity?
3. **Explain why that connection concerns the earlier act.** What in the preparation, history and use of the operation made it matter whether the earlier registration occurred, or what it contained? What would it get wrong if the original thing, the current record and the earlier act diverged?

The third step is the hard one. Every account of an earlier act must work through something available now. So “it only responds to a present condition” cannot by itself defeat the account. Equally, our ability to infer a past act from that condition establishes very little about what the recipient registers.

A present inscription can itself be the means of observing a previous observation. An outside record of Ada’s earlier entry could do the same job. This is why the question about an internal environment and the question about a past subject have independent answers.

## 4. A construction in which it would make a difference

This is a deduction from a proposed arrangement. We have built no new device.

### First, locate the earlier act

Two pieces remain in separate holders. Each has a mark that can be low or high. In an ordinary passage an inlet delivers a reading. A temporary setting registers it for the piece in that holder and controls which path the piece takes. Change the delivered value and the selected path changes. The paths later rejoin.

In a bypass the inlet can receive exactly the same signal. No setting is made. A preset sends the piece along a path. Changing the delivered value now has no effect. The visible route can agree with one taken after a registration. The apparatus can also make a setting even if the subsequent movement is obstructed.

The earlier occurrence we are trying to recover is the setting being made for this piece. Its value can disagree with the external mark. Its occurrence can disagree with whether a movement succeeded.

### Next, let a consequence survive

A completed setting tensions a catch on the holder. The setting itself clears. For now each tensioned catch contributes one unit to a shared load. Bypass contributes none. Other holders can contribute an unknown amount. Only one catch is released at a time.

A later part can sense only whether the total is even or odd. It gets one reading immediately before a release and one immediately afterwards. The mechanism supplies both contacts even on an empty release. A change means that a catch was loaded. Agreement means it was empty.

Take two high marks and arrange for both pieces to travel the same path. One was registered, the other bypassed. With no further load, the readings on releasing the left holder would be as follows.

| Earlier setting made for | Total before | Total after | What reaches the later part |
| --- | --- | --- | --- |
| Left only | 1 | 0 | Odd then even |
| Right only | 1 | 1 | Odd then odd |

The earlier totals, marks and visible journeys agree. Yet the later part can form a new distinction. It has no list of earlier acts. **The particular attachment of the catches is part of the memory.** Had everything been poured into one total with no selective release, we would have lost the distinction.

The act of reading can destroy its source. Once both catches have been released, another inspection of the total cannot tell us which one contributed. Whether the new registration remains available depends on what happens to it.

### Now separate a present use from a historical one

Allow the two catches to reach the two release positions either straight through or crossed. A mechanical setting supplies which arrangement is in force. It says nothing about which earlier settings were made. Each release produces an indication of change or no change.

Give the machine two activities.

- Service the release position that has just discharged a load.
- Arrange a further sampling opportunity for each original holder that missed its earlier registration. Keep a separate readiness for each original holder before the next sampling opportunity.

For the second activity the machine sends each result back along the correspondence in force. A change closes further sampling for that holder. Agreement opens it. Here are three deductions. Each row has exactly one earlier registration to keep the example short. The rule also works for both and neither.

| Earlier setting made for | Route | Where a load drops | Service | Sample again |
| --- | --- | --- | --- | --- |
| Left | Straight | Left | Left | Right |
| Right | Crossed | Left | Left | Left |
| Left | Crossed | Right | Right | Right |

Compare the first two rows. Every indication of release can be identical. The service action stays put. The holder to sample again changes. Compare the first and last rows. The holder stays the same while the release and service change.

There is now a specific way to challenge the proposed use. After the releases, change only one of the two preparations for further sampling. The proposed mechanism changes only that holder’s eligibility. A rule that merely sends a fresh sample to the empty release position fails in the crossed cases. A mechanism that recalculates everything later might still match the table. Inspecting when the preparations exist and which operations use them matters.

### Why describe this as being about the earlier registration?

In the proposed construction we install the second connection for an independently specified job. Each original passage is to receive one completed classification. On a missed registration give that passage another opportunity. On an already completed one refrain, even if the motor jammed. There is a reason to connect completion of the **setting** to that holder’s subsequent eligibility. Servicing the apparatus has a different condition of success.

Suppose a catch silently loses tension after a genuine registration. The release sensor can be accurate. The service operation can be right to do nothing. The holder can nevertheless be prepared for an unnecessary second classification. A catch loaded independently during bypass gives the converse mistake. These cases preserve the earlier act and change what survives of it.

This gives a **designed and fallible** historical use. If the only job we had installed was to respond to available tension, exactly the same readings would give us no reason to call a lost load a mistaken report about the past. A machine responding to the current state of the correctly routed catch still fits the ordinary cases. The table alone cannot choose a unique subject. The reason for the stronger interpretation comes from how and why that connection was established. It remains our contribution.

### Could Ada register what the earlier observation said?

Make the distinction stronger. Let a low setting leave one unit and a high setting two. Keep zero for bypass. The even or odd instrument now misses a two-unit release. Use a contact with three indications cycling A, B, C as the total increases. Compare the indications before and after release. No change, one step back and two steps back distinguish the three histories.

Send the result back to the corresponding holder. Allow the later part to reproduce the earlier setting for a second operation even if the external mark has since changed. On bypass it waits for a new setting. In this variant two real observations with different contents lead to different later uses. A misdelivered first reading can be reproduced accurately.

There is a surprising restriction here. **Even if the later part needs only to know whether any registration occurred, it needs at least three different preparations after the first contact.** Suppose two of the levels zero, one and two leave it the same. From the higher one remove the difference between them. From the lower remove nothing. It now has the same preparation and the same final level. It cannot give opposite answers.

The [proof](../../papers/reading-a-surviving-effect.md) extends this to any number of possible consecutive amounts. At the smallest size a fixed cyclic sensor gives enough information to recover the amount, even if the recipient registers only change. A direct contact with the release itself can escape this bound.

## 5. What is supplied, what would happen, and what remains ours?

| Role | In this proposal |
| --- | --- |
| Designer | The two holders, independent earlier use, catches, controlled releases, contact boundaries, return routing and what counts as missing a registration. |
| Earlier activity | On a particular passage it would form one setting or none, select a path and leave a particular distribution of loads. |
| Later activity | Before any new sample it would compare two readings, apply the current correspondence and set a readiness for each holder. The richer variant would distinguish the earlier values as well. |
| Investigator | We specify the alternatives, prove the limits, locate a possible error and propose what each registration concerns. |

In the terms of our [working theory](../ada-as-a-whole/README.md#8-what-is-sensed-what-is-observed-what-is-perceived), sensing supplies the bounded effects of the total. Perceptual organisation determines which readings constrain which holder. Observation registers a difference for that holder on that passage. The organisation used here is supplied. The particular occurrence and value depend on what happens. No component asks a question or offers a reason.

A literal example in a symbolic machine would be the difference between a grouping that a rule would give an expression now and the grouping that an earlier reader actually used. If an earlier reader misgrouped it, a fresh correct analysis of the same expression could miss the very occurrence of interest.

## 6. Which part of “her own” has been established?

An earlier registration could belong to Ada without Ada registering that it belonged to her.

In [one existing construction](records.md#5-which-process-has-a-past) A received a mark before B was installed. B later recovered the mark and used it. Call the enlarged network a continuation of A and it has used part of its own past. B could never have received that mark before B existed. We have to settle whose continuity we mean independently of which answer we prefer.

Recognising a common maker can require less than naming either maker. Suppose two continuing processes have distinct return paths. Each completed observation leaves an effect on its maker’s path. A later process can compare the path of a receipt with the path it occupies now. With one stable assignment, equality identifies the same maker. Exchange both names throughout and the result survives. Secretly exchange the assignments **between** contacts and it reverses. If both histories can occur and nothing else distinguishes them, exact attribution is impossible from that pair of paths.

This proposal supplies the relation between paths and makers. It would take a use sensitive to the actual maker, such as returning a correction to the activity that made the earlier entry, to make the stronger interpretation worth examining. Receiving a signal on an internal wire does not settle authorship.

Nor does a sequence of repeated reads give us a sequence of observations of observations. [An example derived from the field](records.md#3-accurately-repeating-a-response-can-conceal-what-happened) preserves what can be read while losing which of two opportunities included the preceding read. At each further level we owe another connection to the relevant earlier act. There is no need for an infinite series of observers to account for one such connection.

## 7. What changes for a possible explainer?

A fresh observation can answer a question about what is there now. It can also be a return to the past when its source carries the relevant difference. A fresh encounter with the original thing can be enough for one use and hopeless for another. The relevant distinction might be what was present, what was taken to be present, which registration occurred, which one mattered or which process made it.

If a later activity is to criticise a particular past misreading, it needs a way to distinguish that misreading from alternatives that would call for a different criticism. A new calculation that silently gets the right answer can erase the very discrepancy needed for that purpose. Repeatedly consulting the old entry gives no independent witness to what originally stood at R. None of this requires keeping everything forever.

I would next remove **one** provision. Keep the ability to sense the surviving effects. Remove the supplied return correspondence. What could make the assignment to an earlier observation matter in the actual formation of the later response? The [last two deductions](../../papers/reading-a-surviving-effect.md#4-which-earlier-passage-does-the-release-concern) say when a result about a particular passage is still recoverable despite uncertainty about that assignment. They leave open how the recipient comes to make and use it.

This is a proposed direction. The inquiry stops at theory. It gives no grounds for attributing explanation, deliberate self-examination or criticism to the machines described here.
