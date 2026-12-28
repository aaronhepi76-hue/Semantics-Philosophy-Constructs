# J1 r1 · What a lost choice costs

Analytic review of plans 20, 15 and 16. The three supplied checksums passed. No experiment was run. The comparisons below are deductions and proposals for independent replay.

## Exact scope

Write D for ordinary two-kind balance and R for deletion of aA and bB to exhaustion. Let L be any finite record of D containing both positive pairs. Let F(L) contain all stable replies on nonempty words agreeing with L for which every 1-word may be removed in any surroundings leaving a nonempty remainder. The result also holds if each allowed source must have some finite maximum length for its minimal positive words, with no common upper bound imposed.

For every such L and every two possible nonempty selected spellings u,v,

    R(u) = R(v)
    iff
    for every f in F(L) and every p,q, f(p u q) = f(p v q).

Here p,q may be empty. The old selection must remain possible on either history with that same source. For instance, an unrecorded choice among logged operands can satisfy this. If the selected operand's old answer or other effects survive, condition on those effects when comparing candidates.

This is a statement about the least distinctions for a uniform guarantee of a completed bit. The receiver may contact the same stable source on an arbitrary nonempty representative after the loss. It need not store the literal R string. Distinctions held in a pointer, the common record or elsewhere count. Neither exact reproduction of a spelling nor evidence of its historical use is included.

## Proof and a stronger finite case

The two base rules shorten strictly. Distinct simultaneous deletions are disjoint, so either order reaches the same next common descendant. Induction on length gives a unique terminal word. Each step preserves the bit when material remains. If all material goes, the last whole pair has bit 1. Therefore a representative R(u), using aA in place of the empty result, suffices in every frame. There is no empty sensor call.

The converse in plan 20 works as written. Put x first with |x| ≥ |y| and x ≠ y. Then x is nonempty. Choose k larger than the longest recorded length and |x|+2. In

    M = a^k b c x Z B^k

choose lowercase c and uppercase Z to avoid either base deletion at the two joins. Only the start contains a^k. A border shorter than k would end in B while the corresponding prefix ends in a. A longer proper border would require a second a^k. There is no inclusion or overlap with the base rules. All three rules therefore give unique terminal words by the same disjoint-step argument. Accepting complete reduction respects erasure of every accepted word, since its internal reductions can be performed first. A minimal positive must be a rule because any reduction begins with a rule. All recorded words are shorter than M. The comparison frame with y is no longer than M and unequal to it, so M cannot act even after shortening. Fewer than k letters A cannot cancel the opening a's. This proves the separation even when y is empty. For full original spellings reduce their internal base pairs first.

In fact for **each finite family** of candidate residues a **single admissible source** can separate every pair by suitable frames. Take N at least the largest candidate length. For each nonempty candidate x_i give a distinct lowercase code t_i of common length h ≥ 1. Increase k above h, N+2 and the longest observation. Use the base rules together with all

    M_i = a^k b t_i b^(N+1) c_i x_i Z_i B^k.

The same start and end argument excludes overlaps. Codes exclude an inclusion at the common start. Consider frame i with candidate y ≠ x_i and |y| ≤ |x_i|. At most k+N+1 capitals are present. The first use of any M_j requires at least k+1 capitals, so at most N base deletions can precede it. Those deletions cannot eat the N+1 guard b's and reach the code. In detail, the initial lowercase prefix through the guard can only be shortened from the right. At least one guard b remains. The tail after that guard originally has at most N+1 lowercase letters, and h < k. Thus a^k still occurs only at the start, with the code intact. Only M_i could apply. The length and different spelling preclude it. Without such a deletion the opening a's cannot all disappear. Choosing the longer candidate's frame separates each pair, including a pair with the empty residue.

There is **no one source** separating all pairs of distinct ordinary residues at once. D always rejects any surrounding of aB or bA. Every admissible source accepts all D positives. Any source differing from D must accept some additional word, hence a nonempty R residue r. The two representatives r and aA then have identical replies in every frame by erasure, including the empty frame by their own positive replies. This rules out exchanging the quantifiers. The finite-family construction does not imply one universally separating device.

## Prior use and a separating control

For a hand check, take a common D transcript through length four. It contains aB, bA, aaBB and abAB, all 0. Keep both operands and both earlier uses in the transcript. Let a hidden switch choose which operand's reply actually goes to an earlier gate, with the same 0 driving it either way. The old frame a _ B also gave 0 on both. Verify the gate is live separately by altering its input. Keep the gate output, remove only the operative link identifying its operand, and exclude all other routes carrying that choice.

Use the **same** three rules aA, bB, aaaBBB on both histories from the start. There is no change of source. The transcript still agrees. For the later frame aa _ BB the first choice yields aaaBBB = 1, the second aabABB = 0. Even obtaining both fresh answers cannot identify the forgotten choice. Equal remaining states and the same source give equal subsequent queries and replies by induction, also for adaptive procedures. Restore the link and then swap it while holding both recorded answers and the gate fixed. A live recovered choice should change the new answer. Under D alone both operands are impossible in every frame because their adjacent mismatch cannot be balanced. This control isolates the need for coverage across compatible sources. For any longer finite ordinary history replace the third rule by a^m B^m with 2m beyond that history, using a^(m−1) _ B^(m−1).

If an earlier **successful completed use** is wanted, Aa and AAaa each give 0 alone, both give 1 inside aa _ AA, and a _ A gives 1 and 0 respectively even in D. For an earlier **standalone 1** there is no distinction left to force among ordinary positive operands. They all have empty R. If an earlier use retained a unique identifier, the premise of a lost choice fails.

The lower bound can also tolerate different finite pre-loss probes in the two runs of a fixed receiver. If two runs on D reach the same total surviving state, use the union of both finite contact transcripts when choosing k. The extension preserves each earlier query and answer, hence both earlier runs. The same total surviving state still fails on the separating frame. This argument needs the stable bit port to be the only source influence and requires both histories to remain admissible. It does not infer anything about receiver states reached solely on nonordinary histories.

## Strongest objection and uncertainty

Knowing that D itself is the only possible source invalidates necessity for aB versus bA. An upper bound of two plus all ordinary readings through two suffices to force D. The bound alone with only the two positive pairs does not, as acceptance of every even length shows. Without a fresh contact or a sufficiently informative additional law, even a preserved representative can leave the new bit open between D and the extension. If the old positive pairs can cease to be erasable, sufficiency can fail too. The checks concern an investigator's proof of what can be recovered under specified grants. Whether a particular apparatus really retained a live dependency, or can construct and use a representative, requires an intervention on that apparatus.
