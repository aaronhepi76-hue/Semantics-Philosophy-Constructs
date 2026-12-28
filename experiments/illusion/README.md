# Can an illusion distinguish two constructions?

[Home](../../README.md) · [Report](../../reports/illusions/README.md) · [Interactive cases](../../reports/illusions/Try-the-cases.html) · [Human studies](../../reports/illusions/sources.md) · [Earlier Series 24](../connected/README.md)

28 December 2026. A reanalysis, a new comparison of three ways to reuse a record, and two finite light studies. The public starting point was commit `5a8e34ea4362e3bc19bbd7a468dcd03734c78fad`. The earlier records are untouched.

## What has to happen for this comparison to count?

We use a deliberately narrow criterion. Identify independently what a later operation is about. Show a definite assignment entering that operation before any relevant feedback. Show that the assignment is false of the specified subject. Now vary the circumstances and predict a pattern of such uses. Here *illusion* means a functional resemblance in that respect. Nothing in this study tests subjective appearance, compulsion in the face of explicit knowledge, or whether Ada understands the mistake.

A missing difference, a set of possible subjects and a verbal slip all fall short of that criterion. An isolated false use is also weaker than a predicted family. The same record can be true as a sequence and false when used as a property of an individual.

Our question is whether **an account of the construction** rules anything out. Ada receives no question about her own reliability, no scores and no instruction to discover an explanation.

## Before the calculations

- The [initial plan](evidence/plan/before.md) identifies known results, the grants and tests against them.
- The [clarifications](evidence/plan/clarifications.md) distinguish the order of the readings from the order of presenting candidate expressions. They note a symmetry with the archive before the new implementation.
- An independent count suggested the [four-table follow-up](evidence/plan/follow-up.md). It was added before implementing that comparison. It was absent from the original prediction.
- The [simultaneous additional reading](evidence/plan/extra-reading.md) was specified after the first light results and before that extension ran.

These are local plans. Their adjacent checksum files allow an exact comparison with the copies used here. They do not independently certify when something was conceived. Independent readers first examined the old result, the mathematical conditions and rival explanations separately. Later checks against the written predictions were informed checks.

## The smallest useful test

Consider the information available **at the time and place of use**. Include earlier states still available, order, context and all further contacts actually allowed by then. Our examiner may know more than the recipient.

1. Put two histories together if the operation gets exactly the same effective input in both. Fix what the activity needs to distinguish apart from the machine's answer.
2. For a finite set of histories, an exact deterministic answer table exists if and only if the required answer is constant within each group. If the required answers differ, one table entry cannot give both. If they agree, write that common answer in the entry. This proves existence of a table. A specific architecture might lack the means to implement it.
3. If the receiver may keep several alternatives, the set of all answers in a group never excludes the true one. A later action can still be definite if all the alternatives permit that action. More generally, intersect the sets of acceptable actions within the group. A single always acceptable action exists exactly when the intersection is nonempty.
4. If the receiver must be correct in a reference history, its use is fixed throughout that group. This gives a prediction about a *particular other history*. Without this requirement, information loss can imply that one answer must fail without telling us which one will fail.

A random operation with the same distribution of outcomes in both histories cannot be certainly correct in both when the acceptable answers are disjoint. A lucky sequence of guesses does not violate this result. For an active recipient compare histories along all permitted sequences of intervening actions if claiming that **no** strategy can distinguish them. Matching a single scripted sequence addresses that sequence only.

A fixed transformation can also discard an available distinction. If the raw readings differ but the retained records coincide, investigate that transition. If the retained records differ but the next act coincides, first check whether the act actually needed the distinction. Nothing here requires three separate processing modules.

## What the historical record settles

The [original plan](../connected/evidence/plans/26-four.txt) explicitly mentions 01 followed by 10 yielding 00. It predates its own run. This was known before the present audit. The [old construction](../connected/evidence/four.py) combines the first column of the old kind with the second column of the later kind. Four expressions have a one-to-one assignment to 00, 01, 10, 11. Calibration makes their individual responses available. The hidden transition stays with the examiner.

| Zero-based row | First kind | Later kind | Received | Selected | What this establishes |
| --- | --- | --- | --- | --- | --- |
| 0 | 00 | 00 | 00 | 00 | An ordinary match |
| 2 | 00 | 10 | 00 | 00 | The first kind can be recovered despite a change |
| 4 | 01 | 00 | 00 | 00 | The selected kind can belong to the later occasion alone |
| 6 | 01 | 10 | 00 | 00 | The selected kind can be absent on both occasions |

These four rows have identical records of formation. In this calibration, 00 denotes the expression `aaB`. The label is ours. Row 197 receives the same two bits under another calibration and selects a different expression. A direct conversion of the last bit to an expression cannot explain these selections.

- **Supplied.** The expressions, two contacts, ordering, comparison, condition for treating the readings together and sixteen later contexts.
- **Formed before the later replies.** The recipient identifies the matching expression and inserts it into all sixteen contexts. The holder is no longer available.
- **Compared afterwards.** The examiner checks the earlier kind and the later replies. For row 6, setting 0 hides the false use. Setting 4 gives 0 instead of the earlier kind's 1. Omitting the second comparison leaves two candidates with different replies in setting 4. Substitution and restoration of the retained expression change and restore the prepared acts.

Of 768 histories, 192 in each category were unchanged, matched the earlier kind only, matched the later kind only or matched neither. These are counts of a deliberately balanced construction. They are not rates for natural environments. In the last two groups the use is false of the earlier kind. Only the final group gives the stronger absent-combination result.

[Historical supply](../connected/evidence/records/24-supply.json) · [Conditions](../connected/evidence/records/24-conditions.jsonl.gz) · [Prepared acts](../connected/evidence/records/24-formed.jsonl.gz) · [Later results](../connected/evidence/records/24-after.jsonl.gz) · [Audit procedure](evidence/audit_old.py) · [Checked examples](evidence/records/audit.json)

The independent audit reads the four historical inputs, fixes their checksums, reconstructs the candidate sets and checks seven routes in sixteen settings per history. That is 86,016 route and setting comparisons. The field `transposed_tables` counts 768 row correspondences across 24 assignments.

## What the new timing comparison adds

[Construction](evidence/binding.py) · [Saved summary and examples](evidence/records/binding.json) · [Check against old acts](evidence/check_binding.py)

With 01 first and 10 later, sampling A then B produces 00. Sampling B then A produces 11. With 00 first and 11 later, the incoming **sequence** is 0 then 1 in both orders. Preserving which property was sampled changes the match from 01 to 10. Swapping the calibration columns throughout the old trial gives the same acts and replies as the new order. This is a useful controlled contrast but no independent collection of effects.

The extension gives three recipients different access to retained records. The investigator can complement just the second value in its original column, either before selection and copying, or after those operations but before composition. No refresh occurs. A restoration undoes the late edit before the next use.

| Intervention | Keep the selection | Consult the ordinary record | Consult a private copy |
| --- | --- | --- | --- |
| None | Original | Original | Original |
| Early edit | Changed | Changed | Changed |
| Late edit | Original | Changed | Original |
| Late edit then restoration | Original | Original | Original |
| Edit only the copy | Inapplicable | Inapplicable | Changed |

We crossed 24 calibrations, two candidate orders, sixteen ordered pairs and two sampling orders. That makes 1,536 comparisons, each with thirteen applicable branches, giving 19,968 sets of sixteen expressions. All 319,488 expressions were prepared before evaluation. Each changed selection altered all sixteen expressions and eight replies. The saved summary contains the digest of the complete staged material and the 32 cases for one calibration and candidate order. Replay regenerates the full set. The check compares actual words and replies with archived controls, using the alternate member in the first-only route for a changed selection.

The three designs and the ability to edit the specified store were supplied. An unexpected response to a late edit, failure to restore, or change to an allegedly insulated route would contradict some part of that specification. Without access to the private copy, keeping the selection and recomputing from the copy remain indistinguishable under the ordinary edits. The study establishes no new fact about hidden storage in the historical recipient.

## Why exactly ten errors are forced

[Two readings](evidence/lighting.py) · [All 27 scenes and four tables](evidence/records/lighting.json) · [Independent check](evidence/check_light.py)

The designer fixes positive levels 1, 2, 4 for the surface multiplier S, the light at that surface L, and the light at a unit patch R. The receiver gets only X = S × L and Y = R. Each trial starts in the same state. In this example an automatic use is a mark placed in a class register before comparison with S. The program records the possible values separately. No subsequent recipient of the mark is demonstrated. The earlier expression study gives the stronger example of reuse.

Take any rule that is always exact when L = R. At readings (2, 1), it has to file 2 because (S, L, R) = (2, 1, 1) is an equal-light case. It must file the same value for (1, 2, 1). This is already a prediction of a particular error without specifying how the calculation is performed.

### Proof for any number of equally spaced powers of two

Use n levels from 1 through 2 raised to the power n − 1. Write the three values as powers of two with exponents a, b and c, each between 0 and n − 1. The incoming exponents are a + b and c. An equal-light history with that input must have surface exponent a + b − c. It exists if that number falls in the allowed range.

- With b − c = d greater than zero, there are n − d choices for c and n − d choices for a that keep a + d in range. All (n − d)² assignments are too high by d levels.
- Reversing the light difference gives the same count too low. Adding over d from 1 to n − 1 gives twice the sum of squares from 1 to n − 1, or **n(n − 1)(2n − 1)/3** forced misassignments.
- At three levels this is five high and five low. Eight triples have no equal-light counterpart. Extra mistakes there depend on further assumptions.

There are 2n − 1 distinct sums a + b and n choices of c. Inside one group a proposed surface determines b uniquely. Hence a single table entry can be correct for at most one triple per group. A rule that always files one value must miss at least **n³ − n(2n − 1) = n(n − 1)²** triples. A deterministic table that always files a possible value attains exactly this count. These identities hold for this grid, without any frequencies assigned to the world. The procedures checked n from 1 through 8.

### Four different answers to the question of where the mistakes are

For three levels the minimum for compulsory filing is twelve. Keeping all nine equal-light matches fixes nine of the fifteen pairs. Four more have just one physically possible answer. For (2, 4), either 1 or 2 is possible. For (8, 1), either 2 or 4 is possible. Thus exactly four deterministic tables both preserve the equal-light matches and always file a possible value. The investigator enumerated these tables. They do not represent four independently discovered strategies.

Every table has twelve errors. Two tables with opposite choices differ in which four triples are misfiled. No single tested pair distinguishes all four tables because either varying entry has just two possible answers. Testing both pairs does distinguish all four. The total error count distinguishes none. Even observing the complete table would leave many procedures that implement it.

Three implemented rules gave the following marks before the examiner's comparison. An empty set means the rule admits no explanation for these readings. Multiple possibilities mean several fit. They lead to the same absence of a mark for different reasons.

| Supplied rule | Correct | Too high | Too low | Empty | Multiple |
| --- | --- | --- | --- | --- | --- |
| Equal lights only | 9 | 5 | 5 | 8 | 0 |
| Use nearest endpoint outside range | 15 | 6 | 6 | 0 | 0 |
| Independent lights | 6 | 0 | 0 | 0 | 21 |

## What one additional reading must supply

[Third reading](evidence/extra.py) · [All interventions, restorations and binary cases](evidence/records/extra.json)

At (4, 1) there are three possible surfaces. The corresponding local lights are 4, 2 and 1. Every possible binary reading leaves at least two histories together. All eight labelled binary maps, including constants, were checked. One further simultaneous reading needs at least three distinct outcomes here if it is to settle the surface exactly in every case.

Supply a unit patch in the target's light. Its reading Z equals L. A fixed rule can mark the unique s satisfying s × Z = X. It does so in all 27 cases. Giving the same rule Z = R from a second patch sharing the old reference's light returns ten wrong uses and eight empty sets. Restoring the original contact restores every assignment. The original Y is now redundant for this operation. We did not show that three sensors are necessary. We showed what a **single further reading with X and Y unchanged** must distinguish, and why a signal with three possible values can still fail.

## When to build or render

First specify the target, allowed situations and complete access at the point of use. Look for one pair of situations that a proposed account must treat alike. Write its prediction for an ordinary case, a changed case and a restoration. Then find a rival and a change that separates its prediction. Work with tables or equations until the difference depends on how real inputs reach the receiver. That is when a display or further measurement matters. A failed prediction could challenge the assumed inputs, the mechanism, the link to the observed response or the examiner's account of the target.

In this study no images of a dress were rendered. The model of light omits wavelength, optics, adaptation, shading cues and naming. Neither the calculations nor the human studies show that every possible perceptual architecture must produce illusions.

## Reproduce the checks

Run these commands from the repository root with Python 3.11 or newer and assertions enabled. The checks use the standard library and disposable copies.

```sh
python3 -ISB tools/check.py
python3 -ISB tools/replay.py -v illusion
python3 -ISB tools/replay.py -v connected
```

The second command runs all four producers and both cross-checks, copying the four pinned earlier inputs for the audit. The last command reruns the original collection. To compare the plans with their saved checksums, run `sha256sum -c plan/*.sha256` in [the evidence directory](evidence). The [study inventory](SHA256SUMS) also covers these plans. [PDF production](../../tools/make_illusions.py) is optional and uses ReportLab with Noto Serif and Noto Sans. The [interactive example](../../reports/illusions/Try-the-cases.html) contains the recorded cases and needs no server.
