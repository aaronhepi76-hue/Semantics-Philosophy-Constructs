# Which members returned?

31 December 2026 · [Two directions of use](when-the-return-stops.md) · [An earlier joint response](did-we-fire-together.md) · [Published rule](../experiments/ada-detail/evidence/field.py)

In a field of five sites I would have been tempted to say that one site, C, could detect whether anyone from an earlier group had returned. That explains all the replies in the small example. It fails as a general explanation of the mechanism.

**C responds when the proportion of its earlier companions in the arriving group is smaller than their proportion among all its neighbours.**

This is a conditional result about the specific histories below. The same rule, applied to a different set of loads, need not make this comparison. It contains a comparison with a mean from the outset. The question is what that mean comes to discriminate, whether any record of the earlier group survives intervening changes, and what can still use it.

## 1. Try the smallest cases by hand

Let the four neighbours of C be A, B, D and E. Suppose A and B previously fired with C. A later pair reaches C. Each of the six pairs is possible. No signal accompanying that later pair says who fired with C earlier.

| Later pair | Earlier companions in the pair | C responds |
| --- | ---: | --- |
| DE | 0 | Yes |
| AD, AE, BD or BE | 1 | No |
| AB | 2 | No |

A mechanism that responds whenever the groups have nobody in common gives exactly these answers. For a different explanation, compare one out of two with two out of four. They are equal. Ties are quiet.

Give C six neighbours. Let three of them be earlier companions. Let three return, including one of those companions. Now one out of three is less than three out of six. **C pulses even though somebody returned.** With two returning companions it stays quiet. The physical averages at C in the six-member example are 1/9 and 1/6. The two proportions describe their ordering. No separate computation of the proportions is assumed. This is a disagreement between two accounts of the device. Whether any reply is a mistake for the device depends on what has independently come to require that reply.

## 2. How can that comparison arise in this field?

Take m members and one more site C, with m at least 4. Choose two groups H and G of members independently. Each group and its complement must have at least two members. They may be identical, disjoint or overlap. Put h = the size of H, and g = the size of G.

For a forced group give it strong contacts and everyone else low contacts. A member with an intermediate contact pulses when the average load towards the other sites that just pulsed is less than its average load across **all m** neighbours. No earlier neighbour or a tie gives silence. A group firing together gives every participant one extra unit of total load divided equally among its active partners. No load changes on a lone pulse.

Start from a blank field. Here is the entire argument in order. The column on the left is our provision. The column on the right gives the pulses implied by the rule.

| Contacts | Resulting pulses |
| --- | --- |
| Force H, then its complement | H, then its complement |
| All members intermediate, C strong | H with C |
| All members intermediate, C low | The complement of H |
| Force C alone | C |
| Force the complement of G for m−1 steps, then G for m−1 steps | Those two sets, in their supplied order |
| All members intermediate, C low, twice | The complement of G, then G |
| C intermediate, all members low | C if the overlap is below the stated fraction |
| All members intermediate, C low | Every member if C pulsed, otherwise none |

The several repetitions in the middle give a simple guarantee for **every** admitted combination. We are not trying to teach the rule. Below I show what goes wrong with fewer repetitions in this particular schedule.

### The earlier contrast

After the first two forced groups every member has total 1 towards its own group. The mean is 1/m. H sees zero towards the previous pulses and responds. Each member of the other group sees the load 1 divided among fewer than m active neighbours, so stays quiet. C fires with H.

At the next contact each H member sees its entire total 2 among h neighbours, including C. The others see zero and respond. Every member now has total 2. Force C alone. The last pulses are identical across all preparations. C has total 1, consisting of a load of 1/h towards each H member and zero towards the others.

The two early groups and their order were supplied. Which members responded to the intermediate contact follows from their earlier activity. Delaying the strong contact at C by one step would give C the other group instead. The later use therefore depends on **when** C took part. If C had been kept low through both group responses and fired only by itself afterwards, every connection to it would still be zero and the final comparison at C would always give a tie.

### Let the field itself supply the later group

Write r = m−1. The two later forced sets increase each member's total by r. They leave all C links unchanged. Every member now has mean (r+2)/m, greater than 1.

The members of the complement of G see at most two old units in total towards G. Those later repetitions were confined to their own group. The average they see towards G is therefore at most 2/g, at most 1. They fire. Each member of G sees at least r units towards the other members of G. Dividing by at most m−3 gives a number greater than (r+2)/m. They stay quiet.

The complement of G gains one more unit **within itself**. On the next common intermediate contact its members see at least r+1 across at most m−3 neighbours, again above their new mean (r+3)/m. The members of G see at most 2 divided by the size of the complement and fire. The last two pulses of groups were automatic. No one selected the members separately on either step.

This is a deliberate presentation of the later distinction. The field regenerated the two groups in order under common drive. We have not explained the origin of the original divisions. If an outside switch directly presented G at this point, C could perform the same last comparison.

### What enters C and what uses its answer?

Let t count the members common to H and G. The incoming G gives C average load t/(gh). Its mean across all connections is 1/m. It therefore pulses exactly when

    m × t < g × h,    equivalently    t/g < h/m.

Only C could fire on that step. Each other member now has total r+3, and load towards C at most 1/h. Its overall mean exceeds 1. If C pulsed, every member responds. If C did not pulse, there are no incoming pulses and nobody responds. Holding C low eliminates the first outcome. Forcing C high produces it in either case. These are consequences of the rule, with no model runs.

By the time G reaches C, **each member has pulsed r+3 times and has total load r+3**, whichever two sets were supplied. C has pulsed twice, once alone, and has total 1. For fixed h and g even the pulse count at every preceding step and the unordered list of C's connection loads are fixed. A counter of any of these quantities misses cases that C separates.

## 3. What did the preparation supply?

Keep h and g fixed. Vary H while keeping G fixed. The same immediate input to C can produce different replies even with identical totals and the same unordered list of loads. Vary G while keeping H fixed. The **entire row** at C is unchanged and the reply can change. The hand example already gives both contrasts.

In more detail, for two fixed complementary pairs AB and DE, either can play either role. Only the two crossed choices give a pulse. No fixed rule of the earlier row alone or the current set alone can do this. Even giving the two lists of loads and incoming bits separately, after losing the association to the same physical neighbours, fails. Their common association is part of the mechanism. A fixed wire to a member preserves a correspondence that we have **supplied**. The field does not discover which later inlet belongs to an earlier member.

A further limitation is easy to miss. An examiner knowing the earlier contacts could calculate H again. We can follow the actual route because the [field implementation](../experiments/ada-detail/evidence/field.py) has only its loads and last pulses at the comparison. It reads the C row at the active neighbours and compares their contribution with the total. It neither names H nor consults an earlier transcript. This is a use of the earlier result as a change in how C responds. It gives C no test of whether a pulse was produced by local calculation or imposed from outside.

## 4. How much must survive to give one answer?

The answer of C is one bit. Immediately after C alone the later set G is still free. Could a different exact mechanism discard which H it was and keep only some small summary?

**If every admitted H and G can occur independently, all the different H must still be distinguished somewhere across this interval.** In fact just allowing the later group to be any pair suffices. To see why, imagine the table of replies for every possible pair, considered on separate continuations of the same early state.

- If h is at most half of m, only a pair entirely outside H gets a pulse. Every member outside H occurs in a successful pair, because the outside has at least two members. Those in H occur in none.
- If h exceeds half of m, every pair except a pair entirely in H gets a pulse. Now everyone occurs in a successful pair. The members in H are exactly those occurring in a failing pair.

The two cases can themselves be distinguished by whether everyone occurs in a successful pair. So the table identifies H. This is a proof about possible responses. It does not require testing every pair on one preparation.

A replacement that left the same state after two different H could be given the same continuation on a separating pair. It would have to give two different replies from the same state. Thus, counting all surviving influences and allowing no other information about H to arrive later, an exact deterministic replacement needs at least

    2 to the power m, less 2m + 2

different states at this point. We exclude the empty group, the full one, m singletons and their m complements. Keeping H is sufficient for the last yes-or-no answer when the later set becomes available. This counts distinguishable states, not a requirement to list them. One bit per labelled member suffices. It says nothing about the smallest circuit that also reproduces all intermediate pulses.

Restricting G can change the answer. It need not do so. With four members, omitting one possible later pair still leaves six distinct early states. Five early groups have a different single successful pair each. The sixth alone has none among the five allowed pairs. If it is always one known pair, retaining the single reply for that pair suffices for that later output. Giving a later reader fresh access to the early history also changes the claim.

## 5. Why m−1 repetitions?

The guarantee concerned the field giving the whole complement of G first under the common intermediate signal, and G second. It required that this work even if G is a pair. Suppose r is positive and at most m−2. Pick a member i outside G. When m is at least 5, let the earlier complement of H consist of i and the two members of G. All two units at i after the early preparation point to G. For m = 4 let that complement be i and one member of G. Again both units point to G.

At the first intermediate contact after the repeated groups, i sees average 1 towards G. Its mean is (r+2)/m, at most 1. The strict comparison fails. Thus no smaller positive common repetition count has this particular guarantee. This is neither a bound on all ways to elicit the answer nor a claim about how often a biological input must recur.

## 6. What the small example concealed

The earlier [companion study](../reports/moving-square/README.md) already exhibits a response that depends on whether a previous companion is present. The [receipt bound](what-the-recipients-retain.md) already shows why retaining responses to later uses can demand many possible states. Here both groups vary independently, the later cue returns under common stimulation, and one signed comparison explains the disjointness reading, its failure on larger groups and the amount an exact substitute must preserve.

The architecture supplies averaging, a fixed connection to each neighbour, division of a change among current companions and a common step. These assumptions explain why the fractional comparison works. Removing their contribution and still claiming an autonomous origin for grouping would be circular. A better question is whether the resulting comparison can serve a further use in cases where mere disjointness and relative overlap disagree.
