# Using a repeat and remembering the use

1 January 2027 · [Question](../agenda/using-a-repeat.md) · [Earlier machines](../reports/using-a-repeat/records.md) · [Which earlier contacts count?](which-repetitions-count.md)

Suppose a part of Ada has received a 0. Another 0 arrives. It can do something with this second 0 that it could never have done with the first. **Immediately afterwards it can be impossible, even for that part, to tell which of the two occasions has just ended.**

There is a precise sense in which this forgetting can be forced.

## 1. Give the act a consequence

Take two possible settings, low and high. Each completed contact supplies one brief stroke on the corresponding path. Initially neither path is prepared. One part of the stroke can operate through the previously prepared path. If it passes, it momentarily inhibits a second process. The final part of the stroke leaves just its own path prepared. There is no continuing pressure on the inhibitor. A held level cannot produce another stroke here.

Take a simultaneous short drive to that second process. The drive passes unless inhibited. Its passage has no return path into the comparing part. Thus the comparison makes a difference to an ongoing activity. One can specify this mechanism without storing an answer labelled “repeat”.

| Earlier preparation | Present stroke | What happens to the drive | Preparation afterwards |
| --- | --- | --- | --- |
| Neither | Low | Passes | Low |
| Low | Low | Blocked | Low |
| High | Low | Passes | Low |
| Neither | High | Passes | High |
| High | High | Blocked | High |
| Low | High | Passes | High |

The second row separates two contributions. Replace the older low with high while keeping the incoming low. The inhibition disappears. Keep the older low and change the stroke to high. It disappears again. With the old low and **no stroke**, a drive would pass. The mere presence of the old low cannot do this work.

To test whether a particular device uses the proposed route, interrupt the inhibition after it forms, leave the final preparation untouched and check the drive. It should pass. Restoring that route should block it again. This test assumes independent access and no compensating route. It is a prediction about a proposed construction. The [archived plate](../reports/using-a-repeat/records.md#4-an-internal-recipient-can-use-the-result) is a different, already recorded instance of a further use.

The designer supplies separate strokes, response order, possible preparations, the route through a match and the second drive. The particular path left prepared and whether inhibition occurs depend on what arrives. The investigator supplies the description of those consequences. This construction does not explain how successive contacts were first distinguished or how a machine came to use this rule.

## 2. The exact requirement at one inlet

Allow any finite sequence over q possible readings, q ≥ 1, including the empty sequence. Each contact counts as a completed setting. The required immediate effect occurs just when there is a previous setting and its value equals the present one. Count the distinct reachable **states between contacts** of the deterministic part responsible. Count all past-dependent preparation it can use, including any return from another part, clock, changed rule or external record. Do not give it the event number, a special first contact or any other clue. A gap by itself supplies no information and requires no response.

The count concerns the available alternatives once a contact has finished. It excludes intermediate activity and a consequence sent out on a path that never comes back. A state count measures the distinctions required by the task. It is not a measure of effort or a design objective.

**Exactly q + 1 states are necessary and sufficient.**

Take the empty history and the q histories consisting of one reading each. Any two must allow different immediate effects on some common next contact. For example, a next x must act after x and remain inactive after any different value or after no reading. A single state receiving the very same next contact cannot supply both. The construction above extends to one preparation per value and the unprepared start.

**At exactly this size every correct realisation loses whether the latest contact was a repeat.**

All histories belonging to different last-value conditions, including empty, have disjoint sets of possible states by the very same test. There are q + 1 nonempty sets and just q + 1 states. Each set therefore has exactly one member. The first x, a change to x and a further x must end in that same state whenever the described histories exist. In particular x and xx end alike, although only the second history required inhibition on its last contact.

Every permitted common continuation now gives the same future behaviour. A new source or an outside observer returning the interrupted drive would change the premise. The statement is about this part and these routes. It says nothing about what the rest of the world could tell it later.

**Exactly 2q + 1 states are needed if the latest result must remain available as well.**

After any contact, a further operation may need the previous repeat result before the next contact, and further contacts must remain possible. The empty state can answer no. Histories x and xx now have to remain distinct for every x. Histories with different last readings still have to remain distinct because of the next contact. Store the last reading and one of two results whenever a reading exists. This meets the bound.

For two readings these counts are three and five. If the part is told in advance that a particular contact ends the entire activity and need keep only a yes or no, two alternatives suffice **after** that contact. It is the continued availability of both uses that costs five. The familiar first-low case also fails if an initial 0 is treated as already being a real observation. That changes the question.

## 3. What must the present contact contribute?

Suppose the path delivering the present reading is fixed independently of the earlier preparation. Include doing nothing among its possible physical effects. The q contacts and the absence of a contact must be able to affect the comparison in q + 1 distinguishable ways **across all preparations**. For any two candidate strokes, prepare the value of one of them. Only that one should inhibit. The same preparation separates it from no stroke.

One stroke can carry both the value and the occasion for action. No separate wire reporting an arrival and no report of silence are required. Conversely if presenting another low has the same whole effect as simply holding low, there is no way for that recipient to do different work in those two cases with the same preparation. An internal movement could make a second contact with a steady source. The movement then accounts for the additional encounter. The source need not have sampled anything afresh.

Remove the independence premise. A preparation can already select which physical property of the incoming signal affects the next part. A single inhibition pulse suffices at that later point. The earlier separation has moved to the apparatus producing the pulse. [A change of path can also matter when a copy is possible](a-copy-or-a-repeat.md).

## 4. One, two or any finite number of inlets

Give each inlet i its own qᵢ values. One contact arrives at a time. A repeat is relative to the last completed setting **at that inlet**. Intervening contacts elsewhere neither replace that setting nor advance a local count. Inlet identity is supplied by distinct paths. All interleavings and values are allowed.

For immediate action alone the exact number of joint states is

**the product of (qᵢ + 1) over the inlets.**

Keep one of the earlier preparations at each inlet. Conversely every combination can be reached by delivering just one reading to each of the nonempty inlets. Two combinations differ somewhere. Deliver a value that distinguishes the two local preparations there. When the last result for each inlet must also remain usable independently, the same proof with x and xx gives the product of (2qᵢ + 1).

For two binary inlets there are nine possible preparations for immediate action. A single shared indication that “something once arrived” cannot in general distinguish just the left from just the right when their displays are both preset to 0. But which contacts are possible **next** matters.

### A constraint on the order of first arrivals

Permit an inlet to open only after the first contacts at its specified predecessors. The precedence relation has no cycle. Once open, a first contact can occur at any time, and once used the inlet can always be used again. All values remain free. There is no report of the open inlets.

Let I be a possible set of already used inlets. It contains every predecessor of each member. Conversely every such set can occur by taking its members once in an allowed order. The exact count is now

**Σ over these I of the product of qᵢ for i in I**, with the empty product equal to 1.

The construction remembers I and the last value at its members. Two different valuations of the same I are distinguished by a common next contact at a differing member. For two different sets choose an inlet in their difference in either direction with no earlier differing predecessor. All its predecessors are already used in both. The inlet is therefore available for a common next contact. Supply its remembered value in the history where it was used. The response there must be a repeat. Elsewhere the very same contact will be the first.

Two binary inlets with left required before right therefore need **1 + 2 + 4 = 7** states. Without that ordering they need nine. If the first contact is always a joint pair and every subsequent contact is also a joint pair, with separate repeat effects required at the two places, **1 + 4 = 5** states suffice and are necessary. The earlier histories that needed the other states are now forbidden. These counts concern a freely designed joint recipient. A network whose parts have limited communication might require more or be unable to implement that recipient.

The finiteness qualification matters. For countably many one-value inlets and finite histories, exactly the finite subsets can be visited. There are countably many. Multiplying over all the inlets without restricting the support would count uncountably many patterns, including unreachable ones.

These results rely on the particular next contacts we allowed. Label the first contact differently, supply the phase by its wire as in the [four-position circuit](../reports/using-a-repeat/records.md#2-the-same-zero-can-do-different-work-because-it-arrives-elsewhere), or forbid a decisive next contact, and the argument needs to be made again.

## 5. What the result leaves out

This is an application of the [earlier principle about common continuations](an-exact-memory-bound.md). It concerns the state needed to do the specified job. It cannot identify the physical route from the counts alone.

A repeated **delivery** need not follow a new observation at the source. An accurately performed comparison also leaves open how to recover an actual mistake in that comparison. And there is no general rule that using a distinction requires storing its result, or that the smallest possible device always forgets it. [Letting earlier readings expire](which-repetitions-count.md) gives an instructive exception.
