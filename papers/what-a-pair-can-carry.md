# What can be carried by fitting pairs together?

29 December 2026 · [Question and motivation](../agenda/act-on-the-result.md) · [General test for finite sets of parts](making-a-relation-available.md)

Ada can preserve an answer to a comparison in a very ordinary way. Keep both things compared and let the next process repeat the comparison. When can she keep the one distinction **without having to preserve both original distinctions**?

Here is a case in which every exact arrangement has to give the later process both originals, however many additional parts we put in. One change to the available kinds of state makes that conclusion false.

## What the parts can do

Take any finite number of entries, each low or high, written 0 and 1. A part can impose any restriction on one or two entries. It might require the values to be equal, to differ, or to avoid just the combination 11. Use as many parts, copies, wires and internal entries as desired. Require all the conditions at once. An outside combination is possible if some filling of the hidden entries satisfies them. The pattern of connections is fixed. Distinguish a condition on two entries from an operation taking two inputs **and producing a third entry**. The latter has three places.

The n old inputs x are independently variable. For every x at least one filling exists. Some entries form the carrier. Write C(x) for all the complete forms it can have on input x. No other old information reaches the future use. A reader must work for **every** permitted form. Allow that reader any rule we like at first. This gives a stronger impossibility if even that reader cannot do the job.

An input is essential to an answer if changing just that input can change the answer somewhere. An answer can be a whole list of responses to later uses. A copy can be inverted, provided the inversion is fixed. The arrangement describes joint possibilities. We have yet to say how anything was produced.

## The result

**An answer is recoverable in every case if and only if every essential input is copied at some fixed position of the carrier, possibly inverted.** For k essential inputs there must be at least k binary positions and at least 2 to the power k different attainable forms. Both bounds are attained by copying those inputs.

For agreement or difference, a single bit would suffice for an unrestricted **producer**. Both inputs are essential. Under the stated construction every exact carrier must already contain both of them, each on a fixed wire. Even if it carries other things as well, no two of the four old pairs can share a complete form. The conclusion persists for any visible relation preserving the operation in the proof below.

### Proof

Take three possible complete arrangements. In every position put the value that occurs at least twice. In two specified positions, at least one of the three original rows agrees with both majorities. Two sets of at least two members of a three-member set must intersect. So **every** one-place or two-place restriction is still obeyed. Do this with full fillings before hiding anything. Consequently the visible rows, including inputs and carrier together, also survive taking majorities.

Choose a form u for the all-low input and a form v for the all-high input, with as few differing positions as possible. This is a step in a proof. No part of the apparatus minimizes anything.

1. **Every position where u and v differ is forced at both extremes.** Take u, v and any other form w at the all-low input. Their majority is possible at the all-low input. Where u and v agree, it agrees with them. Where they differ, it takes w's value. If it moved even one position towards v we would have had a closer pair. Hence it equals u. The same reasoning applies to the all-high input.
2. **Every such position is a copy.** Look at all inputs that permit 0 there. With any two of them we can take any mixture of their coordinates. Use that mixture as the third input, with any form it permits. The majority has precisely that input and still has 0 there. Thus the inputs permitting 0 fill a box, with some coordinates fixed and all others free. To see this, start with one input and replace coordinates one at a time from inputs permitting the desired values. The same holds for 1. Both boxes are proper by step 1. A proper box contains at most half the inputs. Together they cover **all** inputs, so each is a half, fixing just one coordinate. They must fix the same coordinate oppositely, since halves fixing different coordinates overlap.
3. **There is a common way of filling the rest.** For each x take u, v and any form at x. The majority preserves x. It puts the same constant value in every position where u and v agree. All remaining positions are the copies from step 2. These choices work simultaneously.

Two inputs agreeing on the copied entries therefore permit a common form. They cannot require different answers from a reader with no other access. In particular an essential coordinate cannot have been omitted. Conversely the copies suffice, since changing any sequence of inessential coordinates leaves the answer unchanged. This proves the result.

### How much has really been shown?

Only the possible arrangements have been used. There need be no operation choosing the common filling. If a new rule chooses among the permitted forms, the actual possibilities may be narrower. An entirely free spare bit could be set by such a rule to the desired answer. The choice would then be doing the work.

* A **determinate** single output can only be a constant or a possibly inverted input. The construction in step 3 must be its actual value. For example 000, 011 and 101 are valid input-input-result triples for difference. Their majority 001 is invalid. No hidden Boolean entries can repair that.
* Even a many-valued answer and a later selection are covered. Put all the required results in a list, one for each independent late selection. Use the essential inputs of the whole list. If all n pairs may be selected separately, their n difference bits require 2n distinct binary positions under these grants.
* **Other entries can vary.** Copy x and y and permit another entry t to be high only when x is high. There can be two legal values for t. It is not forced to be a copy or a constant.
* Independence matters. Under the restrictions x ≤ t ≤ y the old inputs 10 are excluded. The carrier t is forced low for 00 and high for 11, yet copies neither x nor y on all allowed rows. If the only allowed old pairs are 00 and 11, agreement is constant. A claimed report on that test tells us very little.
* No sensor of failure, extra time signal, direction of flow, choice of a successful filling by an observer or switching of the conditions according to hidden inputs is granted by the static description.

## A consequence for a working reader

Let the carrier be fixed before a new instruction. Permit a reader to fetch one binary entry at a time. The next address may depend on the instruction and everything it has already fetched. The reader can otherwise calculate freely and knows the layout. No other address, timing, missing letter, control setting or physical effect carries information about the old inputs. It must serve every attainable form.

**For any exact use the least number of fetches sufficient in the worst case equals the corresponding number of input inspections if the raw entries were freely addressable.** This assumes an exact use is possible from the carrier at all. To go from the raw procedure to the carrier, use the copies of the essential inputs. Fix any unneeded inputs in the raw procedure. Conversely use the common filling from step 3 to simulate a carrier reader on the raw entries. A request for a constant costs no inspection. Any other requested entry needs at most its one raw input. This argument even allows earlier fetches to affect later addresses. The bound describes what can be done before access closes.

For example, after a selection of one pair, either of its two bits by itself leaves the difference open. Two inspections suffice. No arrangement of this kind lets one inspection do the same job. A device that uses the first old bit to address either the second bit or its inverse has already consulted the first bit.

With the [earlier permission to leave several replies open](what-must-survive.md#2-what-does-it-cost-to-forget), replace the list of exact answers by the following condition. For each fixed setting of the copied inputs, and for each fresh use, all old histories permitting that use must have some acceptable reply in common. Necessity follows from the common form. Sufficiency follows by reading the copies. The sender is still required to admit the entire input cube. Empty intersections can first occur for three or more histories.

## Can earlier experience switch a rule?

Here is a further deduction about this restriction. The earlier histories h need **not** be independent bits. They may be any admitted set of binary tuples. After each such history let all assignments of a new input x be admissible. Keep the same restrictions throughout. Suppose the result is one determined bit for every admitted combination, with all allowed fillings counted. Take majority of three complete witnesses whenever the resulting input is admitted.

**Either the bit depends only on the history, or it is the same fixed copy or inversion of a fresh input after every history.** It cannot switch which fresh input to use.

At each fixed history the preceding proof applies to x. If there is a nonconstant case at h, take two inputs whose values differ on the coordinate copied there. Their replies are opposite. For any other admitted history k and any new input w take a third row at k,w. The majority is at history h, and on the copied coordinate it has w's value. Its result must be the third row's reply. Hence at k,w the same copy or inversion must apply. If no case is nonconstant, only the history can matter.

For example, requiring the first entry on one old experience and the second on another already exceeds these parts. A real switch changes the permitted construction, its ports or its state law. This statement does not forbid a process with binary storage from changing a rule. It identifies an operation hidden by saying only that the storage was binary. It is a deduction about the combined relation of old conditions, new entries and outputs. If a prior act selects a new installation outside that relation, include that act before applying the argument.

## Changing one assumption

Drop the requirement that every hidden place be binary. Keep **only restrictions on pairs or single places**. We can say exactly how much is needed for the two-input difference.

An internal binary place can always be removed. For given neighbouring values, each link allows a subset of its two values. Combine the restrictions on each link, including restrictions on the internal place itself. A common value exists exactly when each allowed set is nonempty and every two intersect. Failure means both possible values have been excluded. One empty set or two sets already witness that. These are new one-place and two-place conditions on the neighbours, even if a neighbour has many values. For an isolated place check its allowed set directly. Absorb a failure as an impossible condition. Thus all internal binary places can be removed.

Now allow **one** hidden place with three states. After those removals each state permits a box of visible entries, subject to the same remaining visible pair restrictions. Every two-position projection of the desired triples 000, 011, 101, 110 is full. No visible restrictions can help. A box containing two distinct triples permits at least one change of a single bit, which violates the required relation. At most three valid triples can be covered. Four are needed.

**Two places with three states suffice.** Name the states idle, low and high. Have two such places, numbered 0 and 1. At place i use three pair restrictions, one with each of x, y and the answer d.

* The place is active exactly if x = i.
* While active it has the value y. Idle is compatible with either y.
* While active place 0 requires d to have its value and place 1 requires the opposite. Idle is compatible with either d.

Exactly one place is active. Every input has a unique filling. For 00 and 11 the result d is 0. For 01 and 10 it is 1. No test for the absence of an event is implied. Idle is a distinct available state. A single four-state place naming the pair also works. Its links to the old inputs and the outcome supply the whole correspondence.

### What if the outlet can have many forms?

One hidden three-state place still cannot bring even two old pairs under one common form while permitting exact recovery of difference by an unrestricted reader. Keep a binary carrier of arbitrary width. Remove other hidden binary places as before.

Suppose 00 and 11 share form c. At that form every direct link between an old bit and a carrier bit allows either old value. Both old bits vary independently, so the direct link between them is full. Let a and b be the hidden witnesses. They must be different. Otherwise we could also combine 01 with c. Neither witness can occur for an unequal pair, even with a different form. If one did, its links to the old bits would allow that unequal pair with c.

So 01 and 10 must use the remaining state h. Call their forms p and q. Take the bitwise majority r of c, p and q. Combine these three rows, using first 00 and then 11 as the old pair with c. In both cases keep h. Each binary link survives by majority. Each link to h survives because the majority bit occurred with h at least once. We have obtained both 00 and 11 with the very same r and h. We can then combine 01 with r and h, a contradiction. Inverting one old bit excludes a shared form for 01 and 10 as well.

Apply this separately to any number of independent pairs by hiding the other old bits. A single hidden three-state place cannot allow even one loss of a raw distinction if every pair's status has to be individually recoverable. More generally, if the required answer is the parity of any number of independent bits, two different inputs with the same parity differ at a positive even number of places. Fix their common entries. Split their differing places into two odd-sized sets, wiring each set to its own freely variable bit or its inverse to obtain the two old rows at 00 and 11. The required parity is now the difference of those two bits or its reverse. A shared form would give the same contradiction. This argument concerns retaining the old distinctions. It does not put them on particular wires once a third state is available.

### Supplying a different capability

A place with three states is already enough to express the output that is high just when both inputs are high. The states permit the respective boxes (0, either, 0), (1, 0, 0) and (1, 1, 1). Each box needs only links from that place to the three bits. Together with inversion this can be repeated to express any finite Boolean truth table. For a finite visible alphabet one can use pair links to bits for the individual value tests. Form each allowed row by requiring all its tests, combine the rows by OR, and require the answer to be high. OR follows by inverting both inputs and the answer of AND. Empty and full tables can be imposed directly. There is no restriction here on the number of auxiliary places.

Another way to keep **all** entries binary is to add the three-place graph of bit difference as an available part. Even AND can then be made. Require z ≤ x and z ≤ y. Take the two difference bits between x and z and between y and z. Forbid them both being 1. If either input is 0, z must be 0 and those differences cannot both be 1. If both inputs are 1, z must be 1. Again all finite Boolean relations follow. A single added kind of component changes what the whole repertoire can express.

## Static and directed versions

These are existence and impossibility arguments about **whole sets of possible fillings**. A three-state specification gives no process that fills it. A process that reads one bit and then changes the way it reads another has at least an old state, an arrival and a next state in its transition law. Calling each arrival binary does not place that process under the two-place restriction. Nor is a distinction about an operation the same as a difference detectable by the investigator in its effects.

The preservation of Boolean pair conditions by majority is a standard fact about Boolean constraint relations, often called *bijunctive*. The proof above includes the steps needed here, including the common filling and its consequence for later access. For the general preservation argument and the distinction between a relation and its representation see [Making a relation available](making-a-relation-available.md).
