# When does a change of evidence affect the activity?

28 December 2026 · Corrections and limits

[Updated study](README.md) · [Follow-up plan](../../experiments/after-use/evidence/before-qualification.md) · [New checks](../../experiments/after-use/evidence/qualify.py) · [Their results](../../experiments/after-use/evidence/qualifications.txt)

The main result survived. A particular dependence can stop governing a new delivery while a timer continues to use the observed interval. The interruption by itself still cannot identify a past error. Two qualifications concern **when** the change takes effect and **what information** a recipient has to keep.

## When does deletion occur?

The original guide said that one version deletes the old pairing on first loss. In fact, the activity must run while the age is absent. Updating the example table and running the activity are separate events.

The investigation had run the activity after every example. We repeated the very same five examples, C, C, A, B, A. Each time the activity could run or wait. We then required one final use. In 30 of the 32 schedules the pairing had been deleted. In the two others every opportunity when five was absent went by without a cycle. It made no difference whether the activity ran on the fifth update, when five was back.

A conflict can arise and disappear without changing a later activity if the relevant operation never encounters it. Recording only whether a conflict once existed cannot settle whether the activity encountered it.

## Can one saved number do both jobs?

The compact construction uses a single five for two jobs. That suffices on the ordinary histories we tested. The full recipient keeps the original age for the pairing separately from the timer interval. The compact version cannot change the timer interval independently.

The examiner changes the first timer's interval from five to six. In the compact construction the only corresponding numerical field is also used to permit the old pairing. This is an artificial change of state, outside the ordinary inputs.

| Group currently admits | Full construction | One shared field | Two fields, still one ordering bit |
| --- | --- | --- | --- |
| 5 | Comparison delivers 1 | Silent | Comparison delivers 1 |
| Nothing | Silent | Silent | Silent |
| 6 | Silent | Old comparison delivers 1 | Silent |

At 6 the shared field can **restart the old pairing**. Its original opening is still the second one. It does not form the fresh pairing to the first opening that a new comparison would have formed. Simply looking for an unwanted disappearance would miss this effect. In every row the edited timer fires on six.

We separated the field carrying the timer interval and kept the same single assignment bit. This matched the full construction on all 1,920 edited cycles, including the opposite assignment and both target destinations. The one-bit claim is about assignment information when the other necessary information is already retained.

## When are three states enough?

For a single group with a full window, the run of examples containing five can have length 0, 1, 2 or 3. A further example for that group takes both 2 and 3 to the same next state. Three distinctions suffice to **emit** the next answer on receiving each such example.

If the device must hold the answer for a separate read, the three possible progress values and the last emitted answer together have four reachable combinations. A different qualification applies when the next example can go to another group. Runs of two and three in the first group remain distinguishable. The original plan fixed one group. The [general calculation](limits.md) considers a wider range of uses.
