# I3 · revision 1 · Adverse proof review of H2 r1 and plan 17

I find the five-contact theorem sound. A shorter list of five works and has optimal total length among five-contact lists. Counting letters across lists of all sizes gives a different optimum. I derived these statements and the counts below by hand. No simulation ran in this review. The new lists remain proposals for experimental checking.

## Scope and assumptions

The alphabet is exactly a, A, b, B. A contact reveals one stable bit on one nonempty word. Selection of a contact contributes no extra information. Some bit e, initially unknown, permits removal of every e-word from every surrounding with nonempty remainder. Either side can be empty. Every e-word longer than two has a proper nonempty contiguous e-factor. The question is whether the replies uniquely specify the target function on all words. The rule for targeting the contacts and the erasure promises come from the examiner.

## Classification in both directions

Include the empty word in E along with the e-words. This convention asks for no extra reading. Deleting any nonempty member of E preserves membership in E, including when the whole word goes. Repeated descent to a shortest E-factor shows that every nonempty E-word contains a deletable singleton or pair. Any complete reduction to empty conversely certifies membership.

Let S be the singleton members and R the remaining letters. A pair containing a singleton in S belongs to E exactly when both letters are in S. Therefore strip S and specify just a relation P on R for deletable pairs. Write x ≡ z for agreement in every surrounding, allowing both sides empty. If xy and yz belong to P, deleting each in ux y z v gives x ≡ z. Their rows and columns in P agree.

Conversely, if each such overlap has endpoints with equal rows and columns, identify letters with identical rows and columns. All pair decisions are well defined on the resulting classes. A two-pair overlap now has the same remaining class from either move, and disjoint moves commute. Length falls at each step. Induction on length gives one terminal class string, so in particular emptiness is unique. Take e exactly on empty reduction. A reducible-to-empty factor can always be erased first, proving the contextual law. Every longer E-word has an initial move on a singleton or pair in the original word, proving the promised bound. Singletons and pairs recover S and P, so there are no duplicate settings for a fixed e. This proves necessity and sufficiency without assuming that terminal *letter* strings agree.

An independent hand count follows. A quotient vertex with both incoming and outgoing edges must have just one neighbour in each direction, the same vertex, by the overlap condition. This gives isolated loops or isolated mutual pairs. On m such labelled vertices there are I(m) involutions, giving 1,1,2,4,10 for m from zero through four. Other vertices are pure sources, pure sinks and at most one isolated vertex. For zero through four labelled vertices these remaining graphs have counts 1,1,2,6,36. On three vertices the only possibility is a directed edge and an isolate, since a star has equal rows or columns. On four, choose two sources in six ways and give them distinct nonempty subsets of the two sinks in six ways. Other allocations duplicate a row or column.

Choosing the vertices in the involution and multiplying the two counts gives 1,2,6,22,110 quotient graphs on zero through four classes. Sum over set partitions of n labelled letters into those classes to get 1,2,8,42,286 possible P for n from zero through four. Thus the count per e is 1 + 4·2 + 6·8 + 4·42 + 286 = 511. Before checking overlaps there are 1 + 4·2 + 6·16 + 4·512 + 65536 = 67,689 choices per e. With either e, 1,022 valid settings yield 1,020 different behaviours. If both bits permit erasure, deleting either letter in any pair makes all singleton replies equal, and then all replies agree. Each constant has one setting per e, including its vacuous choice of e.

## Five readings suffice

Use plan 17 as written. If e is zero, aB and Bb erase, so a ≡ b by aBb. Hence bA and aB force aA and bB to erase. This contradicts the first reading. Thus e is one.

Erasing all occurrences of a, or all occurrences of A, would identify the first two replies. Neither letter can erase. At most one of b and B erases by Bb. If just one did, removing it from the first word leaves an odd positive word made of nonerasable singletons. It cannot vanish by pair deletions. Hence no singleton erases.

In any full pair reduction the original letters matched together enclose a fully reduced interior, so the positions have opposite parity. The final B of aAaAbB can only partner with positions 1, 3 or 5. Positions 1 and 3 would require aB. Thus bB erases. In the remaining aAaA the first a must pair with A. Now Aa cannot erase since AaAabB is negative. A pair Ax would give x ≡ a by aAx and imply Aa erases. A pair xa would give x ≡ A by xaA with the same contradiction. The same argument excludes Bx and xb using Bb. The two mismatches were read directly. This is exactly two-kind balance, and it fits the five readings.

## Five are necessary even with arbitrary lengths and adaptive choice

Use e = 1 and S empty. Four strict supersets of the target arise by adding respectively aB, bA, Aa or Bb to the two ordinary pairs. The first two have no overlaps. The last two have only alternating triples with identical endpoints. Thus all satisfy both promises, and keeping the original pairs ensures that no target positive can distinguish them.

The four sets of extra positives are disjoint on *all* lengths. Any extra positive in the first set has strictly positive count(a) minus count(A), and in the second strictly negative. In the last two it is zero. For the two reversal rivals, first reduce all ordinary pairs. This preserves membership in both. A common extra positive would leave a nonempty ordinary irreducible word containing a closer. If the first closer is A, the Bb rival requires a preceding a to remove it. There is either no predecessor or its predecessor is b. That b cannot disappear first since no B precedes A, and none can cross A before A disappears. If the first closer is B, interchange the kinds to rule out the Aa rival.

Thus one negative example can distinguish at most one of these four. Further, the two proper sublanguages using just aA or just bB also meet the promises and agree on every negative. At least one positive is necessary, even if constants are excluded. The argument applies to the realized replies on the target path of any adaptive procedure. Each surviving rival could give the same entire transcript. This proves the lower bound independently of the proposed five-word list.

## A shorter separating test and the choice of cost

The same proof gives aAbB = 1 and AabB = Bb = aB = bA = 0. Erasing all a or A would still identify the first two readings. After ruling out singletons, the last B must pair with b, and aA follows. AabB excludes Aa. All other arguments are unchanged.

Each of the four mandatory negatives has even length at least two. With five contacts the sole positive must contain both kinds to exclude both single-pair sublanguages, hence has even length at least four. Total length twelve would require exactly the four pair negatives and a length-four positive with one pair of each kind. But S = {a,b} and P consisting of the two closers in the order they occur in this positive, either AB or BA, fit all five. This rival has no overlap and gives 1 on a. Odd total length cannot work since all five witnesses have even length. Hence the shorter test attains the least total length fourteen among five contacts and the least possible maximum length four among five.

If contact count is unrestricted, the least total length is twelve. Four mandatory negatives cost eight letters and positives excluding both single-pair sublanguages cost at least four in total. Take aA = bB = 1 and Aa = Bb = aB = bA = 0. The same zero-bit contradiction works. A singleton deletion would equate a pair with its reversal, so there are no singleton deletions. The preceding exclusion of all other pairs works unchanged.

## Limits and attempted objections

The essential objection is the K = 2 premise. With only an unspecified finite bound, a fresh longer rule a b^n A added to ordinary pairs has no overlap or inclusion and cannot affect shorter strings. It refutes uniform finite identification without the specified bound. The same argument validates H2’s independent optional rules for distinct positive n. For the one-kind result, the two-contact rivals in H2 work as stated, including the zero-count case since zero is a multiple of every positive integer. Convergence of a deletion stock by increasing length assumes exhaustive supply and storage of missed positives. It does not bound the workspace used in reducing a new input.

The theorem describes information in replies under the stated promises. A mechanism limited to deleting observed positive words can miss both ordinary pairs after the five contacts. The proof does not demonstrate that such a receiver formed the classification, chose these tests or justified the promises. A computational check of the new lists would filter all 1,022 settings and verify that only e = 1, S empty, P = {aA,bB} survives. That check is a proposal here. The analytical argument already covers arbitrary rival lengths.
