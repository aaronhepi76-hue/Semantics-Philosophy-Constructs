# What survives the first use?

29 December 2026 · Theory before construction · [One commitment](acting-together.md) · [Where the question arose](../reports/many-senses/unnamed.md)

## The same recipient through a change

Choose one physical boundary and state what counts as the same recipient. In the worked case the old register and apparatus persist. A new reader and its conventions are installed from outside. The examiner, the settings behind a shutter and the means of rerunning an occasion are outside. A delivery can affect the recipient only through the stated paths. Moving the boundary to include a record kept in the laboratory can change the answer without changing anything that happened.

There are three claims to keep apart.

1. For each complete sequence of uses there is a way to manage it if that whole sequence is known in advance.
2. One already available arrangement can manage every such sequence as the uses arrive.
3. These are the operations that actually ran and these particular differences affected a later act.

The second implies the first when advance information can be ignored. The third concerns a particular history. An act on one history can occur even where a general guarantee is impossible. Conversely a possible way to do the work might never have been used.

Even a very small example separates the first two. Two contacts both give the same mark x. Using contact i destroys a separate sealed mark yᵢ, where i is 0 or 1. One contact must be made before a further directive arrives. Only then can a sealed mark be examined. The directive specifies which y to report. Every combination of the three marks is possible. Given the script beforehand choose the other contact. With no earlier notice, consider the directive for the mark just destroyed. Change only that mark. Everything available is unchanged. No memory of the first reading can help. A copy made before the destruction, permission to read both marks first or knowledge of the directive can change the conclusion.

## All the operations available separately

There is a sharper version. Put two marks behind a screen that permits **any one yes or no test** of them. There are sixteen possible truth tables, including agreement and either mark individually. The screen returns one bit and erases both marks. All sixteen uses are available separately. The earlier result about reading just one mark [does not cover this stronger provision](../reports/many-senses/earlier.md). Even so, reporting the first mark and then the second is impossible as a guarantee. With the first request fixed, one bit has at most two outcomes for four possible pairs. Later action with no further access cannot force four different ordered answers.

A useful criterion applies to a finite list of exact replies about a fixed past. Suppose one recipient can perform the same inspections regardless of the announced demand, can keep every reply, and has sufficient time and memory. The announcements bring no evidence, new permissions, side effects or resource renewals. Computing extra replies in private is allowed. Every sequence, including repetitions, is admitted. No cost is hidden in copying or later lookup under these particular grants.

**It can meet every finite sequence if and only if one available procedure can recover the whole list of replies together.** If the procedure exists, run it once and keep the answers. Conversely take the sequence listing each demand once. A procedure serving all sequences can be driven through that list internally and the replies kept. This direction specifically requires that the recipient itself can supply the same successive prompts and collect their replies, or is granted that operation. Otherwise even a list in the examiner's possession can be misleading.

The condition is deliberately narrow. Distributing replies among inaccessible private recipients, getting a fresh sensor on each call, allowing different acceptable answers with side effects, changing the world being reported on, or imposing a short deadline requires a different argument.

## When an inspection changes what is left

For one decision maker with a finite model and permission to remember its own observations, there is an exact way of checking what it could do. Keep all pairs of original circumstance and current condition still compatible with its record. These are an examiner's description. The current condition includes consumption, earlier side effects, the state of the world relevant to the next use and what the available procedures can do now.

* Start by marking every nonempty set of pairs permitting one common correct final act.
* Also mark a set when some **single** available operation completes in every case, meets its constraints and leaves a marked set for **each** possible registration. To find a successor, take all the permitted outcomes giving that registration and retain the original circumstances with the updated conditions. Only an actual indication of absence permits a branch on absence.
* Repeat until nothing changes. Keep the operations that led to the marks.

The first mark gives a final act. A later mark gives one operation and a strictly earlier mark whichever registration follows. Conversely a bounded procedure has such a first operation, followed on each branch by a shorter one. Induction proves both directions. For a finite, finitely branching model, eventual completion on every branch gives a finite bound. Otherwise some first branch permits arbitrarily long continuations, and repeating this choice gives an endless branch. Latent nontermination inside an operation must also be ruled out. In the checks the relevant calls block until a return is registered. If no return is possible and the next operation can start independently, represent that transition too. In the erasure case with an early demand for mark zero, one could use contact one, ignore the missing x and read mark zero if the second access is independently enabled. This last example is a deduction about changed permissions. With the finite transitions supplied, failures can be checked by bad exits, reachable blocked states or reachable cycles of pending work, when all interleavings are allowed.

This result grants the means to use those operations and to store and follow a finite branching procedure. A successful table held by the investigator gives no such ability to a particular recipient. Above all, do not silently replace several decision makers by this one. The [two switches](acting-together.md) explain why.

## Continuing service by separate processes

Take the retained realization condition in [Computational Semantics](../sources/README.md#computational-semantics) XII, CT1 and CT2, together with the ownership requirement in XIII. We need to keep **one and the same collection of available local rules** throughout the test. Call it t. Include update rules, any allowed installation or reconfiguration procedure and how the rules themselves can be changed. An externally imposed replacement and an internally chosen one have different sources. The chooser of an internal replacement has its own restricted access. Do not substitute a new collection at the next step just because the examiner can see which one would work.

Look at the complete situations between serial uses. Include the state of all relevant participants, resources, outstanding restrictions on future inputs and any history needed to determine what is allowed or required. Their complete description is available to the investigator only.

1. For fixed t begin with W₀ containing every such situation.
2. Keep a situation in Wₙ₊₁ when for **every** next admitted demand there is a nonempty family of executions, every maximal execution completes as required, all the side effects are admitted, and every resulting situation is in Wₙ.
3. All possible ends of the **same** admitted preparation must belong to the resulting set. The very same t must work at all these ends. For an end-to-end claim also require a nonempty family of preparation runs, every maximal one finishing acceptably. A possible endless preparation invalidates such a claim even if every completed preparation succeeds.

This counts fresh demands, not individual steps. A start on which no further demand is admitted has no new obligation. It cannot be used to withdraw a promised demand by failing to accept it. Include edits, delays and interference among the independently fixed challenges. A deadline, the chance of starvation or the ability to refuse a contact is part of that specification.

Splitting at the first completion proves by induction that Wₙ is exactly the set of starts serving all admitted sequences of up to n uses with t. Each further set is contained in the previous one. Their intersection works for any finite number of uses since the condition on *every* successor preserves intersections. Any set closed under all the required successful services lies in every Wₙ. This is the retention argument of CT2 with the shared local rules kept explicit.

For N possible complete situations between uses the descent stops by N. A single t meeting the first N uses from every end therefore suffices for arbitrary finite lengths. The bound is sharp. A stock of N−1 units, one consumed per use with no renewal, has N possible stocks including zero. It first fails on use N. The cutoff bounds **how many uses** must be considered. To decide the case for a finite menu of locally available t, also require effective tests for all the one-use obligations and successors. Finite graphs of pending steps as in the checks provide them. Even with one state between uses, a service could run an arbitrary tape computation, return to that state if it stops and otherwise never complete. Deciding even W₁ then encounters the halting problem. A central procedure choosing among successful t using inaccessible parts of the situation could pass a different test.

Without a common bound, a way of meeting each finite length need not give one way of meeting every length. Allow any finite amount of charging before the first reply. Close charging with that reply and consume a unit for each further request. For each known length there is a sufficient charge. Charging without end leaves the first use incomplete. The serial argument gives no automatic guarantee of progress under infinitely many overlapping requests.

## When a sensory return can connect the parts

Give A a fixed private bit x. Give B another bit y. On each act A and B operate the detector in [the switch example](acting-together.md). A public instruction specifies *different* or *both*. Both receive the same instruction. Only B receives the new reading from the selected site. This reading becomes B's bit for the next act. The address, the other site's contents, switch settings and time taken are unavailable to B as additional reports. Each pair of new site values can be chosen afresh. The first act is *different*.

For *different* let the switches be x and y. The detector selects x XOR y, called s. If the sites are known to return 0 on the left and 1 on the right, the return r gives s. B can now combine **its own earlier setting** y with r. The result y XOR r is x. B can retain that value after the detector delivers some entirely new bit. On *both*, A can now set zero and B the product of its retained value and its present bit.

Trace the dependency. Change x only. The first detector changes direction. With those particular sites B receives a different reading. A later *different* contact can deliver a fresh bit t by having t at both sites, regardless of where the detector points. B can use the retained difference with t. No direct report of x from A is required. The two parts have communicated through the physical consequences of their joint action. The site convention and the operation for undoing the contribution of y are substantial grants.

### Which sites suffice?

Let the admissible pairs of first returns be given independently of x and y. For one fixed y the two possible x values select opposite sites. B can recover x from y and r in every case **exactly when the two sets of possible returned values, left and right, are disjoint**. If disjoint, classify r by site and undo y. If some value is possible on both sides, choose a permitted pair giving that value at the selected site for each x. These may be different pairs. B receives the same thing. The claim assumes the classification and its use are available and x has both possibilities. A single fixed unknown orientation applying to several contacts is a different source of information.

Thus the guarantee that the sites are *different* does not suffice. Both 01 and 10 might be allowed. If 01 is assumed when the actual pair is 10, the earlier instruction and the inverse operation can work exactly as arranged and leave the opposite value of x. No defect in deduction is required. With no other separating contact, even a perfect subsequent calculation from that material cannot certify the orientation. A later independent means of determining it can change this.

Knowing x explicitly is not required for every joint act. But suppose the next *different* contact can bring either fresh t independently, followed by *both*, with no additional communication. When the first returns can coincide as seen by B, fix y and that return as above. Let the fresh pair be tt. A has no report of t. B has no distinction between the two x values. The four combinations of x and t give exactly the impossible four rows again. Under these conditions a single first contact with overlapping ranges is insufficient for guaranteed continuing use. This argument concerns the family of possible rules, including quite different encodings of x.

### With a restricted connection

Now admit arbitrary fresh pairs throughout, including 00 and 11. B may send one bit to A after the current reading arrives and before the joint commitment by spending a nonrenewable opportunity. There is one window per act. The only alternatives seen by A are the sent bit or, if supplied, an explicit indication that the window closed unused. No information goes the other way except through the chosen site's return to B. For every allowed instruction word beginning with *different* and containing up to K occurrences of *both*, exactly K such opportunities suffice and can be necessary. The worst case includes a first *different* followed by K consecutive *both* acts.

Use the two switches directly on *different*. On *both*, let B send its present bit, then set zero. A can set the product. Conversely consider successive fresh pairs with equal values at both sites. With fixed initial y and earlier returns, B has the same history for either x. Before each *both*, the preceding pair can give either fresh bit without giving A any information about it. Even if silence were a free discernible signal, remaining silent on both possible bits would require the impossible four settings. Choose a bit requiring expenditure. It is the same choice for either x because only B decides whether to send and it has no way of separating them on this history. Repeat, choosing the fresh value independently at each preceding pair. This constructs a word needing K transmissions. No claim is made about average use or efficiency.

One permitted transmission of x from A to B at the outset suffices for arbitrarily many such products with persistent memory. A return of the selected address to B on the first act can serve the same purpose. Spending a transmission in the other direction on the first *different* can reproduce the same first address and reading but lose a necessary later use.

The last comparison is about the difference made by a particular access. It provides no reason for Ada to care about these acts. The meanings, the interaction and the use of the new content are still our provisions. [A machine for checking the proposal](../agenda/one-machine-test.md).
