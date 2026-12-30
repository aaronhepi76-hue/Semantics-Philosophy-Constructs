# What changed when the same sites fired together?

30 December 2026 · [The question](../../agenda/sensing-reorganised/question.md) · [Evidence and replay](../../experiments/sensing-reorganised/README.md) · [Neuroscience and computational neuroscience](literature.md) · [Separate GPU study](gpu.md)

**Can observation and perception arise as sensing reorganises itself?** We can now give a particular example of a change in sensing that organises which contacts affect one another. The organisation can also change the way a new event is registered, and that registration can change the next one. One set of sites does all three jobs. How far this takes us depends on what we mean by observing *something*.

There is an important correction. I first described one site as participating once less often. All three had fired equally often. **One had fired alone once.** That matters because in this field firing alone leaves all connections unchanged. We needed to separate how often a site fired, how much it changed and *where* it changed.

## 1. Start with three sites

A site is a part of the toy machine that can receive a signal and give a pulse. When several sites pulse together, each makes one unit of change, shared equally among its connections to the others that pulsed. A connection changed more in this way has less influence in encouraging another response. Each site compares its connections with their own average. The whole rule is given [below](#6-what-we-put-in).

There are six sites. Earlier exposure has made the first three particularly responsive to one another. We will come back to how. The other three stay quiet in this example. Give site 1 a strong signal. From then on give **all six sites exactly the same unchanging, intermediate signal**. It cannot make a site pulse on its own.

| Step | Which sites pulse | Times each has pulsed since the start of this example | Extra change at each site |
| --- | --- | --- | --- |
| 0 | 1 alone | 1, 0, 0 | 0, 0, 0 |
| 1 | 2 and 3 | 1, 1, 1 | 0, 1, 1 |
| 2 | 1, 2 and 3 | 2, 2, 2 | 1, 2, 2 |
| 3 through 11 | 1, 2 and 3 each time | By step 11, 11, 11, 11 | By step 11, 10, 11, 11 |
| 12 | 1 alone | 12, 11, 11 | 10, 11, 11 |
| 13 | 2 and 3 | 12, 12, 12 | 10, 12, 12 |

Repeat, starting at 2. For ten steps, from 2 through 11, every pulse in the whole machine agrees between the two histories. Then 2 returns alone in the second history where 1 returned in the first. No one has asked the field to remember the first site. No recogniser reads a list of previous pulses.

What made this possible? During the interval of agreement, each site gets a signal from all the other members of its group. For that particular input, the total change at each site suffices to determine which of them goes quiet first. Sites 2 and 3 began with one additional unit. They stop responding together one step before site 1 would. That leaves 1 alone. Its pulse can therefore have a different effect on them again.

Exchanging the changed connections between the two runs at step 2 exchanges which site returns alone. Restoring them restores the result. Freezing the earlier connections before step 0 leaves the three pulsing together. Removing just the change made at step 1 and allowing the ordinary rule to continue leaves all three alike once they fire together. They then stop together.

**What we cannot conclude from that return.** A separate running total at each site could explain who returned first during this particular interval. Exchanging the connections exchanges those totals too. So far we have no need for the machine to distinguish *which other site* contributed to the extra unit.

[Complete trajectories and interventions](../../experiments/sensing-reorganised/evidence/run.json) · [Why steps 11 and 12 differ](../../agenda/sensing-reorganised/continuation.md)

## 2. What if the totals are also identical?

Take four members of an eight-site field. The other four receive the same background contact and remain quiet during this example. Begin both histories with exactly the same earlier preparation.

| What happens | First history | Second history |
| --- | --- | --- |
| We make a pair fire | 1 and 2 | 1 and 3 |
| We give everyone the same intermediate input | The field produces 3 and 4 | The field produces 2 and 4 |
| We make every input low | No pulses | No pulses |
| Extra change at sites 1, 2, 3, 4 | 1, 1, 1, 1 | 1, 1, 1, 1 |
| We give 1 alone a strong signal, then everyone the same intermediate input | 3 and 4 respond | 2 and 4 respond |

The two entire fields agree on every site's total and every current pulse before that last test. The sole difference in their changing state is **which connections carry those amounts**. Move just those four connection values across. The later responses exchange. Put them back. The old responses return. We checked all 35 divisions of the eight sites, both groups in each, all six possible first pairs in a group and all four possible later single contacts there.

The first pair was supplied. The field produced the second. That distinction matters. It also matters that a different machine could keep a record of *when* each site fired and give the same answers. This test identifies what this machine used. It excludes an explanation based on current pulses and individual totals alone for both histories.

## 3. Did the second pair actually contribute?

Here my first example concealed something. Start with 1 and 2. The field produces 3 and 4. Leave those pulses intact and prevent just the change they would make together. Clear the pulses. Keep everything else the same.

| Later single signal | Ordinary change | Remove the change made by 3 and 4 | Restore it |
| --- | --- | --- | --- |
| At 1 | 3 and 4 | 3 and 4 | 3 and 4 |
| At 3 | 1 and 2 | 1, 2 and 4 | 1 and 2 |

The first line alone could have fooled us. The connection between 3 and 4 did change, but that change was dispensable for the visible answer to 1. Its effect becomes evident when 3 fires. In the intact history, the earlier joint activity of 3 and 4 now **keeps 4 quiet**. It makes a difference through an absence of firing.

In the first comparison we held individual amounts fixed to establish that their distribution mattered. In the second we removed a particular change to find out when it mattered. Removing it also alters two totals. The two comparisons answer different questions.

**A failed prediction.** I extended that last pattern too far. In four sites, beginning from blank, give 1, 2, 3 a strong signal together, then 1 and 4. With everyone at intermediate intensity the field produces 2 and 3. I expected removal of their change to make 3 join a later response to 2. It didn't. The initial triple had already reduced the influence of 2 on 3 enough to keep 3 quiet. A later signal at 1 *does* reveal the change. Both 2 and 3 respond with it and neither responds without it. The first failure is preserved in [the record](../../agenda/sensing-reorganised/limit.md#a-failed-extrapolation-retained).

[Every removal, including the four-site controls](../../experiments/sensing-reorganised/evidence/limits.json) · [A general calculation for the two halves](bounds.md)

## 4. Where did the first organisation come from?

At the beginning all sites work alike and all connections have zero load. Consider six as before. Outside the field, two sources each reach three sites. A source can light any subset of its three. In one preparation it produces each particular odd-sized subset three times as often as each even-sized one. The two sources vary independently in the prescribed list. All 64 patterns occur. The field receives only the local strong or low contacts. The rule has no names for the sources, no number of groups and no list of their members.

In 256 steps every site fires 128 times. Every pair fires together 64 times, **whether the two belong to the same source or to different sources**. All ten divisions of six positions into two triples agree on these counts.

A coincidence nevertheless changes a connection more when the two are alone than when several other sites join them. That is the point at which a relation involving more sites reaches the pair. The amount left at the connection now depends on the company in which the pair fired. After this history, a fresh signal at 1 can recruit 2 and 3. Another history with identical individual and pair counts makes that same signal recruit 4 and 5. Even the entire ordered inputs to sites 1 and 2 can be held fixed for this comparison.

An obvious shortcut nearly escaped us. Simply counting how often each pair fired *alone* would do as well on the first use. In the eight-site study every exposure involved five or six sites and both groups always contributed. There were no isolated pairs at all. Every site fired 560 times and every pair together 350 times. The field still formed a selective response. The eight-site exposure uses a different, deliberately constructed joint law. We gave up independence between the two sources in this second control.

The difference is in the sensory history. No rule can recover a distinction from identical complete inputs, identical starting states and identical updates. The relevant advance is narrower. **We can now show how a particular relation comes to affect new sensory activity without supplying a separate component that reads out that relation.** In both cases we supplied a powerful way to be sensitive to the joint statistics.

[Exact exposure laws](../../agenda/sensing-reorganised/proposal.md) · [Removing the shortcut](../../agenda/sensing-reorganised/repair.md) · [Frequency tables and alternatives](../../experiments/sensing-reorganised/evidence/run.json)

## 5. Did it form groups, or do its responses happen to fit groups?

There is a way to prise these apart. Change some of the exposures, keeping every site and every pair equally frequent as before. Keep the same list of possible patterns and the same numbers of five- and six-site events.

The smallest possible number of replacements that can change the immediate response to a lone pulse in the specified positive eight-site history is **28 of the 840 events**. With one such change of 28 events we get the following.

* Site 1 can bring in both 2 and 5.
* Site 2 can bring in 1. It cannot bring in 5.
* Site 5 can bring in 1. It cannot bring in 2.

If “belonging together” meant belonging to the same one of several separate groups, this would be impossible. Overlapping groupings, local relations and an underlying partition with exceptions are still possible descriptions. The field is under no obligation to make all its immediate responses agree with a single division. This is a counterexample to a strong reading of our own earlier result.

The bound applies to one pulse in that specified comparison. With two pulses simultaneously at 2 and 7, just eight changed events could silence the response at 1. We should always ask *which use* a claimed stability concerns.

[Proof and precise changes](../../agenda/sensing-reorganised/limit.md) · [All nine cases](../../experiments/sensing-reorganised/evidence/limits.json)

## 6. What we put in

| Supplied by the constructor or examiner | Formed and used during operation | Added in our interpretation |
| --- | --- | --- |
| Distinct sites, all possible pair connections, simultaneous steps and three input levels | Each site's changing pattern of connection loads and its previous pulse | Calling some of the positions members of a common outside source |
| A high input always passes. A low one never does. An intermediate one needs positive net influence from the previous pulses. | Which intermediate contacts now pass and which of those pulses contribute to the next change | Identifying a selective response as a candidate registration of an occurrence |
| A site compares each active neighbour's connection load with the mean across all its connections. Lower than average contributes positively. When several pulse, each shares one unit of new load across the others pulsing with it. | Which other positions eventually encourage or suppress the effect of a new signal, including changes produced by the field's own activity | Describing a pattern of effects as an organisation and measuring where it ceases to fit a proposed grouping |
| The outside statistics, fresh signals, blank intervals and interventions. Some earlier tests also chose which places would be eligible at each step. | There is no designated reporting component, distinguished leader, external history, training target or instruction to identify anything. The same rule continues. | Judging a response right or wrong by facts about the outside sources known to us |

Every activation in a group of two or more adds one unit **at each participant**, divided among the others. This already requires a way of combining concurrent activity. The sites have access to information about how many others pulsed. We have not explained how to build that access from independent detectors. The [formal account](bounds.md) spells out when such a restriction really does make the task impossible.

## 7. What would count as observation or perception?

The [earlier account](../what-can-ada-perceive/README.md) proposed roles. It did not require three anatomically separate components. The new example suggests a closer relation between those roles.

**Sensing.** A change is admitted within a range of sensitivity. It can change the conditions for the next admission. This is directly part of the apparatus.

**Observing.** In the narrow reporting sense of [Computational Semantics II](../semantics-audit.md#observation-and-scope), a later response can register whether a particular earlier contact occurred, under specified other settings. With only one possible fresh strong input at 1, a later response at 2 can distinguish its presence from its absence. The report can change while that input is fixed, and changing the later response cannot change the earlier contact. [The exact scope and edit](bounds.md) matter. A switch can meet that test. When several inputs are free, the pulse need no longer tell us which one occurred.

**Perceiving.** One proposed role is organising which effects count together, which stay separate and which jointly cease to be effective. For a limited class of contacts the field does this automatically. Its acquired organisation selects the effects of a new input. The new effect itself can alter that organisation. There is no moment when the field stops sensing to ask what its input means. The counterexample in section 5 is a reason to stop short of saying it must already organise its experience into separate individuals.

**The stronger question.** Does the field register “this property of that individual on this occasion”? We supplied times and positions. A continuing source can switch positions unseen, with identical contacts at the field. Everything the field does will be identical until some accessible difference arrives. Even the timing of two opposite assignments can disappear from the surviving connections. At present there is no example here of the field carrying a subject through a change of access and using it to resolve competing assignments of two independently varying properties.

So the answer depends partly on the scope of “building them in”. We gave the field the ability to compare and alter sensitivity through joint activity. We could not honestly claim that all capacity to organise arose from passive, mutually isolated reception. What arose without our specifying it site by site was **which particular contacts would come to matter to one another, and how the field's own later activity could change that relation again**.

## 8. The comparison with neurons

There are several independent reasons to take the comparison seriously.

1. [Markram and colleagues](literature.md#markram-h-wang-y-tsodyks-m-1998) recorded cases where the same sending cell had different effects at different destinations. [Ölveczky and colleagues](literature.md#ölveczky-bp-baccus-sa-meister-m-2007) found retinal adaptation sensitive to which inputs contributed. Both give reasons to vary a route separately from the amount of activity.
2. [Yu and colleagues](literature.md#yu-y-schmid-am-victor-jd-2015) recorded cells sensitive to patterns whose generating laws matched the simple pair statistics. [Ziemba and colleagues](literature.md#ziemba-cm-et-al-2024) help separate sensitivity from a role in an animal's response. Detecting such a pattern while it is present and having it change what a later contact does are separate accomplishments.
3. [O'Herron and von der Heydt](literature.md#oherron-p-von-der-heydt-r-2009) found a previous figure could influence the response to an ambiguous edge after an interruption. In hearing, [Elhilali and colleagues](literature.md#elhilali-m-et-al-2009) showed how earlier timing changed people's ability to detect a later timing difference. These are close comparisons of function.
4. [A self-organising recurrent network](literature.md#lazar-a-pipa-g-triesch-j-2009) develops selectivity with several pre-existing adjustment rules. [A model of hidden memory](literature.md#pals-m-et-al-2020) shows how a synaptic change could leave a later stimulus effective. Other work [challenges the inference from failure to decode a signal to silent storage](literature.md#barbosa-j-lozano-soldevilla-d-compte-a-2021).

The strongest link is a common causal problem. When the present stimulation is held fixed and the response still depends on the past, *some present difference must carry that dependence*. To have distinct effects at different destinations it must also meet something that can distinguish those destinations. That necessity makes a functional resemblance unsurprising. It does not determine where a nervous system keeps the difference. Ongoing firing, changing transmission, feedback, adaptation within a cell and activity elsewhere are real alternatives. Neurons need not use our equal sharing, common clock, exact threshold or indefinitely accumulating load.

The [61-source review](literature.md) includes evidence against a universal developmental story. Some selectivity is present [before ordinary vision](literature.md#elstrott-j-et-al-2008). No paper in this review demonstrates the entire construction in tissue. The numbers of studies, reviewers and matching examples do not decide which explanation is true.

## 9. Where this leaves the research

The [GPU run](gpu.md) concerns a different receiver. Its contribution was to make us examine how a pathway can change without a conspicuous change in the sender. It does not implement the field in these experiments.

I would keep the distinction between sensing, observation and perception and give up any presumption that they must first be built as three consecutive devices. The results require no change to the core Semantics or to a general order of development. They constrain what we could count as a demonstrated transition between roles.

**I would do one further comparison.** Can a relationship remain effective when the same outside source reaches a different site? An unchanged location, an automatic grouping and an enduring subject currently give too many of the same answers. [The proposed comparison](next.md) makes them disagree and identifies a case in which no receiver could succeed. There is no reason to spend another long GPU run on that question yet.

**A result obtained during review sharpens this proposal.** Two things move one at a time and finish at the original two positions. Did they exchange? Every coincidence count between one position and another a moment later can be identical in an exchange and a return. Yet the number of moves together with the count of overlapping three-moment occupancies, including the closing comparison, suffices. Only whether each count is odd or even matters. A device could therefore give the correct ending while leaving both earlier properties where they began. [Proof, counterexample and implications for the next experiment](order.md).
