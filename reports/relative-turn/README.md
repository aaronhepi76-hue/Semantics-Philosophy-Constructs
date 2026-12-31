# Does it matter which directions look alike?

31 December 2026 · [Try the arrangements](Directions.html) · [Proof for every size](../../papers/one-direction-bit.md) · [Two smaller procedures](../../papers/a-turn-without-a-name.md) · [Checks and limitations](../../experiments/directions/README.md)

**Yes.** Consider two senses. Each can make just one distinction at each contact.

* The first reports whether a step goes horizontally or vertically.
* The second reports whether a step goes right or down, as opposed to left or up.

In a finite connected arrangement of the kind we have been studying, the second lets Ada recover the whole pattern of which places touch which. The first can leave her unable to distinguish being on a short loop from being on a loop twice as long. She can remain unable even after receiving everything the other places can report to her, for as long as we please.

There is a second surprise. When the second sense leaves two places indistinguishable, **the whole arrangement of contacts and supplied signals can be rearranged to exchange their roles**. We can prove this for any size. It means we can distinguish a failure of a procedure to notice something from a distinction absent from the supplied relationships themselves.

## What exactly has she received?

Two pictures. Every earlier light moved to an adjacent position in the later picture. Up, down, left or right, one step. Each later position was filled once. No new light appeared. At least one complete movement is possible. We study one connected group at a time.

Ada receives the occupied places, which are earlier and later, and a contact wherever an earlier place is a possible neighbour of a later one. The contact exists even if other lights would prevent its use. She can count repeated reports and keep and relay the results. We supply a common size bound, storage, time and the operations. Which way a step points is always measured from the earlier to the later place. The way each sense groups directions is fixed across all contacts.

I have supplied a great deal. In particular, the neighbours are already connected. At issue is how much of a whole arrangement can become available **at each place** through these contacts. A drawing shown to us, with all the places visible together, would give away the very thing we are investigating. Ada has no such view.

## Start with just four places

Put two earlier lights in opposite corners of a square. The two remaining corners are their possible destinations. There are only two movements. Both lights can move horizontally, or both can move vertically.

Take the earlier light at the top left. Right and down give it the same report from the second sense. The earlier light at the bottom right gets the other report twice, for left and up. Each of the two destinations receives one of each.

1. Ada can recover the arrangement. Two earlier places of different kinds each reach both of two later places.
2. She can work out what movements are possible. Either earlier light can reach either later place, but both cannot fill the same one.
3. She still cannot tell the two destinations apart. Exchanging them preserves every fact in the arrangement she receives.

Now suppose we require a new pulse to pass along the contacts of just **one** complete movement. The pulse is the same everywhere. Using identical rules, the top-left light would have to pass it to both destinations or to neither. Either result violates the requirement.

Make one contact distinctive. No movement has been added or removed. Now the two destinations can be told apart. The recipient we built can transmit along one of the two movements. The mark itself says nothing about which movement occurred.

This is why I would separate recovering a set of possibilities, making one of them effective and finding out what actually happened.

## Why this odd grouping of directions?

Imagine numbering the diagonals of the grid. A step to the right or down always reaches the next diagonal. A step to the left or up always reaches the previous one. Ada has been given the change in this number, although we never gave her the number.

Suppose two places have received identical reports through sufficiently many exchanges. Every walk available from one can be matched from the other with the same sequence of increases and decreases. The greatest net increase available to either must be the same. Since both can reach a highest diagonal in the same connected arrangement, **they must have started on the same diagonal**.

Now imagine lining up, from left to right, all the places that still look alike. Imagine doing the same for another group that touches them. Steps between two neighbouring diagonals cannot cross over one another. This is the crucial restriction.

Suppose each of two places in one group reaches two places in the next and each of the latter reaches back to just one. There must be four in the next group. The leftmost of the original pair must reach the first two, and the other must reach the last two. A different pairing would cross. Ada need never learn which is physically leftmost to reconstruct that relationship.

There is an apparent gap here. The counts tell us that there are twice as many in one group. How does she tell two and four from four and eight? If every group could be divided into two equal halves, the same order would keep contacts in the first halves separate from contacts in the second halves. There would be two disconnected groups. We started with one. This rules out an extra common multiplier. The [proof](../../papers/one-direction-bit.md) covers all the counts together.

On the square grid the numbers of places still alike turn out to be one, two, four, eight or further powers of two. The possible connections have a particularly restricted form. We can rearrange places within their groups in concert so that any one of the alike places takes any other's place, preserving every contact and every signal. It may take several other exchanges at once. A symmetry of those contacts need not be a symmetry of the photograph.

The apparatus that recovers the connections builds a table at each place. For one particular use we also have two ways of doing without that table.

## Which movements can occur together?

On three loops there are eight complete movements. On each loop every other step must be used. Either alternating set will do. We joined the loops so that they can still communicate, but the joining steps at the loops cannot be used in a complete movement.

In A we marked one step on each short loop. In B we marked two on the same long loop. In both cases either mark can be used. Both can be used together and both can be left out.

Can just one be used?

| Arrangement | Neither | Exactly one | Both |
| --- | ---: | ---: | ---: |
| A, on separate loops | 2 | 4 | 2 |
| B, on one loop | 4 | 0 | 4 |

In B the two marks are an even number of steps apart. Whenever a movement uses one it has to use the other. In A there is no such dependency.

We made all four marked steps point **south**. The two films use the same occupied positions and the same earlier and later roles. With the horizontal-versus-vertical sense, at each place in one arrangement there is a corresponding place in the other with the same initial relations. Every incoming report can be matched with one of the same kind. This remains true if we tell each place which of its contacts continue straight through and which meet at an angle. By repetition, each exchange of reports preserves the agreement. Even though the two answers differ, no common result formed this way can differ between A and B.

We can make a straight run around each mark as long as we please. A fixed inspection distance around the marks cannot settle the matter in general.

### What the second sense actually did

The device first worked out which steps are possible individually, as in [the preceding investigation](../without-a-start/README.md). It temporarily left both marked steps out of the comparisons that followed. The places at their earlier ends received reports from what remained.

The two contacts marked south began with identical signals. Including their surroundings in the comparison first separated the earlier ends after one, three and five successive refinements in the three examples. Each refinement can involve many transmissions. The two ends differed in **both** A and B. That difference alone could not be the answer.

It did let Ada keep the marks apart for a further calculation. Temporarily leave one out and see whether the other is still possible. Then do it the other way round. Each was still possible in A. Neither was still possible in B. For two disjoint marks each of which can be used or omitted, we also proved that if the reports remain alike long enough, a movement with just one **must** exist.

In the 76-place example we suppressed the common registration of the difference, preserving the reports themselves. A still passed the later pulse. B, which normally blocked it, now passed it too. Restoring the calculation restored the block.

**Correction.** I initially said that example established an effect from elsewhere. But the other contact at each marked source already gave a different sign. A rule using just the signs at those sources reproduced the effect. The example shows that the comparison was used. It leaves the need for distant reports unanswered.

### Changing only a distant contribution

We tried again with 140 and 268 places. In the larger arrangement the two marked sources agree even on the other contacts touching them. For four successive contacts the reports can be matched. The first differing contacts are at the bends beyond them. A rule using only the immediately incident signs now fails on B.

We kept the original movement problem, permissions and communication wires intact. At the bends we withheld the contributions of two contacts to the comparison alone. Every endpoint of a changed contact is at least four steps from either source in this example.

| Which contributions were withheld? | Can the sources be told apart? | Later pulse in A | Later pulse in B |
| --- | --- | --- | --- |
| Neither | Yes | Passes | Blocked |
| First only | Yes | Passes | Blocked |
| Second only | Yes | Passes | Blocked |
| Both | No | Passes | Passes |
| Restored | Yes | Passes | Blocked |

It matters whether a contribution arrives, but does its content matter? We left every contact available to the comparison. Giving one of the first differing contacts the other one's sign delayed the distinction by one refinement. The answer survived. Making the whole sequence of differing signs on one path agree with the other eliminated the distinction. B then let the pulse pass. Exchanging the two sequences instead reversed the order of the tests and preserved the correct final result.

Here the copy cannot be a genuine second picture. Follow the two paths from the earlier marked sources in the 268-place case B. One ends 17 diagonals higher, the other 15 lower. The two marks taken backwards each subtract one. So the net change round the loop is zero, as it must be. Copying either sequence of direction reports onto the other gives a net change of 32 or −32. The test isolates dependence on the content of distant reports inside this construction. It does not show two real films could differ that way, or that all the changed contacts were individually necessary.

Each site receives the same collection of records for assigning ranks. That alone cannot give different ranks to equal records. The apparatus uses the **final** source ranks. The first stage at which they differ is our reading of the saved sequence. It gives neither a time of first receipt nor a special detector in the apparatus. [Plan and correction](../../agenda/relative-turn/farther.md) · [All six films](../../experiments/directions/evidence/remote.json)

### What if she can only distinguish left and right at a turn?

We gave another recipient no heading at all. It can tell whether a contact continues to the left of an arriving signal, straight ahead or to the right. The sense of turning is consistent across places.

On a second drawing we placed the marks as before. We sent a signal both ways from each mark. Each follows the boundary of a region in the remaining network. It stops after entering a marked step twice more. It cannot recognise a return to its own start.

On both arrangements every signal takes exactly 32 steps. But in one case each goes round a short loop twice. In the other each goes round the long loop once.

Count a left turn as plus one and a right turn as minus one. Four quarter turns take you all the way round once. Add the turns with their signs, counting from zero again after eight. The first arrangement finishes on zero and the second on four. This still works when the boundary has many bends in both directions. [The full rule](../../papers/a-turn-without-a-name.md) also covers branching, variable steps which meet, compulsory steps and impossible steps.

We changed the accumulated turns alone partway through. A single change in B was enough to let the final pulse pass. In A the reverse change had to be made on **all four** travelling signals to prevent it. One surviving signal sufficed. Correcting the changes before arrival restored the old result.

We used values actually reached at corresponding stages on different loops. They did not occur on the same wire in A and B. A second check on the very same wire used a reversed convention throughout the apparatus. Those are different interventions.

## What this suggests about perception

Topology helps because two locally similar contacts can belong to one circuit or two, and this can restrict what happens together. Geometry also matters. One operation depends on the order of unit steps between diagonals. Another depends on how a circuit turns in the plane. Neither fact is contained in a list of unlabelled neighbours alone.

A useful distinction for a sense seems to be **which differences it preserves for further combination**. How many signals it can emit leaves that question open. In the example we can say exactly which combination is lost, why repeated exchanges cannot restore it under a particular rule of access, and what new distinction suffices.

I would still keep this short of attributing the perception of a moving object. We supplied the contacts, timing, markings, constraints and every operation. Different parts of the apparatus formed different things before the later pulse. One formed the full pattern of contacts. Others used a difference between two reports or the accumulated turns to govern the pulse. We compared them afterwards with all complete movements. These are different constructions. The reader who works out why their calculations succeed is doing a further kind of work.

## What was checked

The arguments concern every size under the stated assumptions. The trials looked for failures, including cases outside those assumptions.

* We classified every fixed grouping of the four headings. Nine of fifteen suffice for the three purposes in the [argument](../../papers/one-direction-bit.md). The remaining six admit counterexamples. I misdescribed one of the steps in the first north-only drawing. It points east. All marked steps still had low signals. We then moved the marks and verified a second version with all four pointing north.
* The reconstruction check compared 2,255,383 labelled contacts across 158,793 survey inputs, including configurations without a complete movement. The 56 worked configurations additionally used local broadcasts and independently reconstructed the contacts at every place. A square retained two indistinguishable places. Two disconnected copies returned the information of just one copy per place.
* On 4,626 small legal placements, 553,264 pairs of marks were examined. In 220,588 cases both and neither were possible. Of those, 192,824 also allowed just one. The turn operation agreed with complete enumeration under both common conventions. Reversing the convention at just two corners of a square produced a false signal. The separate comparison of source reports used individually permitted steps supplied by the examiner in this large check. The worked examples ran the local calculations too.
* On the same 4,626 unmarked placements, 2,380 admitted no transmission along just one movement with the diagonal signal. With separate reports for up, down and horizontal the number was 23. Both senses suffice to recover incidence. They preserve different labels on it. In a six-place example merely reversing the order in which kinds were listed changed the route selected. We changed the retained pairing alone and the later effect changed with it. Nothing about the outside motion had changed.
* These totals refer to a chosen finite family, counting different orientations. They are not estimates of the frequency of any effect in the world. The [replay guide](../../experiments/directions/README.md) distinguishes the literal runs from the shortcuts used to check larger sets.

## Where I would go next

Suppose we can recover every contact and have yet to identify which light went where. Could Ada nevertheless register that **all the lights moved together in one direction**? That is a different use of the same sensory arrangement. If we change which headings look alike, the answer about that use might change in the opposite direction.

Even agreement in direction would leave another distinction to be made. Two separate things can move together. Conversely, different parts of one turning thing can move differently. Before treating a change of movement as an object boundary I would want to know precisely which of those possibilities still fit the two pictures.
