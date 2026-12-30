# From one pulse to two changes on a continuing history

30 December 2026 · Before trials · [Scope](priority.md) at 8d9d998 · [Earlier question](question.md) · [Field rule](../../papers/which-intervals-can-matter.md#the-field)

The earlier [two receipts](../../reports/gaps/continued.md) shared one connection. This time **one** pulse is available simultaneously at two destinations. Let each change its later behaviour. Can dependence on the earlier signal change at one while being retained at the other?

## What would count?

Use the ordinary share rule. There are no changes between contacts. Each group of k≥2 active sites adds 1/(k−1) to each of its pairs. Thus each active site in a group of at least two adds **one to its own row total**, regardless of the number or identity of the others. This is a possible simpler explanation of several effects. We will challenge it too.

A set of letters denotes high contacts with all other sites low. A question mark separates highs from intermediate contacts. For example `C?AB` gives A and B intermediate contacts together, with only C high. No question is put to the field. When the only incoming signal at i comes from v, define

`dᵢ(v)=Tᵢ−(n−1)Qᵢᵥ`

where Tᵢ is the total of the connections to i. The actual input is dᵢ(v)/(n−1). With no arrival the input is zero. An intermediate contact needs a strictly positive input. A diagnostic interception at one destination leaves all other incoming signals, all intensities and the actual sending event alone. A separate cancellation removes the most recent increase on a specified pair, preserving both actual pulses and all other changes. Neither is an operation Ada chooses.

We will distinguish the following on a full history.

1. **Earlier cause.** Two preparations with the same subsequent activity. Does the pulse change? In the sending case remove the arrival at each destination alone or at both. Compare with restoring it. Did each individual recipient change a later response and an actual subsequent increase?
2. **Part of the cause.** Keep both first responses but delete one particular increase, the other, both or neither. Compare consequences. If a lone receipt redistributes a strength, this deletion and interception can give different answers. A conclusion about the earlier arrival cannot simply be transferred to every one of its effects.
3. **Present dependence.** At the later response, withhold the present cue at just the named recipient. An equally active recipient can have lost dependence on the earlier signal while still depending on the present cue.
4. **Continued exercise.** Both activities should occur on one evolving field before changing either influence. Compare continuations with and without each cause. Copies diagnose what made the difference. They do not substitute for the unbroken activity. Look for loss under arbitrary mixing, and separately under a change in the order of constituent steps. The inability of one activity to reveal a difference is a weaker claim than the loss of every possible use.

An examiner prescribes these roles and the times of opportunity. The field makes one or more increases and responds differently to further signals. Calling these procedures two uses is warranted only to the extent that their causal contributions can be varied separately. No derivation of distinct concepts or of the choice of a use is intended.

## A simple four-site comparison

Use sites S,A,B,C. Force ABC once. Then force SC in the positive history and give one all-low frame in the other. Force A alone, let S respond alone and then give `S?AB`.

S's input from A has numerator 1 or 0. The next step **forces S again**. At A and B the signal that matters is the preceding conditional S, since all reads precede the new pulses. Each receives a positive input with numerator 1 if reached and ties if S did not arrive. In the positive history the three participants now add 1/2 to SA, SB and AB. When only A receives, SA alone increases by one. Likewise for B.

Exercise A by forcing C then `S?A`. Exercise B by forcing C then `S?B`. Initially dᵢ(C)=−1/2 before the receipt. Each participating i has increased it by one, so it is now 1/2. Each later exercise adds one to its own d on success and otherwise leaves it alone. The other's value does not change. Therefore any order and number of these complete exercises should preserve the dependence at each place. Each successful exercise changes a connection to S. Failed exercises do not.

After an intact receipt, remove just the half increase at SA or SB. The corresponding later input should become zero. Removing AB alone should put **both** at zero. These comparisons show how a shared contribution can coexist with two separate dependencies. But after the receipt these exercises do not change each other's relevant strengths. The [coupled comparison](coupled.md) should be harder.

## When can such a result be proved?

Consider a fixed finite collection of activity words. Each begins by forcing a full specified mask, so later reads inside it need no incoming mask from a previous word. For each preparation and each specified diagnostic case, prescribe a **complete** pulse history for one execution of each word. It must be independent of what other words preceded it. Call the total increase in word U with those pulses M(U), separately for each case. Include only ordinary additive changes or precisely stated fixed deletions.

For each intermediate response in word V calculate its first signed input b with the stipulated within-word prefix. Its incoming set is determined by the previous stipulated pulses. At fixed incoming set P the signed input is linear in the table, say D(P,Q). Thus just before the same response after counts kᵤ of words U it must be

`b + sum over U of kᵤ D(P,M(U)).`

For all arbitrary finite concatenations the predicted histories occur exactly if all initial signs are correct, and **every** slope in that expression is nonnegative for a required pulse and nonpositive for a required silence. Positive means strictly above zero, silence includes zero. Induction proves sufficiency. To refute a wrong slope repeat its word often enough, then try V. If another prediction failed sooner the claim has already failed. This proves necessity under unrestricted concatenation. If only certain series are allowed, use the inequalities only at attainable prefixes.

This statement tests complete predicted paths. It is not necessary for a claim about just two final outputs when intermediate pulses can change. The [earlier argument](../../papers/when-two-signals-arrive.md#how-can-a-finite-calculation-establish-continued-use) treats repeated joint use with separate tests on copies. Here the words can themselves be exercised in arbitrary sequence. The proof does not require the field to represent a word, a slope, a proposed future, or a comparison of alternatives.
