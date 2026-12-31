# When movement can agree

31 December 2026 · [Plain account](../reports/common-motion/README.md) · [Checks](../experiments/shared-motion/README.md) · [Original proposal](../agenda/common-motion/axes.md)

## Statement

Take a nonempty finite set of places in each of two pictures in ordinary Euclidean space. A place is a position at a particular time. Use a fixed list of 2k distinct, nonzero displacements of one length L in k opposite pairs. Call a pair an **axis**. Include every contact from an earlier place to a later one whose displacement is on the list. Preserve this full contact network for communication. Assume it is connected and has a complete movement, a collection of contacts using each place once. No position wraps round.

Ask for two bits under separate specifications.

1. At every place, could all the steps of one complete movement have the same displacement?
2. At every original contact st, must the step from s and the step into t have different displacements in every complete movement? If st is taken the two steps are a single step.

The recipient initially gets the contacts, time roles, a common bound K on the number of places per picture and a fixed grouping of the listed displacements. Equal reports on distinct contacts can be counted. Allow uniform synchronous local operations and storage depending on K and the fixed list. No angles, names of places, positions, chosen movement or distinguished contact are supplied. The convention for grouping directions is known. The [local permission result](one-number.md) applies with degree bound min(2k,K).

**For each specification separately, the grouping suffices on all such pictures exactly when no group mixes axes.** There are 2ᵏ sufficient partitions, ignoring the names of groups. The least number of groups is k. This is a classification over inputs of all finite sizes. An individual film may require less. A different grant, comparison of directions meeting at a place, can also suffice with two axes.

## Why merging two axes fails

Let d and f be directions of different axes giving the same report. Put the earlier places at 0 and 2d. Put later places at d and either 3d or 2d+f. The four places form a path in both cases. In the second case the possible fourth distance satisfies

    ‖2d+f‖² = 5L² + 4 d·f > L².

The outer steps alone give the movement. They agree exactly in the first picture. The middle contact compares those steps. The entire labelled network agrees between the two preparations. Under the path correspondence every subsequent local operation gets the same inputs in both. It cannot give the two required differences. Two earlier places suffice for the failure. With only one there is nothing to separate.

## Two properties of a complete movement

**The sum.** Every movement has the same total displacement, the sum of the later positions less the sum of the earlier ones. Suppose one movement of n steps uses d throughout. Project the fixed sum onto the unit vector along d. Its value nL can be attained only with all n projections at their maximum L. Thus every movement uses d throughout. Each origin has only one possible destination and there is only one movement. The observer can make this argument without supplying the sum to the recipient.

**The exchange.** Suppose one movement takes s to v=s+a and r to t=r−a, and st is an original contact of displacement c. Then v−r=−c. This second cross contact is present by symmetry and completeness. Exchanging the two steps for the cross contacts gives another movement. The axis of c differs from that of a. Otherwise two origins or two destinations would coincide.

## The whole

Call a step possible if at least one complete movement uses it. A common displacement implies that every possible step is on one axis, by the sum. Conversely, suppose all possible steps are on one axis. Contract the selected steps of any one movement. The original contacts keep the contracted network connected. Two selected steps joined by a contact cannot be opposite, since the exchange would give possible steps on a second axis. The directions agree throughout.

For this use alone, one may instead repeatedly take all the pairs forced by a place with just one remaining contact. Remove both ends of each such pair. These choices are compatible because a movement exists and must use each forced pair. A nonempty remainder of minimum degree at least two admits another movement. Contract the pairs of a movement and draw an arrow from each earlier end to the pair of any different available destination. Every vertex has an outgoing arrow. A directed cycle allows the destinations to be permuted along it. Therefore exhaustion characterises uniqueness. If exhausted, test the axes of the selected steps across the original network. If any place remains unpaired, a common displacement is impossible. Uniqueness alone is insufficient, as the bent path shows.

## The two ends of one contact

Find the sets S and T of possible axes at the two ends. **Different displacements are forced exactly when S and T have nothing in common.** In one direction this is immediate. For the other, if st is possible there is a movement using it, so agreement occurs. Suppose st is impossible. Two facts finish the proof.

* The two ends belong to separate components of possible steps. Fix one movement, contract its pairs and direct each contact from the pair of its origin to the pair of its destination. Each possible contact stays within a set of mutually reachable pairs. Indeed substituting another movement permutes the destinations, putting every new contact on a directed cycle. Conversely an arrow with a return path lies on a simple directed cycle, which permutes destinations to give a movement using that contact. This includes a loop for a step already used. An impossible arrow therefore goes between two such sets. No undirected path of possible contacts joins them.
* Consequently any two possible steps at these separate ends can occur together. Take movements realising the two choices and keep their restrictions on the corresponding components. Fill other components from the original movement. If the two choices have the same axis, they cannot be opposite. The exchange would make st possible. So they agree.

The separation argument works for every finite bipartite graph with a complete movement. It is equivalent here to [the weight argument](../agenda/common-motion/axes.md#at-a-contact-which-is-never-used). It uses a chosen movement for a proof only. The local calculation has no such input. At an impossible contact agreement is forced when S and T are the same singleton. If they intersect but are not the same singleton then both outcomes can occur. This extra classification is restricted to impossible contacts.

At each contact keep a separate copy of the two sets and compare them. For the whole answer each contact can signal failure unless both sets are the same singleton. Spread any failure over all original contacts for 2K rounds. With no failure, connectedness gives one common axis. The leaf procedure implements a second version using only its forced steps, including empty sets where it stopped early. At least one contact touches every site. So an unpaired site always produces a failure.

Each axis may keep its two signs together or apart independently. This proves the count. On a square grid even a common name for each axis can be dispensed with if the grant changes. At each end of st, express each possible step as straight relative to st or bent relative to it. The reference contact itself counts as straight. Both ends now use the same reference. There is only one other axis and hence the comparisons just given survive. With three axes two different steps can both be bent relative to one contact. The [cubic and triangular paths](../experiments/shared-motion/evidence/beyond.json) show that even identical angles at each meeting can conceal both required differences.

## Limits

A missing cross contact can invalidate the exchange. Disconnected pairs need not agree. On a ring, opposite translations need not be distinguishable by summing displacements. Two simultaneous destinations in one component need not have independent options. A square with opposite earlier corners has two nonuniform movements yet every original contact can be used. It has no fixed contact requiring a difference. None of these calculations assigns an enduring physical individual or supplies an actual boundary in one picture.
