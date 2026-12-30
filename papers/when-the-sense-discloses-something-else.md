# When the sense discloses something else

30 December 2026 · [A candidate basis](a-basis-for-local-operations.md) · [When a contact fixes a displayed value](which-parts-have-to-communicate.md)

The earlier calculation allowed the next contact to supply exactly the sort of value whose possibilities a place had to show. A sense need not be built that way. A numerical reply can affect a movement without naming a place. What becomes of the argument?

## A direction of influence survives

For now keep the earlier delivery conditions. Fix one preparation, finite places and a finite list of possible contacts. The contacts can be of different kinds. A contact first arrives at one specified place. Several kinds can arrive there. Grant that the content of interest depends on the **set** received so far. Every subcollection of an allowed collection must itself be allowed, and **every ordering of each such collection must be admitted**. The outcome depends on the set, but the recipient could also notice the order. This includes a single optional contact, a bound on their number and mutually exclusive readings at a given inlet. It excludes compulsory batches which cannot be interrupted. Repeated indistinguishable arrivals whose number matters or order-sensitive activities need a further construction.

Each contact rules out some of the original possibilities under a given law. Intersect these restrictions to find the possibilities left by a collection. For each target place take any specified finite set of effects, with each effect enabled exactly if at least one remaining possibility allows it. There need be no contact that corresponds to the effect. Demand exact enabled sets after deliveries settle. Either require every allowed collection, or promise only compatible collections. In the promised case restrict the following argument to that smaller family. It too contains all subcollections of each member.

For a target effect, consider each **smallest in the sense of inclusion** collection of contacts which rules it out. In other words, it is disabled and removing any member would leave it enabled. The empty collection may already disable it.

**Every contributing contact in every such collection must have a path from its place of arrival to the target. Those paths suffice.**

* For necessity, drop one contact from the collection. Both cases are admitted for the job. The target effect changes. Without a path the target and its informants can have exactly the same local events in both.
* For sufficiency, relay each received fact once per edge. Mark a fact by its origin **and which contact occurred**. In the single-pin device the origin alone suffices. Here two distinct reports x and y from one place could be needed together. Discarding the second as a duplicate of the first could lose an indispensable fact. At a target disable an effect on completing any one of its listed collections. An effect disabled in the required answer has at least one such collection among the actual contacts. All its members will arrive by the assumed paths. An enabled effect cannot complete such a collection since additional restrictions can only take possibilities away. An empty collection needs no delivery.

**Why order is a real proviso.** Allow just these histories, including all their prefixes and all subsets as sets, with x and y at the target and z elsewhere. The histories are empty, x, y, z, xy, zx, zy and zyx. Each contact removes one of three enabling possibilities. A fourth possibility with no such effect always remains. Only the triple disables the effect. Yet the target can recognize the triple from local y followed by x. It never needs to receive z. The order constraint itself has given the target the difference. Requiring every order, as in the pin result, prevents this example. More generally the deletion argument needs matching local histories away from the omitted contact's routes.

The lists can be installed by a designer from the permitted possibilities. An automatic device can use a detector per collection and a shared enable bit. Alternatively it can retain possibilities and remove them as signals arrive. No claim of cheap construction or invention of the lists follows.

The paths can now be directional even on ordinary, compatible inputs. A number reader can send a bit to a shutter, while no contact at the shutter can change an effect at the number reader. If another module can move a shutter in a way the first can sense, that is another path.

When the effects are the possible values and **every place** can also receive a pin there, a minimal compatible collection that disables a previously possible value at an unpinned place becomes an exclusion when we add that value. This is the source of the extra entry in the [b+1 result](which-parts-have-to-communicate.md). Pinning a place to a different value needs only local access. Symmetry in the earlier result came from being able to exchange which entry was a proposed value and which was an actual input.

## The memory count need not survive

Consider a display of possible values 0 and 1. A later sense has just one possible positive report, e. It can stay silent. There is no obligation to display whether e could occur. Suppose only compatible reports are promised. Construct three earlier preparations with the following allowed pairs of value and eligibility for e. A report can arrive only in an eligible case.

| Preparation | Permitted pairs | Initial display | After e |
| --- | --- | --- | --- |
| A | (0, yes), (1, no) | 0 and 1 | 0 |
| B | (0, no), (1, no) | 0 and 1 | No obligation |
| C | (0, no), (1, yes) | 0 and 1 | 1 |

A and B may share a record. So may B and C. A and C cannot. It would be a mistake to join all three because one can pass from A to C through a succession of harmless pairwise mergers. Two states suffice, and there are two different ways to give B one of them. Require an empty display on an impossible assertion of e and all three states become necessary.

For a finite family and one unrestricted reader the [earlier test of common continuations](what-must-survive.md) still applies. Join two preparations by an edge whenever a continuation admitted for both requires different results. Assign a state to each preparation so that adjacent ones have different states. Any such assignment works at this boundary if the reader can store subsequent contacts and compute freely. For each state and input choose the demanded result from any represented preparation admitting it. All such demands agree. Conversely a shared state at the ends of an edge cannot work. This is the familiar graph colouring problem. It concerns possible encodings. No recipient needs to solve it.

In the full pin setting and in the [restricted one-pin light example](../agenda/basis-lights.md), different accessible profiles always have a **common** separating continuation. There we can simply count profiles. It would be circular to assume that every sense supplies its eligibility as one more visible distinction just to recover that convenience.

This is a deduction. The three preparations are a counterexample to extending a counting shortcut. They were not an experiment with an extra sense.
