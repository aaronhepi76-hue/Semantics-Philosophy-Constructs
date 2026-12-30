# When a difference returns after every pulse agrees

30 December 2026 · Deduction and predictions written before implementing the [field](proposal.md). [Earlier controls](repair.md).

This is the comparison I would most like to see fail. If all we have is a way to direct one pulse to a preselected place, removing the prompts should expose that. Give just one strong contact at step 0, all others low. Beginning at step 1 give *every* site intermediate intensity indefinitely. No examiner decides which site to visit or which previous pulses to present. Only the changes in the field distinguish these contacts.

## Prediction

With positive separation \(\Delta=V-U\), call the original position the first site, the other members of its group its peers. Only that group can be active. The peers alone fire at step 1. **In the two planned positive cases all group members then fire together, for ten steps in six sites and two steps in eight. The first site then fires alone, then its peers alone, then the first alone, and so on.** Two different first positions within one group should therefore be completely indistinguishable in the entire visible pulse pattern for several consecutive steps and become distinguishable again under the same continuing stimulus. The field has no external log, prompt or store for the index of the first site.

A fixed version that preserves the acquired loads from just before step 0, but stops updating them, should give the same earliest responses and then remain at the whole group. Under zero separation a lone contact is followed by permanent silence. Under reversed separation for two equal groups, the other group fires, then the whole original group, alternating. In this last case two choices of first site within a group should leave *identical entire states* at step 1. There is nothing left in those states to recover that distinction, whatever common inputs follow. The negative case is a particularly important rival to a claim about what alternation means.

## Derivation for a positive separation

Write \(H=m-1\) for the number of peers, \(W=n-m\) for the number outside, \(H\ge2\), \(W>0\). Start with equal within loads and equal cross loads. No outside site can be recruited by an active subset of this group alone. Its unchanged row gives a negative contribution for every pulse from here.

By symmetry all peers stay alike. Write \(u\) for the number of whole-group pulses since the first stimulus and \(v\) for the number of peers-only pulses. A singleton does not change loads. Each whole-group step adds \(1/H\) to every internal connection. Each peers-only step adds \(1/(H-1)\) between peers. Put \(r=\Delta-u/H\). The table gives the numerator \(D_i\) multiplied by \(n-1\) **after** those increments and before the indicated next response.

| Last pulsing set | First site | Each peer |
| --- | ---: | ---: |
| First alone | 0 | \(Wr+v\) |
| Peers alone | \(HWr\) | \((H-1)Wr-(W+1)v\) |
| All group members | \(HWr\) | \(W(Hr-v)\) |

After step 1, \(u=0,v=1\). If \((H-1)W\Delta\le W+1\), only the first site returns. Each further peers-only step increases \(v\), so this alternation continues. Otherwise the whole group fires at step 2. While that continues, \(v=1\). The first step where a whole-group pulse leaves \(u\ge H\Delta-1\) is \(u=\lceil H\Delta\rceil-1\). The first site still has \(r>0\), but the peers cease firing. Now \(0<r\le 1/H\). The second row's peer term is strictly negative, the first row's peer term positive and the first site's response to its peers positive. Each new peers-only step increases \(v\). This proves the alternation. The small-gap case can skip the interval of agreement entirely.

For the negative case with two groups, at step 1 the entire opposite group fires. Within-group loads thereafter only increase. Cross loads are unchanged because just one group fires at a time. Thus after each full group response the other group fires and the current one goes quiet. Its first full response depended only on the first group, never on which member fired.

## Attempts to break this explanation

1. For every partition, every singleton and all three preparations, compare 32 intermediate steps to these forecasts. At step 1 save full states in the reversed case. Compare within each group. Run the fixed-load rival from the same formed state.
2. In the positive cases compare all possible first sites within one group at step 2. Change **only** the then-current loads to the state reached by a different first site, hold the common pulses and future inputs fixed, and restore. Which site later fires alone should follow the loads. Replacement by the other case is reachable. If the pulses are unequal at exchange, the comparison fails.
3. One further difference is decisive. Immediately after the first peers-only response replace its new loads with the pre-cue loads, retaining its pulses. Resume ordinary updating. The group should fire together, then go completely quiet together once the within loads catch up. There is now symmetry between all members once they fire together. These edited states need not have occurred in the unedited trajectory. A blanket explanation in terms of the compartment selected during exposure would miss the freshly acquired difference within it.
4. None of these proves robustness. The field receives continued outside support at precisely the intermediate intensity. Interpose one step entirely low in the common interval. Pulse activity should end, with loads still different. An inference from silence to loss of all distinction would fail. Check also that a later lone strong site in the same group can reveal a surviving difference, or report if this last extension fails. No assumption of sustained activity in complete sensory deprivation.

Exact equality, simultaneous pulses, centred sensitivity, prescribed histories and unsaturated arithmetic are important. The idealised indefinitely alternating outputs do not mean the loads themselves cycle. They can grow without bound. Finite tests cover the recorded steps only. No biological oscillation is inferred.
