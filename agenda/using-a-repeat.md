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
