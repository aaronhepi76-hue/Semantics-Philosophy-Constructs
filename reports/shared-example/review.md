# Which false match can we predict before choosing a particular mechanism?

28 December 2026 · Consequences of a six-message limit

[Study](README.md) · [Follow-up before the calculation](../../experiments/shared-example/evidence/before-classes.md) · [Results](../../experiments/shared-example/evidence/classes.txt)

**The example with two and seven was a property of our chosen rule. Three and seven give a stronger result.** The difference matters for the question about illusions. There are false matches that tell us which particular grouping was used. There is also a false match that every construction in a specified family will make.

## The conditions

A sender receives just the ages common to the latest three examples. Its message has six possible values. The recipient starts with no earlier record and has no independent signal for five, the gap, the age numbers or the inputs. It must say whether two such sets have a member in common, for every history in which the two sets still draw on at least one shared example. The answer is definite. Each sender uses only its own report. The two mappings can differ. The constructions below use the same mapping twice.

Now allow enough additions to remove the last shared example. Retain the same senders and the same decision rule. The task still requires comparing the two endpoint reports. The original restriction on their joint occurrence has gone.

## Why every such receiver will indicate a match for three and seven

1. Six first reports already need separate messages. They are empty, three alone, four alone, five alone, six alone and the double four with six. For any two, some identical possible later report requires opposite answers. [Proof and actual cases](../../experiments/shared-example/README.md#upper-and-lower-bounds)
2. Which message could seven alone use? It cannot use the one for empty. A later seven would require opposite answers. It cannot use the one for four, five or six. Each can occur alongside seven in an allowed example. A later seven can separate it from each of those singles.
3. It cannot use the message for the double four with six. A later four can follow either. Only the double shares that four.
4. The only message left is the one for three. Thus the first sender must make those two reports alike. Reverse the order of examples and the same reasoning applies at the other end.
5. The short comparison of seven with seven must indicate a match. Substituting three for the first seven changes no message. When separate triples permit an actual three followed by seven, the unchanged receiver must still indicate a match. The two reports share no age.

For a concrete history, give **4,3 · 4,3 · 5,3**, then **7,4 · 7,4 · 7,5** and compare the endpoints. Compare this with replacing the first triple by **7,4 · 7,4 · 7,5**. Even if the second sender disclosed everything about its own set, it could not repair the loss from a first sender that had already merged three and seven.

This is a conditional prediction. It was derived after the earlier observations. It was specified before the [new check](../../experiments/shared-example/evidence/classes.py). It is not a claim of a blind original prediction about the earlier runs. A seventh message can separate three and seven while retaining the required short answers. It still leaves other long comparisons unresolved. A recipient given another access route, a changed operation or the option to decline is outside this conclusion. A shared example means one occurrence used in both groups of three. Repeated values in otherwise separate triples do not restore the guarantee.

## What can vary?

Name the four singleton messages after the ages three, four, five and six. These four must be distinct. Empty and the double four with six each require a message distinct from every single age. Two can share with three or six. Eight can share with three or four. Seven must share with three. All four combinations of these choices work. This statement concerns the singles and leaves freedom for some doubles.

Here are two working constructions. The first groups two, three, seven and eight together. The second first drops one and nine, whose obligatory companions preserve overlap, then groups two with six, three with seven and four with eight. Five stands alone. Each uses the same rule for an empty report, a remaining double or two single messages.

| Ages after expiry | First construction | Second construction | Actual overlap |
| --- | --- | --- | --- |
| Two and seven | Match | Different | None |
| Two and six | Different | Match | None |
| Three and seven | Match | Match | None |

Both constructions agree on every comparison while a shared example remains. The two reversals would let an investigator distinguish them after expiry. The third row follows from the constraint on *all* these six-value constructions. The recipient receives no signal that a false match occurred.

Changing only the decision rule cannot resolve every ambiguity after expiry. With the first construction, 10 ordered pairs of received messages each admit opposite answers. With the second, 12 do. Neither construction has any such ambiguity while an example is shared. To check the counts, group all pairs of possible reports by the two messages received and look for both overlap and non-overlap in the same group.

## What does the old signal contribute?

There is a difference between the number of values required on an additional channel and the number distinguishable on the two channels together. Keep the yes or no signal about five readable. When the windows share an example, at least five different messages are required when five is absent and at least two when it is present. Five alone and five with four require opposite outcomes against four. Thus the two signals together distinguish at least seven situations. The added channel can reuse labels across the two conditions, so five values suffice on it. After reading them the recipient can retain just the six distinctions its comparison requires if it is allowed to forget the separate answer about five. For independent triples the analogous counts are fourteen additional, twenty-one joint and twenty-one retained. This concerns a recipient that has to make this comparison with no further access.
