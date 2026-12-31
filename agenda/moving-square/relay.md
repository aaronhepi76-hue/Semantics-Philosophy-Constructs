# Could the ordinary field be affected by a return?

31 December 2026 · Proposed implementation of [the two rules](return.md). [Tests](tests.md) · [Earlier field](../which-neighbour/field.md)

## Grants

Take one apparatus for a bounded grid or fixed potential bipartite graph. Each potential early and late role is prepared, even where a picture will be dark. The designer provides all the wiring below, the timing, extra sites, a common upper bound on the number of possible steps, the alternation of the two pictures, a place for each earlier colour, coincidence on the same point and the distinction between returning to a particular starting point and arriving somewhere else. The designer does **not** enter the occupied graph's chains, loops, assignment, actual earlier colours at the later use, or a list of blocked links. The question is what these provisions let this field do, not why it has these provisions.

Use the same field as before. All sites are connected by symmetric nonnegative loads Q. A group of b≥2 simultaneous pulses adds 1/(b−1) to each connection in the group. A row gains one on such a visit. A single pulse adds nothing. High contact forces a pulse, low silences, intermediate allows a pulse just if

\[
\sum_{\ell\in P,\ell\ne j}(\overline Q_j-Q_{j\ell})>0,
\]

where P is the preceding group, and the mean is over all d other sites. Use initial offsets W equal to initial row mean minus initial load. Supply the stated signed weights symmetrically. Balance each active row at a site L that is always silent. Take initial loads K−W off the diagonal, with integer K greater than every absolute offset after balancing. The actual mean at L does not matter. Every unmentioned offset on active rows, apart from L, starts at zero.

## Storing and using a condition

A single site t with zero offsets to active sites fires only alone. Recall selected sites by allowing them after t. Each emits precisely if it gained a row unit before. A site never shared its pulse with t, so its drive from t alone is its total row gain divided by d. Every ordinary response visit also forces a helper g. This covers cases where only one site responded. Recall of many sites together is safe here because the next recipient is fresh, or satisfies the separation condition below. A bias site is forced on the recall visit, alongside the sites being recalled. In each three-visit operation only t fires, then the selected old sites are allowed with the bias, then the new sites are allowed with g. All unmentioned contacts are low.

A fresh recipient with offset weights w from the recalled sites and b from the bias tests whether their weighted sum plus b is strictly positive. Its own row is unchanged, even if its inputs have a long common history. For integer inputs use b = 1−k for a threshold of k. Fresh recipients for each stage are one way of preventing unwanted contributions from earlier use. A later read via t does not require the previous pulses to survive.

## From two pictures to local restrictions

* At the first picture force g and one colour site for each occupied early point. At the second force g and a site for each occupied late point. No other site can pulse on those visits. At every subsequent visit use only the prepared roles.
* For each potential step i–j set a fresh B to fire if 2 minus the sum of recalled colour sites at i and the recalled late site at j is positive. Call these the initial blocks. An unoccupied place has every potential step blocked.
* In each round prepare fresh local sites F and G by reading B. At a point x and a specified subset H of its potential incident steps, test that exactly H are unblocked. Use weight +1 from the blocks outside H, −1 from those inside H, bias 1 minus the number outside H. Use F for singletons and G for unordered pairs. This identifies every compulsory single end and every available turn through a point with two choices, even where there were more potential steps.
* After tracing returns as below, use a fresh block for each step. It fires for any previous block of that step, any F on a competitor or any sufficient return around that step's endpoint, with unit weights and zero bias. The F on a competitor can only rule out an unblocked step when the forced end is the other end of that competitor. Repeat for the allotted number of rounds. New F, G, relay and block sites are used in each new round.

## Tracing all unbranched lines

In each round provide a separate set of relay sites for every potential start (v,e) where step e is incident to point v. Within that set a site corresponds to a point x different from v and an unordered pair of potential steps at x. It may respond **only** at a live turn G for that pair. Two sites in that set are neighbours if their points are distinct and their pairs share a step. Such points have opposite temporal roles. A site has a seed of 1 if its pair includes e and 0 otherwise. Only the opposite end of e can have such a seed.

Let D bound potential degree, with D≥2. Give each relay site weight A=2D+1 from its own G, +1 from every relay neighbour in its set, and bias seed−A. There are at most 2(D−1) such neighbours. The bias is from one of two different bias sites for these repeated visits. Do one three-visit operation for **late** relay sites, then one for **early**, continuing alternately. Recall just the G sites on the receiving side and the relay sites on the opposite side, with the bias for the receiving side. Only receiving relay sites are allowed with g on the response visit. Logical time here counts these operations.

On a fresh row the rule is therefore

\[
\text{turn present AND (seed present OR a neighbouring relay has pulsed)}.
\]

An active relay can never have fired with its own G, a neighbouring relay or the bias on its receiving visit. Its corresponding connection gains are zero before the end of the tracing stage. The positive row gain adds to its drive. Recalled activity cannot disappear in this implementation. The fresh-row criterion is sufficient on every subsequent visit to an already active relay because the seed persists or the earlier neighbour can still be recalled. Every relay that has not yet fired still has the exact fresh test. Different rounds share none of these relay sites.

Along the unbranched line from e there is exactly one active turn per interior point that can pass on the activity. There is no turn through v in this set of relays. The only way to reach a site whose pair also includes another incident step f at v is a return from that starting point. A missing end or a branch stops propagation. With V potential points, V operations suffice because at most V−1 interior points are visited and there can be a one-operation wait to start. A loop of length l with no other branches first returns on operation l−1 for an early start and l for a late start.

The relay reaching f contributes directly to the new block of each other step at v, excluding e and f. Use a fresh final read of the relays, F and B together before that update. At this stage coactivity does not matter because no relay will be used in another round. Two contrary traversals can supply the same block. A spurious neighbour at another branch with the same number of options is of no help.

## Use of the result

Recall the last B with the original colour sites. For each potential step and colour allow a fresh delivery site with +1 from that earlier colour at the step's source and −1 from this step's block. Each receiving site for a later position and colour takes a positive input from any of its corresponding delivery sites. The receiving sites can fire immediately following the deliveries. No final colour was supplied. On legal films of the class in the [argument](return.md), these responses should be exactly the individually possible colours. This schedule delivers separate responses. No provision here combines the colours into one chosen history or uses a pattern of joint permissions in another activity.

The apparatus is deliberately generous. Separate relay sets preserve which start can affect which end. Many unused rows are prepared. The elementary spreading operation has been supplied. Detecting a return, changing a block and excluding a colour are predicted internal events. A later mathematical reconstruction of all assignments would give the same ordinary answers in the stated class. It has no reason to follow the same intervention.
