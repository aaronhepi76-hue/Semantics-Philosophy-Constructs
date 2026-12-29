# Could the old reading be kept in the wrong part?

29 December 2026 · [One specified act](../papers/acting-together.md) · [What can be used next?](../papers/continuing-access.md) · [Replacing the machinery](../papers/a-machine-for-many-senses.md)

## Reason for asking

The interpreter can implement many different families of communicating parts. This does not tell us when **one replacement** can be made now without losing a later capability. Keeping everything somewhere may fail. Requiring the whole earlier arrangement to be copied would prejudge what matters.

Consider just two switches. They act on a shutter which opens to the right when they differ. The earlier bit x is kept at the first switch. In a replacement it is kept at the second instead. Each can realise every direction depending only on x. Now let a fresh bit y reach the first switch only. In the original construction the first switch can use x and y together. In the replacement there is a joint direction it can no longer obtain, as shown by the four settings in [the earlier argument](../papers/acting-together.md#the-difference-in-one-example).

**When does a change in what is kept, or in which parts can act together, preserve every available later use for a given physical rule combining their acts?** Is access to each original reading in the corresponding place ever a necessary consequence of preserving those uses? Nothing in this question asks the machine to invent a use.

## Hold the following fixed

* A nonempty finite collection of possible pasts. Both constructions have the same pasts. A module's old record is a specified function of the past and includes everything from then that is jointly available to it. Records can be correlated. The replacement is fixed before the use is specified.
* A nonempty finite set of sites. Each has a finite nonempty set of settings and a place for a fresh signal. A module has joint access to all the fresh signals of its sites and sets those sites together. The old modules partition the sites. A replacement may repartition them. There is one commitment, with no further exchange of information. Any permitted dependence on outside timing or storage must already be included.
* The same deterministic rule combines the settings into one effect in both constructions. For each site, at least one variation of just its setting can change the effect in some combination. Examine the importance of this assumption.
* First allow at each site independently a private signal with as many values as that site's settings **plus one**. The signals are independent of the old records in the sense that every combination is admitted with each past. A symbol does not set a site by itself. Check whether this range is actually needed, and what changes when signals are poorer.
* An available later use is a function from all the pasts and fresh inputs to the effect, implementable by some fixed family of local tables. Each table may use exactly its own old record and fresh signals. All such local tables are allowed. **For each** original use the replacement must permit **some** family obtaining that same effect for every past and fresh input. Different uses may employ different families. The effect alone is to be preserved. No agreement on hidden settings or local records is demanded. Compare inclusion of abilities with equality of abilities.

## What would make this unnecessary?

We already have a finite test for any specified use and a sufficient construction by local imitation. If the dependence on place follows immediately from those results, record that implication. If an alternative division of labour works, state the smallest conditions under which it does. In particular keep a physical rule that can itself compute something from the two settings among the rivals.

An exact result on paper ends this comparison. Do not infer that the actual instrument can generate the required independent inputs, that the later tables are present or that an automatic subject already criticises its own organisation. The practical task still waiting is to put the existing machines and their scope in one accessible form.
