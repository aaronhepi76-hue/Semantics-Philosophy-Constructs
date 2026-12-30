# What must travel with a moving light?

30 December 2026 · [Explanation in pictures](../reports/video/README.md) · [Proposals](../agenda/video/question.md) · [Small replays](../experiments/video/README.md) · [Complete comparison of a proposed memory](../experiments/video-grid/README.md)

## Abstract

A receiver may have to keep track of both the possible continuations of a path and what an earlier reading would lose if the path ceased to be possible. Under a positive superposition rule, each earlier light imposes a requirement on its possible suppliers. A single later sample can be treated with two sets per velocity case and the paths eligible for the operation in progress. On certain finite grids these sets also suffice for arbitrarily many simultaneous samples in the next image. The combined answers to every individual sample can fail for just two. We give a precise condition on the intervening observations, counterexamples on relaxing it, and a separate bound on how quickly a new contact can matter at another location. Each claim is relative to stated sensing and delivery arrangements.

## 1. A division which can be used

Consider any linearly ordered collection of rows with a specified family of possible fixed divisions into bands. At transition t let S(i,t) contain all allowed shifts of row i. Suppose an allowable shift is wholly determined by the observed pair of rows, all rows in a band must share it, the simultaneous choices of different bands are independent, and there are no constraints between successive shifts besides the observed intermediate picture and the fixed division.

**Proposition 1.** A division remains possible exactly when, at every transition, the intersection of the shift sets over each of its bands is nonempty.

Any realisation supplies a member of each intersection. Conversely choose such a member for every band and transition. Each chosen step sends the earlier row to one allowed by the later reading, with the same intermediate picture used on both sides. Concatenation realises the division. The last picture and the surviving divisions suffice to determine which current transitions are available. They need not suffice to recover earlier amounts, which can be carried separately.

The [three-row experiment](../experiments/video/evidence/bands.json) fixes a brightness bound, fixed cuts and shifts of one site. It uses different surviving divisions on identical final picture pairs. A new cut on each transition adds possibilities. In one four-view case the second-view site B1 reaches B3 by either two right or two left moves. Permitting fresh cuts also admits B1 as a destination. This tests the fixed-division grant specifically.

## 2. A common motion without a known owner

Drop the rows. Take a finite product of cyclic groups of positions G, a set V of specified velocities, a fixed camera and a finite list of complete binary images I(t). A permitted history is a superposition of arbitrary sets of bright paths with at most k distinct constant velocities from V. A bright place can have several occupants. A dark place has none. There is no occlusion, illumination change or camera motion. A source location x at reference time r with velocity v gives the path x+(t−r)v.

For each velocity take the maximal set of reference locations whose paths meet only observed lights. For a candidate velocity set H of size at most k, translate the corresponding sets back through all observations. This H can account for the movie if and only if their union covers every observed light. When counting exact supports additionally require each represented velocity to have at least one path. When considering permissions only, empty components can be dropped. Blank movies have the empty history. This convention is important when comparing the [support census](../agenda/video/survey.md) with the [receiver](../experiments/video/evidence/neighbor.py) which can use either component of a permitted pair.

The proof uses monotonicity of positive union. Deleting paths cannot fill a missing light. All the maximal paths may be present together. In particular, an arbitrary family of **positive** path requests is feasible exactly when one viable H contains all those paths. A path forbidden by a dark sample cannot be part of the request.

For a lit site x let L(x) be its location-labelled set of possible velocities over viable H. For a collection of lit sites a common velocity is possible exactly when their L sets intersect. If a velocity is possible at each, choose one viable H containing that velocity. Its entire maximal set of paths at that velocity is available. A stronger requirement specifying different velocities at different positions must be checked in a **single** viable H.

**Proposition 2.** If common movement is excluded, at most |V| lit sites suffice to demonstrate the exclusion. The bound is sharp for k≥2 and two or more distinct cyclic displacements.

Choose a site excluding each velocity. To realise the bound start with every site except h lit, followed by a full picture. Any two distinct displacements cover the whole picture from the first. At the later site h+v the only missing possibility is v. The sites h+V therefore fail together and every proper subset can share a displacement. For three possibilities every pair can have a common motion without the three being able to do so together. This is about a single common velocity, not general joint satisfiability.

For a compatible movie, the full map of the L(x), including their positions at r and the known exposure offsets, reproduces the whole movie. Its union of x+(t−r)v over x and v in L(x) gives I(t). Every path listed there meets a light at t. Every earlier light lies on some complete path through a reference position. Thus a storage failure for two lists, or for every site's count and all neighbouring division classes, is consistent with sufficiency of the full map. Neither result assigns a recovery algorithm to a device.

## 3. Presence versus absence

Let R(p,q) be all pairs (v,w) such that some compatible history has a contribution v at p and w at q. If a new signal is equivalent over the current histories to the **presence** of v at p, the remaining possible w are precisely that row of R. This follows by taking the union over the histories with v present. The statement does not require a unique occupant. A signal correlated with v but failing to select exactly these histories does not give that conclusion.

If a sample instead excludes v at p, projecting the other rows can include spurious alternatives. An occurrence of a different motion at p can coexist with v. When p is always occupied by exactly one contribution, projecting the other rows is valid. There are other circumstances where the whole R allows a different rule to handle absence, such as the [reflection example](../agenda/video/square-review.md).

Here is a stronger failure. With bit index 4y+x and time-1 targets (0,0),(1,0), use X=3020 or 7020, M=0b03, Y=a0f0 in hexadecimal. Write W for (−1,−1), U for (0,−1), D for (0,1). Both R are {WU, WD, DD}. The time-3 location (0,2) reads light exactly when D is present at p. The first film permits only U at q under darkness. The second permits U and D. Both admit either reading. No function of M,Y,R and that sample, including any clever deletion rule, suffices on these two films. Adding permission for the up-left path through (1,2) in M can restore the distinction. The brightness reading itself is identical. [Complete assignments](../experiments/video/evidence/dark.json)

This is a conditional information requirement. A different sensor, a different deadline or a different downstream use can remove it. The labelled output at time 3 is the same because both vertical paths coincide there. Later, ordinary lights alone do not show the distinct delivery. Time 4 repeats X and both possible destinations of the mark are already bright in X.


## 4. The requirement left by a light

Generalise to a finite set of possible paths in one case H. A history in H can use any subset of those paths. A test reports presence when at least one path visits the tested point. The whole family can be a union of such cases. Work within each case until all observations in the current sequence have been applied.

Let A be the paths that miss every observed dark point. For each earlier lit observation e put B(e)={a in A that visit e}. The remaining histories are exactly the subsets of A intersecting every B(e). Thus:

* Viability requires and suffices that every B(e) be nonempty.
* Any path in A may occur in a viable case.
* A further dark reading deletes its visitors from A and every B. A light adds the set of remaining visitors as an obligation. No information arrives from an unexamined point.
* It is safe to retain only the distinct inclusion-minimal B. If B is contained in C then meeting B already meets C. Deleting any further paths preserves containment. New positive requirements simply join the remaining ones.

For viable H, if arbitrary **individual path removals** can be presented, the minimal B are precisely the minimal sets of removals which destroy H. Removing all members of any B destroys it. Every destructive removal contains at least one B. This proves both directions. The [earlier communication result](which-parts-have-to-communicate.md) also relies on which changes can reach which output. Here a camera generally cannot withdraw individual paths independently.

### 4.1 One new picture

Start with **each previously viable H**. A failed case stays excluded even if its provisional T and F look like those of a viable case. [A checked pair](../experiments/video/evidence/permissions.json) has identical provisional T,F and mark paths, but an uncovered earlier light in just one case. Each remaining path a has one location f(a) in the next picture. Define T as the image of A under f, C(e) as the image of B(e), and F as the set of z for which some C(e)={z}. A case is possible under bright samples P and dark samples D in that picture precisely when

1. P is contained in T outside D.
2. No C(e) is contained in D.

Necessity is immediate. For sufficiency take every path in A whose landing is outside D. Condition 2 supplies all old positives. Condition 1 supplies every new one. All zeros hold. The same maximal history permits every remaining path through the marked site. For a single zero only membership in F matters. One new positive only needs membership in T. To route the mark retain its possible paths and their new positions as well. The choice of sample site need not be known in advance.

For arbitrary D, inclusion-minimal C(e) are exactly the minimal destructive dark sets in this picture. At different times a single path can visit more than one reported point. Use the original B rule in that case.

### 4.2 Two velocities can require no further stored information

**Proposition 3.** Suppose H is viable after all earlier observations and permits any paths at either of two distinct velocities v,w on a finite product of cyclic grids. Put Δ=w−v. Write d for the first positive integer with dΔ=0. Suppose at least the last d−1 pictures before the new picture were completely observed. Then T,F, the two velocities and the eligible marked paths suffice for **all** simultaneous samples of the new picture. A case fails on darkness exactly when a forced site is dark or two different dark sites in T outside F lie on the same cycle under addition of Δ. With at least d immediately preceding complete pictures T=F.

*Proof.* The only possible suppliers of any old light k steps back have destinations x and x+kΔ for suitable x, both on one cycle. There may be just one supplier, or both may land at the same site. Such sites belong to F. This proves that a destructive dark set must have one of the stated forms.

Conversely suppose x is in T outside F. Follow a path landing at x back through the previous d−1 complete exposures. Each position was lit. Each light must have a supplier at the other velocity landing somewhere different from x. Otherwise x would be forced. With a fixed sign these other landings are x±kΔ for k=1 through d−1. They exhaust the other sites of its cycle. Therefore for any different site y in the cycle there was an earlier light whose only candidate destinations are x and y. Darkness at both removes every supplier. A d-th earlier complete image gives a light for which both candidate paths must land at x. Hence no x outside F is possible then. This proves the assertions.

The last condition is sufficient uniformly. It is not being asserted as a necessary length for each film. On our four-by-four grid d is 2 or 4. With three complete images the cycle rule works in every pair of velocities. With just two complete images it can falsely signal a conflict. Missing observations and an additional velocity can also defeat the extension. The [cycle comparisons](../experiments/video/evidence/orbit.json) include two incomplete films with the same observation gaps, velocities, T, F and mark paths, in which the same double darkness leaves a valid route in only one.

### 4.3 What is lost when cases merge

A receiver might keep only the **combined answers** to every isolated sample. This is less than retaining T,F and the marked paths separately for every H. In the following exact cases the merged answers agree on all 33 possibilities of silence, one light or one zero. The mark site is q=(1,0). At output time 4 the mark can appear at q+3v for a contribution v at q in M.

| X, M, Y in hex | Two time-3 dark sites | Possible output places in hex |
| --- | --- | --- |
| ffff, ffff, ffff | (0,3) and (2,1) | 7077 |
| fff7, ffff, ffff | same | 6037 |
| e0e3, f0f3, f0f3 | (1,1) and (1,3) | 0002 |
| f0e3, f0f3, e0f3 | same | conflict |

The first comparison has nine versus seven destinations under a common legal continuation. This survives a promise of possible input. The second relies on registering a conflict. For the [short geometrical derivation](../agenda/video/two-dark-sites.md), work in coordinates moving at the marked velocity. For the [finite check](../experiments/video/evidence/joint_check.json), every pair of different dark sites was tried. The two pairs of films disagree on 17 and 4 such inputs respectively. These counts concern the **same output question** in the two films of each pair.


## 5. Delivery time is a separate constraint

**Proposition 4.** Take a finite graph with local synchronous updating, one link per round and freely sufficient local computation. After a fixed input history let a new input pattern be delivered simultaneously over the graph. At each output site d specify a required value for every permitted pattern. A mark value, a new contact address and a zero, when delivered, are all parts of this input. Fix all prior state independently of that pattern. For every pair of patterns requiring different outputs at d take the shortest directed distance to d from a site where their inputs differ. Let R be the maximum of these distances over output sites, such pairs and prior histories, or zero if there is no pair.

No exact receiver can always answer sooner than R rounds. If each output can be prepared with the correct local response table in advance, with enough bandwidth and space, R rounds suffice. A difference confined to unreachable sites makes an exact response impossible.

*Proof.* By induction after r rounds a site's state depends only on preparatory state and new inputs within directed distance r. A pair with different required outputs and no such input difference yields the lower bound. For the converse exchange source-labelled inputs along all links up to R rounds. Among permitted patterns agreeing on that neighbourhood none require different outputs at d. Its local table can therefore give the unique required answer on each occurring pattern. The preparation assumption matters. An unknown difference in a disconnected component of the prior history could make the table itself unobtainable.

The argument concerns permitted changes, with their actual encoding. A second copy of the sample or a hidden timing difference can shorten the distance. A fixed time to interpret absence, or an explicit signal for it, is part of the interface. A limit on the size of messages may lengthen the time.

The [neighbour construction](../experiments/video/evidence/neighbor.py) is a separate upper-bound witness. It does not require the earlier pictures on the final route. At each ordinary exposure a site's contact reports a removal of two candidate paths or creates a requirement on them per H. Each candidate is at most two horizontal and vertical links from its time-1 anchor. Delivery takes at most two rounds. Four further rounds supply the other anchor's availability. Another four distribute the possible and forced landings, conflicts and permissions at q. We supplied capacity for the messages, known directions and a clock. From the resulting records the mark and new sample can be used within another four rounds. The preparation stage has three two-round deliveries and two four-round exchanges. Its duration is an upper bound for this method.

With X=02af, M=005f, Y=208f both readings at (2,2) are legal. With exactly the same offered mark, the response at (0,0) must differ. Four is necessary by the first half of the proposition and achieved by the receiver. On adding diagonal links for the new input, the two halves give two. The mark itself cannot carry the answer in advance. Neither bound concerns physical time between camera exposures.

## 6. Limits of the conclusions

The proofs cover the information permitted by the stated laws, and one implementation under additional wiring assumptions. In particular:

* In a job with a response required to every input, two preparations can share one unrestricted state only if their full future response functions agree. For a single future decision that condition suffices via a table. If some inputs are guaranteed never to occur, agreement is needed on common permitted inputs. Pairwise compatibility can fail transitivity. [Specific three-start example](../agenda/video/which-next-contact.md)
* A mark path is a possible contribution at a location. Multiplicity at that point, which surface owns the edge, whether two parts are one thing, and the cause of movement remain open. Accounts differing only in those respects need not have different images.
* If all restrictions, orderings and tests are by design, their organisation may still influence later activity. Investigating how a rule could be acquired requires another construction. Mathematical sufficiency, causal use and the creation of an explanation demand separate arguments.
