# What can one response make available?

30 December 2026 · [Compare four histories](Four.html) · [Derivation and limits](../../papers/what-one-response-can-distinguish.md) · [How to reproduce the findings](../../experiments/reading-a-count/README.md)

**A distinction can occur inside Ada and then do nothing at all.** We can show exactly when this happens and how a different response in the same activity changes what follows.

Take one [four-site Ada](../ada-parts/README.md). Two sites, A and J, have each had an opportunity to receive a signal. Each receipt leaves the corresponding site able to respond once more in an ordinary activity. We call that a use. Begin with the four possible histories in the table. Give every copy the same series of contacts. We decide in advance which sites are held active, held quiet or allowed to respond on each contact.

| At the start | J on step 4 | J on step 7 |
| --- | --- | --- |
| Neither has a use left | Quiet | Quiet |
| J alone has a use left | Fires | Fires |
| A alone has a use left | Fires | Fires |
| Both have a use left | Fires | Quiet |

## Which parts did the work?

S fires first. At step 2 we hold J active. A responds to S if it has a use left. If it responds, A and J fire together and their connection gains one. The pulse A just emitted reaches J on step 3. That cannot make J respond because J is held quiet then. The increased strength remains.

At step 4 J receives S alone. Either its own earlier receipt or the increase with A is enough to make it fire. Since S also fires at step 4, the strength between S and J increases whenever J responds. At step 7 J receives A and C. Responding to this pair reverses the effect of the S input. The other prescribed contacts have arranged the strengths so that exactly one earlier use produces a pulse.

We can leave the actual step-2 pulses intact and suppress just their increase. In the A-only history J then stays quiet at 7. Giving the same increase to JC instead of AJ recovers the response. This matters because J's calculation treats those two increases alike. The successful test tells us about their common effect on J. It cannot by itself tell us which connection changed. We know that from following the separate increases.

**Now reverse only J's pulse on step 7.** That pulse had no companion. Nothing changes on the connections. At step 8 we hold S and A active and all others quiet. From this point on even the complete internal state of the two copies agrees. The field produced a response distinguishing exactly one from both. The later activity does not use that response.

## Does this spoil the earlier activity?

The remaining contacts give each pair a total increase of two. Every input compares strengths in a way that cancels an equal increase. The ordinary restart also makes the pulses agree with a copy that skipped the sequence. So all subsequent ordinary responses agree with that copy. This is true separately for each original history. The four histories retain their differences from one another.

We checked both the 17-contact sequence and a version with one extra S contact on all 3,840 eligible histories out of 4,368 in the specified short enumeration. The proof permits any number of recipients from two upwards. A can have any number of uses left. J must have zero or one here. If J starts with two it can lose both. When A also has a use left, the answer on step 7 can look right even though the older activity was damaged.

## How general is this?

Suppose we specify how J should respond to its own remaining count. We can give J **any** pattern on a known finite range, even one that alternates between firing and staying quiet. The same is possible on an unlimited range if the pattern eventually settles on one answer. We supply the contacts that implement the pattern. J gets no list of answers or counts.

There is a limit to this result. No fixed finite series of these contacts can always give the correct even-or-odd response on unbounded counts. To see why, imagine two histories with large, adjacent counts. In the proof we construct them so that no list of the given length can make even one pulse differ. Yet a longer list can expose a difference. At four sites there are two histories that agree through all 6,561 lists of two contacts and disagree at the third contact of a particular longer list.

There is a joint version. With a known upper bound for J, any rule combining its count with the other counts up to chosen thresholds can give one actual response at J. The contacts can restore all later activities. We leave open which joint rules can always be supplied at a specified site when every count is unbounded.

## What happened to the failure with one use left?

The [earlier 66 contacts](../reading-a-use/README.md) sometimes failed with one use left at J. We now have a different list which works with an unknown initial count at J anywhere in a supplied finite range. It gives the expected later response and reverses it on missing one specific signal even after the pulses agree again. In the same history where A and J received once each, J stays quiet on the intact copy and fires on the altered copy. Neither loses an ordinary later use after restart. Running the zero-to-one version with two uses left at J can again give a false response and disturb a connection.

These are facts about a supplied construction. Ada did not decide what to distinguish, invent a correction, or discover what any of these pulses meant. We have separated the possibility of distinguishing something, an actual response, a subsequent effect of the response and the retention of previous uses. A claim about understanding has to say which of those things it requires and what else is missing.
