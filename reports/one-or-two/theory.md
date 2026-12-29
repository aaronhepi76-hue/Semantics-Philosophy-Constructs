# How much continuity does this use require?

29 December 2026 · Conjecture and deductions before testing · [Why change the question?](question.md)

## What I think happens

A passive contact can change the conditions under which an earlier effect can be used again. My conjecture for the kind of perception at issue is that the recipient can carry **several conditional connections between the same contents**. A later signal can prevent a particular combination from reaching its next application. The signal need neither name a faulty reading nor cause the original reading to disappear.

There are three quite different scopes.

1. In any deterministic receiver an effect must reach a still open part of the particular use in time to change it. This follows by holding every influence after the last possible difference fixed.
2. In the finite class below we can derive precisely which combinations are still possible. These are mathematical restrictions on histories. The derivation says nothing about what the receiver has done.
3. The proposed circuit realises one policy. It carries a contribution until a particular obstruction reaches the place where that contribution is used. Its characteristic vulnerability is a provisional comparison made before the obstruction arrives. A process which recomputes everything at the sample could agree on the answers and fail our account of when the connections formed.

This would explain one form of automatic organisation. No assumption that every perceptual system does this is required. The first result is necessary under its assumptions. The proposed organisation is one sufficient way to do a much narrower job.

## Three claims we had been running together

The earlier construction treated an entrance and an exit as belonging to a single switch. Give the entrance the name X and the exit the name Y. Those are names for **places where effects can arrive or leave**. It is still open whether one change governs both.

A pulse from Left passes X. Another pulse leaves Y and passes Right. A release requires its source up. A passage requires its destination down. Switches start down and stay up once raised. Reports can arrive in either order. Consider three requirements independently.

| Requirement | What it would take |
| --- | --- |
| One change | The entrance closes and the exit becomes active at the very same rise. |
| Entrance closes by the time the exit opens | The entrance may close earlier. There is no period with the exit active and the entrance still open. |
| These two pulses pass in succession | The incoming pulse gets through X before the outgoing pulse leaves Y. This can happen even if the two mechanisms would have allowed the opposite. |

Each implies the one below. The third implies Left rose before Right. That end order can happen even if the outgoing pulse was the first to pass. None of these statements by itself identifies a physical individual. In particular a single change shared by two parts could reflect a common controller.

Now add a pair of successful passages from X through a fresh switch and from that switch through Y. X had to rise before Y. This rules out one change and **requires** the separation between the pulses. The end order now follows by an independent path. Even complete agreement at the final comparison would not show that an earlier tentative connection was used.

Reverse both added passages. Y had to rise before X. This defeats the first two requirements. Yet the outgoing pulse could have been released late and the incoming one could have passed early. Both orders of these actions remain possible in a suitable history.

Instead add a report from Right through Left. The outgoing pulse had to be released before Right rose. Left rose later still. Its pulse could only have passed after that. All three requirements fail.

A report can therefore exclude the **stronger description of a connection** while the particular service we wanted from it is still possible, or even forced. This gives us a way of trying to tell which service an arrangement depends on.

## The general comparison

Take any finite set of labelled contacts. Keep the wiring and sensitivities fixed for a trial. A directed inlet and its destination in the circuit are supplied. For the outside calculation distinct ordinary switches rise eventually in some strict order. We allow a specified pair of sites to share the same change when investigating that possibility. Otherwise separate rises are allowed. No conclusions here concern unobserved simultaneity of independent switches.

One direction report A → B requires the rise at A before the rise at B. We allow optional emissions, positive unbounded delays, independent travel, omission of reports and arbitrary later delivery order. No deadline, pairing of arrivals or declaration of completion reaches the recipient. There is no lower bound on the gap between distinct actions. Unseen events can be inserted when they impose no further condition. In the finite trials each working passage is reported at most once. The continuing episode, fixed apparatus and stable inlets are important grants. Renewing the episode would require an additional account.

Let a **path** mean one or more reported arrows in succession, except where a zero length path is explicitly allowed. First require the reported arrows themselves to have no directed circuit. An inconsistent background gives no positive attribution. We separately test what a device might do even then.

With distinct L, X, Y and R, suppose the two reports L → X and Y → R are present. Consider all histories satisfying the reports, with the freedom to split X and Y. A restriction is *possible* when at least one such history admits it and *forced* when every one does.

| What we require | Impossible exactly when | Forced exactly when |
| --- | --- | --- |
| X and Y share a rise | A path connects them in either direction | Never under these grants |
| X rises no later than Y | A path leads from Y to X | A path leads from X to Y |
| The incoming passage precedes the outgoing release | A path leads from R to L | A path leads from X to Y |
| L rises before R | A path leads from R to L | A path leads from L to R |

The last two rows have the same condition of possibility. This is a warning. A procedure sensitive only to whether a continuation is still possible could perfectly mimic the third row by checking just the end order in this case. It need have no record of the two physical moments.

### Why the table holds

For every allowed order of rises, put the release and passage of a reported pulse in the open interval between its two rises. There is room for all the necessary actions. Delay the reports. This realises the required records. Conversely each report imposes its stated order. A finite diagram without a directed circuit can be ordered by successively taking a point with no incoming arrow. If no such point existed, following predecessors would revisit a point.

Sharing the rise at X and Y means identifying those points. The [cutting argument](question.md) gives the first row. Taking all sites separate always realises a consistent record. For the second row add a requirement that X cannot be later than Y. Only a return path from Y to X obstructs it. If neither path exists one can put the two in either order. The same argument with a strict order gives the last row.

For the third row, if L can rise before R, send the first pulse just after L rises and pass it before X rises. Let the second pulse leave just before R rises, after Y is up, and pass it before R rises. The desired succession is possible. If R must precede L it is impossible. Conversely, if Y can rise before X, release the second pulse just after Y rises and let the first pass just before X rises. If X must precede Y the succession is unavoidable. In each case the other events can be fitted around these actions. We compare a **passage at the entrance** with a **release at the exit**. Neither is the delivery to Ada.

### Many contacts and many uses

Make one point for each rise and one for each relevant pulse, with arrows from its source rise to the pulse and from the pulse to its destination rise. To call two sites one change, require each rise no later than the other. For the weaker closing requirement add just one such direction. To require succession of two pulses, add a strict arrow from the first pulse to the second.

**A collection of these requirements is possible exactly when no closed directed walk contains a strict step.** A strict step on such a walk would put an event before itself. Conversely group points reachable from each other. Inside a group all requirements are weak and can be met by giving its rise sites one change. Order the groups as above. Replace every pulse point by a release immediately followed by a passage. These two separate actions respect all required successions. Necessity can also be seen by putting a point inside each actual pulse journey. This proof concerns positive demands for succession. Treating an overlap as a demand for succession in reverse would be an error.

This comparison permits sites to be joined where required and otherwise detached. There is no independently fixed number of individuals, binding resource count, minimum travel time or duty to transmit. Imposing such restrictions could change the answer. To forbid an unwanted equality, where needed, specify it separately. In the serial result below proposed pairs are disjoint.

### Conflict can be arbitrarily large

Take k proposed connections. Each joins an entrance Xᵢ to an exit Yᵢ. Supply independent reports Yᵢ → Xᵢ₊₁ around a ring, including the last back to the first. All are possible, since every arrow goes from an exit to an entrance. Let each proposed connection require its entrance to close no later than its exit opens. Every proper subset can hold. Taking all k would give a strict circuit. This also works if each connection requires one change. No test restricted to a fixed number of connections suffices in general.

For succession alone give each i its own two pulses Aᵢ → Xᵢ and Yᵢ → Bᵢ. Add Bᵢ → Aᵢ₊₁ around the ring. The reports alone admit the order of groups Y, B, A, X. Connecting both pulses at every i requires a strict circuit. Omitting any one connection breaks it. No one connection is singled out by this conflict.

[What can be retained on a chain](stretches.md) · [What actually reaches the comparison](mechanism.md) · [Test plan](../../agenda/one-or-two.md)
