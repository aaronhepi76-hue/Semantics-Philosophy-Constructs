# How did the first connection get there?

29 December 2026 · [Try it](../../experiments/another-place/README.md) · [Predictions and corrections](../../agenda/another-place-test.md) · [Proof for any number of controls](../../papers/which-switch-could-have-moved.md) · [What a complete inventory contributes](../../papers/room-for-another-place.md)

Ada has reversed three switches, P, Q and R, twice each. Her other part has received readings on lines X, Y and W. Nobody has told it which switch any of those lines responds to. There could be other switches Ada has never encountered.

We supply two important conditions. Each line responds to a different switch. A line cannot change unless its switch has reversed. We will remove each condition in turn.

The operations in both histories are P, Q, R, R, Q, P. The readings in both histories are X low, Y low, W low, X high, Y high, X low, Y low, W high. The first three arrive before the operations begin. The last arrives after all six. Samples can wait for delivery.

### First history

X and Y have both changed **before R has been operated even once**. Only P and Q can account for those changes. We cannot tell which goes with X and which goes with Y. Their second changes are reported after all six operations.

Then W changes. Taken alone, its change could concern P, Q or R. But X and Y together require P and Q. W must concern R.

### Second history

This time Ada has operated all three before the first changes arrive. The second changes of X and Y arrive **after five operations**. Q and R have each reversed twice. P has reversed only once. X and Y therefore require Q and R. After the sixth operation the same W reading now directs Ada to P.

There is no shared sampling time or pairing between a reading and an operation. The receiver does have the order in which completed operations and readings reach it. Saying the two streams of information were identical without that qualification would omit the very thing that made the difference.

| Completed operations when the first and second changes of X and Y arrive | Choices for X in isolation | Choices for Y in isolation | What happens to W when all three must fit? |
| --- | --- | --- | --- |
| 2 and 6 | P, Q | P, Q | R |
| 3 and 5 | Q, R | Q, R | P |
| 3 and 6 | P, Q, R | P, Q, R | Open |
| 2 and 5 | Q | Q | Conflict |

For the fourth history the bench made an additional unreported reversal. Ada was given no such notice. There is no assignment satisfying her original conditions. With independent placements allowed to repeat a switch, W has all three options even here. With only the final counts all four histories look alike.

## What Ada did before the next demand

The device did not start with three places in its records. It registered each control as its first operation arrived. It remembered the last bit delivered on each line and counted changes. It already considered familiar controls for a line that had not changed. At the first change on that line it started its persistent list of controls capable of having produced it. As further changes arrived it checked which controls had already moved often enough **at each relevant delivery**. For each remaining link it found whether the other lines could occupy distinct remaining controls. It published the resulting directions and possibilities.

A [follow-up](../../experiments/another-place/evidence/available.json) corrected our description of when W first became related to R. **Before W high**, the other two lines in the first history already left R as the only familiar possibility for W. It still could have been an unoperated site. The final change excluded those other sites. In the second history the corresponding familiar possibility was P.

There is a [proof](../../papers/which-switch-could-have-moved.md#a-condition-that-is-both-necessary-and-sufficient) that this suffices under the stated sampling conditions. A separate [sample queue calculation](../../experiments/another-place/evidence/delay.py) tried initial settings, reversals, samples and delays directly. It gave the same directions and statuses as the operating receiver on every one of 55,987 visible records through six events on the smaller two-line, two-control alphabet, both with and without one unreported reversal. The general argument does not depend on those particular counts.

The apparatus has a fixed way of forming links. A newly encountered control was not present in a populated list of possible links before the run. Its particular entry was produced and used during the activity. We did supply how names repeat, which events constitute a completed operation, which lines have to be distinct and what could cause changes.

## A consequence of getting the cause wrong

Put W at a previously unseen switch U and let U reverse once without sending an operation report. Keep X and Y on P and Q. The entire received record can be exactly the first history again. The original device still directs W to R. That is wrong about the driver. With an allowance for one hidden reversal it leaves the direction open.

We also put the W indicator on another object and connected it by a relay to R. The same operations, received bits and sample history now agree with the original. R still controls the changes. The two objects need not be the same. This separates identifying a control from identifying the thing on which a reading is physically displayed.

### A control that did not have a name yet

Receive W low, then W high. Only now does Ada operate P for the first time. W low arrives.

With no hidden changes the history was already impossible at the second reading. With exactly one possible unrecorded reversal, P is now the only possible source. Any other site would need two unrecorded reversals.

I had intended to exclude every control not yet encountered at the first change. That rule fails under the additional allowance. The revised receiver retains what any as yet unoperated site would have to account for. A new control inherits that condition when it first appears. This is one way to keep information **about a possible future entry before there is a name for it**.

## What happened when the word arrived?

We cut off the original operations and readings. We gave the second part a limited language and the meaning of a common movement. A new name, Dax, first entered in the statement *W steps 1 + 1 to Dax*. A small arithmetic part counted the ones. The second part received its return, applied the movement to the earlier starting address and installed an entry for Dax before the instruction to look.

| Address of W from the earlier activity | First step | Second step | Site actually reached for Dax |
| --- | --- | --- | --- |
| R | C | L | L |
| P | A | J | J |

Changing only the earlier entry for W changed the new Dax address. Withholding it left Dax open. Changing the numerical return, while holding the words fixed, switched the result to the one-step destination. Replacing only the Dax address changed the visit while leaving the writer's result intact. Half of the changes of W led to the same final reading at a different site. A rival working out the answer again from the unchanged record continued to give the original address. These [interventions](../../experiments/another-place/evidence/episodes.json) concern which carrier actually mattered here. They do not identify all possible machines with the same behaviour.

### What if we cannot identify W?

Make P, Q and R all lead to D after two steps. In the third history the earlier part cannot determine which one W is. We tried two transfers.

* Pass only that W is open. The receiving part cannot send Dax anywhere.
* Pass the remaining starting positions P, Q and R, including that there are no others. The part sends Dax to D.

If one unobserved reversal leaves open a further site U, the second result need no longer follow. The earlier device might need to transmit both what is still possible and whether the alternatives it supplies are exhaustive for **this use**.

## What exactly did the transfer preserve?

Three [follow-up checks](../../experiments/another-place/evidence/available.py) sharpened the interpretation.

* Keep the third history, the same three paths converging on D, and zero hidden reversals. Change only W's last report to another low, sampled at the beginning and delivered late. All three directions still read open. Every line still has precisely P, Q and R as familiar alternatives. Only W's additional possibility of another site changes. D now ceases to follow. **Even all the familiar alternatives can be insufficient without an indication of whether they exhaust the possibilities.**
* With no hidden reversals, the richer lists and the distinctness requirement determine all simultaneous placements. Each permitted link passes its own change tests. Any selection of such links using different sites therefore works together. Replacing only W by P in the first rich packet produces an impossible combination. X and Y still require P and Q. This is a deliberate intervention on the carrier. The later writer reads W alone. It gives the same answer as replacing the whole packet by the genuine second one. Neither result establishes a consistency check at the writer. A further test installed two different fresh names before any request, then selected each independently and tried an absent name.
* With one hidden reversal shared across the lines, separate lists can lose a joint restriction. X and Y both begin low. Operate P and Q, then receive Y high and X high. Alternatively operate P, receive Y high, operate Q, receive X high. In each history both lines could refer to P, Q or a further site. In the first history X at an unoperated site and Y at Q can coexist. In the second that combination needs two hidden reversals. We counted six simultaneous placements in the first history and five in the second, grouping unoperated sites by renaming. The richer lists still served the one-name activity. They cannot generally answer for two names together.

## How much can be hidden by the word “open”?

There is a [family of histories](../../papers/which-switch-could-have-moved.md#how-much-history-can-matter) with m lines and m + 1 controls. At a particular stage every direction is open. The streams of operations and of readings each agree separately. Even the actual physical wiring can be identical. Earlier changes have reached the recipient in different relations to the operations.

For each of m(m − 1) possible links, a later pair of reversals and one delivery can expose whether that link still matters. At least **m(m − 1) bits of distinction** must survive somewhere accessible for exact answers to all these continuations. Three lines give six bits. In the [finite check](../../experiments/another-place/evidence/memory_cases.json) all 64 histories had different lists of responses to the six continuations. At six lines we tested three examples, not every history.

The condition is exact service to those later uses. A device with a different use can have different requirements. No fixed finite store can meet this particular requirement at every scale. An extensible construction can admit new entries without knowing their names in advance.

## What was hidden in the inventory?

Given P → Q and W → X, I initially overlooked the possibility of exchange even with just two positions. Adding Q → Q closes that possibility. One additional position then permits W elsewhere. The [separate calculation](../../experiments/another-place/evidence/spare.json) preserves both versions.

For complete n-entry lists an additional blank part with n distinct positions can help separate **any two different nonempty sets of matches** with at most n − 1 simultaneous points while retaining a possibility under each history. This bound is sharp in the general family for n ≥ 3. With enough spare places and just the positive deterministic rows of the [inventory argument](../../papers/room-for-another-place.md), forcing a difference cannot by itself manufacture a further positive equality. This is why the restriction on what can cause a **change** does so much work here. It locally excludes all switches that could not have changed in time.

We have an account of how an automatic receiver can form a particular new connection under specified conditions. We do not yet have an account of how a learner could originate or criticise those conditions. A signal of conflict and an explanation of what went wrong remain different achievements.
