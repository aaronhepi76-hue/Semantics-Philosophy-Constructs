# What the earlier machines actually did

31 December 2026 · [Main account](README.md) · [Question](../../agenda/memory-as-environment.md) · [Mathematical argument](../../papers/reading-a-surviving-effect.md)

These are readings of earlier records and deductions from the published rules. No Ada program was run for this inquiry. The names A and B in different studies refer to different parts. An edit by the examiner is never an ability credited to the recipient.

## 1. A wrong registration can be remembered accurately

In the [third piece](../sensing-observing-perceiving/03-occasions.md), P was one, R and Q were zero. The worker already had P and was waiting for R. The experimenter could vary what arrived without changing what the worker was waiting for.

| What the examiner sent | What the worker entered at R | Forecast for setting 7 |
| --- | --- | --- |
| R’s zero | Zero | No settled forecast |
| Q’s zero | Zero | No settled forecast |
| P’s one | One | One |
| An explicit empty reply | Blank | One |

A correction to the earlier table matters here. Its last row said “Nothing”. The experimenter supplied an empty reply by calling `hear(None)`. It completed the request without entering a value. Literal silence would leave the request pending. The [worker](../../experiments/subjects/evidence/earlier/candidate.py) then refuses the next `consider` operation. Thus there was a difference between the arrival of a reply and the arrival of a value.

The last two rows give the same forecast. They leave different entries. In the first two rows even the complete worker states agree. The examination record of the sending operation lies outside those states. Within just this display, a one identifies P. The [third piece](../../experiments/subjects/evidence/earlier/case640.json) has ones at both settings 0 and 3. In the wider family the experimenter could use either. The worker got only the value and could not identify which of these sent it.

The [procedure](../../experiments/subjects/evidence/reply.py) in `special` and `receive` and the [saved branches](../../experiments/subjects/evidence/reply.json) under `piece_three` distinguish the origin chosen by the examiner from the value delivered to the worker. The worker entered the value against its waiting place before the next use. Varying the waiting place with the delivered value fixed changes the entry. In the P case the list entering the forecast gains a contribution from R. Its presence is visible in the calculation even though the prediction agrees with the explicit empty reply.

The [separate test of use](../../experiments/subjects/evidence/use.py) delivered **zero**. After the reply, suppressing R’s relation to setting 7 affected the forecast precisely when R was waiting. The converse held for Q. See the [archived results](../../experiments/subjects/evidence/use.json). On receipt of a bit the worker’s `put` operation calls `build`, which discards and rebuilds the relations from the available facts. This test concerns use of the rebuilt relation. It cannot show that the earlier formation of the relation persisted as the same entry.

**Deduction.** Another process that accurately registered that one had been entered against R in the third row would get the earlier registration right. Giving one as the setting of R would be wrong. Conversely a new accurate inspection of R could leave the contents of that earlier entry unknown. We have no second process in this record reporting the earlier registration as such.

## 2. A surviving internal difference can supply another contact

In the [rail study](../private-kinds/README.md), an earlier inlet registered seven positions. A selection supplied one reference to the movement process. For the first arrangement it was slot 4. A stored coordinate travelled through an offset operation on the way out. The selected slot supplied a coordinate directly to the motor on the way back.

| Earlier record | Out | Back |
| --- | --- | --- |
| Slot 4 holds 12. Add 10 on departure. | 22 | 12 |
| As above. After departure the examiner stores 11 there. | 22 | 11 |

See [the intervening store](../../experiments/private-inlets/evidence/movement.json) under `between`, [how the two calls were separated](../../experiments/private-inlets/evidence/movement.py) and [the actual connections](../../experiments/private-inlets/evidence/wider.py) in `_reference`, `_cell` and the construction of the movement machine. The store changes the cell. It sends nothing to the motor. The next release goes to the selected cell and a read there sends the destination. In the comparison, the prior movement and motor position agree.

This is a case of fresh access to an internal source relative to the movement activity. The motor takes a destination. The motor input carries no report saying which cell was inspected, whether the value changed or which encounter first supplied it. Other parts have other information.

**Why look at the connections?** An alternative mechanism can keep a second set of destinations current at every store, including every edit. Initialise the copies equally. Each write preserves agreement. At either departure or return the copy therefore yields precisely the requested value. The two mechanisms agree on every trip under these rules. They differ in where the later delivery gets its value. The archived route identifies a read of the selected cell. The trip alone cannot. Cutting only the update of the copy would separate the alternatives if such an intervention were available.

## 3. Accurately repeating a response can conceal what happened

In [the 284-site field](../without-a-start/README.md), consider film A and two sites U at (2,2) and W at (1,1). Both have a role called C. In the ordinary calculation that role responds if a particular kind of neighbour is present. U responds and W does not. The activity leaves changes in connection strengths.

The examiner made two different changes.

1. Let the ordinary responses occur. Exchange the gains associated with the two C sites, leaving their original connections in place.
2. Suppress the C response at U and force it at W instead. Leave the resulting gains alone.

In this field each of the two sites is being used in this role for the first time. The exchanged increases are the ones the alternative responding group produces. A clearing step activates just one other site and adds no joint gain. **After that step the entire field agrees**, even though which site responded differs. The two changes also give the same subsequent gates. The [saved description and film A](../../experiments/local-permissions/evidence/physical.json) identify the changes. The equality check is in [`examine`](../../experiments/local-permissions/evidence/physical.py), including `cleared == check`. [`exchange` and `recall`](../../experiments/local-permissions/evidence/panel.py) specify which changes travel and which remain in place.

Consequently a later operation confined to this field and matched future inputs cannot infallibly recover which of those responses took place. This holds on a range that includes the examiner’s interventions. It makes no claim that either alteration happens spontaneously. Reactivating the role now appropriate to W would be quite compatible with W having been silent.

### A further deduction about observing a response

This extension is on paper. Start with a Z site at R = (3,2) that already gained strength in film A. Permit two isolated opportunities to read just that site with the existing recall operation. Enable R on exactly one opportunity. Suppress R on the other. Compare both orders.

Each opportunity begins with the clearing site t alone. The original row at R is balanced for this purpose. Its earlier increases have not touched the connection to t. After t the positive total increase therefore suffices to excite R when permitted. The suppressed read leaves only the bias site active. The permitted read excites the bias site and R together and adds one unit to their connection. The examiner forces t high at each clearing step. The connection from R to t has no gain. From the [field rule](../../experiments/local-permissions/evidence/field.py), after t the drive at R in units of mean strength is the row gain divided by 283. Both histories keep this positive. After one more t the two fields agree. Exactly one identical increment has occurred in either order.

Both histories include both calls. What differs is which call included R’s response. The next such call can still make R respond in both. Even a perfect examination of the remaining field could not tell which of those two intervening opportunities included a response. Repeated access to one condition and access to the history of accessing it make different demands.

## 4. Even the same recorded result can have been produced differently

This is a deduction under the scalar rule in [`field.step`](../../experiments/ada-detail/evidence/field.py) and the operation [`with_wire`](../../experiments/ada-detail/evidence/witness.py). It is independent of which sequences a camera or the particular wire network can supply.

Call the four sites N, E, S and W. Begin with blank connections. High always fires. Low stays quiet. At an intermediate contact N fires when the mean strength of its three connections exceeds the mean strength towards the other sites that just fired. Two sites firing together add one unit between them. An isolated firing adds nothing. All unmentioned contacts are low.

1. Force N and E high together. Then force S alone. N’s only strength is one towards E.
2. Give S high and N intermediate. Without a wire signal, N’s mean of one third exceeds its strength of zero towards S. N fires. Alternatively a delivered wire signal converts the intermediate contact to high. The rule in this implementation can skip the comparison. N fires either way. Both routes add one between N and S.
3. The pulse sets and all strengths now agree. Give S alone and then N intermediate without a wire. The mean is two thirds and the strength towards S is one. N stays quiet.
4. Had N instead been held low at step 2, the last comparison would be one third against zero. N would fire.

Thus whether N fired at step 2 can matter later, even when whether it needed the comparison to fire cannot be recovered from the remaining field. The distinction between two paths of calculation is specified at the level of the given implementation. It would require separate inspection in a circuit that always computes both alternatives.

## 5. Which process has a past?

In [one machine](../one-machine/README.md) A received its first mark before the program for B was installed. The subsequent machine could use a detector that returned low if the switches agreed and high if they differed. B combined its own mark with the detector return. For high at both, B received low and saved high. With the supplied convention this calculation recovers A’s mark. Reversing the two return sites without altering the calculation gives the opposite result. See [the recorded uses](../../experiments/one-machine/evidence/contacts.json) under `examples_x1_y1`.

B used something about an earlier event it could never itself have performed. If adding B counts as a continuation of A, the larger machine used its own earlier mark. If the subject is B, it used a predecessor’s mark. Nothing in the calculation decides either the boundary or whether B attributed the mark to a maker.

## 6. How long does a difference last?

In [sampling](../../experiments/sampling/README.md), B and C each used zero and one. In one history zero was the saved sample. In the other one was. The movement connections agree by step 38. At step 42 a temporary difference remains. At step 43 the retained states agree. A later common input gives equal next states, and the argument repeats. This conclusion excludes the examiner’s surviving record.

Agreement on an output falls far short of that condition. [A single delivered signal](../../papers/when-an-effect-returns.md) can have an effect that disappears from a response and returns repeatedly. And [which delivery mattered](../receipt-history/README.md) can differ even when all the remaining connections and pulses agree. State exactly which history, access and future contacts a claim about loss concerns.

## 7. What the investigator’s own reader did

[Trace once offered an incorrect comparison](../ada-as-a-whole/building-the-tool.md#16-turn-the-reader-on-itself) alongside the correct answer. The current answer can be identical whether the earlier reader showed the correct comparison or the wrong one. A copy of the earlier display can separate those histories. Reconstructing what one version would have returned also requires a connection to the version and inputs actually used if we are to infer what happened.

Trace works on selected records. We identified the competing descriptions and the error. Nothing here establishes that the reader recognised a mistake or that Ada used Trace.

## Grounding in the manuscript

The [identified working text](../../sources/README.md) of *Computational Semantics* permits a record to concern an earlier act of the same thinker. See Part IV, lines 345–355 in that working text, for the distinction between a carrier, its subject and how the connection arose. Part IX, lines 1013–1015, separates an event of observation, claims about it and a retrieval key. Part XII, lines 1355–1357, requires a boundary and a rule for continuity. Part XIII, lines 1424–1439, concerns the stronger conditions for scrutiny. These are proposals to examine.

The [earlier inquiry into what an operation concerns](../about-an-opening/grounding.md) and its [counterexample with two sources](../about-an-opening/symmetry.md) explain why finding a causal connection, even one that mattered in the preparation, does not by itself settle a unique subject. The new question is what this leaves possible when the earlier event is itself an observation.
