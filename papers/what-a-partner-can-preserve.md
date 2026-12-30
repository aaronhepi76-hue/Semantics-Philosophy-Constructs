# What a partner can change about the same past

30 December 2026 · [The question](../agenda/two-adas.md) · [Earlier condition on retention](what-must-survive.md) · [Communication and a later act](acting-together.md)

## One question with three answers

If two different outside circumstances give exactly the same whole sequence of readings, can connecting two recipients of that sequence tell them which circumstance occurred? **No** in the deterministic setting here. Give them the same initial conditions, no other access and the same processing and delivery opportunities. Induct on each step. A message produced inside the pair cannot be the first effect of a difference that never reached either of them.

If two **different** sequences left both recipients in the same respective conditions, can we now join them and recover which sequence occurred? **No**, with no earlier effect left in transit, in a display, in the environment they can consult or anywhere else available to them. The argument starts at the join. A later independent disclosure could supply the difference again.

Suppose instead they can affect one another **during** those sequences. Can a distinction that both lose in isolation affect a later act by one of them, even after disconnection? **Yes**, as a mathematical construction. The two stores below hold one bit apiece. Their ordinary isolated behaviour agrees throughout every input stream. An experiment can examine whether a particular realization actually uses the proposed path.

An unrestricted single machine can simulate both and their communications. A proof of what these two can do together cannot prove that two individuals are indispensable for perceiving something.

## A general way to recognize the difference

Choose the time at which access to the past ends. For every permitted past write down two things.

1. What would remain available if all recipients ran **separately**. Include their complete usable states. Imagine granting a later reader the entire collection.
2. What the connected construction would do after that time for every allowed common continuation. Name the act, recipient and whether the links stay.

Assume fixed deterministic machines, a common menu of continuations and no other earlier differences available. An unrestricted reader of the first record, with access to the same future, can reproduce the second behaviour exactly **if and only if** any two pasts that give the same first record agree on all those later acts. Necessity follows by identical inputs. For sufficiency, for each attainable record pick one past giving it and continue from the corresponding connected state. Any representative gives the required acts. This is a sufficiency of information. If the finite table of attainable records and representatives is given, this selection is effective. The proof gives no actual recipient permission to consult the collection.

Here is an effective test with no arbitrary time limit. Assume an explicit finite set of input letters, finite deterministic machines that complete every step, and all finite pasts and continuations allowed, as in our first apparatus. Follow the reachable triples of the two solo states and the connected state under every common outside letter. Group them by the first two states. Compare the connected states within each group by giving them the same further letter, checking the act and continuing from their successor pair. If no unequal act occurs before every reachable pair has been processed, no continuation separates them. The rule after the cut can include removing both wires. Store any scheduling phase that can affect a step. This extends to any finite number of recipients.

Restrictions on pasts and on the common continuations can also be handled if supplied by finite transition tables. Track the permission state alongside the machine states in each search. Select only allowed pasts at the cut, and only steps on permitted continuations afterwards. Do not give the examiner's permission state to the reader. If a step could be the beginning of a longer permitted continuation, a discrepancy on it matters even when the step cannot end one. For a finite table we can find such states by working back from all allowed endings.

A correction after review of c62cb26 concerns the difference between checking one proposed history and searching all permissible histories. Finite recipients by themselves are insufficient for the latter. In the successive-high example below, permit any number k of leading lows alone or followed by one high. Permit those k lows followed by 10 as well just when a given calculation has stopped within k steps. This is a terminating test on each past. Leave every continuation available. If the calculation never stops, the two isolated settings determine the connected ones. If it stops by k, compare k lows followed by 10 with k+1 lows followed by 1. Both isolated records are 11. The connected states are 00 and 11 and A's immediate acts can differ. A uniform procedure for this comparison given only arbitrary terminating membership tests would thus decide whether any calculation stops. The information criterion still applies. No such restriction was used in the trials.

One disagreement within a group refutes reproduction by **any** such reader. A distinction might be present only across the two connected stores. It might reach one of them. It might also reach an act which actually uses it. None of this establishes that the partner needed a particular operation.

## What counts as one of these Adas?

Here each Ada is a minimal continuing perceptual receiver. Each has its own registration, memory, use and outlet. Each can run for any number of contacts on its own. We provide no language, learner, independent interests or capacity for criticism. Calling them A and B fixes where we look for a contribution. It does not decide where one individual ends and another begins.

Every outside contact supplies the same three levels to both recipients, even when they work apart.

- A mark x, high or low, written 1 or 0. Low is a delivered reading. Silence causes no step.
- A fresh value on the left and another on the right. These can vary independently of each other and of every mark.

The old private bit directs **one** of the current values to the receiver's pulse outlet, left for 0 and right for 1. The selected value controls whether a pulse occurs. Neither the branch nor the pulse is stored or fed back. The act has no access to the peer. It occurs on every contact.

Independently of this act each recipient registers the current mark, its old bit and, when connected, the other's old bit. An unconnected inlet reads 0. Both updates take effect before the next contact. The connections just expose the old levels. They have no private state, buffering across steps, comparison or timing code. There is a common succession of contacts and a supplied rule for when old levels are sampled. No receiver gets an index, age or position in a cycle. A missed mark, a different delivery order or access to a new instead of an old bit changes the problem.

All bits start low. We use different pairs of rules for different jobs. Within each pair only one row of the two local tables differs. Nothing selects between jobs for Ada.

## A first use. Has there been an uninterrupted pair of highs?

Use the right reading while the last mark was high. Keep that route available through later lows if two successive highs have occurred at any time. Start on the left. Just after a low, which route is required depends exactly on whether two highs ever occurred in succession. The distinction concerns adjacency in the delivered stream, even if the sensor could have missed an outside interruption.

Here s is the recipient's own old bit. Neither receiver gets the required answer.

| Other bit | A writes | B writes |
| --- | --- | --- |
| 0 or absent | 1 if s or x is high | 1 if s or x is high |
| 1 | 1 if s and x are high | 0 |

The only disagreement is when both old bits and the mark are high. Alone, each retains whether a high has ever arrived. In the connected case the only reachable pairs, written A first, are as follows.

| Past | Pair now | Low next | High next |
| --- | --- | --- | --- |
| No adjacent highs, last low or empty | 00 | 00 | 11 |
| No adjacent highs, last high | 11 | 00 | 10 |
| Adjacent highs have occurred | 10 | 10 | 10 |

The descriptions hold initially. Each column preserves them, which proves the requirement for every finite history. The two recipients can each store two states, and together they use three of their four possible combinations.

### The very same loss in both

Give each either **1 0 0 1 1 0** or **1 0 1 0 1 0**. There are three highs and three lows in each. All isolated stores become high at the first contact and stay there. Even an entire record of their isolated stored bits agrees. A recording of the marks themselves would of course distinguish the histories. We withhold such a record from later operations.

| After contact | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 0 0 1 1 0 | 11 | 00 | 00 | 11 | 10 | 10 |
| 1 0 1 0 1 0 | 11 | 00 | 11 | 00 | 11 | 00 |

At contact five A passes 1 in the first case and 0 in the second. B receives a high in both. Here B's new bit is the opposite of A's old bit, whatever B had stored. A itself becomes high in both. At six the only surviving difference is arriving from B. In the first case A stays high. In the second it falls. B becomes low in both. Cut the wires. Give both recipients the same new readings. A should take the right reading after the first history and the left after the second.

The two histories also agree at each stage of either fixed one-way pair across the two histories. With A alone driving B, after the first two marks the pair is 10 and remains there. With B alone driving A it is 01 and remains there. Two copies of A and two copies of B each end at 00 on both histories. This comparison depends on equal starts, symmetric wiring for copies and simultaneous access to old values.

### How much is owed to two-way contact?

Three conditions are required even for a redesigned single device. The first condition above needs the opposite current route from the other two. The second and third require different routes after a further low. Three conditions also suffice by that table. One solo bit cannot meet the requirement, though it could easily distinguish the two displayed strings under another rule.

Give a redesigned one-way pair one bit each. Require that at **any** boundary A can act by its own bit alone on the fresh values, even if both links are removed then. A cannot be the isolated upstream unit. Suppose B is upstream. In the second and third conditions A is high in both, so B must use different bits to tell these conditions apart. Every occurrence of each therefore has its particular B bit. A high takes both conditions to the third, forcing B's independent update on a high to take both old bits to that one bit. But a high from the first condition has to produce the second, a contradiction. This uses the whole routing requirement, including the provisional act after one high.

Make either of two changes and the conclusion changes.

1. Let B keep the last mark. Let A keep whether a high has ever arrived when B was already high. If the act may read **both** bits, taking right when either is high works with one-way contact alone. If only the uses after a low matter, A alone already suffices for the final read in this design.
2. Keep the private act but let a simple delay send A's previous bit back. With old bits a and b, set B's new bit to a and A's to “high now or both old bits high”. This works. Until two consecutive highs, A is the latest mark and B the preceding one. Two successive highs make both bits high permanently.

The original return can have a causal role even though a delay with a different rule at A could do the job. The delay still counts as storage. A claim that each unit **must** use both old bits requires a stronger example.

[Two stronger limits and their proofs](when-a-return-is-needed.md)

## Further deductions after the trials

These are consequences of the rules, added after [the saved executions](../experiments/two-adas/evidence/histories.json). They were not separate predictions.

**The gain has a converse here.** Compare 00 with 10. Apart the stores end at 00 and 11. Together they end at 00 and 00. Now compare 10 with 11. Apart both end at 11. Together they end at 00 and 10. At the next private act use left 0, right 1. In the first comparison only the isolated A distinguishes the pasts. In the second only the connected A does. Neither record reproduces the other for all pasts. If a later contact disclosed the original marks again the premise about available records would change.

**A different rule is unnecessary for some gains.** Take two copies of B. After 10 together they end at 00, after 01 at 11. Both pasts leave each isolated B high. In effect the linked copies are two instances of one binary memory with a changed update. This is why we also require a job which a single bit with an arbitrary new rule cannot meet. With equal starts, identical rules, identical outside inputs and symmetric access to one another's old bit, equality persists at every step. Replacing both stores by one and feeding its old value to both arguments preserves all their acts. The two-copy system can still behave differently from either isolated receiver, which has 0 on its second argument.

A related test works for many recipients. Group together units with the same initial state, local rule, outside contacts and ordered list of **source groups** supplying their inputs. Require this to hold for all permitted outside histories in the comparison, with transmission of old values and no further memory. Write down any proposed grouping and check those conditions. By induction all members of each group stay equal. One representative per group reproduces all their acts. Distinct roles can arise from different connections even when the local rules agree. Failure to meet this sufficient condition does not prove that every resulting state is used.

**What if all possible interactions were indistinguishable too?** Imagine replacing a recipient by another that sends exactly the same messages and acts after every allowed input history, including every possible sequence of incoming partner levels. With the same outside history, fixed initial preparation and stepwise old-value wiring, the replacements agree by induction. There could be no first different output. Interchangeability in isolation tests only histories with the absent input. Our two recipients agree on all of those. The one different entry lies outside that set.
