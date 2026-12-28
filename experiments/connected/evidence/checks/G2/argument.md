# G2 · revision 1 · Three replies and one general erasure condition

Analytic construction from plans 10 and 13, E1 r1 and F2 r1. No trial ran. The claim concerns a proposed recipient and an examiner's proof.

## What has to come from outside

Keep the stable bit for each nonempty string over a,b. Supply one extra condition.

> At least one of the two bit values marks pieces that may always be erased. For every piece x bearing that value and every u,v with uv nonempty, the bits on uxv and uv agree.

The value is unspecified. No letter order, bracket roles, depth, grammar or list of erasable pieces is supplied. The condition is substantial. It applies to pieces of *every* length. For example, words containing an even number of a's can also signal erasure, with either polarity. The condition alone does not imply an infinite number of classes.

Supply storage that can grow, concatenation, matching, deletion and the following automatic consequences. The examiner arranges the contacts. The recipient generates no questions.

* A recorded x cannot bear the erasure value if deleting x equates two recorded, oppositely marked strings, even through several deletions. Record the conflict against its bit.
* Once one value remains, allow deletion of pieces bearing it. Keep an empty expression as a formal identity. A nonempty word reducing to empty reads the erasure value. To see this, append a known erasable piece. Deleting that piece gives the original word, while making the reductions first leaves the appended piece. This requires no answer on empty.
* Let s have the opposite value. If sx or xs reduces to x, for x nonempty, x must also have the opposite value. For instance sx has x's bit by reduction. If x bore the erasure value, removing x would give s's bit as well, a conflict.

The last rule is a general consequence about concatenation. It has no specified partner, letter or orientation. These rules need not decide every input under the condition. Leave unresolved cases open. A conflict that rules out both values invalidates the grant or the record.

## Formation and use before any further whole reply

Take a=0, ab=1, ba=0. Deleting a would identify ab and ba through b. There need be no reading on b. Hence 0 is excluded. The recipient now has ab as a deletion and a, ba as opposite pieces. On a new expression it deletes ab repeatedly. If anything remains, it tries the opposite pieces on the two sides and checks for reduction back to that same residue. This is finite work on each finite input. No table of all products is required.

For example aabb reduces to ab and then empty. It reads 1. The residue of abba is ba. For a fresh residue bbaa, placing ba before it gives babbaa, which reduces to bbaa, so it reads 0. Blocking use of the recorded a leaves the initial erasure value unresolved. Restoring it resolves the conflict again. Exchanging the replies for ab and ba with a=0 instead gives ba as the deletion. These are proposed checks.

## What the examiner can prove

Every deletion shortens the spelling. Any two occurrences of ab are disjoint, so deleting either first permits deleting the other next. Induction on length gives one final residue. It has the form bⁱaʲ. Every nonempty such residue starts in b or ends in a. In the first case placing ba before it creates an ab whose deletion restores the residue. In the second case placing ba after it does the same. Thus the rules give 0 on every nonempty residue and 1 on empty for every possible length.

Deleting ab preserves final height and whether any prefix is below zero. No nonempty residue is balanced with all prefixes nonnegative. Thus the result is exactly the stated bracket language. Join two residues and reduce again. By uniqueness the result equals reduction of the whole.

Equal residues therefore agree in every surrounding. For unequal residues bⁱaʲ and bᵏaˡ, choose their order so i ≤ k. Place aⁱ before and bʲ after each. The first reduces to empty. If k > i the second retains an initial b. If k = i a mismatch between j and l remains. Thus residues give exactly the classes for all surroundings. In particular suffix bⁿ selects aⁿ alone among the positive powers of a. E1 rules out a fixed finite associative table. Here every actual use needs only a finite expression whose length can grow.

## Sharpness and objection

Under this particular grant even two arbitrarily long contacts cannot force the whole bracket language. Equal replies permit a constant. Otherwise let x be the accepted word and y the rejected one.

* If x has n ≥ 2 pairs, require balance as before and additionally require that the count of a be divisible by n. Every accepted piece is still erasable. This preserves both answers and rejects ab.
* Otherwise x is ab. If y omits a letter, give 0 exactly when that letter occurs an even number of times. If either letter occurs k ≥ 2 times in y, one may instead give 0 exactly when its count is divisible by k. Each test makes 0 erasable and gives ab=1, y=0. It differs from balance even on a single letter.
* The remaining y is ba. Exchange the bracket roles and complement the bit. Now 0 marks the erasable words and the two replies still agree.

Without the extra condition, success through any chosen finite length leaves a rival. Keep the bracket answers through that length and reject everything longer. This finite language defeats a later positive prediction. It can preserve any fixed initial record from the bracket source by taking the length large enough. The same operations without the condition could issue provisional readings, but no unseen bit would be forced by stability alone. Three is a minimum for contacts under the stated grant, with no claim that the grant is uniquely weakest.
