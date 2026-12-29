# When can a change elsewhere force a different grouping?

29 December 2026 · Mathematical argument · [Question and hand cases](argument.md)

Take an even ring of **2m places**, with m at least 3. There are k lights, one per occupied place, with 1 ≤ k ≤ m. The first view reports the strength sums in m fixed adjacent pairs, starting at 0 and 1. The second reports the other m adjacent pairs, starting with the last place and 0. Call each pair in the first view a cell. Cell i consists of places 2i and 2i+1. Treat indices around the ring cyclically.

Keep the complete opening and closing fields fixed between two histories. Use the same number of displays and keep the first view throughout. Give every occupied site on every intermediate display strength 2. This makes the number of lights in each cell the same across histories at each step. We need that equality of counts for the first bound. We do not need to change the starting amounts to change the assignment.

Consider only legal histories whose fields are uniquely determined by the views and whose transitions admit complete one-to-one assignments. Each light can stay or move one place. There is no further restriction on combining assignments across steps. We compare sets of possible mappings from opening sites to closing sites. The strongest examples below force different origins for the very same final site.

## Result

| Lights | Fewest intermediate displays on which the second view must change to force different origins in some pair of histories |
| --- | --- |
| 2k < m | Impossible, however long the histories |
| k < m and 2k ≥ m | Two. A change on isolated displays only cannot suffice. Two consecutive displays can. |
| k = m | One can suffice. |

The minimum is over choices of endpoints and lengths. It need not be attainable for any one fixed start or finish. A change means changing the **whole report from one view on one display**. It may alter several of its measured sums. The claim is about changing one forced partner into a different forced partner. It does not promise identical lists, identical reports about visits, or immunity to a change from a single possibility to several.

Only the six-place receiver belongs to the old study. The statement for larger rings concerns a mathematical extension with the same rules.

## Why sorting can be used in the proof

If a transition has an assignment crossing no particular cut in the ring, open the ring at that cut. On the resulting line there is a legal assignment from the first occupied site in order to the first new site, the second to the second, and so on. Indeed, if two assignments cross, swapping their destinations still leaves both within one step. With sites one unit apart the only strict crossing exchanges adjacent sites. Staying at those sites removes it. Repeat to eliminate crossings. This proves existence. It does not say the receiver sorts the assignments this way.

### When the ring is sparse

At a single transition choose a legal assignment in each history. There are m edges between the fixed cells. Each assignment traverses at most k such edges. If 2k < m there is a boundary neither traverses. Use the same cut there and sort both transitions as above.

For each display identify positions across histories by their rank starting at 0 in the usual numbering. The rank where the cut starts depends only on the counts in the intervening cells. Those counts agree across histories, both before and after the step. The two sorted transitions therefore map the same old ranks to the same new ranks. The cut can be different on the next step. The rank correspondence at the shared display is unchanged. Compose. The two histories have **at least one complete opening-to-closing assignment in common**. They cannot force different origins.

### One differing display with a common gap

Whenever k < m, there is an empty cell in the unchanged view of that display. Cut **inside** it. Both endpoints of this cut are empty at the intermediate time in both histories. No assignment can cross that edge on either adjoining step. Sort those two steps from the same cut. The combined mapping from the earlier unchanged display to the later unchanged display is identical in the two histories. Use any common assignments everywhere else. The same argument works separately for any number of isolated differences. Two such intervals may meet at an unchanged display.

The common gap alone suffices here. Neither the same internal records on the changed display nor a unique global assignment was assumed. In particular if some cell is empty, the one-display obstruction applies even for more lights.

### Why these fields can actually be separated

For two fields with identical adjacent sums, differences at neighbouring sites are negatives of one another. Differences therefore alternate with a single magnitude around the ring. If a field has a zero at an even site and another at an odd site, any nonzero such change makes some entry negative. All fields used below have both kinds of zero. When k < m this is automatic.

## Two changed displays suffice as soon as 2k ≥ m and k < m

Choose k of the m cells around the ring with gaps of one or two cells between successive selected indices. For example, use m−k gaps of two and 2k−m gaps of one in any cyclic order. At least one gap is two. Call this set S. Start at the first site of each cell in S. End at the first site of each cell **one cell ahead** of S. Use two intervening displays.

- In the first history, go to the second site of each starting cell, then take one further step forward. Stay for the last display.
- In the second, stay for the first step. For each starting cell i, let p be the previous selected cell in cyclic order. If i is one after p, stay. If i is two after p, step back one site. In either case the light is now in cell p+1. Finish at that cell's first site.

On the first intervening display both histories occupy precisely S, one light per cell. On the second they both occupy precisely the cells one ahead of S. The other view changes at both times. All paths are forced.

In the first history the first light of each consecutive run of selected cells cannot take the preceding vacant cell. It must go forward. Its successor must go forward too. This forces the first step. On the second step the first light in each run cannot move back to a first site in a cell with no preceding selected cell. Propagate again. The last step is between identical sets of separated even sites.

In the second history a first site in the second intervening display could be supplied only by itself. A second site there is in a previously unselected cell and can be reached only from the first site of the following cell. On the last step its forward destination is absent because its own cell was unselected at the start. It must go back to the first site of its cell. Every stationary first site can only stay.

Thus the two histories send each opening to different destinations. An opening of strength 1 and the other openings of strength 3 can expose a selected difference in the subsequent mean comparison at a fixed destination. The [six-place example](argument.md) uses the same principle.

## A single distant difference suffices at k = m

Write L = 2m. Choose d from 1 to m−2. Use the following sets of occupied sites. Successive entries within each range differ by two.

| Display | Occupied sites |
| --- | --- |
| Opening | Evens 0 through 2d−2, odds 2d+1 through L−3, and L−2 |
| Middle in the first history | Evens 0 through 2d−2, odds 2d+1 through L−1 |
| Middle in the second | Replace 2d+1 by 2d in the first middle display |
| Finish | 0, odds 1 through 2d−1, evens 2d+2 through L−2 |

Give the opening 0 strength 1 and L−2 strength 3, the rest 2. After that every occupied site has strength 2. Both middle displays put one light in each cell of the unchanged view. Only the two sums of the other view adjacent to the shifted pair change. All fields have a vacant even and odd place.

On the first step, 0 at the middle can only take the old 0. The last site therefore takes L−2. All other lights stay apart from the indicated shift in the second history. Each remaining destination has its own available predecessor only, after L−2 has been taken. In particular **the two earlier records at 0 and L−1 available to the final 0 agree exactly across histories**.

On the second step, in the first history, the final site 2d−1 can take only 2d−2. Then 2d−3 can take only 2d−4. Work backwards through the odd destinations to 1. The middle 0 has to go to 1. The final 0 therefore takes L−1. The remaining assignments along the other side are forced in succession.

In the second history the final site 2d+2 can take only 2d+3. Work forwards through the even destinations to L−2. This uses L−1 there, leaving 0 to supply the final 0. Again the others are forced.

So the current strength 2 compares with 5/2 in the first case and 3/2 in the second. Taking d near m/2 places the only moved light arbitrarily far from 0 as the ring grows. **There is no fixed radius around the target that supplies this comparison on every ring in the family**, even granting all earlier local records and all readings in that radius. Here distance refers to sites and the neighbouring sums they affect. A message from outside the radius could of course convey the difference. A succession of nearby exclusions can do that work. The proof does not require an instantaneous distant effect or a particular means of computation.

## What can still be wrong

The mechanism can be wrong about actual sources if replacement is allowed. Losing an observation, allowing jumps, encoding unequal strengths in the same sum, or carrying further restrictions across steps can change the comparisons. A list of allowed journeys is an examiner's tool. It does not entitle us to attribute an explicit journey list to the recipient. The [test plan](../../agenda/count-together.md) separates the arithmetic from which contributions the old procedure actually uses.

## An exact alternative for this kind of grouping

There is a way to find the possible partners without constructing every complete history. This is the familiar alternating-cycle argument for bipartite matchings, applied here. It requires one-to-one continuation between two known finite sets, equal in size. It applies to any number of senses providing the eligibility information.

First find one complete legal assignment, if there is one. Start empty. Add a pair when possible, or follow a chain from an unused old site through a possible new site, back through that site's current assignment, and so on to a free new site. Exchange the used and unused links on that chain. If an old site remains unmatched and no such chain exists from it, every reachable new site is already taken by another reachable old site. Together with the starting site there are more of these old sites than possible destinations. A complete assignment is impossible.

Given a complete assignment, draw an arrow between old sites u and v if u could serve the destination now given to v. For a different proposed link from u to v's destination, ask whether there is a path back from v to u. If so, rotate the assignments on the resulting cycle. That exhibits the link. Conversely any other complete assignment permutes the old suppliers of the destinations. Its changed links form cycles, so every changed link passes the test. A link already used obviously qualifies.

This finds exactly which old sites may feed each new one. When eligibility depends on positions alone, a possible history ending at an old site can use any such link. Its companions can take the other links of a completing assignment. Apply the argument step by step. The same conclusion need not hold if movements depend on the past payload, or if two separate answers must be attainable in the same history. The method does not keep all correlations and says nothing about the number of different payloads a single site can acquire.

A simpler rival would repeatedly take a pair required by a single old or new site with only one option, remove those two sites, and allow all remaining links. It works for the forced steps we used above. We should test its range before recommending it.
