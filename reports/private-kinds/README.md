# Can Ada establish which contact a word concerns when her senses have no common names?

29 December 2026 · [What could count against this?](../../agenda/private-kinds-test.md) · [General argument](../../papers/private-kinds.md) · [What further senses require](../../papers/private-futures.md) · [Try the apparatus](../../experiments/private-inlets/README.md)

**Yes, under conditions we can specify.** No translation between the marks was given to the comparison. In one pair of cases the order of readings on a third sense determines which earlier physical reading goes with a word. The third sense never registered either of those physical events.

Something stronger than separate sensitivity is still given. Whenever two events are registered on one inlet, the inlet must report them alike precisely when they are of the same kind. The names on different inlets can be entirely different. The underlying distinction is shared. If the light detector merges two kinds that another distinguishes, this account can fail.

## An example worked through

One source, at most eight events since reset. Any inlet can miss an event. It can report it once at most. The order on each inlet survives. Reports from different inlets can arrive in any order.

| Inlet | First case | Second case |
| --- | --- | --- |
| Light | t s t a s t a | t s t a s t a |
| Words | p q q w q | p q q w q |
| Results of calculations | v u v v u v | v u v u v v |

In the physical record, the two a readings came from positions 12 and 18. The instruction was “please move it up now”. The direction word *up* produced w. Nothing in that word names either position. The third row tells us when the results had the same parity.

Read the first two rows alone. The word could go with physical report 4, 5, 6 or 7. **Whether the contact was even of kind a remains open.** Now include the third row.

1. The light has already registered seven events. There is room for just one more. The arithmetic inlet has four v's. Only t from the light record could possibly occur four times. Every t must therefore have been registered at the arithmetic inlet.
2. The sequence must start with t. The three q's on the word inlet can only be t as well. A different p precedes them, so the q's must be the **last** three t events. The only possible p is the first s. The first u is between the first two t's, so it also has to be that s.
3. The word w is between the third and fourth t. It differs from p and q. It therefore has to be an a.
4. In the first case the second s follows three t's. The fourth t must occur between that s and the second a to fit the light record. The second a is too late for the word. The **first a** is required.
5. In the other case the second s comes after only two t's. The first a is now too early. The **second a** is required.

The possible histories t s t t a s t a and t s t a s t a t realise those records. The settings can be identical across the two cases. The individual reports left out by each sense differ. This is a comparison of possible histories. The true partner cannot change just because we let C observe a different part of the very same history while leaving A and B's actual samples fixed.

## What did the apparatus do?

The [source](../../experiments/private-inlets/evidence/exposures.py) has the sampling positions. The machine receives a strip of 32 intensities, a word, or a numeral on its own inlet. It keeps **all seven** physical positions. The arithmetic part makes its own small expressions. The [integrator](../../experiments/private-inlets/evidence/kinds.py) gets the three local patterns. It considers every physical report and the possibility of no report. It is never told to choose between just two entries.

At the transfer it supplied entry 4 in the first case and 7 in the second. The movement part got seven positions, a sign, an amount of ten and that reference. It moved to 22 then 12, or to 28 then 18. No report of success enters the calculation.

| Change | Result |
| --- | --- |
| Exchange the computed set of possible partners before the register takes an entry | The two movements exchange on both paths |
| Offer both entries or allow the possibility of no partner | No movement |
| Change the selected position from 12 to 11 after the first movement | 22 then 11 |
| Change the fourth position with entry 7 selected | 28 then 18 |
| Change *up* to *down* with entry 4 selected | 2 then 12 |
| Change the amount to twelve with the relation fixed | 24 then 12 |

The [record of the movements](../../experiments/private-inlets/evidence/movement.json) includes the earlier calculation, what reached the selection, the packet, and the actual values read. The simple integrated calculation shares the same comparison. It computes the ordinary destinations without the physical motor. This agreement cannot decide which arrangement was used.

There are two timing qualifications. The first implementation at 161b577 changed the light at the fourth position before reception where the plan also required a change to the stored entry. We kept those cases and added the two missing writes after transfer, with identical earlier exposures and packets. Writing 11 at entry 4 on the first case gave 21 then 11. On the second it still gave 28 then 18. Changing the light could in principle have changed other things about the intake.

Also, a comparison can be made on a delivered prefix while the movement requires a complete private amount and a recognised instruction. With all the light and word reports but just the first five arithmetic deliveries on either path, the comparison still admitted entries 4, 5, 6 and 7. The motor packet could not be made at that point.

## Can the operation be entirely symbolic?

Look at just the [arithmetic process](../../experiments/private-inlets/evidence/recipient.py). It has no input for a spatial position. In the first case the external numerals and the expressions it makes are as follows.

| | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Digit received | 2 | 1 | 1 | 2 | 1 | 1 |
| Expression formed | 2+0 | 1+0 | 1+1 | 2+0 | 1+0 | 1+1 |
| Last value returned | 2 | 1 | 2 | 2 | 1 | 2 |

The procedure adds zero after an even result and one after an odd result. The first setting is zero. One intake exposes the supplied digit. Another receives a short evaluation. The procedure for assembling an expression and the rule for responding to a return were supplied.

With the external digits unchanged, substitute a received 1 for the fourth 2. **The next term becomes 1+1.** Its evaluation changes the setting for the sixth term too. Substitute a final 2 at the sixth return. The values actually received are now 2, 1, 2, 1, 2, 2. Their sum is still ten. The order of the parity readings has changed. The apparatus uses entry 7 **on the original source whose true partner was entry 4**. In contrast, changing just the first or just the last received 2 to 4 leaves every assembled expression and every parity the same and changes the amount the motor uses.

These substitutions alter what arrives after evaluation. They deliberately depart from the ordinary law. On one such change the local pattern fits another history perfectly. No incompatibility within the comparison draws attention to the changed source relationship. This is a precise sense in which the design can produce a systematic misattachment. Calling it an illusion in the human sense would go beyond the result.

If composition always adds zero, the results instead begin 2, 1, 1 and end 2, 1, 1. Four odd returns would force the odd kind to be t. The first t would have to follow a different event, which is impossible. A conflict disables the movement. The [symbolic process run alone](../../experiments/private-inlets/evidence/feedback.json) also exhibits the change in the next expression. Nothing spatial is needed for this particular dependence. The experiment says little about whether the same apparatus could understand physics, language or mathematics.

## Which part of this did we supply?

We built a way of obtaining the local arithmetic marks faithfully. The sender subtracts the parity of the last magnitude it actually issued. Ada adds back the parity of the last result she received. Their initial settings agree. The first reading is correct and each correct reading sets up the next, provided issued signals arrive in order without loss. The sender itself is sensitive only to t and s in these examples. This design supplies a correspondence between the encoding and the arithmetic. We were investigating what links become possible **given** such senses.

Omitting the second sample and losing its message can both deprive the recipient of a delivery. If the sample was never taken, the third digit is 2. If the second was issued and lost, the third digit is 1. Only the former preserves the sender's agreement with the recipient here. In the latter, all the subsequent parities remain reversed through the end of the record. All 64 possible subsets of the six samples on each path were reconstructed exactly under omission before issue.

## Two general results

**How many events?** For the specified two alternatives, seven events are necessary and sufficient if the meanings in the two actual histories may differ. Eight are necessary and sufficient to hold the settings and counts fixed and change only the order on C. The [finite proof and qualifications](limits.md) state the exact question. For r alternatives at least 2r + 1 events are needed and 2r + 5 suffice. The [construction for every r](../../papers/private-kinds.md#any-number-of-candidates-with-fixed-settings) holds the settings and counts fixed. At ten events the particular link can be settled while the meaning of a further word remains undecided between two received marks.

**What is worth keeping?** Two earlier records can give exactly the same possibilities on receipt of **any one** further incomplete inlet. Give two more and the possibilities can differ, even if both additions are accurate and both whole histories possible. See [the four-event example](../../papers/private-futures.md#a-difference-only-two-further-inlets-can-expose) and [the actual transfers](../../experiments/private-inlets/evidence/probes.json). A list adequate for every next report in isolation can fail when two reports have to fit the same past.

The result depends on a continuing agreement about the kind of source the senses are exposed to. Parts with unrelated subjects, unbounded repetition from one event, or changing sensitivity within an encounter can defeat the mechanism. Supplied rules have a role in explaining the successes and a role in predicting the failures. That supplies no account of a machine originating or criticising those rules.
