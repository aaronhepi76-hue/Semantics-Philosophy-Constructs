# What must survive a change of question?

*Working paper · 27 December 2026 · Computational Semantics and Fable Inquiry*

[All papers](README.md) · [Report](../reports/sensing-observing-perceiving/README.md) · [Notation](../glossary/formal.md)

**Abstract.** A reading can determine one fact while leaving another open. A way of keeping readings can preserve every present answer yet prevent a later correction. I give conditions for each result, an exact bound for a problem about grouping and a small example in which the remedy depends on the relation between two records. These are claims about possible evidence. A learner's use of it needs a second argument.

## 1. What can be known from a reading?

Fix a recipient, a time and a collection H of possible histories. Include permitted faults and interventions. For each h in H write E(h) for everything available **together** to the operation in question. If some reading is in a book in another room and the recipient cannot consult it, leave it out. Include the initial condition if it can vary and affect this operation. F(h) is the exact answer sought.

**Identification.** There exists a function g giving F from E precisely if

> E(h) = E(k) implies F(h) = F(k) for all h and k in H.

**Proof.** Equal arguments to g yield equal results. Conversely, take any attainable record. Pick one history yielding it and assign that history's answer. The condition ensures that the result is independent of the history picked. For one particular record one need only check its own histories.

This familiar condition appears in Part VII of [Computational Semantics](../sources/README.md#computational-semantics). It requires neither spatial coordinates nor a count of organs. For uncertain reception include each possible delivery in a history. When the entire jointly available evidence can be identical in histories requiring different answers, a guarantee is impossible. It gives no estimate of error rates. Independent guessing cannot make that guarantee true. Correlated assistance has to be included in E.

The proof supplies a mathematical answer. Even the existence of a finite table gives no account of who had it, built it or used it. A passive reading can meet a test of causal dependence and still leave its cause ambiguous.

### Partial information

For an attainable record e let A(e) contain every value F(h) compatible with e. Add a channel B without altering the histories or removing earlier access. A(e,b) is a subset of A(e) on each attainable joint record.

- It can reduce uncertainty about the answers even when more than one remains.
- It newly identifies an answer on a record if the old set had several members and the new one has one.
- To settle the question **throughout**, every attainable joint record must have just one answer.
- It can also be an easier route to an already determined answer. That is a difference in access. The inclusion above says nothing about it.

Suppose all four pairs of bits are possible. Either bit alone leaves equality open. The two readings settle equality if they concern the relevant pair. We need not know which reading belongs to which position. If one might come from another pair, equality can remain open. If an added instrument disturbs the source, first specify how to pair old and new histories. Direct inclusion need no longer follow.

## 2. What does it cost to forget?

Let M(h) be what remains of earlier work. A later circumstance q may include a fresh message, an allowed test, or a new question. Let D(h) be the circumstances possible after h. For each admitted pair there is one required outcome Y(h,q). A single reader of M and q suffices precisely when

> M(h) = M(k) implies Y(h,q) = Y(k,q) for every q allowed after both.

The argument is the same. Fix M and q. Any two histories supplying this pair must require the same answer, which can therefore be assigned to that pair. A circumstance only possible after one history can itself discriminate. Counting every difference in past events would overstate what has to be kept.

If all q are available after all histories, two histories may share a memory exactly when their lists of answers agree. With an unrestricted encoder and reader, one memory value per distinct list is necessary and sufficient. With different admissible questions, two histories can have disjoint futures. One may group histories provided no group contains a conflicting pair. When a **set** of replies is acceptable, consider each q in turn. All histories in a memory group that admit that q must have at least one reply in common. The sets {a,b}, {b,c}, {a,c} meet pairwise and have no common member. This distinction matters before assigning a size to memory.

The result assumes a reader free to use any function and no further help. It concerns an encoding at a specified time. A continuously updated device needs something more. If its only update reads the present memory and the next common input, histories put in the same memory must still agree in the next memory after that input. An otherwise satisfactory list of codes need not have that property. See Part VIII, lines 898 to 907, Part XIII and derivations 12 and 15 of the [working text](../sources/README.md#computational-semantics).

### A stronger question about return

In one history a recipient has two independently sufficient records for the same conclusion. In another it has only the first and a copy of it. Both histories yield the same current answer. Now disqualify the first record and all copies of it. Leave the other record admissible and available only in the first history. If there is no further route, support survives in the first history alone.

This is a direct application of the condition with a new q. It requires the recipient to distinguish the cases **somehow** if it must react correctly to this challenge. It does not prescribe storing a narrative, the original readings or two physical places. Complete reliable access to the evidence again may do the work.

### Substitution and cause

Replacing an organ by its present report can preserve all current answers. If later operations can redirect it, delay the read, inspect the underlying variation or compare what it left behind, equality of the current report is inadequate. Check continuations after the substitution, including the signals that alter later exposure. Where one action changes the next input, compare the same admissible external conditions and interventions. Fixing the entire future input by hand can suppress precisely the difference being investigated.

For a deterministic pair of devices, a sufficient proof is a relation between their reachable states that holds initially, gives equal required outputs and is preserved by each common permitted step. Induction then gives equality for every finite sequence of those steps. For equality of the capabilities themselves, also require that related states admit the same next steps. This proof of equivalence for specified uses still gives no proof that both devices perform the same work inside.

## When pair counts fail

What if every reported pairing is exact? Suppose a collection of figures is described by m qualities, each with at least two possible values. All combinations are possible. For each of several fixed sets of qualities we receive the exact counts of combinations on that set. The number of figures is known. Repetitions are allowed. The reports carry no common names, positions, order or further evidence. The required answer is the collection of complete descriptions with their multiplicities.

If one report covers all qualities, it settles this question. Otherwise let d be the smallest size of a set of qualities that no single report covers jointly.

**Bound.** The first size at which two different collections can have all the same reports is 2^(d-1). This is a first possible ambiguity. Many collections that large can be unambiguous.

| What is missing | d | First possible size |
| --- | --- | --- |
| One quality altogether | 1 | 1 |
| Some pair, all singles covered | 2 | 2 |
| Some triple, all pairs covered | 3 | 4 |
| Some four together, all triples covered | 4 | 8 |

**Why smaller collections cannot do it.** Suppose two different collections agree on every group of k qualities and on size, with k less than m. They must each have at least 2^k figures. For k = 0, each has at least one. Now assume the result at k-1. Cancel all common complete descriptions one copy at a time. The remaining collections are nonempty, disjoint and still agree on the required counts. Some quality has at least two values among the remainders. Counts on a single quality agree by summing over other values, so each such value occurs on both sides.

Take any one of those values. Restrict both sides to it and omit the fixed quality. The two resulting collections still have no complete description in common. They have equal counts on any k-1 other qualities by restoring the fixed quality in the original comparison. Each restricted side has at least 2^(k-1) members by induction. At least two values contribute, giving the bound. All sets of size d-1 are covered, so put k = d-1.

**Why this many suffice.** Choose an uncovered set of d qualities. Give each two values, 0 and 1, holding the rest constant. Collect the strings with an even number of ones on one side and those with an odd number on the other. Every report misses a chosen quality. Changing that bit pairs each even string with one odd string having the same report. Thus the counts agree even though the collections are disjoint. Each contains 2^(d-1) figures. Add the same extra figures on both sides for any larger size.

With three binary qualities, compare 000, 011, 101, 110 with 001, 010, 100, 111. Every pair has each of 00, 01, 10, 11 once. The pairing between the two collections can differ from report to report. One shared address could therefore change the problem. This restates the project's earlier counting argument. [Finite check and matching cases](../experiments/joint-reports/README.md)

## An attachment can remain open

Here a receipt means an actual delivered reading. Its attachment is the event that the recipient takes it to concern. Suppose a shutter opens at exactly one of two instants in each of three encounters. The left connection always reports open and the right closed. The contacts are reliable. Which instant left reports may change once between encounters. The light samples are in known time order, independently of the shutter wiring. The two connections report opposite instants and keep the same assignment throughout each encounter. A flash occurs exactly when the lamp is on and the shutter is open.

The light records are 10, 00 and 01. The first and last fix the opening at the first and second instants respectively. Writing the instant left concerns in succession, the two possibilities are 112 and 122. The middle lamp histories still possible are as follows.

| Middle opening | Possible lamp histories | Certain conclusion |
| --- | --- | --- |
| First | 00 or 01 | Off at the first instant |
| Second | 00 or 10 | Off at the second instant |
| Unsettled | 00, 01 or 10 | Off at least once |

A present test of the final connections cannot separate 112 from 122 if it has no access to the earlier arrangement. A record of the middle **can**. Suppose a marker passed through precisely the same routing arrangement during the middle encounter. A separate record says which instant it was sent. Another says which connection carried it. Both instants were possible with either wiring. With only the time, either wiring is possible. With only the connection, either is possible. With both records of **one marker**, left concerns the recorded instant if the connection is left, and the other instant otherwise. If these are records of different markers independently sent, either wiring is again possible.

For each route there are two lamp histories per encounter, since the state hidden by the closed shutter is free. There are two marker times. Thus there are 2 × 2 × 2 × 2 × 2 = 32 complete histories in this design. The [finite calculation](../experiments/receipt-logic/README.md) verifies the alternatives, including the unrelated-marker control. It makes no claim that the hidden lamp was on, that the marker records can be associated without help, or that a learner thought of requesting them.

**A consequence for memory.** Compare identical ordinary records with different recorded marker times, first versus second. At this stage the marker connection remains unavailable. Both permit the same four combinations of opening and lamp history. Now let the same later record say left in both. The correct opening differs. Keeping just the set of four current possibilities, with no way to recover the marker time, cannot suffice for that later use. This is so even though the time alone rules out none of the four possibilities. A similar argument applies if the connection arrives first.

This last result is the immediate reason to try the [proposed experiment](../agenda/receipt.md). A distinction can become indispensable at the very point where a reader working only with the present question has cause to discard it. The experiment asks whether one recipient can preserve and subsequently employ it.

### Could the light readings have been ignored?

Yes, in the 32 cases as originally selected. An answer that always says the lamp was off at least once and assigns darkness to whichever opening the marker reveals agrees throughout. Neither success nor sensitivity to the marker would prove reliance on the light.

A follow-up keeps the route, marker and unobserved lamp state in each case fixed. Reverse the lamp only at the middle opening. This gives 32 more histories. The middle record is now 10 if left concerns the first instant and 01 otherwise. The flash itself settles the opening. At that opening the lamp was on. The lamp could be on both times or off once. The general conclusion is therefore unsettled. A response that ignores the light cannot cover both members of a matched pair.

There is a second check. Block either middle light reading before any marker record is given. Make absence different from dark. One remaining dark might have been behind the closed shutter while the lamp was on both times. When the linked marker records arrive, the general conclusion is recoverable exactly when the unblocked reading was at the opening. The [21 groups of attainable reports](../experiments/receipt-logic/evidence/light-controls.csv) record the results across the enlarged family. These checks concern necessity of evidence in the new problem. Attribution to a recipient still requires a separate history of use.

## Status

The first two sections specialise the working manuscript's results. The count argument comes from the earlier study of joint reports. The three encounters and the application to memory are proposals in this review. No priority claim about these mathematical results is intended. The general conditions apply to the evidence available for a specified job. They do not define understanding or require a particular construction of a mind.
