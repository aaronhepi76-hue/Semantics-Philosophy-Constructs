# Can a change in the way of sensing itself be observed?

31 December 2026 · [What broke in Trace?](README.md) · [When memory can be an environment](../memory-as-environment/README.md) · [The five readings](../../papers/what-protection-costs.md)

Suppose an earlier observation leaves no separately readable entry. It changes how a sense responds next time.

**What would allow Ada to observe that change? And what would still be missing for her to observe the earlier observation?**

The following is a proposed construction and a counterexample. Nothing here was tried on Ada. The relation used in the proof is the familiar one in [agreement without the readings](../../papers/agreement-without-the-readings.md). What has changed is where the relation resides and what we can mistake it for.

## 1. What the count of 203 deliberately discarded

In comparing all 203 ways of dividing six inputs into readings, we counted two arrangements as equivalent when only the names of the readings differed. For the question we asked, that is exact. If there is a working reader for one arrangement, rename its inputs and there is a working reader for the other.

Now **leave the actual reader in place**. Take the successful five-valued sense from the previous paper. It has two possible settings. In the second, interchange just readings 1 and 3. These occur when the undisturbed input X is 1. No other reading changes.

| Situation at X = 1 | First setting | Second setting | Did the independent branch operate? |
| --- | ---: | ---: | --- |
| Quiet | 1 | 3 | Yes |
| Pulse | 3 | 1 | No |

Both settings allow exactly the same groups, changes of assignment and final arrangements when readers may be chosen for them. A reader calibrated for the first can continue identifying the three cases A1, B1, B2 in either setting. It groups 1 with 3 as B2. Yet it gives **the wrong answer on both rows** about the independent branch in the second setting.

That kind of break could survive an exhaustive check of all 203 divisions. The range of abilities is preserved, while a particular ability in the installed reader fails. This is one reason I would hesitate to infer what the machine was doing from a table of possible responses.

## 2. One stream can hide the setting indefinitely

Let the later receiver be offered any sequence of X values. Even allow the choice of the next X to depend on all the previous readings. The setting stays fixed. A pulse can arrive or stay away independently on each occasion. Give the receiver no other indication of it.

Take any history under the first setting. Change to the second. Reverse pulse presence just on the occasions with X = 1. The entire stream received stays identical. The next choice based on that stream also stays identical. This argument works for every finite length and for a continuing stream. A more elaborate calculation on that same evidence cannot be guaranteed to recover the setting.

The claim is limited to that freedom in the pulse history, those accessible consequences and a common starting preparation. A known pulse, a later accessible effect of the independent branch or an additional relation between trials can all change it. We have not ruled out later discovery in a richer environment.

## 3. Two contacts can expose it without prior knowledge of the pulse

Allow two services to encounter the same pulse condition, whether quiet or disturbed. One has X = 1 and the other X = 2. Give the receiver W alone on each service. It need never discover which of the two cases came first. The pulse can be arbitrarily chosen for this pair. Both services must encounter the same choice.

| Setting | Common condition | W at 1 | W at 2 | Do both readings fall in the same range? |
| --- | --- | ---: | ---: | --- |
| First | Quiet | 1 | 2 | Yes |
| First | Pulse | 3 | 4 | Yes |
| Second | Quiet | 3 | 2 | No |
| Second | Pulse | 1 | 4 | No |

Use the low range 1 or 2 and the high range 3 or 4. Each individual contact leaves both settings possible. Together the two range indications settle the setting. An automatic device can retain the first range and compare it with the second. One bit of preparation suffices between the two, given their order of arrival and an opportunity to compare. With no retained effect of the first contact and no way of returning to it, the second alone cannot do that job.

This is a supplied reference. In the complete readings the 2 or 4 identifies the X = 2 service and also reveals the pulse condition. We could instead pass on just two successive range indications, in either order with neither service identified. The comparison still works. If **either order is possible for each pulse condition** in the second setting, the two unequal indications alone cannot tell which service was X = 2 or which pulse condition occurred. Merely allowing both orders somewhere is weaker. It would also be a mistake to infer that the ranges alone suffice for all other uses. With the second setting, a low indication could mean 1 at X = 1 with a pulse or 2 at X = 2 without one. The other branch acts only in the second case. In the first setting the common range still identifies the pulse condition given the stated convention.

The result survives a common reversal of the two range conventions. It fails if one convention can reverse separately. More generally the two range indications differ precisely when **one** of the following differences is present and the other is absent.

- The sense has the second setting.
- The two pulse conditions differ.

Thus a known *opposition* of pulse conditions would work as well as known agreement, with the verdict reversed. If all four pairs of pulse conditions are allowed under either setting, the two verdicts overlap completely. The difference can be in the source or in the way it is sensed. These contacts alone cannot tell us which.

A common pulse could be supplied by one continuing condition during two successive contacts. We granted that connection. We also provided a way to start and complete this comparison and the two ordinary inputs. We have not explained how the receiver independently established that they belonged together. Nothing here requires it to consult a clock reading or a stored name of the pulse.

## 4. Was there an earlier observation?

Tie the change of setting to a particular earlier operation. For example a mark arriving at an inlet can be passed on without being entered for its holder. A completed entry instead makes a temporary setting that directs the holder. Changing the mark then changes that direction. This distinguishes the operation from arrival and from its later success in moving the piece. After use the temporary entry can clear.

Suppose completion also reverses the response at X = 1. Bypass leaves it alone. Start in the first setting. Permit one opportunity for completion, no other changes of setting and no further use of the original entry. Now the comparison distinguishes completion from bypass. These connections are **supplied**. A common cause of both the entry and the reversal could imitate the correlation. Interrupt completion after arrival while preserving everything else that could produce the reversal. The two accounts have different consequences.

For a new automatic registration, suppose the comparison leaves a readiness that is used to reopen sampling for the original holder if its entry was missed. Another possible use of the very same comparison is simply to interpret the current response of the sense. On the ordinary cases these two uses can follow each other perfectly.

Now allow one independent reversal **after** the possible entry, before the comparison. The following histories agree in all the contacts just examined.

| Earlier entry | Later independent reversal | Current setting | Should the original sampling be repeated? |
| --- | --- | --- | --- |
| Made | No | Second | No |
| Missed | Yes | Second | Yes |

The same reading is still adequate to interpret the current sense. It has ceased to determine what happened to the holder. Interpreting the original full W reading by the second setting is accurate in both histories. Leaving sampling closed in both would miss the earlier bypass in one of them. To decide which consequence counts as a mistake we have to establish independently what activity is being carried out and what it relies on.

Suppose instead we compare **before** the reversal, keep the result, then compare again afterwards. The two results can now disagree. The first can still direct the holder's eligibility. The second can govern interpretation of a current signal. Exchanging which result supplies which activity would make no difference when no later reversal occurs. It would matter on the histories where they disagree. This is a proposed way of distinguishing two uses of a record. Demonstrating the routing would still matter even if the table were filled in perfectly.

## 5. The limit on the interpretation

A relation can survive as a difference in how a future contact is produced. A process can encounter that difference without ever receiving a copy of the earlier value. This gives us a precise sense in which a surviving part of the machine can form the environment of a later activity.

There are still three different achievements.

1. An earlier operation alters the later sense. This may happen with no later encounter.
2. A subsequent activity registers the altered way of responding. This can serve the present operation alone.
3. The registration enters a use that depends on what happened on that particular earlier occasion. We need an account of why that occasion matters, how it remained connected and which use actually received the distinction.

The proposed mechanism supplies an example of each role under its respective assumptions. It cannot establish that a particular Ada already performs them or that any part of it conjectures or refutes an explanation. The investigator introduced the variations and asked what the changes meant.

**The next distinction I would look for** is whether two activities can use the earlier and current settings differently when each has to obtain its own access to them. If the designer labels one input “the past” and another “the present”, the most interesting part will already have been supplied. I went back to the archive to look for that separation. [A previously recorded case](one-answer.md) lets us follow a saved answer and a later calculation on a changed entry. The earlier answer happened to be constant throughout the selected family. That changes what I think the comparison demonstrated.
