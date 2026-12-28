# H2 · revision 1 · Bounds under erasure

Independent analytic review of G2 r1 and plans 14 and 15. No trial ran. Count each reply on one nonempty word. Assume a stable total bit, an unspecified erasure bit e, and both sides of a context possibly empty provided some context remains. A part is contiguous. When stated, K bounds the length of every factor-minimal nonempty e-word.

## What the grant buys

Adjoin the empty word to the e-words, giving E. Inserting any member of E preserves membership even in empty context. In the monoid of words identified by agreement in every surrounding for E, the identity class is exactly E. One direction uses insertion, the converse the empty surrounding. Conversely any monoid's identity preimage under a homomorphism gives such an E. The grant supplies substantial information across all lengths.

G2's three readings suffice by its two-sided attachment proof. Two never suffice. Equal replies allow a constant. For opposite replies let x be balanced and y rejected. If x has n≥2 pairs, require balance and pair count divisible by n, preserving erasure and excluding ab. For x=ab choose a letter whose count in y is k≠1, if possible. Assign 0 exactly to counts divisible by max(2,k). This value permits erasure, ab gives 1 and the chosen single letter also gives 1. Otherwise y=ba and complementing balance with the roles reversed works. If e were specified as 1, ab and ba alone would suffice.

## No supplied bound

Plan 15's single new pattern works. A stronger family uses aA, bB and any subset of the words a bⁿ A for n≥1. No pattern contains another or has a proper suffix that is a pattern prefix. Overlapping deletions are impossible, disjoint ones commute, and length decreases. Thus the residue is unique. Reply 1 for empty residue. An accepted piece can first be deleted internally, establishing erasure. Each optional word is positive exactly when chosen and is then minimal. Any finite record leaves all longer choices independent. Even a promise that some finite K exists admits a single late addition to two-kind balance. Infinite subsets give examples with no finite K. No finite stock of actual positive deletions handles those minimal words. This does not exclude other finite procedures.

With e and K known the full stock through K determines the bit by shortening. For K≥2 a mixed pair of opposite singleton readings takes the nonerasable bit. Unanimous singles force a constant if erasable, otherwise a contrary observation identifies e. For K=1, differently marked singletons leave two choices, each permitting erasure exactly for words made solely of letters bearing that value. General erasure guarantees agreement of final bits with complete stock. Residues can differ. For even-length erasure aab leaves a or b. In increasing length, every missed positive must be minimal since otherwise a shorter minimal positive is available and the nonempty remainder stays positive. This proves stabilization of this stock exactly when there are finitely many minimal positives, given exhaustive contact.

## Sharper two-kind result for known K=2

Exactly five readings force ordinary two-kind balance, even with e withheld. Take

    aAaAbB = 1     AaAabB = Bb = aB = bA = 0.

If 0 permits erasure then aB and Bb give a=b in the monoid. Thus bA and aB yield aA and bB as identities, contradicting the first reading. With e=1 neither a nor A is erasable since removing all copies of either equates the first two words. At most one of b,B is erasable by Bb. Removing just that one would leave an odd positive word with only pair deletions available, impossible.

Consequently positives admit complete pair deletions. The first a of aAaAbB must pair with position 2 or 4 since aB is excluded. Either way aA and bB are required, as pairing position 3 with 6 is also excluded. Now Aa is excluded by AaAabB. No other pair can erase. Any pair starting with a closer or ending with an opener would make that letter invertible, forcing Aa or Bb. Both mismatched opening-closing pairs are already excluded.

For necessity, take four rivals adding respectively aB, bA, Aa or Bb to the ordinary pair deletions, accepting empty residue. Each is confluent. The only overlaps for a reversed pair are alternating triples with equal endpoints, and either deletion leaves the same letter. All satisfy K=2. Their extra positives are pairwise disjoint. The two mismatch rivals have opposite strict signs of count(a) minus count(A) on extra positives. Both reversal rivals preserve zero difference. Reduce any common extra positive of the reversal rivals first by ordinary pairs. Its nonempty residue must contain a closer. If the first closer is A, the rival adding Bb needs a preceding a to cancel A. Either A is initial or the preceding letter is b, which cannot disappear before A since no B precedes A. The case of B is symmetric. Thus four distinct negatives are necessary and a constant requires a positive.

The five-contact proof is an examiner's identification result. A recipient restricted to already recorded positive deletions need not derive those pairs. The strongest objection is confusing these two capabilities. The shorter use has not been implemented or tested.
