# Can a repeated value matter as it arrives?

1 January 2027 · Question 1 · Starting from the local edition 6db32fc

## The proposed question

A part of Ada is already set to 0. It receives 0 again. **What would allow us to distinguish its using this particular incoming value in an ongoing operation from its merely using the earlier setting again, even if the setting afterwards is identical?** Specify which distinction, if any, could reach a later operation. Would establishing this much justify describing a further observation?

This is a question about the automatic activity of a specified recipient. The investigator supplies the alternatives. The word “again” here describes the value at the inlet as compared with the setting. It leaves open whether a source took a fresh sample, a previous report was copied, or the recipient compared them. An external clock, a labelled call in a program and a record kept for the investigator are not automatically available inside Ada.

## Why put it first?

The [last argument](../papers/when-writing-changes-nothing.md) separates a transfer, a new inscription of the same value and the effect of such a transfer on later availability. A rival can receive and compare the value even if it omits an unnecessary assignment. Before attributing a later observation of that earlier act, we have to specify which earlier act is at stake. [The account of memory](../reports/memory-as-environment/README.md) and [one registration or two](../papers/one-registration-or-two.md) distinguish access to a record from sensitivity to what produced it.

Two older cases are especially close. In [the occasion records](../experiments/occasions/README.md), a second zero and a copy can both change a count. In [the cell table](../experiments/private-inlets/evidence/wider.py), a matching store instruction could leave the isolated cell unchanged. The [host](../experiments/one-machine/evidence/host.py) also has an inbox. The investigator can see a delivery. What does the recipient get to use?

## When the direction would fail

If this is settled already, identify the identical claim and its limits. If the terms presuppose the use, or if there is no possible difference for the proposed recipient under the stated access, narrow the question. A counter changing on every arrival could track a delivery independently of its content. Changing a source or suppressing a delivery may also change the situation in which a rival uses an old setting. Neither comparison alone should be assumed decisive.

The first pass is confined to deductions and earlier records. No new run of Ada and no attribution of explanation, criticism or a question to her.

## Revision 2 · What survives a match?

The first formulation made two errors. A device can use **both** values. Take the earlier one on agreement and the incoming one otherwise. The incoming one controls the comparison even when the earlier one supplies the result. Every answer equals the incoming value, just as on a wire carrying it directly. This [old counterexample](../papers/which-result-reached-the-site.md#4-what-remains-unidentified-even-then) rules out the proposed either-or test. Also a [recorder](../experiments/occasions/evidence/original/sense.py) starts with level 0 and age 0. Its first zero already agrees with its setting. Calling every agreement a repeat would invent a past for that zero.

**What must survive from an earlier registration for a new contact to have an immediate effect specifically when the value repeats? What, if anything, must survive from that effect once it has done its work?** A further issue is whether another process can encounter what was actually registered, including a misregistration.

Use a finite set of possible values. A repeat at one inlet means an actual contact of the same value as the preceding completed setting there. No earlier setting and a held level without another contact each fail the condition. Give the recipient separately effective contacts. In the basic case each contact completes a setting. Allow every next value after every history. Count every difference still available to the recipient between contacts. Do not grant an external position, a restart sign, a clock, the source history or a report of agreement. Compare this with recognition of any earlier occurrence, several inlets and a source that can send copies.

### What was already visible

The [earlier click study](../experiments/what-changed/evidence/Readings.txt) separates a saved indication from reconstructing it. The [later plate study](../experiments/second-use/evidence/records/three.json) uses membership before insertion. The [circuit](../experiments/contact-basis/evidence/circuit.py) gives distinct inlets to successive arrivals. These are known examples. The deductions here are retrospective. They are not advance predictions of those records.

### Conjectures and ways to defeat them

1. Repetition needs an effective present contact and sufficient earlier preparation for the comparisons still possible. Try to merge an unprepared start with a prior value or hold the preparation fixed and offer two indistinguishable contacts needing different effects. Check especially whether the inlet, admissible next values or timing already reveal which is first.
2. It can be necessary to retain a distinction between **all possible previous values** even though the whole comparison has just two outcomes. At the smallest sufficient number of accessible states the comparison itself may be irrecoverable immediately afterwards. Look for a smaller realisation, a minimum realisation with different surviving states for one and two identical readings, or a difference accessible on a later common continuation.
3. A consequence of the act might let a later recipient meet the earlier registration even after the comparing part has lost it. Try bypassing the comparison while preserving the request, independently changing what is registered, and obstructing what the registration usually drives. A report available only to us, another calculation from the inputs, or an unchanged condition of a present record could defeat a stronger interpretation.
4. A copied value may provide exactly the contact a repeat detector needs. Vary the point where copying is allowed. Seek a history where the recipient's entire access agrees yet the claims about the source differ. If a new consequence is proposed, identify what generates it and what a copy could also reproduce.

Only earlier public records, inspection of the stated operations and deductions on paper. An intervention mentioned as a way of telling two accounts apart is a proposal unless the earlier record is cited for it. No new experiment.
