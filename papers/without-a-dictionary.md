# What can a third sense change about the relation between two others?

29 December 2026 · [Question and priority](../agenda/without-shared-names.md) · [When a new use can begin](../reports/many-senses/earlier.md)

## A word, a movement and a calculation

Ada has three physical places A, B, C. Applying a certain movement at A takes her to B. Only this one movement has been observed.

An utterance says that applying the movement to *Dax* leaves *Dax* where it was. Suppose that this statement is accurate and that Dax names one of these places. It cannot name A. It could name B or C.

Now let a calculation have three entries of its own p, q, r. We have **no dictionary** between these letters and the three places. We supply one thing of considerable importance. In the ordinary cases the movement, the utterance and the calculation describe the **same function up to renaming**. Each entry has one successor, possibly itself. The choice of names in each part is unrestricted. No observation has paired entries of different parts.

| Results of two calculations | Consequence for the remaining entry | Physical place of Dax |
| --- | --- | --- |
| p gives q and r gives q | The only possible fixed entry is q | B |
| p gives r and r gives p | The only possible fixed entry is again q | C |

In the first row, every change ends at the fixed entry. A changed to B. In the second, the two changing entries exchange places, so neither is the fixed entry. A and B are those two entries. C remains. Both cases can happen. In the first physical completion, B stays and C goes to B. In the second, B goes to A and C stays.

The calculator has not provided an observation of the named thing. It has changed the possible ways the other two observations can be connected, through a supplied restriction. Even the statement that some fixed entry exists came from another part.

Three places are least for this change with just one total function, bijective names, unrestricted renamings and observations of arrows. With two places an identity or exchange permits both matches whenever compatible. Only the remaining shape, a constant function, can force a particular match. Any observed arrow then identifies its unique destination in its own presentation. If a presentation has no observed arrow every assignment remains possible in it. Thus two different calculations cannot give two different unique destinations for fixed physical and word observations on two places.

## Precisely which provision did the work?

There can be any finite number of presentations, that is, systems of local entries and observations. They need not all be available at once. Take a finite family of possible common structures. A structure can have several sorts of place, relations and operations. It need not be a spatial world. Count two structures as the same **type** when the entries can be renamed by bijections in their own sorts while preserving exactly the designated relations and operations. Use one representative of each type T.

For each presentation i let Eᵢ(T) be its possible placements in that representative. These include all constraints from its local records, its admissible mappings, and any stipulated facts about what a local entry can mean. In the example a placement is a bijection sending each observed arrow to an actual arrow. Unknown arrows make no restriction. A missing observation is not an observed absence. A placement can also include local hidden facts needed to realize the records.

We require two things.

* Renaming the common structure carries admissible placements to admissible placements. In particular a common symmetry that changes no designated relation preserves admissibility. All extra shared markings must be included.
* At fixed T **every combination** of admissible local placements is allowed. There are no additional cross-pair restrictions or correlations. Any factor common to two views has to be represented in T if we are to apply this result.

An old link means that two local entries have the same image. A demand Q may concern one or several links at once or their absence. It must not depend on an arbitrary choice of names for T. A possible witness to Q consists of a common type and one placement of each presentation which meet all its conditions together.

## The exact effect of adding a presentation

For each demand Q on the old links keep the set S(Q) of types with at least one such witness. Keep S(true) for mere consistency. Let U consist of the types in which the new presentation has a placement.

> The revised set for Q is exactly the intersection of S(Q) with U.

Every new witness restricts to an old witness in that intersection. In the other direction take any old witness there and add any admissible new placement in its type. This is permitted by the second assumption. It retains all of Q. This proves the result, including its extension to several added presentations by repeated intersection.

Consequences follow without choosing a mechanism.

* A compatible extra presentation cannot remove some old placements **within** a surviving common type. It can remove entire types. If the common type is already fixed, even an elaborate additional observation with these independence conditions cannot settle a previously ambiguous old link. It may supply an actual way of performing an operation. It may be indispensable to a particular mechanism. These are separate effects.
* A complete copy on one side that already fixes the common type is sufficient for this obstruction. In particular matching three complete copies is a poor test of the hoped-for change. The [earlier question](../agenda/without-shared-names.md#decision-after-f00b1ad) records this correction.
* Possibility of a particular destination is preserved exactly when at least one of its supporting types survives. An intended unique destination is forced if it stays possible and every rival loses its last support. Require a destination to exist in every world for this last expression, or include absence as a rival. If nothing survives, report conflict separately. No consequence about a physical destination follows from an empty set of cases.
* Two added presentations can matter only together. At the level of possible types, let a rival be supported by T and V. One addition permits T, a second permits V, and both permit a third type supporting the desired answer. Each alone leaves a rival possible. Together they remove it. They need not send information to one another.
* For k additional presentations it is possible to require **all k**. Take k+1 types distinguished by a common value taking k+1 possibilities. For type zero the old link is forced, for each other type its alternative is possible. Each new view excludes just one nonzero value. To realize this using entries, take two commonly distinguished roles L and R. An old presentation has local entries for both in known order. A second has an entry attached to the role dictated by the common value, L at zero and R otherwise. A new view registers only that a particular nonzero value is absent. This is a construction with supplied common roles, illustrating the general intersection claim.

If a new presentation actually shares an anchor with an old one, or its orientation must follow the other one's orientation, the extension step can fail. For two entries with no distinguishing feature, two arbitrary correspondences can send an entry to either destination. An observation that fixes both to the same external mark can settle the link without changing the type of the two-entry structure. In this use the claimed independence was false. Include the mark and its role, or retain joint placements explicitly.

## How a particular connection can be made

How could a recipient reach the same conclusion without having been given a list of cross-presentation pairs? One procedure for finite data works as follows.

Mark a local entry of interest as the distinguished position. For each possible completion, write the structure in all orders of its places with that position distinguished. Treat descriptions differing only by renaming as a single record. A fixed convention for comparing finite strings suffices to give each class a common spelling. Such a record describes a *role in a structure*. An automorphism here means a permutation preserving all the relations and operations. Two positions in the same complete structure have exactly the same record when such a permutation carries one to the other.

Two entries of different presentations can stand for the same place if and only if their possible distinguished records overlap on a type which also permits every remaining presentation.

* A common placement would furnish the same distinguished record on both sides.
* Given such a record, the two chosen placements in a representative have positions related by an automorphism. Compose one placement with that automorphism in the appropriate direction. The positions now coincide. The other presentations can be independently placed.

To require several coincidences together, distinguish the corresponding **ordered tuple** of positions together, allowing repeats. For several views a safe general method is to retain the possible placement of each whole tuple in the same representative. Check the constraints on those placements jointly. Independent choices of a position for each entry need not belong to any single placement.

For a complete pair of presentations, once one exact match is known all others arise by following it with a symmetry of the destination. Its image for a particular entry is forced precisely when all those symmetries fix that image. This needs **all** isomorphisms to be admissible and no independently distinguished pairing. A unique correspondence here concerns roles in the stipulated organization. Two distinct objects, even two distinct mechanisms, can occupy just that role.

## What needs to survive for a further use?

Consider first future demands only on the **old** links after new, otherwise independent presentations arrive. Assume **the same isolating tests and demands are available after every history under comparison**. In particular allow an incompatible delivery and require the procedure to register the resulting conflict. If a new complete presentation can isolate each type, the list of S(Q) for all allowed demands is exactly the information that needs to survive, up to recoding and assuming an unrestricted reader.

Sufficiency follows from intersection. For necessity, if two old records differ on a type for some Q, give a complete presentation of just that type. The answers to possibility of Q now differ. Include consistency and keep a conflict different from an ordinary negative where required. If the only permitted new contacts cannot isolate every type, retain just enough to distinguish the allowed intersections. An outside procedure with these sets is not an actual recipient.

When future demands can use **new names too**, keep this common-test assumption and take for each type all simultaneous placements of the old named entries, identifying two placements if a single symmetry of T carries the entire first list to the second. Ignore local hidden facts once they can affect no later demand. This information suffices because a simultaneous symmetry carries every later placement along with it. It is also necessary if a future complete presentation can name all positions, isolate the type and ask whether a proposed matching of the whole old list to those positions is possible together. Just ask for the list on which two histories differ. The possible changes of the complete presentation are exactly the common symmetries, hence this checks precisely its class. Less access, alterations to the old records or dependence on private hidden facts change the problem.

### What if a future contact is always trustworthy?

A promise about future evidence can itself supply information. Take two places with only identity and exchange admitted as common functions. A physical report P → P fixes the first type. A report P → Q fixes the second. Take an empty name table. Both types allow every permutation, hence the same possible name-to-place matches. If only a truthful complete further copy can ever arrive, it reveals which type we had. Keeping the two different sets of types is unnecessary for matching in this example. An incompatible copy was the very test the necessity proof needed.

For exact answers under restricted futures an unrestricted reader can merge two old records when their required answers agree on every common admitted input. A group can be merged when this holds for every pair, provided the future input space is specified separately and a single exact answer is required. This need not partition the records into disjoint equivalence classes. See [What must survive](what-must-survive.md#2-what-does-it-cost-to-forget) for the general rule and its qualification when more than one answer is acceptable.

### Why even all smaller groups can be inadequate

Take n presentations of n places with one specially marked place, n at least three. Each reports a local place which lacks the mark. Consider a proposed way of matching all the places across the presentations. In one history the reported negatives under this matching cover every place. In another they repeat a place and leave one free.

On any proper subset of presentations **every** coherent matching is possible in both histories. There are fewer reports than places. Choose any still available place for the mark, and let omitted views align their negative elsewhere. But the full proposed matching fails in the first history and works in the second. Even the full collections of possible alignments on each proper subset lose a fact needed for the whole. Keeping the local observations for a fresh calculation could retain it.

This example is compatible with the earlier fixed-type result. Adding an independent presentation cannot change the possible links **among old presentations** in a known type. The final demand now involves the added presentation itself.

## Three senses of “a new relation”

1. **A newly established instance.** A previously open correspondence can become forced under supplied general rules. It can become usable when a recipient forms and uses a binding that was absent.
2. **A new operation available to a part.** A local address book can be written, connected or extended. A word alone can now direct a contact which the same part could not direct earlier. An interpreter with the ability to write tables already possessed a more general capability.
3. **An enlarged class of constructions.** If the admitted class already includes arbitrary finite combinations of its own operations, constructing one of those combinations cannot enlarge that class. Substitute its construction wherever it is used. A change of primitive operations, accessible data, state space, permitted wiring or procedure for constructing combinations can change what is attainable relative to an earlier restriction. State which change is in question.

On a bounded finite comparison a collection of fixed local tables with enough memory can reproduce each participant's permitted finite histories and their continuation, including reactions to the specified local edits. For a deterministic receiver, store its local history and use the next row prescribed for that history, preserving its actual access. For a finite record of internal edits, keep the corresponding accessible internal state and expose the same edit sites. This is no proof that an actual receiver was such a table, or that the table has the same organization outside those comparisons. A claim about **which route this machine used** requires inspecting that route. A separate claim of an open-ended construction has to be supported by a rule applying beyond the tested finite list.

The [earlier argument about availability](making-a-relation-available.md) and [the copy result](what-a-pair-can-carry.md) explain why having a necessary distinction somewhere is insufficient. In the account above the operations to enumerate, join and store have been granted. Where they come from is a further question.
