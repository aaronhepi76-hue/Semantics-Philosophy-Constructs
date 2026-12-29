# Which switch could have moved?

29 December 2026 · [The problem](../agenda/another-place.md) · [Room for an unencountered position](room-for-another-place.md)

A switch has a setting, low or high. Operating it reverses that setting. Some other part of Ada reports a reading under a local name, say W. Suppose that after seeing low at W the receiver sees high. If only P and Q have been operated so far, W could be P or Q. There could be any number of other switches. The reason to exclude them would be that **something changed at W and none of those other switches could have changed it**.

We have traded an exhaustive list of all things for a restriction on the causes of a particular change. That is a large assumption too. We will weaken it below. First ask how much follows if it holds.

## The exact assumptions

* There is no given bound on the number of sites. Each local reading line samples a stable site. Lines in this one part sample distinct sites. Within that range each line can have its own fixed polarity. The initial settings are unknown and unrestricted. New names and controls may be encountered at any time.
* Starting at a known reset with no earlier samples waiting, each completed operation reverses one site, named in the control vocabulary. Those names designate distinct sites. Operations are the only way a setting can change for now. There is no spontaneous drift. The list of **completed reversals** is reliable. A request that could still be pending would demand a different treatment.
* Samples can be missed or repeated. Their delivery can be delayed, but a sample must exist before it arrives and the order of samples on a given line is preserved. There is no bound on the number of samples within an interval. A finite set of samples can be taken at the initial setting or between any two operations. Line deliveries need not preserve the order of sampling **between** lines.
* The continuing recipient has access to the interleaving of completed operations and arrivals. It can use how many times it has already operated each control when the next delivery enters. There is no numerical time, common sampling cadence, report of sampling time or label connecting a sample to a particular operation. Access to order at the recipient is indispensable to this version.
* The required act goes to a familiar control only when the reports force that direction. Allow an open direction and a separate conflict. The actual existence of a connection, a possible connection, a forced direction and a stored address are different claims.

## A condition that is both necessary and sufficient

At each cut t in this sequence, let c(p,t) count completed reversals of p. Let r(w,t) count **differences between successive delivered readings** on w. The first reading contributes no difference.

> A changed line w can use control p exactly when r(w,t) ≤ c(p,t) at **every** cut, subject to the further requirement that the changed lines can be placed together on distinct controls.

For necessity, each observed change requires at least one intervening reversal. Those intervals are disjoint on one line. The reversals have already happened by the respective deliveries, even if the deliveries were delayed.

For sufficiency, take any distinct assignment obeying all the inequalities. Set the initial reading at each assigned site to be its first reported value. Sample the whole first run of equal values at that setting. Sample the second run just after the first reversal of that site, the third just after the second, and so on. Take enough samples in each run. Even if the actual site subsequently changed, each chosen sample can wait for its delivery. The inequalities ensure none is required before it exists. The initial values and sample schedules can be chosen independently because the sites are distinct. Give every unchanged line its own unoperated site if needed. This is a possible history. It is an existence argument for finite records. Ada does not need to know these sampling times or this future schedule.

An unchanged line can be outside the familiar inventory. It is never forced to a particular control on these assumptions alone. A particular old control may still be excluded if other lines need it. If *every* assignment fails the result is conflict. We cannot infer a direction from an impossible history.

### How a connection can enter without an advance list

An unchanged line may already be considered against familiar controls, as well as unoperated sites. On the first difference at w, start its persistent list with just the controls already operated. Every other control has so far been used zero times. A control first encountered tomorrow cannot have caused yesterday's received change. On each further difference, strike out retained controls whose count is now below the accumulated count for w. More use of an excluded control cannot repair a shortage at an earlier cut. Repeated readings leave this condition unchanged.

Check which of these links can be used together. For a proposed w to p, set that pair aside and ask whether the remaining changed lines can occupy different remaining controls on their lists. This is an ordinary finite matching calculation. A fixed procedure can do it by tracing paths that reassign already occupied controls until a free one is reached. The machine need never enumerate a list of objects that could conceivably exist. The means of creating a local entry, counting a contact and testing exclusivity remain supplied.

There is a reason the separate lists can be insufficient. Suppose two other changed lines each have only P and Q available, and W has P, Q and R. Then W must reach R. Neither of the first two lines has a settled destination. No single report identified any source.

## Same two streams, different binding

Operate controls in this order in both histories.

> P, Q, R, R, Q, P

Receive these reports, in this order, in both histories.

> X low, Y low, W low, X high, Y high, X low, Y low, W high

The first three reports arrive before the first operation and the last report arrives after the last. Only the intervening deliveries move.

| History | X high and Y high arrive | X low and Y low arrive again | Possible controls for each of X and Y | Required direction for W |
| --- | --- | --- | --- | --- |
| First | After the second operation | After the sixth | P, Q | R |
| Second | After the third operation | After the fifth | Q, R | P |
| No early restriction | After the third operation | After the sixth | P, Q, R | Open |
| Both early restrictions | After the second operation | After the fifth | Q | Conflict |

In the first history, by the first reported change only P and Q have moved. In the second, all have moved then, but only Q and R have moved twice by the second change. W's one change is compatible with all three in isolation. Even the final operation counts are identical. Dropping the requirement that X and Y occupy different sites removes the force of this argument. A device given only the two separate sequences cannot decide which interleaving occurred.

In the second history the required direction for W is P. The last operation also happened to be P. The first history refutes using that coincidence as the explanation of both answers. A more serious rival keeps the complete interleaved record and can derive either answer on demand. Looking at a direction alone cannot distinguish that rival from installation before use.

## One unreported cause

Suppose up to d extra local reversals may occur anywhere, with no record of their locations or times. They can be interleaved freely after the initial samples, even before the first delivery. For a proposed placement of w at p put

> shortage(w,p) = max over all t of max(0, r(w,t) − c(p,t)).

For an unoperated fresh position the shortage is just the final number of reported changes. A distinct assignment is possible **exactly when the sum of these shortages is at most d**. Each shortage is necessary at that one site. For sufficiency insert that many extra reversals there after the initial samples and before any other events. Use the same sampling construction as before. This works because no one sees the times of those samples, and there is no limit on how many can occur at each stage. If the times are constrained or a single outside event affects several sites, the sum need not describe that situation.

With d = 1 and W showing just one change we can put W outside the inventory in either of the two decisive histories. X and Y still take the two eligible controls. The direction is no longer forced. With unbounded extra reversals no finite succession of these readings forces the line to a particular old control. This gives a specific reason why a fixed automatic organization might repeatedly misdirect an act. It can be applying its rule correctly under a false assumption.

## How much history can matter?

In the following family, all earlier **acts** leave the directions open at the comparison point. The individual sequences of actions and deliveries, held separately, are exactly alike across histories. Yet a later contact may need almost an entire square table of distinctions.

Take m ≥ 2 reading lines and m + 1 operated controls, one labelled Z. Index the others from 1 to m. No other place has to be excluded from the world. Use m(m − 1) rounds, one for each ordered pair of different indices i,j in a fixed order. The rounds are a method of building cases. Ada is not told their numbers or boundaries. Initially deliver low on each line.

In each round do the following.

1. Reverse every control except j once, in a fixed order.
2. Deliver the next changed reading of i **just before or just after** reversing j once. This is the one independent difference in this round.
3. Deliver the next changed readings of every other line in a fixed order.

One physical realization for all these histories has each line reading its own numbered control. Every site is operated once per round. Take its sample when it moves and delay it until the specified delivery. No delivery precedes its necessary reversal because i is different from j.

At the r-th round all have moved r times by the end. Immediately before j moves it alone has moved just r − 1 times. Delivering i before that operation therefore removes exactly the link from i to j if it was present. Delivering it afterwards permits the link. All other lines retain every link still present. So the m(m − 1) off-diagonal links are independently variable. Every line retains its own position and Z. Every direction remains open. Each allowed off-diagonal link can actually be used in a simultaneous arrangement. If i takes j, let j take Z and leave everyone else at their own positions.

Now choose any two histories differing on i,j. From the comparison point give both the same continuation. Operate i and j once more and deliver the next change on line i. The only possible controls with enough reversals now are i and j. If the earlier i to j link was lost, i must take its own position. If it survived, the response remains open. The continuation is admissible in both histories. We did not need to invalidate either of them.

**Therefore there must be at least 2 to the power m(m − 1) distinguishable states**, or m(m − 1) bits in a fixed binary store, wherever this information must survive for all such later uses. This requirement counts everything accessible, including any surviving logs, queues and outside records. It only binds a recipient required to give the exact definite or open response, given the same future deliveries and no extra access that distinguishes the prefixes. A system that only has to go somewhere plausible or never commit need not meet it.

For comparison, retaining the individual possible links costs m(m + 1) bits on these fixed lists, plus counters and the means to use the information. On this family at the comparison point the counts, last readings, labels and diagonal and Z links are constant. The m(m − 1) variable bits themselves suffice to recover the earlier restrictions for all further ordinary contacts. This gives an exact count of distinctions at that point in this family. It is not an estimate of total working memory for a general machine. No choice among later tests was made by the device.

If the number of controls or reading lines is not bounded in advance, a fixed finite store cannot provide this service in all cases. Each particular finite record can nevertheless be dealt with using only entries encountered so far. There is no inference here from that limitation to a limit on all future experience.

## What a binding is about

This mechanism could track the **control whose operation changes a reading**. Another physical organization might relay P's changes to an indicator on a different object. It could have exactly the same causal effects on all the above deliveries. Agreement would not settle whether the indicator and the switch are parts of one enduring individual. An independent change at the alleged object, or an account of how a coupling was established, might matter to that further claim.

To use the relation in a subsequent movement, give the physical and word parts reports of the same deterministic operation on the relevant positions. If W has become connected to P and the movement took P to J, a new assertion that W led to a fresh name fixes that name at J. This application borrows the **common movement law**. It need not borrow the W to P connection. A distinction between those gifts is the point of the [proposed test](../agenda/another-place-test.md).
