# How small can the difference between two continuations be?

29 December 2026 · Deductions for [What could the other operation have revealed?](two-continuations.md)

Use the assumptions and notation of that paper. A word is a finite sequence of operations. Concatenation uv means u first, then v. A separation means that equality at two reported positions on each fixed path is independent of the start, yet equality between two continuations from one state can depend on that state.

| Limit | With an initial report | Without an initial report |
| --- | --- | --- |
| Smallest separating machine | 5 states | 3 states |
| Smallest if every state can reach every other | 12 states | 4 states |
| Length sufficient to expose failure across continuations with k ≥ 2 marks, longer word counted | k−1 | k |
| Length sufficient to expose failure on one path with n states | 2n−2 | 2n−1 |

The bounds on comparisons **across continuations** are sharp for arbitrary machines. For k ≥ 3 they are sharp even when all within-path comparisons are independent of the start. The path-length bounds in the last row are upper bounds. A fixed finite number of marks by itself does not bound how long a failure on one path can hide.

## The number of different futures

The main paper bounded the number of distinguishable classes by k! when both properties hold. To attain it, let a state be any ordering of the k marks. Report its first entry. Supply a rotation that moves the first position to the last and the next position to the front. Each endpoint samples one specified position in the original order. Two endpoints agree just when they sample the same position. Any two orders differing at position i give different named reports when rotated to that position. Even if the first report must follow an operation, a full turn reaches the first position.

## Five states with an initial reading

The table in the main paper gives the upper bound. For the lower bound identify states whose marks agree after every word, including the empty word. There is an induced operation on the classes because the same operation may be prefixed to any word. The two properties and any failure are unchanged. Work on this reduced set S. We can now conclude that states whose marks always agree are the same state.

With just two marks or fewer, comparing each endpoint with the initial mark already settles every comparison. So at least three different marks occur.

For a word w, write Sw for the set of states it can reach from all starts. Take an image E of least possible size. There is a word e with that image which fixes every point of E. Indeed, if E = Sw, applying w again cannot shrink E and cannot take it outside E. On the finite set E, w permutes its elements. A positive power that returns all elements of E to themselves is the required e.

The initial mark and the mark after e agree everywhere because they agree at one point of E. Thus E contains every mark. For every word u, the word ue acts as a permutation on E. Its image there has minimum possible size and is contained in E.

Suppose the marks on E were all different. Take a positive power of ue which fixes E. It preserves the mark globally, since it fixes at least one point. Every state is sent into E and must go to the unique point there with its initial mark. So this power is exactly e as a transformation on S.

Consequently ue commutes with e, its own power. Since ee = e, this gives `ue = eue`. The final e always preserves the mark, so `h(xu) = h(xeu)` for every x and u. In the reduced set x and xe must then be identical. This makes E the entire set and every operation a permutation, precluding separation.

E therefore needs a repeated mark as well as the three different marks. And at least one state must be outside E, since otherwise every operation permutes S. There must be at least five states.

With the initial mark withheld, the three-state example in the main paper suffices. Two states cannot separate the properties. If they have the same mark there is no difference to find. Otherwise the marks distinguish the two states. Any nonconstant operation then permutes them. Its image contains both possible starts, so by putting that operation first we get the within-path property **including** a reading of either starting state. The two-mark argument applies. If every operation is constant, each nonempty word's report is already independent of the start.

## Twelve states if a return is always possible

Here include the initial mark. The requirement is that for each ordered pair of states **some** word takes the first to the second. It need not be the same word for every pair.

Take the six orders (i,j,k) of three different symbols and a bit d. Report i. Use the following rules.

| Operation | Condition | Next state |
| --- | --- | --- |
| L | Either bit | (j,i,k,0) |
| R | d = 0 | (j,i,k,1) |
| R | d = 1 | (k,i,j,1) |

The first operation reports a symbol different from i, places i second and sets the bit according to the operation. For two runs of the same word there is now a unique renaming of the three symbols matching the two orders. It also matches the initial reports since i has become the second entry. Every subsequent step respects that same renaming. Therefore all agreements along the word are fixed. But L and R from the same old state agree exactly when d was zero.

L reaches bit 0. At bit 0 the operations L and RRL respectively exchange the first two entries and send (i,j,k) to (j,k,i), ending again at bit 0. They generate all six orders. One more R reaches any desired order with bit 1 by starting from its first-two exchange.

### The lower bound

Continue with the reduced set and E above. Reduction preserves reachability. All permutations of E given by ue form a group G. Composition is again of this form, the identity is available, and inverses are positive powers. For any two points of E there is a word taking one to the other. Following it by e does not change the destination. Thus G acts transitively on E.

Two permutations in G agreeing in mark at one input agree in mark everywhere on E. To see this, follow the inverse of the first with the second. This word preserves the mark at one point. The initial-report premise makes it preserve the mark at every point. Apply it to the results of the first permutation.

Let H consist of those members of G preserving the marks throughout E. If two points have the same mark, a member of G taking one to the other preserves one mark and hence belongs to H. Thus the sets of points with a given mark are the orbits of H. Every member of G fixing a point belongs to H too. For any two points, conjugating by a permutation carrying one to the other gives a bijection between their stabilizers in G. Those stabilizers are already contained in H. For any point in an H orbit the number of permutations in H sending it to a specified point of the orbit is the size of its stabilizer. So the orbit has size equal to the size of H divided by that stabilizer size. All mark classes on E thus have equal size. Since one repeats, each repeats. So E contains at least six points.

### Why at least two images are needed

The following argument works with either convention for the initial report. Work directly with the states and a least image E. Any word u sends E bijectively to Eu. There is a word p which undoes this move **on E**. To see this, choose an operation sequence e that maps all states onto E and fixes E, as above. Then ue permutes E. For p take e followed by a word implementing the inverse of ue on E.

Fix a comparison u,v between two continuations. Starting in E, the reports after u and upv are on a single path and the latter equals the report after v from the original start. Their agreement must therefore be constant throughout E. Without an initial report both u and v are nonempty. With an initial report a comparison involving the empty word is already a within-path comparison.

Every state belongs to some least image. From E reach it by a suitable word w, and Ew is again a least image. If two starts disagree on the comparison between u and v, any two least images containing them respectively must be disjoint, since the answer is constant throughout each. We need two such images. With the initial mark, the preceding argument on the reduced machine gives size at least six for each, hence twelve states in total.

## Four states for a return with the initial mark withheld

A least image cannot have size one in a separating machine where every state is reachable from every other. Otherwise a sequence can take all starts to one state. Following this by suitable further operations can take all of them to **any specified state** t. Call that combined sequence r. Compare u with ur, for any nonempty u. The second report is always the mark of t. Choose t to be the state after u from some one start. The within-path condition now makes the report after u the same from every start. This is true for every such u, precluding separation. By the preceding argument, at least two disjoint images of size at least two are needed.

Four suffice. Use two bits (i,d) with mark i. L takes (i,d) to (i,0). R takes it to (i,1) when d = 0 and to (1−i,1) when d = 1. After the first operation the second bit is determined by the letter just read. Thereafter the reported bit changes exactly when two R operations are consecutive. That fixes every equality between reported positions. But the two possible first reports agree precisely when the initial d was zero.

L reaches d = 0 without changing i. From d = 0 the word RRL reverses i and leaves d = 0. A final R can set d = 1 while retaining the desired i. Thus every state can reach every other. Giving an initial report would allow the first R to preserve it at one start and change it at another, defeating the premise.

The very same construction works if both bits are reported after each operation. The second bit at any reported position is fixed by the corresponding letter, so adding it cannot disturb the within-path condition. Compare L with RL. Both ends have second bit 0. The first bits agree precisely when the initial d was zero.

## How long a disagreement can hide

### Comparing two continuations

For each word w ending in a report, let its column be the function taking s to `h(sw)`. Start with the empty word if its mark is supplied, or with all one-letter words if it is not. Grow the set of distinct columns by putting one letter in front of each word. This works because the column of aw is the column of w evaluated after operation a. Equal columns stay equal under this change and columns differing everywhere still differ everywhere.

The desired property fails just when two different columns agree at some start. As long as this has not happened, at most k distinct columns exist, since at a fixed start they must all differ. If a layer adds no new column we have closure.

Start at depth 0 or 1 as appropriate and take k−1 more layers. If no failure and no earlier closure occurred we must now have k columns, at least k−1 of which were present one layer earlier. For any fixed letter a, putting a in front of those k−1 earlier representatives produces k−1 distinct members of the known set. The image of the remaining column must differ from all k−1 everywhere. At each start only one mark remains, given by the one unused column. Thus there will be no additional column. This proves the stated bounds, even for an infinite internal state space. Finite lengths alone do not make inspection of infinitely many states or operations effective.

To see sharpness, take a single operation cycling through k−1 states with different marks. Add one state with the remaining mark leading directly into that cycle. With the initial mark included every path shows distinct marks up to and including step k−2. At step k−1 the cycle starts have returned to their original marks and the extra state has not. To withhold the initial report while keeping this same example, add a predecessor to the extra state. The first step then reaches any of the original states. The first failure is at step k.

### The same bound when every single path agrees

Here k ≥ 3. Make two cycles of length k−1. At positions 0 through k−3 both show the corresponding number. At position k−2 one cycle shows k−2 and the other k−1. R advances and L holds throughout both cycles.

Add two states of mark 0 outside the cycles. L interchanges these two states. R sends one to position 1 on one cycle and the other to position 1 on the other. Every single run agrees on exactly the positions separated by a multiple of k−1 occurrences of R. The extra states select which cycle will be followed at the first R.

With an initial report, compare k−2 occurrences of R against L followed by the same k−2 occurrences. They agree from the cycles and disagree from either extra state. Shorter pairs cannot separate. Within the cycles comparisons are fixed by the count of R. From the extra states the two cycles have identical displays until k−2 advances have occurred. At length at most k−2 there is only one word making that many advances.

Without an initial report, delay all marks by one operation. The new states are pairs (x,p), where x is any old state and p any mark. The display is p. Each operation a maps (x,p) to (xa,h(x)). Every nonempty word now reports the old mark for that word with its final letter removed. All positive reports on one path reproduce the old path with its initial report. The first separating pair thus needs length k.

For k = 2 no separation is possible with an initial mark. Without an initial mark under the path premise, if all first-operation comparisons across continuations are fixed then every later mark either agrees with the first or is its unique alternative, so all comparisons are fixed. A failure then already has paths of length one.

### Comparing two positions on one path

Suppose the machine has n states. If an agreement on a single path changes with the start, begin instead at the earlier compared position in both runs. This is possible because all starting states are allowed. Without an initial report, begin one operation earlier, retaining the same first letter for the two runs.

Let p and q be the states at the earlier compared position. In one copy of the machine flag the states with the mark of p. In another flag the states with the mark of q. Seek a common suffix that carries exactly one of p and q to a flagged state of its own copy.

Partition the 2n states by their flags, then repeatedly split classes whenever the same letter takes two members into different classes. After j rounds of simultaneous refinement, two states remain together just when no word of length at most j separates their flags. This follows by removing the first letter. A round without any split is final. A failure requires both flags and starts with two classes, so at most 2n−2 rounds with splits are possible. Add the initial operation when required. The bounds concern witness length, independent of the means a recipient might have to find one.

With only two marks, the pattern of adjacent agreements and differences determines every comparison along the sequence. Each difference switches to the unique other mark. If one earlier-later comparison varies with the start, at least one adjacent comparison must vary. Move its earlier position to the beginning as above. This takes at most one operation with an initial report or two without it.

Three marks suffice to conceal a failure for as long as desired. Give p mark 1, q mark 2 and states z₀ through zₗ₋₁ and r mark 0, for any positive integer l. Operation a sends p to z₀, q to r, every z to p, and r to q. Operation b advances along the z chain into r, fixing p, q and r.

Until l occurrences of b can intervene between two successive a operations, every run alternates its pair of marks at a and holds at b. Leading b operations can determine which pair before the first a. With fewer than l intervening b operations the new z₀ after leaving p cannot reach r before returning to p. But a followed by l copies of b followed by a ends at q from either p or q. Only q has returned to its original mark. This first difference needs l+2 operations with the initial report. With no initial report prepend a, starting from z₀ and r to reach p and q respectively. The extra reported position costs one operation.

The short limit on comparing two continuations therefore cannot be transferred to a search confined to two positions in a single sequence. All these arguments concern what the stated machine permits. No recipient in the experiments was equipped with this proof.
