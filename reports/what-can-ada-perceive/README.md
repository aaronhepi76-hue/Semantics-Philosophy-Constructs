# What can Ada perceive?

*Computational Semantics and Fable Inquiry · 29 December 2026 · A synthesis of the arguments and working machines*

[Reading copy](Read.html) · [Plain text](Read.txt) · [Use the machine](../../machine/README.md) · [Earlier synthesis](../sensing-observing-perceiving/README.md) · [Proofs](../../papers/README.md) · [Studies and records](../../experiments/README.md) · [Glossary](../../glossary/README.md)

Two things give readings of 1 and 3. They move. One is now in front of Ada and gives a reading of 4. Has it become stronger?

Suppose the readings are comparable and those same two things are still there. Yes. It used to give either 1 or 3.

Now change the 4 to a 2. Suddenly it matters which earlier reading belongs to this thing. In one case it has become stronger. In the other it has become weaker.

We have changed a number. We have also changed **what the recipient would need to distinguish**. In the first case an earlier maximum would do. In the second, retaining both earlier values can still be insufficient. Something has to determine which value applies here.

And if another thing could have entered in the meantime, even the first conclusion is in doubt.

This is [a deduction we made](../whose-past/README.md). The point of building Ada is to go a step further. Which of those distinctions does a particular machine make, when does it make them and what does it do with them?

## 1. Three roles in one activity

Imagine that the two things are lights moving amongst other lights. One reading gives a strength. A second tells us which places are occupied. The new strength can be exactly the same while the intervening movements change the earlier strength that enters the comparison.

| Role | What to look for in the machine | What can go wrong |
| --- | --- | --- |
| **Sensing** | Some variation reaches a part through its particular sensitivity. It may change what that part can do next. | The variation falls outside its range, or different causes give it the same input. |
| **Observing** | A difference is registered as holding of something on an occasion. Establish what gives the registration its subject and scope for this recipient. | The right value can be entered against the wrong occurrence. A dependence visible to the examiner can also be all that has been shown. |
| **Perceiving** | The recipient organises effects so that some count together, some stay apart and some combinations cease to be usable. | A grouping can be wrong, a distinction can be lost, or a relation we can infer may never take effect in the recipient. |

These are proposals about work being done. In the [circle study](../../papers/what-got-stronger/README.md), early registrations of position helped a receiver continue one history. That history in turn supplied the subject of a later comparison. In [another device](../../experiments/sampling/README.md), using a registration altered where a subsequent sample was taken.

So observation can contribute to perception, perception can contribute to another observation and either can affect further sensing. A single operation may serve more than one role. Nothing in these cases requires Ada to ask a question, defend a reading or attempt to explain a conflict.

**What makes observation active?** Receiving a signal and determining what it counts as can be separate. Consider a [zero delivered to a waiting operation](../../experiments/subjects/README.md). What was already waiting helped determine which earlier activity the zero entered. The source alone did not settle that. A movement to seek the signal is a further activity again.

There is still a limit to this account. The [formal test of reporting in the Semantics](../semantics-audit.md#observation-and-scope) can be met by a switch. A use of an address can establish which record was read. We have no general proof that either condition suffices to say Ada made a primitive judgement *about* an external thing. The stronger attribution remains a conjecture. Requiring a reasoned defence would change the subject to criticism.

## 2. What must a sense provide?

A detector pulses at 5 or above, then cannot pulse again until it samples 3 or below. It has just pulsed. Give it 4 followed by 7. Nothing happens at the output. Give it 3 followed by 7. A pulse appears at the 7.

The 3 produced no pulse. **It changed what the next 7 could do.** In the [original records](../a-missing-occasion/renewal.md), exchanging the two states of readiness before the last high exchanged the outcomes. That detector need remember neither a time nor a count of low readings. A part receiving only pulses does not receive a separate report of the low.

The minimum requirement for a particular distinction is that the alternatives can make a difference **somewhere accessible to the operation that needs it**. A sense can contribute by changing what happens later. Passive reception is consistent with selective response, accumulation, a change of state and being directed by an earlier act.

### What does another sense add?

A lamp adds two units to the background. A total of two could be all background or all lamp. A second contact sensitive only to the background, sampled under the same conditions, can settle which. It helps precisely through sensitivity to something other than the lamp. If the background can change between the measurements the conclusion can fail. [Range and comparison](../sensing-observing-perceiving/02-sensing.md)

Here is a stronger result. Suppose any number of contacts sample **one changing two-valued condition** accurately, each in its own order. Repetitions and missed stretches are allowed. There is no common clock.

* A registers active, quiet, active.
* B registers quiet, active, quiet.

Either alone requires at least two changes. Together they require at least three. With only two changes both would have to visit all three stretches, beginning in opposite ways. Four stretches suffice. A can take the first three and B the last three.

For any finite number of finite records, collapse consecutive repeats within each. Take the greatest remaining length. **Add one if two of the longest begin differently.** This gives the minimum number of stretches required. Every shorter record can start on the first or the second stretch and fit. With no readings there is no required stretch. For a nonempty collection of readings the minimum number of changes is one less than that number of stretches. [Proof and conditions](../a-missing-occasion/stretches.md)

This proves a constraint on the source without supplying paired samples. It does not show that Ada counted the stretches. Nor does it say which of A's contacts, if any, happened at exactly the same time as B's.

### The general test

Hold fixed the possible histories, the access of a particular operation and the time by which something has to be done. If two histories present that operation with exactly the same usable material and require different exact results, no fixed rule of that material can give both. Conversely, for one unrestricted reader, if every identical input always requires the same result, assign that result to the input.

The converse constructs a mathematical function. In a finite case it gives a possible table. It leaves open who can compute the answer, who actually did and whether the investigator selected the right alternatives. [Exact argument and limits](../../papers/what-must-survive.md)

A further sense settles a previously open distinction precisely when it separates all the remaining conflicting histories for the relevant case. It can still help when it separates only some. It can also bring an already determined distinction to a part that could never access it before. This comparison assumes the new sense preserves existing access. When sampling changes the source, compare the actual possible continuations in each construction.

## 3. When do separate contacts count together?

A record can be consistent with many histories. Two records about the same source can rule out histories that either permits alone. This already tells us why no universal demand for a common display or a common clock follows. We do still need **some restriction on how the records could have arisen together**. If every permitted origin of the first can accompany every permitted origin of the second, the second cannot eliminate any of those origins of the first.

Consider three controls, P, Q and R. Each operation reverses its switch. Three lines X, Y and W each read a different switch. More switches may exist. Each line can miss settings. Samples can wait before delivery. At first all three lines report low. The switches are operated in this order.

> P → Q → R → R → Q → P

X and Y both report high, then both report low. W finally reports high after all six operations. Hold the two sequences fixed. Change only where reports arrive amongst the completed operations.

| Counts of completed operations at the first and second changes reported by X and Y | What X and Y together require | What follows for W |
| --- | --- | --- |
| After 2, then 6 operations | P and Q. R had never moved by the first change. | R |
| After 3, then 5 | Q and R. P had moved only once by the second change. | P |
| After 3, then 6 | Any two of the three | Open |
| After 2, then 5 | Each would have to be Q | Conflict |

Before W changes, there can still be an unoperated switch that W reads. Its change excludes those sites under the given law. The receiver actually created entries as it encountered the controls. It kept track of possible sources and used the exclusion of shared switches. It was given the rule, stable line identities and the order of arrivals relative to completed operations. [Working comparison and timing correction](../another-place/README.md)

Now allow one unreported reversal at a fourth switch U. In the first case W could really be reading U. The original recipient still directs W to R. A recipient allowing that extra reversal leaves it open. Both follow their supplied procedures.

This is how a mistake about the world can coexist with a valid deduction. The source can violate a premise while the reports still fit the old rule perfectly. A calculation operating deductively can participate in such an error. We have demonstrated a wrong attachment relative to an independently described driver. Whether a person experiences an illusion, or Ada judges the source, requires a further account. A fixed architecture alone does not imply inevitable error. A restricted environment may prevent the ambiguity, or the recipient may leave it open.

### How much can actual use tell us?

In [case 0805](../about-an-opening/uses.md), a delayed 1 came from the first opening. A later pulse took four ticks. The recipient used the second opening, whose record was four ticks old, and combined its immediate 1 with the delayed 1. Change only the pulse to six ticks and it uses the first opening, giving 01 instead of 11. Change the actual sender while keeping delivery and the pulse identical and the same record is used.

The earlier calibration gave a correspondence between a journey and a later pulse. It had never required choosing between two competing senders. This makes it possible to examine how that correspondence was applied. Explaining the origin of the correspondence by pointing to that preparation would be circular. A rule for selecting an age also remains a rival to a claim about judging the sender.

### Do two later effects prove there was one earlier perception?

No. Two procedures can read the same old log afresh. In a [worked rival](../one-selection/rivals.md) the calculators also use the same ordering of possible histories to pair their replies. That supplied ordering matters. Freely combining their replies can invent joint results. Even identical final **internal records** can conceal different earlier operations.

Take two old bits x and y and a reference r. Say that a comparison gives 1 for different and 0 for equal. One machine compares x with y and compares the result with r. A second compares r with x, then that result with y. Both keep r and the last result. For every input they end alike. Only the first sent the comparison of x with y as a separate intermediate signal.

Set x and y to 0 and r to 1. Both ordinarily store 11. Replace the **earlier delivery** by 0 before the next part reads it. The first still stores 11. The second stores 10. Reversing the earlier bit in both would have missed the difference. [What the receiving part read](../operand/README.md)

This gives us a practical test. Identify the proposed common contribution before either use. Change it there, then change each later path separately. Check the values actually read, the unaffected cases and the restoration. Altering only a final answer can never substitute for that examination.

## 4. What makes an individual available?

Return to the lights. In [a three-light construction](../count-together/results.md), the present strength at site 0 was 2. Two earlier histories could each have reached it considered alone. One had an average of 1½, the other 2½. Both histories stayed the same across the comparison. A third light needed a place too. Changing its route changed which earlier history could be used at 0. The comparison went from below to above. Allow the same earlier light to be used twice and both reports become possible.

It is possible, then, for the organisation of a whole situation to supply the individual history a later observation uses. It is also possible to observe a change that follows under every available identity, as with the opening example of 4. An assigned predecessor, a continuing body and a comparison that happens to be right are three different claims.

Here is a case where a later contact settles something about a body. At most two vessels are available. On every appearance exactly one unit drains from the vessel presented. No refilling, transfers or unseen drains occur. The first two quantities before drainage are 3, then 2. One vessel may have returned, or another may have arrived with 2. Now a vessel appears with 5. Neither earlier vessel could have grown to 5. The third appearance needs a vessel of its own. The first two must have been of one vessel.

There is a general result for this [family of changes](../enduring/argument.md). For each possible state, count departures through each contact and subtract returns to that state **strictly before** the contact. The largest positive difference, or zero, gives the number of bodies required there at the start. That many suffice because at every departure at least one eligible body is present. Which eligible body moves makes no difference to those counts.

Suppose two accounts disagree about a past identity but both work with just those required bodies. Every permitted longer record accommodates both. Any extra bodies required for the longer record could have waited untouched through the past. The same continuation is then available to either account. Waiting can rule out some histories, yet can never resolve **this** disagreement under these conditions. A new way of marking bodies would change the problem.

## 5. Can light, words and arithmetic work together?

The [working apparatus](../../machine/README.md) takes light strips, words and written digits. One part locates an active cell in a strip. A second recognises the direction in “please move it up now”. A third makes expressions, receives their evaluations and uses the last result in making the next expression. The motor must move a given amount from the position belonging to that word’s occurrence, then come back to the position. Nothing in the word “up” names one.

We give it one source with at most eight events since reset. A sense can miss any event. It preserves the order of the events it registers and reports an event at most once. Each sense has **its own** marks. Within one sense, two registrations have the same mark exactly when the events are of the same underlying kind. This last condition does considerable work.

Here are two histories described by their separate records. Spaces separate entries on one line only. Read across.

| | First history | Second history |
| --- | --- | --- |
| Light | t s t a s t a | t s t a s t a |
| Words | p q q w q | p q q w q |
| Returned arithmetic results, by parity | v u v v u v | v u v u v v |

The comparison knows which word is the direction, marked w. It gets no correspondence between the letters of the three rows. It can consider every light entry and the possibility that the relevant event was missed. With the first two records, entries 4, 5, 6 and 7 are possible. Even the kind of light entry is open.

Here is the deduction.

1. Seven light contacts leave room for only one more event. Four v's require four events of the same kind. Only t can reach four. The arithmetic sense has registered **every** t.
2. The three q's must also be t. The source starts with t, and a different p precedes the three q's. So these must be the **last three** t's. The p and the first u can only be the first s.
3. The w is different from both. It falls between the third and fourth t's. It has to be an a.
4. In the first history the second s comes after three t's. Only the first a can fit between t number three and t number four. In the second history the second s comes after two t's. Only the second a can fit.

Two possible source histories are **t s t t a s t a** and **t s t a s t a t**. In these examples the arithmetic sense encountered neither a. It nevertheless determines which a the direction goes with. The order of its results constrains the positions of the other events. It does not send either possible position.

### What was made before movement?

The integrator calculated which contacts could go together. Its procedure considers the possible histories directly. The preceding short deduction is ours. Before either movement the **rail assembly** received seven positions 3, 8, 6, 12, 11, 15, 18, a positive direction, an amount of ten and **entry 4 or entry 7**. They went to different places. One cell held each position, the offset part took the direction and amount, and the reference register took the entry.

The **motor** received none of that packet. In the first case it was told to seek 22 after the first release, then 12 after the second. The following table describes what the assembly did.

| Case | First release | Second release |
| --- | --- | --- |
| First | Read 12 at entry 4 and move to 22 | Read 12 there and return to 12 |
| Second | Read 18 at entry 7 and move to 28 | Read 18 there and return to 18 |
| First, change only entry 4 to 11 after going out | Move to 22 | Read 11 there and return to 11 |

The third case separates reading the position again from simply replaying the first coordinate. Changing the fourth position before either release when entry 7 was selected left both destinations alone. [Records of the transfers and the two uses](../../experiments/private-inlets/evidence/movement.json)

### What changes when a sense is purely symbolic?

Consider just the arithmetic part in the first case. It receives 2, 1, 1, 2, 1, 1. It adds zero after an even result and one after an odd one, starting with zero. The third expression is therefore 1 + 1. The six results are 2, 1, 2, 2, 1, 2.

The intake of the digit and the return of an evaluation play different roles. Keep the incoming digits fixed and deliver a 1 in place of the fourth result. The fifth expression changes. Deliver a 2 for the sixth result. Now the results are 2, 1, 2, 1, 2, 2. The amount remains ten. The comparison gives entry 7 **on the first source**, where entry 4 was correct. [Feedback and the substitutions](../private-kinds/README.md)

There is a cost to the ordinary agreement. The sender subtracts the parity of the last magnitude it issued. The receiver adds the parity of what it last received. We arranged their initial agreement. Skipping a sample before issue can preserve it. Losing the same message after issue can reverse every following parity in the example. That difference could matter in a design which records only that a message was missing.

For this operation a bounded symbolic contact is meaningful. A rule specifies which differences reach it, what is returned and which later acts can change that return. No spatial coordinates are required in the arithmetic part. A second route can also be useless for a particular distinction. If two external rules give identical visible expressions and never affect the private evaluator, repeated use of that evaluator cannot decide which external rule was used. [Three symbolic arrangements](../whose-past/symbolic.md)

A detector, a fixed five-word grammar and a small arithmetic procedure suffice to exhibit this interaction. They leave open what language, mathematical and physical **understanding** require. Our [reading of Pinker](../late-reading/pinker.md) offers a useful way of separating the physical problem, the available information and the operation a visual system could perform. It supplies no general necessity for training every possible learner in a simulated physical world.

### Was the answer supplied?

It matters which answer we mean.

* **We supplied** the bounds, distinctions within each sense, grammar, feedback rule, shared source conditions, way of testing compatibility, choice of the direction word, motor and occasions for release. We designed the two histories knowing their effect.
* **The recipient formed and used** particular expressions, patterns of repetition, possible partners and an entry. In different histories the fixed comparison can return different entries, several possibilities or conflict. In the file reader the last two cases can both leave the motor still.
* **We later described** the role of the arithmetic return in identifying an occurrence. The receiver never had to formulate this explanation, establish the law or criticise it.

Supplying the rule is appropriate when investigating what it can do. If the claim were that Ada originated the rule or discovered that all three senses follow this source law, the same preparation would fail to address it. [What the seven- and eight-event bounds actually assume](../private-kinds/limits.md)

## 6. What must remain available for later use?

There is no fixed list of contents implicit in the word “perception”. We can be quite precise once we say what the next operation must be able to do.

Suppose one part keeps a record of a past. It will later receive some further input. It must give an exact response, and has no other source of information. Two pasts can share a record only if every later input possible after **both** demands the same response. If this holds throughout a proposed grouping of pasts, an unrestricted reader can use the record and the next input to give the required response.

A later input possible after only one past can itself reveal which past occurred. Consequently **“lost” always needs a qualification about access**. A fact can be unavailable now and recoverable tomorrow. A record in the environment, another sense or an operation not previously admitted can change the answer.

Three qualifications are particularly important for building a machine.

### The means of acting can change what is worth keeping

Suppose an object can be at any of eight positions. The receiving part has to indicate the final position when it is determined, and otherwise leave it open. The sensory part will be disconnected before the movement sequence is known.

If the only operation moves one place left, stopping at the end, a settled position needs its own value. For any unsettled set it suffices to send the rightmost possibility. The set stays unsettled until that possibility reaches the left end. Eight settled and seven unsettled messages suffice.

Now also allow a step right wrapping round to the beginning. Pick any position whose presence in a set is in doubt. Rotate until it is last, then move left six times. Every other position reaches the left end. That one does not. This can expose each difference between two possible sets. **All 255 nonempty sets must be distinguishable.** Eight binary places can encode all 255 messages. For n positions the two bounds are 2n−1 and 2ⁿ−1 under the [stated movement laws](../next-operations/README.md).

The difference arose from changing what the recipient can do later. Its original senses did not change.

### A complete answer now can omit something a later contact needs

Two lines may still admit the very same connections. In one history an earlier switch reversal could account for a delayed report on X. In another the allowance is at Y. A further movement of P and a high report at X can leave X open in one and settle P in the other. [The two histories](../continuing-source/README.md)

A newly installed sense and a previously silent sense can also make different use of the earlier situation. Only the second could have sampled a setting before installation. There are cases where a record adequate for **every future use of one sense by itself** has already lost something that matters to the two together. [Shared causes](../shared-reversals/README.md) · [Two later additions](../../papers/private-futures.md)

Does the recipient have to keep every history? In the stable switch case, no. With forty lines and forty different controls there can be 40 factorial assignments. A [working table](../../experiments/ongoing-lines/evidence/bursts.json) used 1,600 links together with counts and restrictions, including the requirement that assignments use distinct controls. After a particular change it kept one forced link and 39 × 39 others. The [argument for the table](../../papers/a-table-instead-of-the-list.md) depends on the particular source law. In other constructions even all separate possibilities can lose which combinations are possible together. [What fails jointly](../one-or-two/README.md)

### The right information in the wrong place

Two switches open a shutter to the right when their settings differ, to the left otherwise. The first part knows an old bit x and receives a fresh bit y. It can make the shutter open right exactly when both are 1. It sets its switch accordingly and the other part leaves its switch at 0.

Move the memory of x to the second part. Leave y at the first. Each must set its switch without hearing from the other. All four input pairs are possible.

* On 00 the settings must agree.
* On 01 the first part sees a different input. It must still agree with the unchanged second part.
* On 10 the second part sees a different input. It must still agree with the unchanged first part.

So both settings are forced to agree on 11 too. The required act has become impossible. The whole machine still has x and y. Give one part a timely message or change the shutter's physical rule and the impossibility can disappear.

There is a [general result for any finite number of parts](../../papers/where-a-reading-has-to-remain.md). Consider one act, a fixed way of combining settings into an effect and independent new private signals, with every combination possible after every past. The sites controlled together can act jointly. There is no further communication. Allow every local rule of the available inputs. Count two settings at one site as equivalent if exchanging them makes no difference for any combination of settings elsewhere. Call an old group active if at least one site in it can affect the outcome through its setting.

Suppose each site can receive at least one more distinct new signal than it has distinguishable settings. A replacement preserves **every** available earlier use exactly when both conditions hold.

1. All the sites in each active old group stay together within a single new part. Different groups may merge.
2. That part's retained record determines the old group's record.

Why the **whole** group? Imagine that only A's setting controls the result. B has just one setting and receives a high or a low signal. When A and B work together, A can copy B's signal. Split them without communication and A cannot do that. B's setting was irrelevant. Its sensitivity mattered.

Why can a spare signal matter? Ordinary signals can already call for every setting. A spare can require an additional pattern of effects depending on the past or on a signal elsewhere in the old group. A replacement that severed the necessary access can run out of distinct ways to respond. With fewer signals the physical rule can sometimes do the work. The [limits and counterexamples](../../papers/what-the-new-input-can-change.md) matter.

This describes which effects remain possible with an appropriate fixed rule for each use. Installing the required records, having a single procedure that can manage successive uses and tracing the actual dependence in one run are further problems. A broadcast still readable by a part counts as accessible information even if it extracted only one bit from it.

## 7. Can more experience always settle the matter?

Consider a hidden state and two operations, L and R. The state names are visible only to us.

| State | Reading now | After L | After R |
| --- | --- | --- | --- |
| A | 0 | D | D |
| B | 0 | E | E |
| C | 0 | D | E |
| D | 1 | A | A |
| E | 2 | B | B |

Along every possible journey the readings alternate between two values. Each differs from the previous one and agrees with the one two places earlier. No pattern of equality along a single journey depends on the start.

Begin with a 0. Would L and R have given the same reading **from that starting point**? Yes at A and B. No at C.

Choose L first. A and C have both become D. The actual numbers received so far are the same, and the whole remaining state is the same. Choose R first and B and C have both become E. Whatever the first operation, it destroys a distinction needed to guarantee the answer. Every later operation can now be identical for the two starts it merged.

This argument puts **no time limit** on subsequent experience with these operations. It includes a recipient with unlimited memory of the numbers. A copy of the starting state, a reliable way of returning to that very state or information from elsewhere could defeat the argument. Receiving another 0 would not guarantee such a return.

There is a [general theorem](../../papers/two-continuations.md) behind the example. Assume finitely many possible marks, deterministic operations always available, every initial state allowed and a pattern of equality along each fixed journey independent of the start. Two states count alike if every available continuation gives the same named reading from them. Then equality of readings **across alternative journeys** from a common start is independent of the start precisely when no operation merges two unlike classes. The argument even permits unbounded hidden memory. The theorem concerns equality patterns. The impossibility of recovering the answer in the five-state example has the additional direct proof above.

## 8. How general a machine can we build?

The [interpreter](../../experiments/one-machine/evidence/host.py) accepts finite tables. A part can read a letter on its own tape and, when expecting an input, the first item in its queue. It can write, move one place and send a letter. Wires carry deliveries between parts. A change to a wire leaves letters already delivered where they are. A process with no matching rule waits unchanged. The examiner specifies which process next has a chance to act.

That is enough to implement any collection of the [specified discrete processes](../../papers/a-machine-for-many-senses.md). Here is why. Keep the letters to the left of a head in one store, nearest on top. Keep the current letter and the letters to its right in another, current on top. After dealing with the old letter, a move to the right puts the new letter on the left store. A move to the left puts the new letter back on the right store and the nearest left letter above it. Missing letters are blanks. Staying put just replaces the top letter. At every step the next part reads what it would have read on its original tape.

The argument carries through the pending messages and permitted changes too. It allows any finite number of parts at a finite stage, additions over time, feedback and storage extended as needed. It covers a combined procedure simulating the parts if it preserves their limits on access and the points at which outside changes can occur.

This is a **conditional coverage result**. It requires effectively specified operations, the given order of deliveries, indivisible steps, adequate resources and matching opportunities for interaction. A real deadline, a new way to consult another part or an extra signal conveyed by the schedule can change the result. Continuous sensing needs its own account of what reaches the computation. The physical machine running a file has finite resources.

The reader makes two things directly available. One can supply new parts described by tables. One can also supply new raw readings to the specialised light, word and arithmetic receiver, whose movement uses the interpreter. [Other demonstrations](../../machine/README.md#compare-the-earlier-machines) start separate recipients. Matching their outputs would be insufficient to establish one agent with every capacity.

The existence of a common form of construction leaves the content of any creative process to be explained. In particular, no fixed finite device can preserve every arbitrary past for every possible later use. If any one of n independent earlier bits could be requested with no other access, merging two histories that differ anywhere defeats the request at that position. At least 2ⁿ distinguishable remaining states are then required.

## 9. What could a later explainer use?

I would build the first prototype around the following commitments. Each has a condition under which it matters. They are a design proposal. A machine that can obtain the same distinction by a different route need not keep our representation.

| Later activity | What needs to remain accessible if no new route exists |
| --- | --- |
| Compare a thing with its own past | Enough to determine the applicable comparison. Sometimes a bound suffices. Sometimes which history was used matters. |
| Combine two reports or withhold the combination | Which applications can hold together, including missing and incompatible cases when those lead to different later acts. |
| Use a contact again after another act | What the first use could change or consume, and the earlier differences needed for subsequent use. |
| Respond differently when a source is withdrawn | Enough to separate contributions affected by the withdrawal from independent ones. Keeping every causal detail is unnecessary if a smaller distinction does that work. |
| Add a new sense or share a new operation | Earlier distinctions where the new part can use them, a way to relate its inputs to the others, and an account of when it could first have sampled. |

A record of what really happened in the laboratory is useful to us. Supplying it to Ada would change the construction. Likewise, a register that says “several possible” or “conflict” is an automatic result. It does not establish that Ada regards her way of organising the contacts as mistaken.

### What would change the account?

* **Sufficiency.** Produce two admitted histories identical in everything the proposed reader can use, with a common continuation requiring different effects. That defeats the proposed sufficiency.
* **Necessity.** Exhibit an allowed recipient doing the work throughout the specified cases without the proposed distinction. Check for another route, including the control of the experiment. This can refute a proposed representation while leaving the need for access intact.
* **Process.** Locate the first use. If the proposed grouping was still absent then, or an independent recalculation supplied the value instead, withdraw that account of the process.
* **Subject.** Change the independently tracked source and change the registration separately. If what we call tracking a body always follows a transferred mark instead, the proposed account of which body was followed fails in that case. One mistake can defeat a guarantee without settling what the recipient took the reading to concern.

Agreement with a prediction leaves rivals open. The [programme for criticism](../perception-agenda/programme.md) and the [test for supplying the conclusion](../../agenda/episode.md#could-the-setup-already-settle-the-claim) are part of the procedure.

### Where I would stop for this layer

We can build automatic differentiation, separation, grouping, conflict handling, retention and feedback. We can say when particular distinctions are indispensable and demonstrate particular uses of them. We can also see why prescribing one universal stock of contents before specifying the possible interactions would go too far.

I would keep the [working Semantics](../../sources/README.md#computational-semantics) as a source of problems and definitions. Parts II and VII help separate a report from the recovery of a value. Parts VIII, XII and XIII press the further questions of what survives, what remains executable and whose means are being used. Nothing here forces a wholesale revision. The earlier [scaffolding review](../../sources/scaffolding/Comprehensive-scaffolding-and-gap-analysis.md) already gives grounds to avoid a rigid succession of stages. The evidence of feedback fits the existing qualification.

### What the movement has already lost

I had proposed finding out whether the moving parts could tell that a reference had changed in transmission. The [saved records already decide it](../../papers/which-part-could-have-seen.md). The two releases, including every internal read on the rail, agree in all four cases.

| History | Fourth digit | Calculated | Sent | Used |
| --- | --- | --- | --- | --- |
| Ordinary second source | 1 | 7 | 7 | 7 |
| Two altered arithmetic returns on the first source | 2 | 7 | 7 | 7 |
| Altered set arriving at selection | 2 | 4 | 7 | 7 |
| Altered reference after sending | 2 | 4 | 4 | 7 |

The last two cases have the same external source and the same calculation. In both, entry 7 is used in place of the correct 4. Only in the last was a different reference sent to the rail from the one that arrived. The rail was built from the delivered packet. Nothing in it distinguishes those cases. Even a copy of the calculation would be insufficient.

On the promise of **just these four cases**, the sent entry alone settles whether it changed on the way to the rail. The fourth digit alone identifies the physical history here. Neither test works in general.

Now change the requirement. **Which of the four rows occurred?** Restrict a proposed reader to the digit, calculated entry and sent entry. If it has to choose the places to read in advance, all three are necessary. Each neighbouring pair agrees everywhere except at one of them. If those places remain accessible, inspect the calculation first. A 7 leaves the first two rows, so read the digit. A 4 leaves the last two, so read what was sent. Two readings suffice. In either case four different final records can be kept with two bits. This is our deduction for a reader promised just those four cases. The motor has no such promise or access.

**The practical consequence is to preserve access before closing a route.** A later part can need what was sent, what arrived, or what was actually used. A record of one does not generally replace the others. The [previous withdrawal cases](../later-contacts/README.md) also show how a contribution can matter when its arrival changed no immediate answer.

For a prototype that will later examine its own activity, I would allow a further part to receive selected ordinary signals at the time they occur. The first difficulty is to establish which departures and arrivals could concern the same transmission when several overlap. Supplying ready-paired records would assume that answer. Before adding a new study, compare the permitted order, loss and delay with the [earlier delivery results](../a-missing-occasion/bounds.md). A change of vocabulary alone would add nothing.

Whether such a dependence becomes the subject of an explanation or a criticism belongs to a further inquiry. We can build and examine the means of access without attributing that next achievement to this layer.

[Machine and examples](../../machine/README.md) · [Current handover](../../memory/README.md) · [What the formal terms mean](../../glossary/formal.md) · [How to repeat the work](../../tools/README.md)
