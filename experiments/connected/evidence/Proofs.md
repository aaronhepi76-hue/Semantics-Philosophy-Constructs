# Conditions, proofs and counterexamples

[Guide](README.md) · [Report](Report.md) · [Evidence](Evidence.md) · [Construction](Construction.md)

These are the investigators' arguments. The recipient has the operations and information specified in each particular study. Reading a proof here does not grant the recipient its conclusion.

## What any construction must leave available

Specify the activity, the possible histories, what the recipient can still reach, what can arrive later, the required time and the allowed results. Include independent records and the effects of obtaining further observations. Suppose that two histories put a deterministic recipient in the same available condition. It must act alike until something accessible differs. If the same act elicits the same delivery and preserves the same accessible differences, repeat the argument after that delivery. No length of such interaction can recover the lost difference.

The general condition concerns **one procedure**. For all histories left alike by the available information, there must be a continuation available to the recipient that serves every one. It can branch on later observations. A different successful method chosen by an informed examiner for each history need never supply such a procedure. If the only acceptable actions on three occasions are respectively {0,1}, {1,2} and {0,2}, each pair of occasions has an action in common. All three together have none.

For exact answers on a fixed finite collection of subsequent inputs, with every input permitted after every history, this has a simple converse when arbitrary readers are allowed. List the answers for each history. Different lists require different states. One label for each distinct list and a reader which looks up the entry suffice. For restricted inputs forbid sharing only where some input common to the histories requires different replies. A group with no such conflict has a reader, obtained by uniting its partial answer lists. Finding a reader or originating its use is an extra problem. See *Computational Semantics*, Derivation 15, and [G1](checks/G1/critique.md).

**Why this is conditional.** If an extra delivery may arrive and exact use of it is required, the range of common demands grows. If it is guaranteed, responding without it may no longer be required. If it can simply be ignored and the obligation is unchanged, its mere availability cannot make the old procedure fail. If silence occurs only for certain histories, silence itself can disclose a distinction. These are different experiments.

## The later reading

Let X be the p possible earlier values and Y the q possible later values. Both are nonempty finite sets. A sender gets a nonempty relation R of still possible pairs. It supplies one record. After that the reader has no other access to R. It receives two arbitrary binary settings f and g, one for each side. It must give forced agreement, forced disagreement or open across the pairs still possible. A faithful delivery of x restricts R to the pairs beginning with x. We count different possible records. This charges nothing for the independently retained sample.

| Permitted later observation | All nonempty relations, two values on each side | Five relations realised with the switches |
| --- | --- | --- |
| A. Never | 11 | 4 |
| B. Optional, with silence always possible | 15 | 5 |
| C. A faithful x guaranteed before use | 9 | 3 |
| D. Either x may be presented, flag the impossible ones | 15 | 5 |

**A.** Draw a line between the two members of each possible pair, keeping the two sides distinct. Include isolated values. Agreement is forced exactly when all values connected by paths have the same assigned bit. For forced disagreement reverse every bit on the later side and do the same check. Hence only the partition into connected groups matters. To separate two different partitions, assign 1 to a whole group in one partition and 0 elsewhere so that two vertices connected in the other get different labels. Agreement holds throughout the first. Somewhere along the second path the labels differ. For arbitrary sizes [O1](checks/O1/argument.md) counts the partitions. Page 15 of the report gives the two-value proof without using this notation.

**B.** A and its distinctions are still required. Within the same partition exactly the same earlier values occur. Different relations therefore have some common earlier value x with a different list of possible y. Deliver that x. Let f always give 0 and g give 1 only on a disputed y. Agreement is forced precisely where y is unavailable. Hence every one of the `2^(p q) − 1` nonempty relations must be distinguished.

**C.** With a faithful x guaranteed, earlier values that cannot occur will never be requested. Fill any missing list with any nonempty list. The resulting `(2^q − 1)^p` records suffice. Relations in which all p earlier values occur already need that many by the same single-row test. [O2](checks/O2/NOTE.md) independently searched the complete two-value problem. There are 729 ways of grouping the fifteen relations into nine compatible sets up to relabelling. No fixed spelling for a representation follows. These nine preserve different information from keeping the two separate lists in series 26.

**D.** A distinct response on a missing row now separates missing from present. The other differences are still detected by a test on one row. This again needs all nonempty relations. A special signal for inconsistency cannot detect every wrongly attached value. The wrong value may itself be permitted.

**Different use.** Require the status of both replies being 1 instead. Let each setting give 1 only on one selected value. Forced 0 says exactly that the corresponding pair is absent. All nonempty relations are then distinguishable immediately. A single fixed comparison has just three possible statuses on consistent inputs. The counts in the table concern the entire specified range of later uses.

## Why the five sets occur in the experiment

Hold the earlier first property and later second property fixed. Let x be the missing earlier property and y the missing later one. Two side readings are x when u = 1, otherwise 0, and y when v = 0, otherwise 0. Each operation sees only its own piece. Here are the possible xy values.

| Side readings | Common switch u = v | Independent u and v |
| --- | --- | --- |
| 00 | 00, 01, 10 | 00, 01, 10, 11 |
| 01 | 01, 11 | 01, 11 |
| 10 | 10, 11 | 10, 11 |
| 11 | Impossible | 11 |

The only immediate equality merger is between the first row's two sets. In B the late x = 1 separates them. In C three sets have both earlier rows present and differ on at least one row. The set {10,11} can share with the full set, and {11} with {01,11}. In D their missing rows must be distinguished. The [separate check](checks/Q1/recount.py) tests all partitions and sufficient families of pairwise conflicts. This calculation counts the representation of just those five sets, with no other route to the switch law or the original readings of the side channels. Series 28 executes the mechanisms, without requiring them to use the smallest possible representation.

If the actual earlier and later pieces are 00 then 01, the two missing values are 00. With a shared switch at 0 the two side readings are 00. Substituting the present second value 1 for the earlier one leaves only 10 and falsely forces disagreement. An intact trial on 01 then 01 supplies that same 1 to the same state and legitimately forces disagreement. A reader of the stated arguments cannot detect the wrong origin. See [Q3](checks/Q3/review.md). By a different route, treating shared-switch calibration as complete for independent switches excludes 11 even though it can actually occur. Agreement with an earlier set of demonstrations does not establish the source law.

## What must continue across two observations?

With four labelled pieces, suppose only earlier A and later B are received. The permitted changes are supplied. For each fixed earlier A, the two possible earlier rows must have disjoint sets of later B readings to recover the earlier row every time. A shared later value gives identical data on the different earlier rows. Conversely, if disjoint the later reading names its unique earlier row within this A group. For binary B the two nonempty sets are opposite singletons. A preserved or a known reversed bit suffices. The relation may differ across A groups.

Each of the two predecessors in one A group can have 15 nonempty successor sets. Of the 225 joint possibilities, 18 separate them, with two assignments of the later B values and three nonempty choices of the other coordinate per predecessor. Across the two A groups, zero, one or two separated groups give respectively 207², 2 × 207 × 18 and 18² change rules. With s separated groups the observations distinguish 2 + s earlier classes. Exactly `2^(2+s)` binary consequences can be constant on those classes. This gives the three counts in [series 25](records/25-totals.json). Knowing only that preservation or reversal held without knowing which permits the two histories to collide again. Recovering both digits leaves an identical replacement possible.

For any positive number n of channels, admit every n-bit tuple whose number of ones is even for one signal and odd for the other. Fix any m fewer than n positions. Choose all but one of the remaining positions freely, then force the last. There are `2^(n−m−1)` completions for either signal. No proper subset distinguishes them. The whole tuple does. This construction shows why joint availability can matter. It sets no minimum count of physical sensors.

## How much syntax is already supplied?

In the first family every mark has a fixed nonnegative number of arguments. A parent receives exactly the binary reply its argument gives as a whole. Each attempted string is tried on a stable source. A malformed one gives the default d. A complete one may also give d. One guaranteed complete expression w includes every mark. Repeating w gives two complete terms, so the resulting invalid contact establishes d. The last mark is necessarily a leaf.

Start with one unfilled argument place. On each mark add its number of arguments minus one. For a whole expression the successive totals are positive until the final zero. Equivalently the sum of the increments is −1 and every proper prefix has nonnegative sum. All possible assignments on w are thus finite in number.

Let P contain the marks occurring anywhere in a nondefault term. **The assignments compatible with every possible contact are exactly the ones keeping w whole and agreeing on the true argument counts of every mark in P.**

1. Take a nondefault whole U, a true part v, and the surrounding expression C with a gap for v. Substitute U for v. If this gives d, then v itself must give d, since substituting an equal reply would have left the nondefault result unchanged. Substituting this new d-valued term for v restores the nondefault reply. Thus either C[U] or C[C[U]] is nondefault.
2. Every proposed assignment consistent with the contacts gives increment sum −1 both to U and to that successful substitution. The increments in the surrounding marks therefore sum to zero. It follows that v has sum −1. Apply this to a node and each child. Subtraction forces the node's true argument count.
3. If a mark is missing from P, w gives d. No nondefault expression can contain a d-valued part, for replacing it with w would expose the missing mark. Each exposed mark therefore gives the other bit on arguments all giving that bit. The nondefault strings are exactly the complete terms made entirely of exposed marks. Assign each remaining mark a constant default operation at any argument count keeping w whole. The entire contact behaviour is unchanged. The case with no nondefault expression is included.

This is a fact about all possible contacts. [A2](checks/A2/argument.md) gives a finite search and explains why the first passing endpoint matters. [D1](checks/D1/derivation.md) handles several faithfully delivered values. If a parent can see extra information, even the answer about whether `qa` is one argument in `pqa` can become inaccessible. In both hidden instruments a successful word is `a` or `pq` followed by a successful word. One uses two unary operations, the other a binary operation with an atomic first argument. [C2](checks/C2/argument.md) constructs both.

## What a clash can make available

Call two strings interchangeable when surrounding either by any fixed left and right strings gives the same reply. Equal effects persist under concatenation. If a particular test separates two candidates, they cannot have the same true effect. No finite number of agreements establishes unrestricted interchangeability without a bound or another argument.

For the ordinary `(pq)*a` case, let `p` go from S to T, `q` return to S and `a` go from S to a final F. A nonempty successful path must start at S and end at F. A nonempty stretch is a path with one of six possible endpoint pairs or fails to be a path anywhere. Prefix and suffix completions can pick out each endpoint pair. Thus there are precisely seven effects. For a single exception and a periodic exception [G3](checks/G3/note.md) proves the two different 43-effect results.

In the automatic procedure a row lists replies in tried surroundings. A conflict between a grouping and the result of a use can supply new surroundings. In the beginning `p` and `q` agree alone but disagree before `qa`. The operation for constructing a distinguishing comparison was supplied. Which concrete comparison became active depended on the contacts. Recording `pqa` with the old operation disconnected does not produce that change.

For a finite number of true effects, retained pieces, increasing tests, a total stable source and eventual exposure of every persistent error, each completed repair forces a new distinguishable row. The number of rows cannot exceed the true count. [E1](checks/E1/argument.md) proves the claim including repairs for inconsistent bracketing. If any word is forever untried, a source changing just its bit preserves all earlier contacts and can still have finitely many effects. The recipient has no general finite certificate. The external stopping condition in the census uses information unavailable to the recipient.

## An unbounded use and its limits

For the balanced one-kind bracket rule, different numbers of unmatched opening marks can always be separated by the appropriate number of closing marks. There are infinitely many effects. A finite associative table of the special kind used in series 10 cannot even reach a first release. A representative of `ab` has a positive reply. It is balanced and acts as an identity under every surrounding. In a finite associative table, if multiplying a by b gives the identity, the operation of multiplying on the left by a is onto, hence one-to-one. Since a times ba equals a times the identity, ba must then equal the identity. Its reply is 0. This is impossible. A growing representation is one way out.

With the supplied erasure law and `a = 0, ab = 1, ba = 0`, erasing 0 would identify `ab` and `ba`. Thus 1 permits erasure. Remove `ab` wherever it occurs. Every nonempty remainder begins with b or ends with a. For b followed by z, prefix `ba`, then remove the crossing `ab` to recover bz. If bz itself could be removed, the same word would give the 0 of `ba`. Thus bz gives 0. The other case follows by appending `ba`. If all material disappears the last pair gave 1. The law applies to every length. The three replies alone do not grant it. See [G2](checks/G2/argument.md), [I1](checks/I1/review.md) and [J2](checks/J2/review.md) for minimality and what follows when the first reading is absent.

For two kinds, `aA` and `bB` may disappear. Beyond any finite ordinary log, a new long rule such as an independently removable `a` followed by many lower-case b marks and then `A` can leave every logged result intact. It has no overlap with itself or the two base pairs. With the stronger bound in [plan 17](plans/17-five.txt), [I3](checks/I3/proof.md) derives the full finite class of possible laws.

Finally suppose a private choice of spelling has gone, the ordinary log includes both basic deletions, future surroundings are arbitrary, and renewed contact on a representative is possible. Removing the two pairs leaves a unique remainder since deletions shorten and disjoint moves commute. Equal remainders therefore suffice for equal replies, including total disappearance. Conversely for each pair of different remainders choose the longer x and insert it into a protected longer pattern. Permit this pattern to be deleted. The same surroundings with the other remainder can never trigger the new rule. The pattern can be made longer than every earlier contact, without overlaps or a new basic deletion at its joins. [J1](checks/J1/proof.md) supplies the construction and the stronger finite-family version. [K1](checks/K1/note.md) checks it. The stable source is the same in the two histories being compared. It may be different for a different pair of remainders. The new rule was already in force when the old readings were received.

Reproducing the bit, reproducing an earlier spelling, and recovering which delivery actually controlled an operation can therefore impose three different requirements. No inference to the necessity of an explicit object register, a universal format, or an explanatory theory follows.
