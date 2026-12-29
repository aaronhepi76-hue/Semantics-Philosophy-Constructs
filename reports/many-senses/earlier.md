# What if we do not yet know which sense will be added?

29 December 2026 · Proposed account 1 · [Question review](../../agenda/many-senses.md) · [Plan to challenge it](../../agenda/later-module.md)

## One preparation, an open family of later uses

A recipient may have done everything required of it yesterday. Today a new process can read some of what yesterday's activity left. Could that same preparation serve a use that was never specified yesterday?

Here is one case with an exact answer. Consider a row of three fixed cups, left, middle and right. Between them they have one, two and three beads, in some order. A contact reports one place and the number there. The observer can no longer see the beads after filing the reports.

| Receipt | Earlier history B | Earlier history C |
| --- | --- | --- |
| First | Left 1 | Left 1 |
| Second | Left 1 | Left 1 |
| Third | Middle 2 | Right 3 |

Both give exactly the same complete arrangement. Set aside any one receipt. They still agree on all the arrangements left possible. Now set aside the first two together. In B the three could be on the left or right. In C the three must be on the right.

This is possible for any number r ≥ 1 of duplicated reports of Left 1 followed by the distinguishing last receipt. Every fewer than r withdrawals leaves either one Left 1 and the distinguishing receipt, or matching remaining evidence. Removing all r reports of Left 1 together while retaining the last report separates the histories. This concerns distinct, separately suppressible receipts. No statistical independence is needed.

A new language process could bring an instruction referring to a particular cup by a name unknown yesterday. A mathematical process might contribute the relation by which the cup is to be identified. The earlier work need contain neither that name nor that mathematical expression. What, in general, could it have retained?

## A proposed answer with a fixed boundary

Name in advance **what may be reached later**. In this first problem the later activity can reach a finite set of old quantities together. Call one complete set of their values b. In the example b is one placement of the three counts. A later activity can also set aside any subset W of a fixed list of labelled receipts. The list names the slots available for suspension. It need not reveal what each receipt said.

An earlier situation may depend on private facts p. Permanent conditions must hold. Receipt i imposes a further condition on (b,p) whenever that receipt is in use. Setting it aside removes just that condition. Suspension does not run the past again, reset a detector, or create a new reading. Restoring it puts the same condition back. No change here is made to how the receipt originally came about.

For each b and each permitted p, form the set of receipts whose conditions that very situation would violate. Such a situation is usable if and only if all those receipts have been set aside. At a fixed b, if a second situation requires setting aside everything the first one does and more, it can never be the only way to recover that b. Keep just those sets with **no smaller set among them**. This is minimal by inclusion. It gives no preference to disbelieving fewer reports.

For example, one private arrangement could require setting aside the first and second receipts, another the third. Keep **both**. A third arrangement requiring the first and second and third adds nothing for this purpose. Never confuse an empty list of ways with a list containing the empty set. The former says no permitted situation can give b. The latter allows b immediately.

**Criterion.** For any later withdrawals W, b remains possible exactly when at least one kept set for b is contained in W. The argument just given proves both directions. A witness for the kept set suffices. Any successful witness has a contained minimal set because the list of receipts is finite.

### Why this is enough for a new module

A later process may apply **any finite relation** to b and its own quantities z. It may introduce alternatives and new receipt slots of its own. Its private facts and the earlier private facts must be able to coexist once their common values agree. No other old fact may enter this use.

1. For compatible rows of two processes, join their assignments to the shared quantities. Take the union of the sets of withdrawals required by the two witnesses. A genuinely shared receipt has one name across both processes. Its condition can be a conjunction of the two local restrictions.
2. Across alternative witnesses for the same visible row keep all the resulting sets with no smaller one among them. Replacing any discarded set by a contained one can only make its union with any further set smaller or equal.
3. Hide a quantity by pooling alternatives only when no later process will need to match on it. Keep it shared across **all** constraints that must agree on its value. In a loop, checking merely that each pair of neighbours can agree can yield a spurious answer.

Every joint witness yields a row in this construction or a contained alternative. Conversely compatible witnesses can be assembled by the independence condition. This proves sufficiency for any finite collection, including a collection presented gradually. It requires no limit on how many processes the designer might later supply. Each stage must be finite and have adequate resources. If later suspensions can restore alternatives, do not destroy the kept sets when displaying the current rows.

### Why a difference in this record can matter

Suppose two earlier preparations have different lists for some b. If they nevertheless gave the same yes or no for b under every W, the inclusion-minimal successful W would recover identical lists. Thus there is a separating W. A later operation allowed to test just that b after those suspensions separates the preparations.

This proves necessity **up to any way of making the same distinctions available**, for this family of later uses, in the absence of other access. It gives no compulsory internal data structure. The raw records plus a working means of reconsidering them could do the job. If only a restricted set of values can be reached or named by a later operation, the necessity claim can fail. Even when every b can be tested, the same original arrangement may be preserved by different mechanisms.

The [earlier retention paper](../../papers/what-must-survive.md) already gives the criterion on all later answers. The additional claim here is constructive. Compute a record from the **earlier** relations alone, with a rule for combining such records, without listing future activities. The underlying ideas of keeping minimal conflict sets and combining relations are familiar. The issue here is which changes of access they preserve.

### Why a fixed small record can fail

Take n ≥ 2 separately withdrawable reports and a single shared bit. Value 0 is always possible. For value 1 let an earlier permanent input allow any selected family F of private alternatives, each indexed by a subset T of exactly floor(n/2) report labels. Report i rules out that alternative exactly when i belongs to T.

All these inputs now permit only 0. On withdrawing precisely a set W of that size, 1 is possible exactly when W belongs to F. Two different families can therefore be separated. If **all** these permanent inputs are allowed, a single preparation needs as many distinct memory states as there are families. In bits this is exactly the number of subsets of that size. One bit per subset works, even for other W, by the containment test. This example allows a very rich earlier input. There is no exponential claim about a stream of n one-bit readings.

## Where the proposed answer stops

**A later connection that reaches further.** Suppose the old rule says i = x, where x is private. Viewed only at i, both values remain possible. If a later contact reveals x = 0 about that very same x, i is now fixed. A record that erased the relation to x cannot supply this inference. To require that use, expose the relation to x, retain something from which it can be recovered, or regain access to the relevant earlier system. The shared boundary was too small.

**A new observation can change what else can be done.** Two separately readable marks may be stored perfectly. If the first inspection burns both, each can be inspected, but no instruction using just those inspections can always determine whether they agree. Whichever one it reads first, change the other one. The entire available result is the same and the required answer reverses. A contact able to register agreement directly changes the case. A theory for interacting modules has to say what is left after a use.

**A record that never arrived.** A new name or rule may reveal a consequence that nobody had considered. When two outside histories are identical in everything now or subsequently accessible through these means, a later computation on that material cannot force different answers. New contacts that separate the outside histories are a different matter.

**An interpretation.** The detector need not register a relation *as a reason*. A later process can build a particular route from a name to an earlier place under supplied conventions. Showing that this route is used leaves the origin of the conventions, the subject ascribed to the route, and the emergence of explanatory criticism open. The next test concerns just the particular route.

## Qualification before construction

The equivalence for possible uses is a mathematical claim. To compute the kept sets, we additionally require finite effectively given old situations and tests, or an equivalent effective means of finding all the minimal sets. A finite interface alone does not make the hidden facts computable. In the cup construction the private alternatives are finite. The suspension labels and the repertoire of old variables were fixed before the late addition. A single permitted operation can neither restore a reading that never arrived nor supply an operation that the recipient cannot perform.
