# What has to survive, and which parts have to communicate?

30 December 2026 · [Question](../agenda/candidate-basis.md) · [A construction from successive contacts](a-grouping-made-before-use.md) · [Proposed checks](../agenda/candidate-basis-test.md)

## The problem

Ada has three places for further readings. Suppose the first two must agree and the third can vary freely. Learning the first value changes what is possible at the second. Nothing about the value at the third follows. But suppose every place must also indicate a conflict. Then some influence from the first two must be able to reach the third.

Now require an even number of ones among the three values. No single reading changes what is possible elsewhere. Any two fix the third. What we would have to retain and what would have to travel depend on **which later contacts are allowed**.

There is one way to calculate both requirements. Take the combinations the recipient's provisions exclude. Cross out each that already contains a smaller excluded combination. Look at how many entries are left in each of the remaining combinations.

## Which job?

* There are n ≥ 1 named places, each with its own nonempty finite range of possible signals. A **preparation** leaves a nonempty collection R of permitted complete assignments, one value per place. Use the restrictions available to this recipient. An examiner might know more. R describes the job. The recipient need never list R.
* A **fragment** fixes particular values at some of the places, at most one per place. It fits if some assignment in R agrees at all these places. A **minimal exclusion** is a fragment that fails to fit although every proper part fits. It suffices to check the removals of one entry. There may be exclusions of different sizes. A signal unused at a place is a one-entry exclusion.
* From this preparation allow **any** further fragment p of at most b places, in any order, where 0 ≤ b ≤ n. An arrival pins one local value. No revocation, second pin at the same place, unseen end marker, or extra information from silence. A history may end at any prefix. These are model conditions, including the ability to tell the places apart.
* The required content at each place i is the set of values there **still possible jointly** with p. Write it Sᵢ(R,p). It is the set of v for which p together with i=v fits. A value different from an existing pin at i always fails. If p fails to fit, all these sets are empty.
* For the **compatible job**, require exact contents only when p fits. For the **conflict job**, require them for every p, including empty sets everywhere on a conflict. The budgets are upper bounds. No device receives a list of which pins will arrive.

A set can be held as several enabled effects. No recipient has to ask a question, report a belief, choose a best assignment or recognize the externally actual one. These jobs are exacting. A device that only has to turn left in some cases may need substantially less.

## 1. Exactly which earlier differences must survive?

Compare preparations on the same places and ranges. After preparation, turn off every source except the new pins. Count the *whole* accessible state, including any altered connections, surviving displays and undelivered messages. For now allow a single reader of all of it, arbitrary finite capacity and no charge for recomputation. Fix one device across preparations and continuations. Its permanent instructions cannot change secretly with the preparation.

**Two preparations can leave the same state for this job if and only if they agree on which fragments of at most b+1 entries fit.** Equivalently they have exactly the same minimal exclusions through size b+1. The result holds for either job. Sizes above n are immaterial.

**Enough.** A fragment fails exactly when it contains some minimal exclusion. Start with an impossible fragment and delete entries while it is still impossible. This must stop. For a proposed value v at i check the pin at i, then check p enlarged by i=v. There are at most b+1 entries to test. The retained exclusions therefore determine every required answer. Keep the new pins as they arrive. This prescription works across all preparations with the same retained list.

**Necessary.** Suppose two lists differ in what fits through that size. Take a smallest fragment on which they disagree. The empty fragment fits both, so remove one entry i=v. What remains fits **both** preparations and uses at most b pins. Present exactly those pins in the same order to each. Value v at i must remain possible in just one. Even a recipient promised compatible inputs has to distinguish the two preparations. With the same complete state and no further source of difference, this is impossible.

Consequently the number of distinct such lists across an admitted family is exactly the least number of distinguishable states required **at the end of preparation** in the unrestricted single-reader account. An index into the lists suffices. This counts neither the workspace to construct it nor the copies and routes required in a distributed realization. The argument does not say the device stores a list. For b=0 only the separate sets matter. For b ≥ n−1 the distinction between every two different R must survive. A full surviving assignment still need not record how it was obtained.

**A precaution about discarding early.** This is a boundary after which the *only* changes are the specified pins. During preparation, two records which look alike for the current budget can react differently to the next restriction. Even and odd parity on three bits agree on every pair. Restrict the third bit to zero and they require respectively agreement and difference on the other two. Dropping the distinction before that restriction would lose a later use. See also [withdrawal of a contribution](what-a-later-sense-can-use.md).

## 2. Exactly where is a route required?

Now fix R. Give each place a separate recipient and prescribe a finite directed network. A path can go through relays. A local operation and storage can be as large as necessary. Give the sites the necessary fixed restrictions in advance. An arriving pin is initially available only at its own site. A path is the only means of influence between sites. No reach through the environment, delivery scheduler, back pressure, shared store, common display or opportunity to observe the passage of time. All of those, if present, would have to be included.

Each contact is handled locally in finite work. Allow reliable delivery with arbitrary finite delays, no blocking, sufficient storage and fair processing. After the last external pin, the contents must eventually be right and stay right for every allowed schedule. Earlier contents can change. There is no duty to certify completion. The preparation itself can supply the initial contents. A device can be built for this R and b once, before the pins. This question concerns **possible implementation**, not actual use of a path in a particular device.

Draw an undirected link between two different places when they occur together in a minimal exclusion of size at most b+1.

**Compatible job.** Exactly the following condition suffices and is necessary. Each linked pair can reach one another in both directions. Equivalently, each connected group of links is contained in a region of the actual network whose sites are all mutually reachable. A link need not be a direct wire.

**Necessity.** Let an exclusion contain i=v and j=w. Present its other entries. Then v is possible at i. Now also present j=w. The enlarged input still fits by minimality and uses at most b pins, but v at i is impossible. With no path from j to i the local events at i and all its possible informants can be kept identical in both histories. In particular a fair delivery schedule there can be repeated in both, interleaving the remaining work independently. They cannot settle differently. Exchange i and j to force the reverse path.

**Sufficiency.** Forward pins along directed edges with their origin, remembering which origins have already been seen. Each site sends a given origin at most once on each outgoing edge. Under the delivery assumptions every reachable site gets it and only finitely many sends occur. In a compatible case a proposed unpinned i=v can fail only through an exclusion containing i=v. Every other entry of that exclusion has a path to i. Block v as soon as all those other entries have arrived. Handle a pin at i directly. This leaves exactly the required contents once the information arrives.

**Conflict job.** Keep all the preceding requirements. In addition **each place occurring in a minimal exclusion of size at most b must be able to reach every place**. Self-reach needs no wire.

For necessity compare that exclusion with the same fragment missing the chosen entry. One history is incompatible and the other compatible. At every place a nonempty set must become empty. For sufficiency use the same delivery. Every complete exclusion that can occur among the actual pins becomes detectable at every site. In its presence block all values. On the remaining inputs the compatible construction applies.

The cutoffs differ by one. An extra proposed value is available for testing what *might* hold locally. A conflict of the received pins must already be present without that addition.

## 3. Consequences and limits

**A first possible influence.** For a pair of places take the size of a smallest minimal exclusion containing both and subtract one. This is the least budget at which adding a pin at one place can eliminate a possibility at the other while both histories fit. The construction in the necessity proof attains it. Conversely any such disappearance gives a failing fragment by adding the lost value to the new pins. Every minimal exclusion in it must contain both that value and the newly arrived pin, since deleting either leaves a fitting fragment. With no such exclusion this kind of influence is impossible. A route through a third site can still be needed to carry other information.

**Independence of whole groups.** When b ≥ n−1 all minimal exclusions are visible for the compatible job. A complete assignment is permitted precisely when it avoids each of them. Each exclusion lies within one connected group. Combining any one permitted local arrangement per group therefore always works. Conversely any partition allowing every combination of its separate projections must keep each minimal exclusion in one part. If split, every piece of the exclusion fits separately and the pieces could be combined, a contradiction. This gives the unique finest partition allowing unrestricted combination. At a smaller budget the link groups need not describe independent full assignments. Parity with one later pin is a counterexample.

**Before the preparation is known.** If the same physical network must cover several preparations, take the union of the path requirements. It is necessary to meet each one. It suffices when the sites can be initialized with their relevant restrictions and can all use the same delivery rule. This makes no claim that those initializations can be achieved on the given network. A machine may realize only a few of those possibilities on any one occasion.

**Where this reasoning stops.** A single output at one site, joint control of a shutter, trusted synchronized batches, only complete reports allowed, uncertain origins, extra senses, or approximate contents can change the answer. If output must be irrevocable before any evidence of completion, an arbitrarily delayed pin that changes it defeats that requirement. Co-located places may communicate internally. Unknown laws leave a different collection of permitted assignments. If a contact itself can change the law, or a later instruction can withdraw a separately named contribution, the list at the stated boundary need no longer suffice. The [earlier result about changing the division of labour](where-a-reading-has-to-remain.md) asks about all achievable effects through a specified joint action, a different obligation.

These are statements about distinctions and access, conditional on the job. The minimal exclusions are one description by an investigator. One can construct a working recipient [by a very different route](a-grouping-made-before-use.md).
