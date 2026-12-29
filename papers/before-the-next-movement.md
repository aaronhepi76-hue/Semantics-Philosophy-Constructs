# Before the next movement is known

29 December 2026 · [The question](../agenda/next-operations.md) · [The earlier source of the positions](which-switch-could-have-moved.md) · [Which differences must survive?](what-must-survive.md)

Suppose an earlier process leaves W at any of three possible positions. Another part can move from wherever W is. It is to give the direction at the end if all possible starts lead to one destination. Otherwise it leaves the direction open.

Two parts might consequently need very different information about the same thing. Suppose the first can only step to the left and stops at the left end. The second can also go round to the right, returning to the first position from the last. What must each part receive **before anyone knows which movements will be made**?

Take the whole line of positions, and then the same line without one intermediate position as a possible start. Repeating the left step gives identical replies. Both extremes are present. A turn round to the right can put the missing possibility at the far right. Now step left until all the other possibilities meet at the left end. The reply is open with that possibility, definite without it.

An earlier investigation required one open address and then a definite direction. Here one additional means of moving can make **each** of the earlier possibilities independently consequential. We will give exact bounds, including how few movements it can take. We will also give a procedure that can retain distinctions without requiring the designer to list all the sequences.

## The comparison

A finite set of sites contains n possible starts P. A single actual start stays unknown. At a transfer the nonempty set S of positions still possible for it can vary. First allow every such S. Later we show how the earlier sensory construction can produce them. An independently specified collection of total movements acts on the sites. A movement always takes one site to one site. No feedback reports the actual position. The movements and their effects are known before transfer. Their particular sequence is received afterwards. Include the empty sequence.

At any allowed stopping point the prescribed output for one entry is a site if every remaining possibility is there, or open otherwise. This is an exact output requirement. It matters whether a unique destination is available. A machine allowed always to withhold its direction would need no such memory.

The only variable information about S reaching the later part passes through the transfer. There is no access around it, through the sender's messages later on, a private copy or the timing of a command. If the two parts are integrated, count every difference still available to the continuing activity. Public fixed machinery is common to the alternatives. A carrier with k possible values can identify at most k cases requiring different replies to some common sequence. A varying choice of channel, length or time that carries information counts too.

Unless specified, commands can continue indefinitely, each actual sequence being finite. With length bound h the total number of movements since the transfer is at most h. The **count at transfer** is the number of distinguishable messages necessary and sufficient. A machine serving subsequent movements may need further states.

## From primitive acts to the exact transfer

For a sequence w and destination v, consider the set of starts which w takes to v. Call this a region. The output is v exactly when S lies wholly inside that region. Otherwise check the other destinations for this word. If none contains S, the result is open.

Enlarge S by keeping every start that belongs to all the regions containing S. Take the full start set when no region contains S. Call the result C(S).

1. No available response changes. Every region that contained S still contains C(S). A region that failed to contain S cannot contain the enlargement.
2. A difference between two enlargements implies a difference in response. Some region contains just one whole input set. Its sequence witnesses the difference.
3. Every nonempty intersection of regions is its own enlargement, including P obtained by taking no regions. Thus **count these different intersections** for the exact answer. For restricted families count only the different enlargements attained on those families.

There is no need to list infinitely many sequences. On all sites, begin with the single destinations. For each movement and region already present take the sites whose next step enters that region. Repeat until no region is added. At most one region for each subset can enter. Restrict to starts only at the end. A non-start may lie on a path. With a length bound, take at most that many rounds.

**A continuing machine.** With all sites allowed in the ongoing calculation, send the enlargement, apply the next movement to that set, enlarge again and continue. If two sets agree for every sequence, after the same movement they must agree for every remaining sequence. Prepending the movement proves this. In a bounded calculation decrease the remaining length by one. At initial transfer one may first enlarge just within P. For indefinitely repeated service distinguish the enlargements on all reachable states, using all sites as the common domain. With a bound, the exact count applies at a common remaining length. Do not add together the different lengths to obtain a minimum. For example, let starts be 0 and 1, with one step available, either identity or a map taking both to q and q to 0. Initially the open pair has enlargement {0,1}. After identity and with no steps left the same open pair has enlargement {0,1,q}. One open state alongside the three singletons serves both times exactly. Enlargements can include sites that are not physically possible. Using them for a new operation outside the specified collection can give a false answer.

One implementation can keep an index of these sets. Another can keep the outcomes of all the region-containment tests and update those directly, by reading the test for the corresponding preceding region. The count above concerns distinguishable states. The number of bits consumed by a particular implementation need not be the least possible.

### If a movement can branch or fail

Replace a step by a relation and let each site have zero, one or several successors. Give a separate conflict output when no continuation survives. A missing successor here means **incompatible**. An undocumented movement with unknown consequences needs explicit possible successors.

Use the regions for having **all** terminal outcomes inside the empty set or one specified singleton. Begin with those sets if the terminal report is the site itself. If the terminal report is a function of the site, begin with the inverse images of the reported singletons and the empty set. Work backwards by taking all sites whose complete successor sets lie in a given region. A site with no successor passes every such containment test. A conflict passes every test for that sequence, a definite reply passes just the corresponding singleton test and an open reply passes none. This proves the very same transfer and update rule. It covers a new contact that filters out some possibilities as long as even an impossible contact has a required response.

More than one entry can be involved. Use possible **joint** states if the steps or terminal reports combine them. Separate lists suffice for movements operating independently with just one coordinate reported and no losses of other branches. A step that checks agreement of two coordinates need not respect separate lists. Consider {00,11} and {01,10}. The individual lists agree. An equality report separates the sets. No claim about a receiving part interpreting equality follows from giving it that operation.

If only truthful continuations need be served, conflict versus success can be irrelevant. Even agreement on common legal continuations need not be transitive in general. One situation allows only input a and replies 0. A second allows only b. A third allows only a and replies 1. Give the three the same empty reply. The middle agrees with either on all common inputs. Its two neighbours disagree. We treat continuing contact in the specific switch model separately.

## One movement

Return to total deterministic movements and exact position reports for all the numerical bounds that follow, except where a different reporting rule is expressly stated. A single partial movement can already exceed the bound. Send 0 nowhere, 1 to 0 and 2 to 1. On {0,1}, {0,2} and {1,2} the next replies are 0, 1 and open. Together with the three initially distinct singletons this gives six messages on three sites. For the general containment construction each set is indispensable exactly when every complement of a single start occurs as a test region restricted to P. Compare P with that complement, then use the same test on any two sets differing at that start. Three filters each retaining just one site can do this by conflict versus survival alone.


At step t, partition the n starts according to where they end up. Once two starts have met they never separate under the same remaining movements. With a single repeated rule these partitions become coarser. Nonempty intersections of their blocks are themselves blocks. If the full set never becomes a single block, count it once more. In ordinary terms retain the **first time and place of agreement**, or the fact that agreement fails throughout the permitted steps.

For a fixed total movement put I equal to the number of different blocks of size at least two that appear. Let r be the number of blocks at the horizon, or after the partitions stop changing in the unbounded case. A repeated partition can precede a later merger, so do not stop on the first repetition. Write [condition] for 1 if the condition holds, otherwise 0.

> Exact number of messages = n + I + [r > 1].  
> Largest possible at length h = 2n − ceil(n / 2^h) + [n > 2^h].  
> Largest possible with unrestricted length = 2n − 1.

To see the bound, draw the containment trees of different blocks. There are n leaves and r roots. Every internal block has at least two children, so I ≤ n − r. A tree of height at most h with L leaves and J internal blocks also satisfies L ≤ 2^h (L − J). At a leaf this holds directly. At a branch, the children's differences between leaf and internal counts sum to L − J + 1, at most twice L − J. Apply the inequality for height h − 1 to each child. Summing at the roots yields I ≤ n − ceil(n / 2^h). Together the two bounds give the formula. For equality label starts from 0 to n−1 and replace each number by its integer half at every step. Each merger is binary and there are ceil(n / 2^h) final blocks.

Extra sites cannot raise these maxima. If all available movements are permutations of the sites, however many there are, a set of two or more stays open. The count is n + 1 for n ≥ 2. Conversely an initial singleton is always distinguishable because of the empty sequence.

## When each possibility is indispensable

For n ≥ 3, the complete 2^n − 1 messages are needed exactly when, for every p in P, some allowed sequence takes every other start to one site and p elsewhere. Call this isolating p. Compare P with P lacking just p for necessity. For sufficiency take any two different nonempty sets and isolate a position in one alone. The set without it gives the common destination of the others. The set containing it gives open or the exceptional destination.

Two movements on the n sites suffice. Rotate a line of sites cyclically so the exceptional position is last. Take n − 2 steps left, stopping at zero. The exceptional position finishes at 1 and every other at 0. For n ≥ 3, two is the smallest number of movements that can do this, by the one-movement bound. For one or two starts every set is already distinguished by the empty sequence.

The ability to move is only one possible origin of the requirement. Keep the cyclic rotation alone and replace the terminal direction by whether a specific position would be occupied, including an open result if undecided. Rotating each p to that position has the same power to distinguish sets. This is about a determination from possibilities. Merely copying a fresh, reliable report of occupation might need no earlier information at all.

## How short can the separating sequences be?

Let d ≥ 2 be the number of command names available. Keep n ≥ 3. We may design the d tables once, before the transfer. For **all** sets to be distinguished, the least achievable bound H on sequence length is as follows. Here ceil means round up and log base d counts digits.

| Sites | Least H |
| --- | --- |
| One or more extra sites beyond P | ceil(log base d of n) |
| Only P, n ≤ d | 1 |
| Only P, n > d | 1 + ceil(log base d of (n / (d−1))) |

For two commands it takes exactly one more step without the extra site. The result describes the best possible coverage by fixed tables. A particular pair may never separate anything beyond the initial singletons.

**First limit.** Choose one isolating sequence for each p. None can begin with another in full. Once all the others agree they cannot be split to isolate a different start. Thus H digits allow at most d^H witnesses, by padding the shorter ones.

**A stronger limit on the start sites alone.** Every site must be alone in its group under at least one first command. Otherwise it can never be isolated. Suppose n > d and one prefix of length H − 1 had witnesses under all d last commands. After that prefix the d selected targets and one further start have distinct images. The image of the further start would merge with some other image under **each** last command. It is itself an allowed start. It could never be isolated, a contradiction. Consequently n ≤ (d−1)d^(H−1). A shorter chosen witness consumes its own subtree of sequences and can be assigned one slot there without affecting the bound.

**With one additional site.** Number the starts from 0. Command b keeps a start whose lowest base-d digit is b and removes this digit, by division rounding down. It sends all others to an extra site which remains there. Feed the H digits of p, padded with zeros, lowest first. Only p reaches zero.

**Without additional sites.** If n ≤ d give each target one command. Otherwise let k be H − 1. Label a site by a colour c from 0 through d−2 and a string u of k base-d digits. Define its parent by deleting the first digit and appending c, keeping the colour. Include a site s of colour 0 whose string is entirely d−1, and its chain of parents up to the all-zero root. Include n sites in all, closed under parents. This is possible. The chain has k + 1 ≤ n members, the universe has (d−1)d^k ≥ n members and any added site can be taken with its parent already present, or as a new root.

Command b takes the parent on a matching first digit and goes to s otherwise. To isolate (c,u), feed u followed by c. A full match of u leaves a site at its own colour root. Any earlier mismatch leaves its site at s or less than k steps up that chain, with first digit d−1. Thus the final command sends every other site to s and keeps the selected root. No extra place is being used.

For example with three sites labelled 0, 1, 3 and two commands a and b, their destination lists in that order can be (0,3,3) and (3,0,1). The second command cycles the sites. The sequences a, ba and bba isolate 0, 1 and 3. The full set and {0,1} give open for every sequence of length at most two that does not already collapse the full set. They first differ at bba.

## Counting what remains during use

For two commands take H = ceil(log base 2 of n), n ≥ 3. An apparatus that achieves full distinction by H using additional sites needs **at least n+1 fixed binary places** to serve indefinitely, compared with n at transfer. Assume no side information about the past or the step number and a single continuing apparatus. This is a statement about the count of distinguishable states, independent of implementation overhead.

There must be two witnesses sharing a prefix of length H − 1 and ending with different commands, by the stronger counting argument. Let y₀, y₁ be the images of the respective targets just before the last commands. Let q be the image of a third start. It merges with y₁ under 0 and y₀ under 1. At least one of these three distinct sites must be extra. Otherwise q could never be isolated as a start. Two reachable extra sites would already give two new singleton replies in addition to the 2^n − 1 initial classes, more than 2^n.

**If q is ordinary and just one extra is reachable**, take y₁ to be the extra, exchanging the command names if needed. Under command 1, q merges with ordinary y₀. A sequence isolating q must begin with 0. Thus q's image under 0 is unique among ordinary starts. The reachable pair {q,y₁} is open, then gives that very image under 0. No ordinary open set can do so. So the pair adds another class beyond the extra singleton.

This case corrects an error in the first proof, which assumed q itself had to be extra. Let the starts be 0, 1, 2 and the extra E. In that order take a = (0,E,1,E) and b = (0,0,1,1). The three witnesses aa, ab, b isolate 0, 1, 2 respectively. After a the third start is at ordinary site 1, while the second reaches E. The pair {1,E} gives the additional class and the total is nine.

**If q is the sole reachable extra**, the y's are ordinary starts.

The pairs {q,y₀} and {q,y₁} are reachable. Could both behave exactly like ordinary start sets A₀ and A₁? Each A must have at least two elements. For b equal to 0 or 1, command 1−b collapses A_b. Every isolating sequence for one of its elements must therefore start with b. Hence the two A's are disjoint. For an x in A_b outside the two y's, take a sequence isolating x. Under its first letter b, q follows the other y. The pair consequently gives the common destination of the other starts, whereas A_b gives open. This is impossible. Two disjoint sets of size at least two cannot both be drawn from just the y's. So some reachable pair adds another class beyond q alone.

The bound in bits is attainable. With the extra absorbing site construction, after any nonempty sequence only the first ceil(n/2) ordinary labels and the extra site are reachable. For any set of at least two ordinary labels, adding the extra site changes nothing. Successful digit removal is injective among matches. Until all fail the report stays open, and afterwards only the extra site remains. A complete digit sequence detects each ordinary label's presence. The extra singleton and its pairs with the first ceil(n/2) labels are reached and distinguished as well. The exact count is 2^n + ceil(n/2). The slower construction with no extra site needs just 2^n − 1 continuing classes. A schedule or a different input rule can change these counts.

## Can a sense actually leave those starting sets?

Use [the open switch arrangement](which-switch-could-have-moved.md) with no hidden reversals. W starts low. In round j operate all n controls once, j last. Deliver the next alternating reading on W just before or just after that last operation. An early arrival eliminates precisely the possibility j if still present. Every other control has been operated once per required change. No unoperated control can account for the first change.

For a desired nonempty S use late delivery exactly in the rounds for its members. Pick any true driver in S and sample at each of its reversals. The delivery order is physically possible. Across the family the operation stream and reading stream taken separately are identical, as are the final counts. Even the earlier address replies stay open whenever at least two choices remain at the end. No single driver could be common to mutually disjoint sets. For the comparison of all sites against all except one, use a common remaining driver.

The [earlier many-line construction](which-switch-could-have-moved.md#how-much-history-can-matter) gives a further result. With m lines use m ordinary controls and one spare **possible start**, positioned last. Every line can take its own position and the last, with any subset of the other m−1 positions independently possible. Those m(m−1) differences already occur between histories that can share the same physical wiring and samples.

* With just the step to the left, every line stays open until m steps and then agrees at zero. On this family **one message** suffices.
* Add the rotation. Selecting a row and isolating an optional start on that row exposes any one of the m(m−1) differences without a further sensory arrival. Exactly **2^(m(m−1))** messages are required on that family. It has that many members.

These are requirements for any one later selection, made after a single transfer covering the entire collection of lines. If the selected line were given before transfer the required message count on the second task would fall to 2^(m−1). The examiner compares different continuations of the same past. No one run used all those selections. No recipient had to choose which command would settle a question.

## Scope

The intersection calculation uses standard ideas about deterministic state equivalence, subsets, inverse images and closure under intersection. The specific bounds concern this response rule and these permitted commands. The connection between a known means of acting and an earlier sensory history is the point of the calculation. The result gives no way to identify an unknown movement law, and a status computed from a set says nothing by itself about whether a particular apparatus used that set.

See [the proposed construction and ways it could fail](../agenda/next-operations-test.md).
