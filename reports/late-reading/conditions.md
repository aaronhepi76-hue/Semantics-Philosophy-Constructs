# Predicting an attachment with more than two openings

28 December 2026 · Consequences worked out after the two-opening tests

[Report](README.md) · [Recorded cases](../../experiments/late-reading/README.md) · [First plan](../../agenda/before-the-late-reading.md) · [Second plan](../../agenda/before-pairing.md)

This is a deduction about the specified kind of comparison. The experiment used only two openings. These general cases were not preregistered or run.

## Work backwards from the delivery

Let a reading arrive at time T. Let the earlier openings have occurred at times t₁, t₂ and so on. For each opening calculate the elapsed interval T − tᵢ. Retain the **opening** beside its interval. Two openings can give the same property. Two clocks of limited resolution can even give the same interval to different openings.

Suppose the operation admits a set of travel times D. It passes on exactly the records whose intervals occur in D. The examiner knows which opening released the value. The recipient need not.

- A single false attachment requires exactly one admitted record and the absence of the actual source from the admitted set.
- The source survives whenever its true elapsed interval is admitted, provided it was recorded, the clock gave that interval, and the later operation has kept all matches.
- If the true source survives along with other records, the present operation has left alternatives. A further operation that uses just one of them needs a separate account.

Consider the special case where a fresh measurement admits just one duration p. The true opening occurred at time t and the true journey took d. Receipt is at t + d. The only opening the operation can use is therefore the one at **t + d − p**. A definite mistake requires one other accessible record at that time. If there is none the result is empty. If two records share the time the result remains multiple.

This gives a direct procedure for predicting the pattern of mistakes without drawing the items or simulating journeys. For every ordered pair of openings mark the signed time from the first to the second. A mismatch d − p can transfer a reading only over exactly that signed interval. The prediction is exact when one record occurs at each marked time and timing is the only restriction. A content restriction, a lost record, a different clock or an operation permitted to break ties changes the problem.

## How a common interval can be misleading

Fix one duration of the returning pulse. In each earlier example form a set of ages, one age from each possible opening to receipt. Across examples keep only ages present in every set. The surviving ages are exactly the **constant travel times compatible with those registrations**, if each example may have any one of its openings as source and there are no other restrictions. This last clause matters. An additional constraint on the properties, ordering of sources or allowed flight times can narrow the set.

Pick an age c that no actual trip took. For c to survive every example, example j must have an opening at time Tⱼ − c. In terms of its true source time tⱼ and travel time dⱼ, the required other opening lies at tⱼ + dⱼ − c. This is the same signed difference as above, applied separately to the earlier examples. For c to survive **alone**, every competing age must be absent at least once.

In the recorded case a four-tick journey needs an opening one tick **earlier** to make five possible. A six-tick journey needs one a tick **later**. Both exist. A two-tick gap removes those particular alternatives. It would not remove every misleading possibility in other arrangements. If a third example really takes five ticks, five still fits it.

### What would a wider gap buy?

Suppose every real journey is known to last between four and six ticks. Separate adjacent openings by more than two ticks. The possible arrival intervals from distinct openings no longer overlap. A recipient using that known range and a sufficiently precise clock can assign the arrival without taking a second measurement. At a gap of exactly two, the endpoint at six from the first is still the endpoint at four from the second.

This is a conditional way to make the distinction available. It also shows what would be supplied by the experimenter who chose that spacing and gave the admissible range. The second construction was deliberately given no such range.

## Which impossibility is genuine?

For any specified set of possible histories, collect the ones that give a recipient the same complete available information and starting state. Include every permitted contact that can change its state, including silence, order and the results of its own actions.

If two histories in such a group require different single attachments, a fixed rule using just that information cannot make both attachments correctly. A second sensor helps only if its effects separate histories the activity needs to distinguish. One sensor used at another time can sometimes do that. Additional senses that merely repeat the ambiguity leave it intact.

The converse is conditional too. If the required attachment agrees within each group, a finite table **could** realise it. This does not show that a particular recipient can store the table, derive it from its contacts or identify its limitations.

The all-pairs recipient is a counterexample to a stronger claim on the tested family. It made 1,152 definite attachments and left 576 open, with no wrong single attachment. So being fixed, finite and capable of acting does not force a false single attachment on this family. The cost is the distinction left open. Moving to a wider family requires a new argument about what is accessible there.
