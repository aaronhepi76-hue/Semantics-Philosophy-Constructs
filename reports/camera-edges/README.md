# Could the light have stayed?

30 December 2026 · [Change the six readings yourself](Six-squares.html) · [Plain text](Six-squares.txt) · [Proofs and limits](../../papers/how-many-readings-can-first-matter.md) · [Reproduce the comparisons](../../experiments/open-camera/README.md)

**The upper-right square stays bright in both films. In one film an earlier light in that square could still be there. In the other, every light there had to move away.** A different light took its place. What changed in the first picture was the bottom left.

```text
   First A      First B      Next in both
     ● ●          ● ●             · ●
     · ●          · ●             ● ·
     · ●          ● ●             · ·
```

First specify the world. Each light stays still or takes one step to any of its eight neighbours. A film uses at most two movements in all. Rest counts as one. Any number of lights can move together and several lights can coincide. A light cannot simply disappear. It can go beyond the camera. A new one can enter from outside. No edge of the camera joins the opposite edge.

The last paragraph is our contribution. Change it and the conclusion can change without altering a single picture.

## 1. Why does the bottom left matter?

Suppose a light stayed at the upper right. Rest takes one of the two available movements. At most one other movement is available to everyone else.

In A we can use **right**. The upper left goes to the upper right, joining the one that stayed. The two lower lights on the right leave the picture. A new light enters from the left into the middle row. That accounts for every reading.

In B one more earlier light needs somewhere to go. It is at the bottom left. It cannot stay because that place goes dark. It cannot move right because the bottom right also goes dark. So rest and right together fail. Could another direction work with rest?

| Second movement | Which earlier light would have nowhere to go in B? |
| --- | --- |
| Up-left, down-left or down | Middle right |
| Up or left | Bottom right |
| Up-right or right | Bottom left |
| Down-right | Top left |

For example, from the middle right a downward step ends at the bottom right. Both are now dark. Rest with down would strand the earlier light. The same check rules out each row. The two pictures in B are possible. Let lights on the right leave to the right and those on the left leave down-left. A light can enter diagonally from above the right edge to supply the upper right, and one from the left to supply the middle left.

This is a statement about replacement. It does not give a unique direction of departure. A contribution at the upper right in B could move down-left within the frame or could leave the field of view.

## 2. Which readings actually make the difference?

[Try it here](Six-squares.html). Make just one of the four dark readings unmeasured. An earlier light can now stay at the upper right in both films. Repeat with any of the other three. The outcome is the same. Hide just the two new bright readings and keep the four dark ones. The difference survives. In B the earlier light has to leave, although now we do not know whether anything replaces it.

Every site in the next view can be dark, bright or unmeasured. The 729 resulting patterns are all physically possible for both earlier images. Exactly **six** give different lists of possible destinations for an upper-right contribution. Those six have all four specified dark sites, the upper right either bright or unmeasured, and any reading or none at the middle left. The result still holds if we name the destinations outside the picture individually.

Our receiver prepared for the later readings without knowing which would arrive. An independent calculation constructed every set of paths touching either picture that was consistent with the first image. Under the nine allowed movements with at most two in a film it found 272,185 such histories in A and 817,801 in B, counting each set once. The lists agreed with the receiver on every pattern. We counted paths that can affect the comparison. Extra lights whose complete paths stay outside are immaterial.

**The third movement control.** Let a third movement be permitted while keeping the visible images fixed. A stationary light in B is possible again. Use the account for A and let the extra bottom light leave down-left. In fact the upper-right destinations now agree on all 729 patterns. In a two-column camera left and right motions already allow every old light to leave and every required new light to enter. A third motion can take the mark anywhere its own endpoints permit. Removing the requirement that the earlier bottom light continue can also restore the stationary path on the displayed film.

Changing the camera law has a different effect. If we know there are no entrants, neither film permits rest at the marked site on these complete pictures. If we prohibit departures too, both films become impossible. [Controls on the same pictures](../../experiments/open-camera/evidence/same_film.json). Try **Allow a third movement** in the [reader](Six-squares.html).

## 3. What does the receiver make before a new reading arrives?

For each allowed pair of movements consider an earlier lit site. What could supply it? There may be a path for either movement or for both. A dark observation anywhere along a path rules it out. If the path will be outside the next picture it might still have supplied an earlier light. No pattern of darkness **inside** the next picture could exclude it.

The receiver forms a list of places where a new light is possible. Separately, for every earlier light it works out whether one of its suppliers will have to land inside the next picture. If so, at least one of their landing places must light. This can give a requirement at a single square or a requirement that a pair of squares cannot both be dark. The list can change before anything needs to be sent. It also keeps the routes through the chosen earlier site. It does this calculation for each movement case separately.

Now turn on a fresh independent signal at that site's input. We call it a **mark**. It has a value but carries no information about which way a light went. The receiver sends the value to every destination still possible for such a contribution. Sending to two places means each remains possible. It does not tell us that one particular light went to both.

In the viewer you are choosing later observations and reading the consequences. The receiver need have no question of its own. We designed this test to see what consequences were already available in an automatic arrangement.

## 4. Does the boundary actually do anything?

We need to pull apart three statements.

* Two equally bright neighbours could not have shared a movement.
* A receiver computed that separation and also used different routes.
* The separation itself controlled the route.

The first two do not entail the third. We made two receivers whose answers on the following trials agree and for which the third statement has different answers.

Take a different pair of films. This time a light keeps the same movement over several exposures. Here is the centre of the middle picture. Each letter stands for a lit square. The other lights are shown with dots and the empty squares with dashes.

```text
   – – ● – –
   ● a q ● –
   – ● p h –
   – – ● ● ●
   – – – ● ●
```

The first view lacks q in both. It also lacks h in A. The third view is the middle picture with a new light z immediately to the right of h. Surround this scene with measured darkness in a larger rectangle. None of these central lights needs to enter or leave. The [exact coordinates](../../agenda/camera-edges/theory.md) specify the whole film.

For both films the possible movements at a and q are identical, even as pairs.

| At a | At q |
| --- | --- |
| Stay | Right |
| Right | Right |
| Stay | Up |

In a fourth view, z now reads dark. In the alternative with rest and right, how could h have been lit in the **third** view? It could have received a rightward contribution from p in the middle. But that would now be at z, which is dark. Or a contribution could have stayed at h. That needs h to have been lit in the first view.

In A this removes the whole alternative with rightward motion. Only staying at a and moving up at q remain possible. They cannot share a movement. In B either alternative is still possible, including both moving right. A signal from q can still travel along that second route. A separate check of the histories establishes that all the claimed routes can really occur. [Independent path sets](../../experiments/open-camera/evidence/crossing_reference.json)

We then made two different changes inside the machines.

1. Change just the stored requirement that the case with rightward motion needs z lit. Under the later dark reading, both the shared-movement signal and the rightward permission reverse. Restoring the requirement restores both results. A machine recalculating from the pictures ignores the changed copy. A different film where we keep h lit in the first view and remove p from the third also forces z in that case. Simply remembering the first h would miss it.
2. Change the shared-movement signal itself, leaving the earlier requirement, remaining cases, incoming sample and marked paths unchanged. One receiver still sends the mark to precisely the same places. Its permission for a rightward route and its calculation of possible sharing had a common cause. In the other we deliberately wired the shared-movement signal to the rightward gate. There the rightward delivery changes and returns on restoration. Here shared movement is possible exactly when the rightward route is possible. The only shared movement on these trials is right. Whenever q can move right, the third light at q also requires a rightward contribution from a, since the earlier q was dark. The alteration can produce a route no legal history permits.

The agreement is specific to these films. Light only a and q in three successive pictures with z dark on the fourth. Both can stay. Neither can move right in this movie. The specially wired circuit now sends a mark right even without an intervention. The [counterexample](../../experiments/open-camera/evidence/reader_control.json) rules out using that particular connection as a general rule.

This distinction matters when attributing perception. We can establish what the signal does in a particular machine even when its unaltered behaviour cannot tell the two machines apart. It does not follow that a working recipient has to compute an explicit boundary first.

## 5. Can an observation far away change that division?

Keep B with z dark. Now keep two places along the far left edge lit in the first three pictures and one new light just above them in the third picture. The extra light can be supplied from below if upward motion is permitted. It can also have entered from outside if rightward motion is permitted. Both accounts work.

Give one more reading immediately to the right of the new light in the fourth picture. In the rightward account the entrant has to go there. In the upward account nothing can supply a light there. Brightness permits a shared movement at a,q. Darkness requires a division. The possible direction at q changes between right and up. A single dark measurement of the rightward entrant's earlier position, just outside the original view, can instead remove the rightward account in advance.

We can move this cluster arbitrarily far to the left. It still works because **the two-motion limit applies to the entire scene**. Within a surviving case a new dark reading can only remove paths that cross it. A positive report can coexist with every other surviving contribution. If the marked paths miss the distant reading, the only remaining route for influence is a change of viable case. Give the two parts independent motion allowances, or permit all three movements together, and the influence disappears in this test. An incidental entry or departure leaving both cases untouched also makes no difference.

This differs from [the earlier distant effect](../count-together/README.md), where one contribution could not occupy two places in a matching. Here paths can coincide without any such restriction. We supplied the common limit. The calculation does not establish how an agent would discover it, or why distant parts of a real scene ought to share it.

## 6. Two different limits

**How many readings can it take to reveal a difference?** Consider an arrangement that retains just the combined answers it could have given on every smaller test. We now have an exact bound for the class of positive, overlapping paths used here.

For any fixed destination, consider each case in which the mark could originally reach it. Count the velocities permitted by each such case. Add the counts. Whenever some later pattern rules the destination out, a subset of the pattern with at most that many readings already rules it out. In the worst examples this cannot be improved. To see why, one earlier light has at most one possible supplier per velocity in a case. Killing all of those possibilities is enough to destroy that case. Several cases may need to be removed before a route closes. [Full argument including the other ways a case can fail](../../papers/how-many-readings-can-first-matter.md).

For the six squares we can restrict the camera to just four pairs of movements without changing which readings distinguish the films. Two pairs permit staying. The bound for that route is two plus two, and the difference first appears at four. With all nine movements it still appears at four, earlier than the general upper bound for that broader grant.

**How much must the receiver remember?** This is a different question. We made another two-column camera, with any number of rows whose earlier left light can vary. In this construction every possible single later reading gives the same responses across all those films. Even the records of which future sites can and must light, and which paths can carry the mark, agree within each movement case. Two dark readings in any chosen row make one particular route available exactly when the earlier left light there was absent. All films can continue. As long as that row can be chosen after preparation and the earlier images can no longer be consulted, m independently variable rows require at least m bits of distinction somewhere in the machine. Those m bits also suffice here. We tested all 256 starts for eight rows and have a proof for any number.

In the opposite direction, for any number of later contacts required in the family of [larger constructions](../../papers/how-many-readings-can-first-matter.md), there can be only two different complete responses across all the earlier pictures. One bit suffices. This construction uses a larger rectangle, specifically chosen groups of velocities and motions big enough to leave it in one step. We made the examples to separate two quantities. We have no frequency estimate in ordinary films.

The earlier [cyclic camera](../video/README.md) supplied a shortcut. With enough complete pictures, within a fixed pair of velocities we could reconstruct two-contact requirements from the individual possibilities and necessities. This does not hold for an arbitrary finite viewing window. It can fail even when every path stays within the field for the whole comparison and the number of previous pictures can be made arbitrarily large. The [contained line example](../../papers/how-many-readings-can-first-matter.md) uses a wider field as the number of pictures grows.

## 7. What can we call understanding here?

There is a difference between a site continuing to be bright and a light continuing to be there. Under the specified conditions, a machine can use the way earlier observations constrain one another to treat those differently. That is a candidate primitive for understanding a film.

**Sensing** here supplies a bounded reading or none. **Observing** includes the automatic comparison between a possible contribution and the next place it could reach. **Perceiving**, in the proposed functional account, includes keeping contributions organised across comparisons so that an observation can change what is available for a different use. Two machines can perform that organisation differently while agreeing on every unaltered comparison in a given experiment. None of these terms supplies a criticism, an explanation, or a justification to Ada.

The designer gave the camera positions and exposure times, the possible movements, the rule about their coexistence, the marked site and the operations. The receiver computed and used particular surviving requirements and routes from the observed film. The later interpreter described possible replacement, sharing and separation. This is a new experimental receiver. The [four-site arrangement and the evolving groups](../ada-parts/README.md) have yet to be shown to make these distinctions.

Can we give the receiver a film in which both candidate destinations stay bright, and a reading somewhere else settles a **unique** direction? Could the same film allow both directions if the camera covered less? Those are sharper demands than ruling out rest. [Next question](../../agenda/camera-edges/width-question.md).
