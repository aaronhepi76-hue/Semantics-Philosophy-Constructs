# Can our own records challenge what we say about a receiver?

29 December 2026 · Before implementation · Working tree at 1fa3fc1 · [Scope and current commands](README.md)

## What would warrant another tool?

[Checking files](../tools/check.py), [repeating a trial](../tools/replay.py) and [checking a named comparison](../tools/reading_routes.py) already work. A replay can reproduce every saved number while we misdescribe the result. For instance, the synthesis at f17cc48 gave a packet to the motor that only the rail as a whole received. The [current correction](../reports/what-can-ada-perceive/README.md) was made by hand. Can the archived records and a controlled observation of existing parts refute the stronger claim in a form we could reuse?

The programme is for an investigator. It has no role in the receiver. An attribution in ordinary prose must be stated as a precise claim with a named recipient, what counts as available before which event, and a specified range of cases. It does not have to parse prose. Do not infer the presence of an earlier operation from agreement, or confer on a participant the records held by an examiner.

## Three checks worth sharing

1. Was an indicated message or set of messages actually consumed by this recipient by this point? Separate the request, proposed deliveries, actual deliveries, writes reaching a part and its remaining state. A trace may disprove a claimed receipt. A delivery does not prove it changed a later act.
2. Given exactly these accessible values, could a single unrestricted reader give an acceptable answer throughout the stated cases? For an exact answer, look for two identical views demanding different answers. When several answers would do, intersect them across the **whole group**. Find a smallest conflicting set when feasible. Two histories need not suffice. Use only information available at the named boundary. Any new demand is explicitly the investigator's. The answer does not establish which function was used.
3. Would keeping two sets of results separately and recombining them within a key permit a combination absent from all its original rows? Compare the actual relation with the product in each group. A concrete extra combination is an objection to that summary for a joint use, even though no individual item was invented. Name a positive control in which the separation is harmless. This is a finite special case of a question about components. It does not replace the original formal verifier.

## Before building

These are deliberately **known** cases. The value of the tool lies in reliable reuse, coverage and checkable examples. There is no prediction of a novel sensory discovery.

* [Rail](../experiments/private-inlets/README.md). On both ordinary runs the motor starts the same. Its first incoming seeks are 22 and 28. The reference register has received 4 and 7 respectively. The old release records alone start too late to prove what arrived during installation. Observe the actual constructor separately and compare later movements. The most important negative control is a correct attribution to one part made false by substituting another.
* [Ordered replies](../experiments/enquiry-history/evidence/settling.json). For the delayed P example the old reader requests P, M and Y. In some orders it has already stopped after receiving Y. An offered batch, a delivered report of silence and a pending batch are different. Independent counting during source search found only three orders in thirteen in which all were delivered. A difference from this requires examination.
* [A second reading](../experiments/occasions/evidence/messages.csv). Blank, missing field and delivered zero must not collapse. A copy and a fresh reading can give the same delivery list.
* [Opening intervals](../experiments/one-path/README.md). For the earlier left history after T, with U fixed outside the view at 1 and both ages in 5 to 7, the blank strip can accompany ages {5,6}, {6,7}, {5,7}. Any pair allows an age in common, all three do not. This is a new reading of the stored numbers. There was no such task in the original machine.
* [Two jointly registered properties](../reports/one-selection/rivals.md). On line 6441 the comparison signs and the visits on the same final report do not vary independently. Check the whole motion file and count the cases where recombination adds answers. The whole-file count has not been calculated here before this plan.

## Tests that could disqualify it

Require source identity, unique records, explicit missing data, named boundaries, complete coverage for any assertion of absence and no empty successes. Make unrecorded local facts unavailable to claims of access. Do not let an investigator label, number, withheld future or a receipt which never occurred leak into the view by default. Use affirmative and negative controls, a deliberate reversible change to a copy, a reference calculation by a second method and unseen small inputs. Include valid new input from outside these studies. Reject duplicate keys, a missing row in a pinned study and malformed or incomplete evidence. Test all claims against fresh source reads. Preserve any difference until resolved.

The test needs to earn its place over a hand check. If all it can say is whether a supplied table matches a second copy, or if the expected verdict selects its examples, it has failed. An unsupported claim should be returned with a concrete case or a clear statement about missing evidence. A counterexample may also implicate a premise of the reader or the way a record was extracted. Agreement with a finite file carries no justification for an explanation.

## Exact interpretation for the first edition

For delivery, ask about a specified inlet and a named point. Count consumed arrivals up to that point, including only batches actually taken before stopping. A report with an empty sequence and a duration can be a genuine arrival. The motor's initialization, pending inbox and consumed letters are distinct. The local interpreter's control, inscription and queue will be observed at the installation boundary. The examiner's copy stays outside.

For possible answers, each record supplies only the explicitly selected view. It can be a complete record for a particular procedure, or merely the projection under test. Each history supplies a nonempty set of acceptable answers to an outside demand. One table works exactly when their intersection is nonempty within every identical view. This follows by choosing one member per view, with no assertion about executable access in an installed procedure. The complete intersection, independent of row order, is required. A minimum witness is a smallest subset with empty intersection, and can have more than two members. Do not call an inclusion-minimal subset smallest without checking the smaller sizes.

For the motion comparison, the group is one **whole four-display input**, with views of both channels kept. One row is one jointly permitted final report. Keep the positions, earlier reading counts and comparison signs of both final items in order in one list, and the positions, earlier reading counts and new or repeat registrations of both in another. Test only recombination of these two lists from the same group. The test does not mix items independently across sites. Count distinct original and extra reports per group, the number of affected groups and one actual pair of different source rows for an extra report. Check independently using the allowed physical journeys and the old strength and visit rules. Controls include retaining a constant alongside one whole list and checking the original grouping of complete reports. A changed answer under a proposed summary would not imply that the original programme actually uses that summary.

No proposed intervention on the original machine is needed for this tooling comparison. These records were selected because errors were already suspected. Do not infer a frequency of misattribution in the research from this set.

## Clarifications following the review of 4e007aa

In the ordered replies, fix `fields=PMY`, `delay_admitted=false`, `actual=["PMY",true]`, `question=settled`. The last field names the requested outcome. The older text asks which pair differed. With the same world but `question=first`, requesting the initial comparison, full receipt occurs in two orders rather than three. With P then MY offered the second reader stops after P. Include both cases separately. An offer lists the intended batches, including ones the examiner never presents. The receiver gets the encoded files for the consumed batches.

For opening intervals the nine dots are the last **frame** at T. The common five earlier frames are already on the strip. Include them in the view. For installation, use the register and motor's full actual consumed inputs under the interpreter during construction. Matching states alone cannot exclude an earlier delivery. Distinguish a queued delivery from its consumption.
## A further control using the earlier verifier

Added after the direct check and the walk reconstruction. They both counted 768 additional reports in 408 inputs. Sorting and numbering the distinct values on each side within each display has now revealed seven different tables, each with at most two values per side. This count and the direct answer are known before the following comparison.

Test the same proposed separation with the original F1 implementation at revision 1fe1c1452b334591dbfba8f62c6268b98324b0fc. Use all fifteen nonempty subsets of a two by two table, including the seven represented by these reports. Each detailed component says which value occurs in each row. The proposed summary retains only that both sides concern the same display. It has one key in each comparison. Use a single fixed boundary and identity edit. The comparison of either component by itself should always hold. A pair allowed by the summary should lack an original row exactly when the direct test has an extra pair.

Require the same decision for each table, a concrete absent pair in every negative result and successful translation of each proposed pair back to the actual lists in every represented group. A disagreement, timeout, incorrect witness or invalid translation would block the comparison. Count joint calls separately from display groups. The original checker can find one missing pair without counting all of them. Its agreement here would bear on this translation and this one operation only.
