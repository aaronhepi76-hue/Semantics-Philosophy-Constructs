# When two senses can be affected by the same cause

29 December 2026 · [The question](../agenda/shared-reversals.md) · [What each part can already do](what-another-reading-needs.md) · [Its table](a-table-instead-of-the-list.md)

**Two parts can each keep everything needed for every one of their own further observations, yet together have lost something indispensable for an observation neither could make alone.**

One source of loss is where an unreported reversal was required. A second loss is possible even when **no** reversal goes unreported. This one depends on whether the two parts agree on which setting they call high.

## What is held fixed

Use the previous law within each part. There are finitely many active lines at any finite point. In a part the lines have distinct stable sources. Keep arbitrary sampling and delay with order preserved on each line, no earlier samples at reset and no change to a setting except by reversal. A line can take as many samples as needed at the initial setting or between reversals. The whole apparatus admits at most d unreported reversals. A reversal happens at one site and costs one unit there, however many lines it can affect. Initial settings are unrestricted.

Every part receives the **same visible operations** in the same order. Each has its own interleaving with its own readings. At transfer the movement prefixes agree. This is a shared physical reference. There is no common schedule of sample times, assigned pairing of samples or common word for a reading line. Readings arriving later can come from samples taken since reset. This includes a line that has made no delivery yet.

The later recipient receives each part's exact [continuing table with conflict](a-table-instead-of-the-list.md), the counts of visible reversals per control and whichever additional fields we specify. No other history is available. It must continue returning a direction when determined, open otherwise, and report conflict if the record becomes impossible. All the rules are fixed before the histories. A combination must handle any finite number of parts and any finite continuation. A permitted new line can enter in any part.

We will distinguish three arrangements. First, no site can be used by two lines anywhere. Second, lines in **different** parts can share a site and each has its own independent, fixed, unknown inversion. Third, different parts can share a site and every line reports the same high and low settings faithfully. The polarity choices in the second arrangement mean that the first setting seen under one convention need not have the same name under another.

For the first arrangement, either polarity convention works. A joint assignment is possible exactly if its local assignments are possible, they use disjoint sites and their required hidden reversals sum to at most d. Necessity follows by counting distinct sites. For sufficiency take the earlier local constructions on these sites and interleave them under the common visible operations. Unnamed positions can be chosen distinct across the assignments. Each local table already determines the amount needed for each whole assignment. The same criterion works after each local update. **No extra distinction is needed.**

## Shared site, independent inversions

Compare two histories of a part with lines X and Y. Another part has just Z. The allowance is one. A letter alone is a visible reversal. A digit following a letter is the delivered reading on that line.

```text
A    X0 Y1 P Q X1 Y0 X0 Y0
B    X1 Y0 P Q X0 Y1 X0 Y0
Z    Z0 P Z1 Z0 Q
```

Both X and Y end low. One changed twice and the other once. X changed twice in A, Y in B. Either can take P if the other takes Q. A line changing twice already needs the sole hidden reversal. Neither can now use any unoperated site. Both have zero reserve at either named site. All the local assignments have zero allowance remaining. Both give exactly the same local table.

Z has changed twice before Q reverses even once. It must be connected to P and there must have been one hidden reversal at P. Thus the twice-changing line must use P too. **At combination X goes to P in A and to Q in B.** Both records are possible. In each the twice-changing line and Z can sample the same two reversals at P. Nothing about the local cost or the reserve on an individual link in the local table said which row needed that hidden reversal.

In particular the loss occurs before any new instruction. The local criterion of exactness referred to what *that part* could do under its previous restrictions. It did not cover this combination.

## Shared site, common high and low

Now take **no** hidden reversals.

```text
A    X0 P P Q X1
B    P X0 P Q X1
Z    Z1 P Z0 P Q
```

At X either P or Q is possible, with reserves 1 and 0 respectively. At Z only P is possible because the change arrived before Q moved. Even the two local **counts of changes** are the same across the two comparisons.

Since Z reports high before the first reversal of P, P began high. In A the low at X arrived before P could be low. X must be connected to Q. In B that low could be a report of P between its two turns. X stays open. If the two lines could invert independently X would stay open in both.

In this comparison it is possible to keep the physical wiring and samples fixed. Use X at Q, initially low, and Z at P, initially high. Delay the same first X sample until just after the first P in B. B admits a second possible wiring. The actual setup used to emit a record must be distinguished from the alternatives the recipient can still use.

## What additional information suffices?

Let c(p,t) be the visible reversal count at p by a cut t. Let r(i,t) be the changes between successive deliveries on line i up to that cut. Use c and r without a time argument for the values at transfer.

On each locally possible link (i,p) let a(i,p) be its greatest shortage so far. This is the maximum of zero and all the differences r(i,t) − c(p,t). Let s(i,p) be the reserve, already in the local table. Then

> a(i,p) = s(i,p) + r(i) − c(p).

**So keep the number of delivered changes on each line.** This is one possible encoding. At unencountered controls a(i,p) = r(i). Any joint assignment has to be possible when restricted to each separate part, since its local sources are distinct and at most d hidden reversals occurred. Locally eliminated links will never be needed.

With independent inversions take, for each occupied site, the **largest** a required by any line assigned there. Add those site amounts. The assignment is possible exactly when this sum does not exceed d.

To prove necessity consider the line making the largest demand at a site. For sufficiency put that many hidden reversals at the site after reset and before the visible ones. The first reading on each line can be made to match the initial setting by its own fixed inversion. Sample successive runs of equal values at successive reversals, delaying the deliveries. Having more reversals at the site than a particular line needed causes no difficulty. The line can miss the surplus. The lines can sample the same reversals. This construction can be carried out on all sites at once.

### If every high has the same meaning

The first bit on i is determined by its last bit and the parity of r(i). If p began with the opposite bit, one reversal is required before even the first run can be sampled. To calculate the required hidden amount, compare r(i,t) + 1 with c(p,t) at all cuts **from the first delivery on i onwards**. A cut before that first delivery must not impose the requirement.

When a(i,p) is positive, the new requirement is a(i,p) + 1. When a is zero there are two possibilities. The extra reversal could have been supplied by the visible ones throughout, or there was a delivery at which the observed changes had already used them all. For this case retain one further bit.

> Was there ever a delivery on i, including the first, when r(i,t) equalled c(p,t)?

Call this the **equality bit**. It is always yes on a possible zero-shortage link to an unencountered control. A delivery at equality makes the opposite initial setting require one hidden reversal. Without equality, the opposite setting requires none. Only a delivery can introduce a new requirement. Visible reversals cannot raise it.

For a proposed joint assignment and each possible initial setting of each site, take the largest required amount at that site across lines assigned there. Use the smaller of these two site totals. Add over sites and compare with d. Necessity follows by taking the actual initial settings. For sufficiency fix settings attaining those amounts, insert the indicated reversals and use the previous sampling construction. On a mismatching line start one reversal later. The corrected inequalities ensure its samples can be taken before they have to arrive. The choice between initial settings here is for testing a particular possible assignment. It does not prescribe a direction where two assignments survive.

### Keeping the record in use

Update the ordinary alarm table in each part. Count changes by comparing with its previous last bit. Increase common visible counts on operation. For every still possible named zero-shortage link update the equality bit at a delivery by comparing the two current counts. A newly named control inherits the information previously held for an unencountered one. The equality bit is no longer needed once shortage becomes positive. Marking conflict in a local part entails conflict throughout. Joint conflict can also occur when no local part reports it.

Repeated readings that do not change the bit need no special update here. The earliest delivery of the current run already tested equality at a weakly smaller visible count. If that earlier count was too small the shortage was positive already.

## Is each additional distinction necessary?

Compare two histories at the same local alarm table, registered lines and common visible movement sequence. Compare the additional change counts, and for common polarity the equality bits specified above. Their equality suffices for every later integration by the preceding argument. Their difference always has a **common lawful continuation** exposing a difference of direction. Even the same one extra receiving part with no prior deliveries suffices. The continuation can depend on the disputed histories. The part must have been able to sample since reset.

First fix any one currently possible assignment μ of the original part. Choose names for its as yet unnamed sites. We can force this assignment by ordinary further movements and readings, without altering any old shortage or any ability to use the opposite initial setting **on the chosen links**. For each old line in turn, let M exceed the present visible counts on both sides. Operate its selected control M+d+4 times. Deliver M+d+2 alternating bits on that line. Every outsider fails because even the smaller number of new changes exceeds its count by more than d. The chosen link gains more reversals than new changes, even allowing one extra for an opposite first bit. Repeat with a new larger M. No already lost assignment can return. The same sequence works on both sides.

### Unequal change counts

If r(i) differs then the charge on any possible link from i differs by the same amount. Take μ using one such link to p. Write a₁ > a₂ for the two charges and D for the remaining allowance on μ, the same in both tables. Force μ as above.

Let the new part have a single line Z. We will admit p there at charge a₁ + D, or a fresh alternative q at zero, ruling out all other controls. Choose a number H greater than all current visible counts plus d + 1. Bring p's visible count to H − (a₁ + D) and q's to H. These targets are reachable since a₁ + D ≤ d. Deliver a first reading on Z followed by H alternating changes. With common polarity give Z the first bit that i had in the first history. Each unused alternative other than q costs more than d.

In the first case, taking p at Z adds exactly D to the cost of μ. With common polarity both lines can use the initial setting of i. In the second case this same link would add at least a₁ + D − a₂, more than D. The alternative q is possible in both cases. Thus Z is open in the first case and fixed to q in the second.

### One unequal equality bit

Suppose r also agrees and a possible link i to p has zero shortage in both but differs in its equality bit. Take a μ using this link. Force μ without disturbing the comparison. Use up its remaining D if positive. To do that, admit a new line in the original part. Give a fresh control u exactly H − D operations and deliver an initial bit followed by H changes on that new line, again taking H greater than the current counts plus d+1. Only u can serve it. Its initial setting is free. This leaves the old links unchanged.

On the new part's Z require a first bit opposite to i's first bit. Allow just p and a fresh q at zero charge. As above, raise both counts to a fresh, sufficiently large common value and follow the first bit by that many changes. Without additional hidden reversals Z can use p only if p began with Z's first bit. At i the equality bit therefore decides whether Z can share p. Elsewhere no additional allowance is available. The direction on Z is again open versus q. Both complete records are possible.

The witness works even though Z's first delivery came very late. We used the possibility of many earlier samples waiting for it. This is an exact result about what a receiver can afford to identify across histories before knowing its later partners. It does not require the receiver to ask for those particular readings, let alone guarantee it can elicit them.

## Exactly how many further distinctions?

Take m ≥ 1 registered lines, p ≥ m named controls and fixed d. Fix the local alarm table and common movement sequence before comparing extra messages. Let them vary between families to ask for the largest number of alternatives inside **one** such family. These are counts at the transfer. A physical implementation may use more memory.

### Independent inversions

> The exact largest extra count is the number of ways of writing d as a sum of m ordered nonnegative integers, namely choose(d + m − 1, m − 1).

Fix any possible local assignment. Its total hidden cost is known and no larger than d. Its individual charges determine the r's by the reserve formula and the common visible counts. This gives the upper bound. With m = 1 or d = 0 no extra information is required under independent inversion. We give the construction attaining the bound together with the next case.

### Common polarity

For a vector y with m nonnegative integer entries, let z(y) count the zero entries. Define

> B(U) = sum of 2 raised to p z(y), over all such vectors y with sum U.

The exact largest extra count is **the greater of B(0) and B(d)**. In particular at zero hidden reversals it is 2 raised to mp. Here just **one additional yes or no per line and named control** suffices and can be necessary even though every part already has its exact continuing table.

For each line i take Lᵢ to be the greatest c(p) − s(i,p) over its possible links, including the unnamed option if present. Write yᵢ = r(i) − Lᵢ. This is the smallest charge in that row. All entries yᵢ are nonnegative. Their sum U is fixed within the family. To see this take one common permitted assignment. Its total charge is fixed and its selected c and s values determine the sum of the r's from that total. Also U ≤ d by this same assignment.

For a given y, the r's and all charges are fixed. Only a row with yᵢ = 0 can have a zero charge. It has at most p additional bits, since the unnamed case is fixed. Thus B(U) bounds the number of descriptions. For positive U, adding one to the first positive coordinate embeds these vectors into those for U+1 without changing the positions of the zeros. So among positive U the largest bound occurs at d. Compare it also with U = 0.

### Attaining both bounds without varying the movements

Choose U equal to 0 or d. Set M at least mp and larger than d. The target visible count is M+1 at every control. Every line is to have reserve 1 at every named control and finish low. Put r(i) = M + yᵢ. The charge at every named site in its row is to be yᵢ. The unnamed alternative is impossible because r(i) exceeds d. Any distinct placement on the p controls will cost exactly U.

For each y, take one fixed wiring to m distinct named controls. At a positive row deliver its initial reading and then yᵢ changes before any visible reversal. Insert the yᵢ unreported reversals there. Choose the starting bit so that all M later changes will end low. Reverse every control once visibly. Only now deliver the initial bit at each zero row, with the same provision for its final bit. A zero row can have sampled initially and kept that sample waiting. At this point each row has one reversal in reserve at each control.

Take M further rounds in the same order for every member of the family. Use one round for each pair i,j, with any additional rounds ordinary. Reverse each control once per round, j last in the round for i,j. Deliver one more change on every line.

* In the round for i,j deliver the change of i either just before j's operation or just after it. Deliver all other changes after the round's operations. In ordinary rounds put all deliveries last.
* For a zero row, delivery just before j sets that equality bit, and just after j avoids it. Every other control already has a spare reversal. Thus the mp decisions can realise every requested equality bit on the zero rows. Even the line actually driven by j can use the reversal held over from the previous round.
* For a positive row either timing leaves its largest shortage at yᵢ. The charge has already been established before any visible movement.

Use all the early hidden changes and sample the first M of the M+1 visible reversals on each driver. The deliveries can be made in order. Thus the construction works with a single physical switch for each driver, without an arbitrary assignment record in the input. Within U, the ordinary table is fixed. Its reserves are 1, the last bits low, all distinct placements work, and the allowance left in each is d − U. For independent inversions take U = d and vary y. For common polarity include all the choices on zero rows and take the larger family. The distinguishing continuations just proved expose every difference.

At U = 0 the initial settings, actual drivers, sampling histories, visible movement sequence and reading sequence taken separately can even be held fixed. Vary only the arrival order of one delivery relative to one movement in each selected round. Keep i's delivery ahead of the other deliveries of that round in either case. Any additional demand for initial settings, exposure of old samples to new lines, or restriction on the supply of operations must be specified before exporting these bounds to another system.

## Fewer named controls than lines

This supplement gives a finite counting rule for 0 ≤ p < m. It matters when not all sources have made themselves known. For example with three lines, two named controls and d = 0 the exact largest extra count under common polarity is **36** at a fixed movement word. It rises to **56** when the counts alone reach the recipient and the order can vary. Simply giving all three lines two free bits would predict 64.

Under independent inversions the same binomial answer holds even here. Take d changes distributed across the lines, all before the first visible movement, with the same last bits. Give each of the p sites one later operation. Every assignment costs d, all reserves equal the visible counts and any individual allocation of the d early changes is possible using distinct sites.

For common polarity take the following finite maximum. For an empty display there is always just one message. Put k = m − p. The quantities U, L and y are as in the preceding proof.

1. Choose U from 0 through d and m numbers βᵢ from 0 through d + 1. Require the sum of their smallest k entries to be at most d − U.
2. Mark the rows i for which the same inequality holds after deleting i, still taking k entries. Mark none if p = 0.
3. Choose d + 1 permutations of the controls, one for each t = 0,…,d. Consider every y of sum U. Use only marked rows with yᵢ = 0. At a used row with βᵢ = d + 1 allow any subset of the controls. Otherwise form a subset by taking the union of one suffix, possibly empty, from each permutation numbered 0 through βᵢ. Use all distinct subsets obtainable this way. Let F(y) be the set of tuples of allowed subsets, one for each used row. No used rows gives one empty tuple.

For the fixed-word result sum the sizes of F(y) across y and maximise over the choices in steps 1 through 3. This is a worst case over words, with each family held to a single word. For counts alone take the **union over the common permutations inside each F(y)** before counting and summing. Then maximise over steps 1 and 2. This last distinction matters. All rows observe the same movement sequence.

### Why this bounds the messages

Use βᵢ = min(Lᵢ, d + 1). Here Lᵢ is nonnegative since a shortage is never greater than the final r(i). An unnamed link costs yᵢ + Lᵢ. At least k rows need unnamed sites in every assignment. This proves the first requirement, and only marked rows can use a named site.

At a zero row the changes number Lᵢ. Consider only its possible named links with zero charge. When the delivery starting run t arrives, starting with run 0, each such site has reversed at least t times. The sites at equality are exactly those still waiting for operation t + 1. These form a suffix of the order of those operations, restricted to the relevant links. Put missing operations last in any fixed order. Repeated deliveries within a run cannot add a new equality. Taking the union through t = Lᵢ gives precisely the desired bits. Long rows have already been granted all subsets. Restricting the full subsets to the row's relevant links cannot increase the number of tuples. These restrictions are fixed by the shared table, counts and y even when the movement order varies.

### How to attain it

**Correction after 0501353.** First put βᵢ = 0 on every unmarked row. No previously marked row loses its mark, since no entry increased. A newly marked row has the empty subset available in every permutation and can be assigned that subset whenever yᵢ = 0. Thus all the old tuples still have distinct extensions, at fixed word and for the union. This adjustment can be made at a maximum without reducing it.

The earlier argument missed this step. With two lines, one named site, d = 1, U = 0 and β = (1,2), the word `P X1 Y0 P X0 Y1 P Y0` forces Y at P. X must use an unnamed site. Its only permitted link therefore has c − s = 0 and the measured L for X is 0, even though the proposed construction called for 1. With the adjustment any row confined to unnamed sites has prescribed L = 0. Any marked row has a named link at its prescribed L by the cost and placement argument below.

Take Lᵢ = βᵢ on short rows and Lᵢ = d + p on rows with βᵢ = d + 1. Perform rounds numbered 0 through d + p, each with one operation per control. Use the chosen orders for the first d + 1 rounds. In the last p rounds give each control a turn at being last. For p = 0 no row needs to encode a subset and the earlier independent construction suffices.

On a zero row let the first delivery of run t take place during round t in the gap giving the desired suffix. It may precede or follow the round's entire movement sequence. A long row can form any subset using singleton suffixes on the last p rounds. On a positive row place the first delivery and all Lᵢ + yᵢ changes just before round Lᵢ. Fix all last bits. Every named link now has charge yᵢ and every unnamed one yᵢ + Lᵢ. The cost of a full assignment is U plus the sum of Lᵢ over its unnamed rows. The first inequality ensures an assignment exists and every marked row can use every named site. The remaining allowances, viable links, reserves and final bits are fixed. The sampling argument above realises each history with a lawful assignment. Unmarked rows and unused suffixes may take the empty subset.

For three lines, two controls and d = 0 at least one row is short. With one short row it must take an unnamed site so there are at most 16 possibilities. With two short rows every row can take a named site. Each short row can choose empty, the last control, or both. This gives 4 × 3 × 3 = 36. With either operation order available the two short rows give 9 + 9 − 4 = 14 tuples, hence 56 possibilities in all. Three short rows give 27 for a fixed order and 27 + 27 − 8 = 46 across orders.

[When the new sense could never have sampled the past](when-sampling-begins.md) changes which part of the record can matter at all.
