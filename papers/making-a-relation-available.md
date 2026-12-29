# When can the result of a distinction be used again?

29 December 2026 · [Question](../agenda/act-on-the-result.md) · [The case of two-valued entries](what-a-pair-can-carry.md) · [General interpreter and its scope](a-machine-for-many-senses.md)

Suppose one part of Ada can proceed only where two marks agree. This places a restriction on what can happen. Can another part compare **the agreement or difference itself** with something else? Even a definite yes to this second question need not provide a particular letter meaning *same*.

There are several tests here. They answer different questions.

| Demand | What would be sufficient in a static description? |
| --- | --- |
| Insist on agreement | A permitted condition on the old pair |
| Have a specified letter for agreement and another for difference | A permitted joint condition on the pair and a third entry giving exactly that letter |
| Carry the result in some form without retaining further distinctions in the set of possible forms | A permitted comparison of two instances for sameness of result |
| Use a particular further rule | A way of realizing that rule, including the operations the reader needs |
| Establish that the result passed from one part to another before a later use | None of these static tests alone |

## What counts as a construction?

Fix finitely many nonempty finite types of entry, and a list of available restrictions on tuples of specified types. An entry can occur more than once. Require equality between wires of the same type, put conditions together by requiring them all, add internal places and hide them. A visible row is allowed when some internal filling works. The same construction has to serve every offered row. No complement of a condition, choice between constructions, test of failure, fresh word or setting of a constant is available unless it can be made from the parts. We allow a free unused entry. In logic this form of construction is called a *primitive positive definition*.

Restricting every place to two states and every part to at most two places is one special case. [It matters how many entries a part relates](what-a-pair-can-carry.md). Two incoming contacts and an outgoing result already give three.

## A test independent of the number of outlets

Let x be the complete old input tuple. Let f(x) be the result of interest, defined on all these tuples. The result is initially a way of describing the distinction under study. Its name need not occur in the apparatus. Ask whether a construction can connect x to some tuple c of further entries, with the following requirements.

1. Every x permits at least one c.
2. Inputs giving the same result permit **exactly the same set** of c's.
3. Inputs giving different results have disjoint sets.

Under these grants the sets of possible forms preserve exactly the intended distinction. Individual forms can vary. A particular rule choosing between them can carry additional information. Probabilities and correlations with another system are outside these three conditions.

**Such a construction exists if and only if the available parts can express the following relation on two copies of the old inputs.**

> E(x,y) holds exactly when f(x) and f(y) are the same result.

If a construction exists, apply it twice with separate hidden places but a common c. Hide c. The common filling exists just in case the results coincide. Conversely, if E is expressible, let the new outlets c have the same types as x and require E(x,c). Every member of the result class is allowed. A reader can compare c with y using E(c,y). Any permitted c will work. There is no need for a chosen representative.

A weaker demand also yields that test. Allow the old inputs to affect the forms in additional ways, but require a further permitted relation to accept a form c with a fresh y exactly when the results of the old x and the fresh y match, for **every** available form. Connect producer and reader and hide c. That expresses E. Hence a carrier satisfying the three conditions above could be specified even if the original carrier did not satisfy them.

In particular, any permitted use H(x,z) whose answers depend on x only through f can take c in place of x. Use exactly the same construction on c and z. Conversely a permitted reader working on every form gives a construction on x and z by hiding c. A reader which happens to work on one preferred representative need not satisfy this condition.

These arguments concern **ability under a given set of parts**. They do not show that an operation selected a representative, discarded the originals, or made the relation before the later use. The tuple c could have the same length as the original tuple. Even x itself is a permitted representative.

## A part can answer every actual call without being able to compare its ways of answering

Suppose a rule gives a single reply F(x,t) for every old x and later input t. Assume its full graph is available. Consider as the intended result the whole list of replies the device would give over all t. If every t can be fixed internally, we can compare two lists. For each possible t separately require the two graph instances to share a reply. Require these conditions together, then hide the replies. The list is finite. No comparison of the actual outputs need have been made before the later use.

What if the only way to have an input is to receive it? Take three letters a, b, c, with no pins for specific letters and only the following graph and equality available.

> The reply is c when the old input is a and the later input is c. Otherwise it is a.

The rows for b and c give identical lists. The row for a differs. Apply the substitution c → a throughout any permitted construction, leaving a and b as they were. Every instance of the graph is still satisfied, since the transformed later input is never c and every transformed reply is a. Equalities survive too. We can transform the hidden witnesses along with the visible entries. Therefore any expressible relation holding at the pair c,b must also hold at a,b. Sameness of the lists fails that condition. No construction of this kind gives it.

This part can give every required reply when the requisite input arrives. That achievement by itself leaves out a capacity for comparing what it would do across those circumstances. Supply the possibility of setting the later input to c and the graph at this one setting already separates the two types of list. **The capacity to receive a value and the capacity to set it can make different distinctions available.**

## Without a privileged word for agreement

Use two-valued entries with no fixed values. Give a part with four places that accepts an even number of high marks. Two old marks agree exactly when the other two agree. This is E for the result *same or different*. It can carry that result on a pair of entries. Either equal pair may stand for agreement and either unequal pair for difference.

It cannot supply a single letter whose value is fixed by agreement alone. Simultaneous inversion of every bit preserves the four-place relation and equality, including any hidden uses. It preserves the truth of agreement while reversing any one chosen bit. Hence a fixed bit for each answer is impossible. Supplying a reference bit changes this. Hold the third entry low and the last entry gives the difference bit. With a variable reference r a directed device could produce a second bit equal to r on agreement and to its opposite on difference. Both become available together. Neither alone specifies the result under both settings.

There is a general distinction here. Any transformation of the entry values which preserves all available parts also preserves every constructible relation. If it keeps the intended result fixed and moves every possible value of a named outlet, no deterministic code for that result alone can appear at that outlet. This obstruction need not apply to a *relation* between outlets.

## A surprising change with a third mark

Now allow q kinds of mark, q at least three, and give just the condition that two marks differ, with equality by wiring. No mark has a name in the apparatus.

**Every relation unchanged by a common renaming of all the marks can be specified.** The converse follows from the renaming argument. Here is a construction. It may use many extra places.

1. Express the condition “if x = y then z = x”. Take q−1 auxiliary places all mutually different and all different from z. Require the first also to differ from y and the rest from x. If x = y the places must avoid that mark, forcing z to be it. If x and y differ and z differs from x, put x first. If z = x differs from y, put a mark different from both first. In all allowed cases the other places can be filled. Call the condition I(x,y,z).
2. Express “if x = y then u = v”. Take a full list of q different marks p₀ through p₍q−1₎ with p₀ = x. Set a₀ = y. For i above zero require aᵢ to differ from y and from every pⱼ with j above zero other than i. For every i require I(u,pᵢ,wᵢ) and I(wᵢ,aᵢ,v). When x = y each aᵢ is pᵢ. At the index with u = pᵢ the first condition forces wᵢ = u, and the second forces v = u. If v = u take every wᵢ = u. When x and y differ, take aᵢ = x for i above zero and wᵢ = pᵢ throughout. Every u and v then works.
3. Two implications give E for equality of results of two comparisons. For any other relation unchanged by renaming, share one list of q mutually distinct marks across the whole construction. Express each forbidden row relative to that list. For a forbidden row of length n make a chain of n links. For each coordinate require equality of the two entries of its link if the actual value equals the specified list member, by step 2. Require the two ends of the chain to differ. Exactly the forbidden row fails. With even one mismatch we can place a change there. Use separate chains for all the forbidden rows. A different ordering of the list merely renames all the marks together. For zero places the empty condition and the impossible condition suffice.

Thus the very same description of a part, requiring its two entries to differ, has dramatically different possibilities according to the range admitted at each place. At two kinds even all possible pair conditions together could not express E for comparison results. Its three rows 0000, 0011, 0101 have majority 0001, which it forbids. At three kinds difference alone suffices. No fixed native mark meaning *agreement* follows at either size.

## A complete finite test

For a fixed finite vocabulary on finite types there is a general test for any specified target relation. This is the finite preservation theorem for primitive positive definitions, in the tradition of David Geiger, *Closed systems of functions and predicates*, Pacific Journal of Mathematics 27 (1968), 95–100. We spell out the version needed here, including its conventions about empty relations. This is an application of a general result from logic.

List the m allowed target rows, initially taking m positive. Form a column for each target position. For **every** vector of length m of the appropriate type, introduce a place of that type. Do this for each type. Use the same place for equal vectors of the same type.

* Whenever a basic condition holds across some such vectors in every row, impose it on the corresponding places. Include all such instances. The vocabulary and the lists are finite.
* Expose the places corresponding to the target columns. Repeated columns are wired to equal values. Hide the rest.
* The resulting construction includes every target row. For any row index, fill all places with the entry at that index in their vectors.

If no other visible row occurs, the construction gives exactly the requested relation. If an extra row occurs, a witnessing filling gives a rule for combining m values of each type into one value of that type. Read the value at the place named by the vector. These rules preserve every basic condition under simultaneous application, by construction. They preserve any further relation formed by the allowed means too. Just combine m complete fillings, including all hidden entries. Yet the rules take the m target rows to a row outside the target. That proves impossibility. In the literature these preserving operations are called *polymorphisms*.

For an empty target put one place per type and impose every basic condition on the corresponding places, using the same place at every occurrence of its type. If inconsistent, that is an impossible construction and can be joined to any free visible places. If consistent, taking its one value per type everywhere satisfies any assembly. Nothing empty is expressible. This assumes equality and any pins are included on the same terms as above. It does not silently grant a false condition.

The test can be very large. The vectors are **our** means of settling an existence question. No apparatus in these studies is credited with finding its construction by this test. It concerns the fixed parts before any actual intervention, including which constants, if any, may be used.

## What an operating machine still owes us

An input can be jointly constrained with another entry and have no forward effect under the permitted changes. Imposing an opposite value on an intact exact relation can simply make the arrangement impossible. For an actual delivery specify the production, where it can be interrupted or replaced, how the receiving operation runs without further help, and which side keeps access to the old entries. A computation made later from the originals and a report received earlier can survive every ordinary comparison of final results. Where direction is claimed, vary one side with its circumstances intact and check the reverse possibilities on the stated scope. See [Computational Semantics, I–IV](../sources/README.md#computational-semantics).

The available and unavailable constructions above are mathematical. They describe how features and relations could be combined under particular grants. None imports a question, a criticism of a rule or an explanation into an automatic operation.
