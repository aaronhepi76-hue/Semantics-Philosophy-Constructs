# How many different pasts must the recipient retain?

30 December 2026 · [Ordinary field and definitions](one-signal-two-uses.md) · [Report](../reports/two-receipts/postponed.md) · [Replays](../experiments/two-uses/README.md)

Consider one sending site S and m≥2 recipients. We want a separate later effect at each recipient of **one pulse** of S. Hold the field state fixed just before delivery. S alone has sent. On alternative histories intercept that delivery at any subset of recipients, so each reached recipient fires and each missed recipient is quiet. Give all other contacts identically. After receipt, require that ordinary further contacts can in principle distinguish all 2ᵐ alternatives by their labelled pulses. First require the very next step to force a common pulse set, consuming no information about which sites fired. Then relax just that requirement.

## An extra site or an extra step

With the immediate replacement, **m+2 sites are necessary and sufficient** for this task in this field.

With S and m recipients alone, S either fires or stays quiet during receipt independently of those interceptions. If quiet, no receipt and any single receipt leave no pairwise change. If active, no receipt leaves no change and full receipt adds the same amount to every connection. Uniform additions to all pairs leave every D unchanged because the change in the average cancels the change on each active connection. After forced replacement even the pulses agree. In either case at least two alternatives are then indistinguishable by induction under every ordinary continuation.

This bound can fail with just **one intermediate step** before replacement. Use m+1 sites and take b=m+2. Force all recipients together (m−1)b times, so every connection between them is b and all links to S are zero. Force S. At receipt keep S high and recipients intermediate, with deliveries only to U. Now give S low and every recipient intermediate. Then force S alone to replace the active set.

For a nonempty proper subset U, the row of S has increased precisely on that subset by 1/|U| and the extra step does not touch this row. Cue S with each recipient alone, giving S intermediate alone on the next step. No pairs change. The signed numerator for S is 1−m/|U| on a member and one on a nonmember. Both extremes give all zero responses. On full receipt the gain has been uniform, the extra step has no active recipient, and on empty receipt the extra step has activated all recipients together. The second case has therefore added one more unit to each recipient's total when the uniform gain is factored out. Force SA b times, then S alone, then A intermediate alone. For A on S the initial numerator was (m−1)b and each forced SA subtracts m−1. This leaves zero in the full case and one in the empty case. Thus **one common sequence** distinguishes every subset. We have not shown indefinite separate uses at m+1 sites. Here the initial S was forced. With S high during receipt and immediate replacement, all nonempty proper subsets already have the stated member and nonmember responses at S. Only empty and full give the same all-silent replies. Dropping either extreme from the requirement therefore suffices for distinguishability with m+1 sites even without the extra responsive step.

## Sufficiency with continued use

For immediate replacement add one site C. We now use a conditional sender. Put

`z = T_S−(m+1)Q_SC,    dᵢ = Tᵢ−(m+1)QᵢS,    rᵢ = dᵢ−(m−1/m).`

Start from blank. Force S together with all recipients once, then all recipients without S exactly m times. Each i has Tᵢ=m+1 and QᵢS=1/m, so rᵢ=0. The sender has z=1. Add a blank contact for the positive preparation, or SC for a negative control with z=1−m. At a cycle boundary in the positive family use the following contacts.

1. Give C, then `?S`, then C high with the recipients intermediate. Each reached recipient responds as dᵢ=m−1/m+rᵢ>0. The subset can equally be realised by low contacts at the excluded recipients. Write uᵢ=1 for an actual participant and zero otherwise. Its dᵢ goes up by uᵢ. Without the high partner a sole recipient could fail to change anything.
2. Force each pair Si once in a fixed order. The very first pair replaces the previous pulses. Each dᵢ drops by m to rᵢ+uᵢ−1/m. The sender's z rises by m.
3. Offer any finite list of complete activities. The activity for i has m−1 repetitions of `S, C?i` and one `S, S?i`. When dᵢ>0, the first m−1 responses each raise it by one. The final response brings it down by m. These m responses together reduce it by one. When dᵢ≤0, all m are silent and dᵢ stays put. No other recipient's d changes. Every final success raises z by one.
4. Force all recipients together m times, then SC. Each dᵢ goes up by m. The sender loses m in z, thus remaining positive at the boundary. The negative preparation with no initial sending, zero counts and no successes stays negative at this boundary.

Hence, if aᵢ is the number of complete opportunities offered to i in this cycle, the boundary rule in the positive family is exactly

`rᵢ next = max(0,rᵢ + uᵢ − aᵢ).`

This proves nonnegativity and the assumed sender behaviour inductively. The j-th activity at i succeeds precisely when j≤rᵢ+uᵢ. In particular, with one opportunity at each recipient in each cycle and initially zero counts, the m outcomes identify the subset in every cycle and the counts return to zero. These are successive actual responses on one field. The word defining an opportunity and the selection of contacts remain external.

## Size of an exact description

For all subsequent complete cycles, with labelled pulses as the record, the exact number of distinguishable histories after k cycles in the positive family is **(k+1)ᵐ**. Each coordinate can independently range from zero to k by arranging receipts and offering no activities yet. Different vectors are exposed by one common cycle offering no new receipts, then k activities at each site. Equal vectors entail identical subsequent pulses by the boundary calculation. The claim starts at a cycle boundary and allows no external memory of prior inputs to help a replacement. An internal state capable of that exact prediction for unrestricted k cannot be finite. The field itself has unbounded rational strengths. No claim of indefinite storage in a finite physical device follows.

Even within complete cycles it matters which site is newly reached. A new receipt at i leaves the pulses and increases of the first rᵢ complete activities unchanged, changes them at the next if offered, and leaves the remaining pulse sequence unchanged once both counts have reached zero. The input at the first opportunity has already changed. If rᵢ=37 was acquired with no uses yet, removing a different one of those receipts now leaves 37 successes available with the new receipt and only 36 without. The destination of later **opportunities** is supplied. Nothing in the construction identifies which particular occasion is consumed first.

**An identical final table need not settle a question about dependence.** Give A alone two receipts over two cycles. Offer one activity at A in the first cycle in one history and in the second in the other. Both give identical forced changes and the same two receipts and one success, in different orders. Both close with the same pulses and r_A=1. Now withhold just the first receipt in each. In the first history the activity fails and the second receipt remains unused. In the second history the activity uses what the second receipt supplies, leaving zero. An ordinary next cycle with no new receipts can expose this difference on the altered copies. The original histories remain indistinguishable by any ordinary future. This hand consequence is outside the count of ordinary future replies. It calls for a separate treatment of [a change to the past](../agenda/receipt-history/question.md).

### Why an interrupted activity is different

Take one receipt at i from rᵢ=0 and a single complete opportunity. Suppress only the final increase Si, keeping the pulses. This omits a subtraction of m and leaves rᵢ=m after closing. With no intervening exercise or new receipt, exactly m further activities will succeed if offered in the next cycle. Extra complete activities in the current cycle consume the corresponding number first. These are sufficient starting conditions. More generally, if one final increase of a successful activity is omitted and all else is ordinary, the ending count at i is max(0,rᵢ+uᵢ−aᵢ+m). Before that success no opportunity at i could have failed, and the omission leaves m extra units, so the remaining opportunities consume them in the same way. A carried count of one with no new receipt and one successful activity produces the same m. This corrects the “only if” in the [pre-trial amendment](../agenda/two-receipts/amendments.md). Withhold instead one of the earlier m−1 singleton cues locally. The later reads up to and including the final one remain positive. A unit increase was lost, giving rᵢ=−1. A fresh receipt next cycle followed by one activity gives dᵢ=−1/m at the first read, so all its responses are quiet. After closing rᵢ=0. Another such cycle succeeds. This direct derivation relies on m−1/m−1>0 at the first new receipt. It is outside the induction for complete activities.

## When do totals stop sufficing?

Let sᵢ be the number of successful complete activities so far. There have been sᵢ+rᵢ receipts at i, m participations per success and m+1 forced participations per cycle in addition to the initial m+1. Consequently

`Tᵢ = (k+1)(m+1) + (m+1)sᵢ + rᵢ.`

Through k=m a recipient's total alone gives rᵢ as its remainder modulo m+1. At k=m+1, equal Tᵢ with unequal rᵢ requires a difference of m+1, hence counts k and zero. A site with count k must have received every time and never had an opportunity. Therefore, **with identical offered lists** the other history cannot have had the one extra success required by the equality. This gives lower bounds of m+1 cycles for varying the lists and m+2 for keeping them the same.

Both are attained. Exchange A and B throughout the receipt histories below. All unmentioned sites have no receipts or activities.

* Vary the first opportunity. Give AB at first receipt and offer A alone. Give B alone at each of m further receipts, with no opportunities. For the second history give AB then offer B, followed by A alone m times.
* Keep the list fixed. Give A alone at first receipt and offer A then B. Give B alone at each of m+1 further receipts with no opportunities. Exchange only the receipts, still offering A then B in the first cycle.

In each pair, one site has one success, the other m+1 unconsumed receipts. The total for each is the same across histories. S always gets one additional unit due to success, and C has the same number of participations at receipts and at successful activities. Thus **all** totals agree. The next A opportunity without new receipt gives −1/m or m+1−1/m. The earlier [four-cycle example](../agenda/two-receipts/amendments.md) for m=2 is sharp for the second comparison alone. The first comparison and its shorter limit emerged on checking the [mixed orders](../experiments/two-uses/evidence/defer.json).

## What remains outside the stipulated activities?

After a single cycle with just A or just B receiving, exercise each once. All r and z values agree across the two histories. Nevertheless forcing A then giving `C?S` produces signed numerator −m−1/m or 1−1/m at S. Indeed S gained m from the forced pairs, one from a success and one from SC, and Q_SA is 1/m+1 plus one precisely when A succeeded. Only the second history produces an additional SC.

With two cycles and **every total equal** there is a stronger example. At m=4 let the two receipts be AB then DE, or AD then BE. Offer everyone once per cycle. In both cases all r are zero and T_A=20 at the boundary. AB has 1/4 from the preparation with S and 12 thirds from the three sets of four forced groups of recipients. It has a further half only in the first history. In the next full receipt it gains 1/4 and A's total gains one, then a further two from the forced SA and first success with C. Pause the first activity here. On a B singleton, A sees 23−5×5=−2 or 23−5×4½=1/2. Responding with C high therefore causes an extra AC unit just in the second history. The remaining intermediate contacts succeed on both. At closing only the second history has one extra activity available at A. [Exchange and removal tests](../experiments/two-uses/evidence/pairs.json) track both changes. After removing only that extra AC unit the end of cycle three has T_A=30, with AB now 5+4/3 or 9/2+4/3. Another B cue gives numerators −5/3 and 5/6. The stored pairing still affects the possible response. This final probe is a hand deduction.

Reversing either of the two original receipt orders instead produces equal final tables and masks. The additions commute here because each cycle starts with zero counts, positive z, and fixed lists of activities. This stronger loss of order holds for **every** ordinary continuation from these states. One must name the permitted future activities before claiming that any smaller description captures all that has survived.
