# An effect with no fixed deadline

31 December 2026 · [Earlier activity](what-kept-firing.md) · [Question and scope](../agenda/directed-return/scope.md) · [Reproduction](../experiments/directed-return/README.md)

A difference can remain in a physical arrangement indefinitely. At any finite delay it can still make a difference to a later pulse. Yet for every fixed number of further opportunities, a long enough delay can make it impossible for the difference to affect a pulse in that time. The same automatic sequence can eventually express the difference for **every** finite delay. The following is a construction and a lower bound for the same field.

## Conditions

Two neighbouring lights o and i become i and u by moving one place together round a ring with n≥16 visual sites. Let x be the other neighbour of u. Begin with the [twelve additional sites, preparation and 28 contacts](../agenda/simultaneous-lights/same-sites.md), no sender and the [steady continuation](what-kept-firing.md#beyond-the-last-visit). After the first two pictures no position is singled out by a further light. During the wait the centre i alternates with its two neighbours. Let k be the number of times the two sides o and u have fired together since 28. Either phase is allowed except that at k=0 the ordinary phase is the centre. Every return adds exactly one unit to their shared connection alone.

Subsequently all visual positions receive the same intensity as one another at each visit. The helpers can have separate intensities, with L quiet. Never choose an input according to which of the opposite films occurred. The same conditions permit high contacts forcing pulses, low forcing silence and intermediate permitting a response. There is exact unbounded arithmetic. A shared clock and a named helper that earlier accompanied the first picture are supplied. A later response is an event in the field. The indices i,o,u,x and k belong to the investigator.

Define H as the fewest further visits in which u can be the only visual response. Count the visit of that response. The bounds below apply using either the ideal or the specified reachable preparation.

**Claim.** At fixed n,
\[
 H=\frac{4k}{n+9}+O_n(1).
\]
The discrepancy stays bounded by an amount depending on size but independent of the length of the wait. The lower bound applies even to the first occasion of unequal responses at o and u. The construction for the upper bound does not need a different instruction for each delay.

## A restriction on every available contact

For any side s let \(F_{sj}\) be the mean strength of its connections less its strength to j. The terms over the \(d=n+11\) other sites sum to zero. On an intermediate contact, s fires if the terms for the previous arrivals excluding s sum to a strictly positive number.

Suppose every term other than the term for the opposite side is positive. Then a nonempty set of arrivals missing the opposite gives a positive sum. A proper subset including the opposite gives a negative sum, by taking its complement. Empty and full sets give zero. As long as both rows have this property, if the two sides fired together or neither fired on the preceding visit, they must respond alike on this one.

At 28 the two rows have entries at least −21. Indeed the lowest initial offset is −16 and each row has gained at most five units in total. The compensating link to L has a large positive offset. After k returns every term **except the one for the opposite side** has risen by \(k/d\). Hence for large k at least one of the terms that are now positive must fall by at least \(k/d-21\) before the sides can differ.

A decrease of a term for a third site requires that site to fire with both sides. This costs a group of at least three. Thus the greatest decrease per visit is \(A=1/2-1/d\). With visual input high, at least n sites fire and the decrease is at most \(B=1/(n-1)-1/d\), where \(2B\le A\). Until the first nonpositive term, an intermediate firing by both sides requires a preceding visit on which both were quiet. Their intermediate writes therefore each require a distinct nonwriting visit, apart from at most the first. With h visits up to and including creation of the first nonpositive term, the possible drop is at most \((h+1)A/2\). The separation requires another visit. It follows that
\[
 H\ge 4(k-21d)/(d-2).
\]
For small k this gives no useful restriction. The proof uses no bound on how many different helper combinations the examiner might try.

### Why another site cannot separate the opposite shifts first

Consider 01→12 and 12→01 about the same centre 1 at the same phase and number of returns. Through 28 the pulse sets differ only by exchanging 0 and 2. The pulse comparisons before the steady continuation are given in the [earlier argument](what-kept-firing.md). In particular, the unlit places outside the triple have identical membership in every group. Removing the two side rows and columns leaves identical tables. At every other position the **sum** of its two strengths to the sides is the same across films, even when the two separate strengths are different.

While the sides continue together, each remaining position receives the two sides together or neither. Its two drive terms then use only that sum. The quantities just described are preserved by the subsequent common increases. The corresponding side responses agree across films by reflection. This proves that every pulse in the field agrees across the opposite shifts until there is a separation at the sides. A fixed helper cannot say which absolute direction was taken even after separation, by reflection. A particular **spatial position** can behave differently.

## A sequence fixed before the delay is known

For possible k=0 first give one further ordinary steady visit. That ensures k≥1 without finding the phase. Count k below after this optional visit. It has changed by at most one. Then repeat two visits.

1. Force a alone.
2. Force a again, giving every visual site intermediate stimulation.

All other inputs are low. The first visit clears the previous pulses for this purpose. Each visual site's drive at the second is its current entry for a. Put \(t=1/d\) and write \(q=t+\epsilon\) for the actual initial offset to a. Here \(\epsilon=0\) or \(|\epsilon|<t^2\). An outside place z is any visual position other than o,i,u. The [earlier row gains](what-kept-firing.md) give the initial entries

| Place | Entry for a |
| --- | --- |
| i | \(q+5t-1\) |
| o | \(q+(k+5)t-1\) |
| u | \(q+(k+4)t\) |
| z | \(q+4t\) |

All who respond with a lose exactly \(1/m-t\) from their entry, where m is the number of visual responders. Everyone else retains the same entry. Participation therefore stops permanently on the first failure to respond on this test. This is [a general consequence of these contacts](../agenda/directed-return/common.md). A distinct largest initial value on its own would be insufficient to ensure a solitary response.

The centre is quiet. As long as u and the outside places still respond, \(m\ge n-2\) and the decrease is at most \(13t/(n-2)<t\). The u entry exceeds the outside entries by \(kt\ge t\), so u survives the disappearance of the whole outside group. Its advantage over o when both participate is \(1-t\). The decrease while both alone respond is \(1/2-t\), so u again survives. At the first solitary response its entry is positive and at most \(1-t\). The response itself costs exactly that amount. **It is the only solitary visual response, followed by permanent visual silence under the two contacts.**

For k≥d−1 the old side starts at least as high as the outside group. The first J repetitions have n−1 visual responders, followed by C with two responders, then one with u alone. With \(\delta_m=1/m-t\),
\[
 J=\left\lceil(q+4t)/\delta_{n-1}\right\rceil,\qquad
 C=\max\{0,\left\lceil(q+(k+5)t-1-J\delta_{n-1})/\delta_2\right\rceil\}.
\]
Thus \(2(J+C+1)=4k/(d-2)+O_n(1)\). Smaller k at fixed n are a finite family. Together with the lower bound this proves the result. Adding d−2 to k adds exactly four visits to **this** procedure in the range of the formula. There is no claim of an exact minimum for each individual k. At n=16, k=10,000 and 10,025 yielded 1,612 and 1,616 visits respectively in [ordinary follow-up contacts](../experiments/directed-return/evidence/barrier.json).

### Timing can change under a previously satisfactory substitution

The earlier rounded construction preserved the qualitative classifications in their specified use. On twenty places take k=25. In the ideal preparation o ties at the first joint response. In the rounded preparation the offset to a is slightly greater. One extra participant changes the size of the first decrease. Seven groups of eighteen give way to one group of nineteen and seven groups of eighteen. The solitary response occurs in block eight or nine respectively. Both constructions still select u. [Record of rounding differences](../experiments/directed-return/evidence/coverage.json)

Clearing pulses also requires a precise time. Just before forcing a alone, clearing the pulses changes nothing about the procedure. Just **before** a further steady contact it can prevent the next increase on the link between the sides. At k=0 this can remove the distinction between u and the outside group. At k=26 and n=16 with i active it can move a response from block nine to block eight.

## Can it affect a place beyond the final light?

Add a **third** visit to every block. Give all visual sites intermediate stimulation and all helpers low. Up to the first solitary visual middle response, each earlier third contact is either quiet or just the centre. Neither writes a change. Hence the middle responses up to that event are unaltered. At the first solitary u the next visual response is i and x. The [full sign argument](../agenda/directed-return/beyond.md) checks every earlier third contact. Its key observation is that the successive middle sets shrink. Every visual member still present has participated in every earlier middle write made by a currently tested position. This accounts for its exact increase on that connection.

For example, take sixteen places with 01→12. At k=26 and 27 the eighth middle response reaches position 3 in the same way from a and 2. At 27 position 0 is also active. The whole row at 3 is identical at these two receptions and also at the next reception at k=27.

| Delivered to 3 | Drive on the ideal preparation | Result |
| --- | --- | --- |
| a, 2 | 3568/945 | Pulse |
| a, 2, 0 | −23351/1890 | Silence |
| a | −1/45 | Silence |
| 2 | 3589/945 | Pulse |
| a, 0 | −30529/1890 | Silence |

The [omissions and restorations](../experiments/directed-return/evidence/contacts.json) distinguish necessity of the delivery from 2 at the event and the timing of release from 0's suppression. The table at 3 does not have to change for its response to change. At 27, the pulse from 2 was already present at the preceding opportunity.

On an edited copy, move the k-unit gain between o and u to two links to the quiet L. Each visual row still has the same sum. The two-contact procedure uses only the entry to a at each position and therefore gives the same responses. The three-contact procedure allows the opposing arrival itself to get through. At k=235 the eighth third drive at u is 1/15 on the edited copy, 1/15−235 on the original. Only the edit lets u join i. The two-contact procedure can ignore **where the waiting gain went** as long as both the visual row totals and the connections to a remain fixed. The third contact can depend on its location. Totals on their own do not suffice. On sixteen places at k=1, exchange the marks from a at 0 and 2, compensating through p. All totals agree but [the solitary visual response changes from 2 to 0](../experiments/directed-return/evidence/contacts.py).

## What remains a claim of the investigator

The construction has not been instructed when to single out u. There is no evidence of a separate recipient that recognises this event as such. A supplied rhythm determines which contacts can do what. Reading off one phase is an additional operation. The observation at x occurs alongside a response at i. The investigator knows the trajectory and which site lies beyond the last light. The simplest alternative using the onset and the final pair already identifies x, without a conjecture about an enduring thing. The question of a later source remains distinct.
