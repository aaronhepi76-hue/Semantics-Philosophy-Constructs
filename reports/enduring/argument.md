# What could a later reading settle about an earlier individual?

29 December 2026 · Proposed explanation, revision 1 · Written before constructing the new test

[Question and earlier instances](../../agenda/enduring.md) · [Predictions and possible refutations](../../agenda/enduring-test.md)

## The question after checking the earlier work

Imagine that two vessels can be brought to the same opening. At each appearance exactly one unit drains away. A detector registers the amount just before the drain and a second property, the present brightness of the surface. Nothing tells it which vessel this is. A different vessel can have exactly the same amount and brightness. One vessel can change brightness between appearances.

First 3 units, then 2. Did the first vessel return? It could have. A second vessel could also have arrived with 2. Now a vessel arrives with 5.

With at most two vessels altogether, **the first two appearances have to be of one vessel**. A vessel starting at 5 was needed for the third. Neither of the first two could have become that vessel. That leaves just one for both earlier appearances. If instead the third reading is 2, both earlier arrangements survive. One vessel started at 3, another at 2. Either could have supplied the second reading.

This is a proposed explanation of when earlier readings can become usable together. It requires a particular connection between a change and the thing that underwent it. It does not explain how a learner would acquire that connection. The [ring study](../sensing-observing-perceiving/05-individuals.md) granted persistence and restricted movement. [Two wires](../one-or-two/question.md) could leave the number of switches unsettled. The new case allows replacement at the opening. Its central problem is what the later contacts could settle about two earlier ones, including cases in which waiting longer cannot help.

## One precisely stated family

- Each contact concerns one intact body. The experimenter can follow it independently of its contents or readings. Two contacts share an individual exactly when that body is the same. A global change of names changes no answer. Holding the opening fixed establishes nothing about the occupant.
- There are at most **K distinct bodies across the entire record**. Some may never return. A body first presented late can be counted as having waited unchanged. Initially any allocation to the allowed states is possible, with repetitions. K is known. Nobody is given the allocation.
- There are finitely many states. On each contact the body goes from state **x** to state **y** along an allowed transition. The ordered input makes both states exact. Often x alone suffices because the change is fixed. There is no change of this state between contacts, no undisclosed contact and no transfer of the effect to another body. A terminal state may have no outgoing transition. A transition back to the same state is allowed.
- Any body in the required state could undergo the transition. There is no hidden restriction on which is presented next. The whole observation is an ordered series of individual contacts, with no clock, name, position history, object count signal or cross-contact grouping. The additional quality can vary freely on each presentation and does not restrict the transitions. All examples are discrete. Contact boundaries, local pairing of the measurements and order are real grants.
- These are possible histories. A permitted continuation can depend on which initial preparation actually obtained. **Existence of a continuation gives Ada no ability to bring it about.** Even a record that could settle a relation might never occur.

The detector receives a change made by the apparatus whether or not Ada uses it. No action is chosen by Ada. A shell can be replaced at any visit by a different eligible shell within the bound. A transfer of its history to a different shell changes the assumptions and will be tested separately.

Call an earlier relation **forced** if every history permitted by the record gives that answer and there is at least one such history. A contradiction in the supplied conditions is a separate outcome. All talk of forcing is initially the investigator's mathematics. The later construction has to show which part enters Ada's activity.

## 1. What the record requires

For each state s and each cut t just after a contact, count incoming transitions to s and departures from s up to and including t. At the beginning both counts are zero. Count a body departing before it comes back, even for a return to the very same state.

Let **D(s)** be the largest of zero and all the following differences, one per contact t.

> Departures from s through t minus arrivals into s strictly before t.

Write **m** for the sum of D over the states. A starting allocation N is possible exactly if N(s) ≥ D(s) at every state and its total is at most K. We allow unused bodies in such an allocation.

**Necessity.** At a departure the bodies delivered so far and the initial ones must cover every departure so far. A return on that very contact is too late.

**Sufficiency.** Start with D(s) bodies in every s. The count at the required state just before each departure is at least one by construction. Present any eligible body. Send it to the declared destination. The new counts depend only on the declared transition. The same argument works at every step and with any extra initial bodies. Thus all the separate lower bounds hold together. If m exceeds K, the record conflicts with the conditions.

Call this particular allocation D the **least starting stock**. It is a device for proving statements about *all* allowed allocations. No preference for using fewer bodies is attributed to the world or to Ada. The different assignments to the very same stock must all be considered.

## 2. A restriction on what any later contact could disclose

Take a past record h and a valid longer record beginning with h. Its required stock D′ can only increase component by component. Take **any** assignment of the past using D. Start with the extra D′ − D bodies, leave them untouched throughout h, then perform the continuation. The sufficiency argument guarantees that this is possible, whatever the names assigned in the past.

Consequently every past arrangement possible on D survives **every permitted continuation**, when the arrangement concerns the bodies actually contacted and is independent of unseen stock and arbitrary names. One cannot remove the ambiguity between two such arrangements by waiting for ordinary readings. Nor can two futures of the same exact record force opposite answers about the same earlier pair. Either future has to accommodate all those arrangements. This argument covers every finite length. For an endless permitted record with fixed finite K, the integer demands eventually stop growing. Use their final values and continue making eligible presentations.

This differs from [the Semantics](../../sources/README.md#computational-semantics) on two histories having identical future behaviour under every permitted operation. Here **some** pasts may indeed be eliminated. It is the survival of a common set of earlier assignments that gives the restriction. There is no probability law, inquiry policy or claim about new kinds of access.

## 3. When two contacts have to share a body

Consider contacts i and j, i before j. If m < K, take any assignment on D. If those contacts already differ we have a witness. If they agree, split that body's role after i. A previously unused body starting in the state just produced can perform all its subsequent contacts. This proves that no positive identity is forced while a spare is possible.

When m = K, take any assignment on D. If i and j have different bodies in it, sameness is already defeated. If they agree, follow that body at every cut from just after i until just before j.

- **Company at any such cut defeats forced sameness.** If another body is then in its state, exchange their roles from there onward. This includes the case where one role consists solely of staying where it is. The reports survive. The bearer of j changes.
- **Solitude at all these cuts forces sameness.** Starting at i, whenever a transition next needs the state where this body waits, only this body can be taken. All allocations have exactly the same counts at each cut. At other departures it stays where it is. Induction follows that body up to j in every assignment.

Thus when the endpoints must belong to one body, the intermediate contacts of that body are fixed as well. Conversely a chain of compulsory consecutive visits always gives compulsory common endpoints. This test distinguishes compulsory sameness from its absence. To distinguish compulsory difference from ambiguity as well, keep the possible states of the body met at i for each allowed initial allocation. It can stay through another body's departure from its own state only if there was company. It can move when that state is requested. At j ask whether it could be presented. Counts depend only on the allocation and the record, so no other information about the remaining bodies is required for this test.

## 4. What can become settled together?

Take any nonempty list of required same-body pairs in h. A pair already disputed among assignments on D can never be compelled. For the rest, assume all the listed pairs agree positively on D. For each pair follow the solitary body on the cuts just described, now considering only D. Collect all states occupied on those stretches into one set S. These stretches are determined even if other parts of the history are ambiguous.

**A valid extension forces all the listed pairs together exactly when its required stock totals K and has not increased at any state in S.**

If it totals less, a spare still permits the split. If it has increased at a state in S, leave the extra body there throughout the past, exchange roles at the affected cut and complete the future. Conversely, if the total reaches K and the counts at all those past cuts stay solitary, the same induction proves every pair at once.

An exact existence check follows if every listed kind of transition can be repeated whenever a suitable body is available. Let k = K − m. If k = 0 nothing further is required. Otherwise inspect the states **outside S**.

1. If any one of them has a transition to a different state, repeat it until all bodies present there at the end of h under D have departed, then k more times. This increases that state's requirement by exactly k.
2. Otherwise only returns to the same state or no departures at all are possible outside S. Each initially empty position in the following sense can supply one additional demand. It must be a state with a self-return and zero bodies there at the end of h on D. Use that return once. At least k such states are necessary and sufficient. A state already occupied never needs another body for a self-return. Arrivals from elsewhere cannot increase its demand.

In the vessel case a full vessel of maximum amount L is never produced by a drain. No interval after a visit can need that state for its solitary body. Exactly k further readings of L will therefore settle **every** positive pair agreed on D, together. Fewer than k contacts cannot bring the total to K because one contact can add at most one new demand. This describes the possible observations. It says nothing about access to more full vessels in the actual preparation.

## 5. A case where the separate futures cannot be combined

Every presentation flips a switch. There are at most two switches. Read its position before the flip. Write A for one position and B for the other. The earlier reports are **A B A**. On the least stock one switch flips three times. One spare is still possible.

- A later **A** requires another switch starting at A. The first two contacts must now belong to one switch. The last two of the original three need not.
- A later **B B** requires another switch starting at B. The last two of the original three must now belong to one switch. The first two need not.

One extra switch has to start somewhere. Waiting between the first two appearances requires solitude at B. Waiting between the second and third requires solitude at A. There is nowhere else for the other switch to start. **No continuation by these means can establish the first and third as the same switch**, even though each of the two shorter connections can separately become compulsory. No continuation can force the first and third to be different either. The one-switch assignment always survives.

This is a conjecture about the effects of the specified access. A state that can be entered only by a fresh body, a new sensory distinction between bodies, or an intervention that restricts what can be presented next might alter the conclusion. A receiver could obey this entire calculation without asking a question, knowing the rule as a proposition or possessing an account of what a switch is.
