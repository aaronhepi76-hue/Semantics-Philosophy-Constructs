# Who has to reach whom to preserve the first use?

1 January 2027 · [Plain account](../reports/which-completion/README.md) · [Original construction](first-and-all-the-others.md) · [Scope of the question](../agenda/which-completion.md)

Our first construction supplied every activity with an operation at every completion. It also made every local update occur in a common order. These are different provisions. From three activities onwards, the first provision can be relaxed. So can the second. We cannot remove every influence of the order.

## 1. A local alternative

Place A, B and C in a directed cycle. A can send to B, B to C and C to A. Each activity takes one of three equal completed comparisons. On acceptance its local part doubles its position around a three-position circle. It also sends one ordinary pulse to its successor. Receiving such a pulse advances the local part by one position. The numbers on a circle are 0, 1, 2, then back to 0.

All three sites start at the same unknown x. Take any one. If it accepts before its predecessor, it doubles and then advances, giving 2x + 1 around the circle. If its predecessor accepts first, that predecessor's pulse must arrive before the site's acceptance. It advances and then doubles, giving 2x + 2. A pair of identical operations in the other order would lose this distinction. Here the two operations can give different results in the two orders.

Both outcomes must occur. It is impossible for every site to come before its predecessor all the way around the cycle. It is also impossible for every one to come after. The missing position on the circle is therefore 2x. Each observed position tells us which way one pair was ordered. With three sites this covers every pair.

For x = 0 the final positions are as follows.

| Order of acceptance | A | B | C |
| --- | --- | --- | --- |
| A then B then C | 1 | 2 | 2 |
| B then A then C | 1 | 1 | 2 |

The site at 1 is not always unique. In the second row A precedes C, B precedes A, and C follows B. The first recipient is B. No site received a signal from both other sites.

## 2. The condition for any number of activities

Fix n ≥ 2 named activities and a directed network, with no self arrows and at most one arrow in a given direction between a pair. Each activity accepts once, in any order. Each has its own local state, with all states initially equal and any common value possible. Use the same two operations everywhere.

- An acceptance applies V to that site's state and sends one identical pulse along each of its outgoing arrows. It sends regardless of state.
- Each received pulse applies U. It has no sender mark, does not change the connections and triggers no further messages. A site does nothing else. No other state carries timing or order into the reading.
- Each pulse reaches its recipient exactly once before final contact. If the sending site accepted first, the pulse must have arrived **before the receiving site accepts**. A pulse sent later acts later. Pulses on the same side of the acceptance can arrive in any order. There is no demand that all sites change together.
- A reader with access to the final states in site order and the fixed network must address the first recipient through fixed outlets. No outside record of the order is supplied. All orders and all common starts are possible. The reader is allowed a finite calculation on this array.

**There exists a finite choice of local states, reversible U and V, and a suitable reader, exactly when every pair of activities has an arrow in at least one direction between them.** In fact the construction below makes the entire order available. This is a claim of existence. If U and V are fixed in advance, even putting arrows in both directions everywhere may fail, for instance if they commute.

### Why no pair can be left unconnected

Suppose A and B have no arrow between them. Put A and B first, in either order. Neither receives a pulse from the other. Somewhere else both might have sent pulses but each such site gets the same two ordinary operations before its own acceptance. A site reached by just one gets one ordinary operation either way. Continue with the same later acceptances. Every site's sequence of local operations is identical in the two histories. The required first recipient differs. This proof allows irreversible operations too.

A shared neighbour can fail to carry a distinction about the order of two arrivals. Here it gets the same operation twice. A neighbour that responds differently to the two senders would have a different resource.

### Why one direct influence per pair can suffice

Let d at a site count its incoming arrows. Let c count the incoming pulses which arrived before its own acceptance. The site never has to count them explicitly. Let D be the largest d. Give each site positions numbered around a circle of length 2D + 1. Use the same advance and double operations as in section 1. Both are reversible since the length is odd.

At a site experiencing c advances before its acceptance and d − c afterwards, the final position is

    2(x + c) + d − c = 2x + d + c    around the circle.

The fixed network supplies d. Subtract it at each position. The available values are now 2x + c. The first recipient has c = 0. So 2x itself occurs. It is the unique **occupied** position from which every other occupied position is at most D steps forward. If two different occupied candidates both worked, the two positive distances around the circle between them would add to at most 2D. Their sum is 2D + 1. Once the reference is found, each site's c is the forward distance from it.

Now consider just the sites with c = 0. The first recipient belongs to this group. It cannot have an outgoing arrow to another member of the group, since that member would then have received an earlier pulse. Every other member has an arrow **to** the first because each pair has an arrow. So the first is the unique member sending to none of the others in the group.

To recover the remainder, set that site aside. Subtract one from the count at every remaining site to which it sent a pulse. The new counts give the number of earlier senders among the remaining activities. Apply the same rule to them. At the last site the order is settled. No additional signals about the actual origins of the pulses are needed. For the first service alone the reader can stop at its first selection.

## 3. Equal exposure and how much contact is being supplied

Each arrow is used once per passage. There are n(n − 1)/2 unordered pairs. Hence at least that many ordinary pulses are needed in this family, and choosing just one direction per pair attains the bound. Each such ordinary pulse is separate from the site's own acceptance.

If every site must receive the same number d of ordinary pulses, then d is at least the smallest integer no less than (n − 1)/2. This can be attained while also making the number sent by each site equal to d.

- For n = 2k + 1 put the sites in a circle. Each sends to the next k sites around it. Every pair has exactly one direction. Each site sends and receives k pulses.
- For n = 2k use the next k sites again. Opposite sites send in both directions, every other pair in one. Each site sends and receives k pulses.

For n ≥ 3 no acceptance needs to send to all other sites. But if each site can reach at most a fixed r others **and** every pair must be allowed to go first, the present construction rules out n > 2r + 1. This is a constraint on a single round of direct pulses. It says nothing comparable about repeated relays or variable connections.

## 4. What can be dispensed with?

A single late arrival can defeat even the three-site case. Let the order really be A,B,C with start 0. Delay just A's pulse to B until after B accepts. Everything else is timely. The final positions are 1,1,2, exactly the ordinary result for B,A,C. A full reading of those positions and the arrow pattern alone cannot settle the two cases. If every pulse can wait until after every acceptance, all orders can end identically.

It is enough to preserve each arrival's side of its own site's acceptance. The times between those events and the order of ordinary pulses on one side do not enter this result. A new proposal that changes which site accepts, lets pulses relay, tags senders, exposes timing, or makes local operations depend on extra states needs a fresh analysis.

### Which event sent the pulse?

A selector might send the pulse when it directs a result to A. In the proposed arrangement A sends that pulse when it actually takes the result. With straight deliveries these can have exactly the same effect. Even a crossing after selection cannot separate them if both apply V on actual uptake and both preserve every pulse's side of that uptake. Each site would still receive precisely c advances before doubling and d − c afterwards in both accounts.

Use just A → B, a three-position circle and start 0. Keep the selections A then B. Give a pulse from the selector for A time to arrive at B before the first delivery. On an ordinary passage A takes the first result and sends to B before B takes the second. Either account gives B an advance before doubling, so B finishes at 2.

Now exchange **only the destinations of the results** after selection. B takes the first and A the second. Both accounts still double on actual acceptance. If actual uptake at A sends the pulse, B now doubles before advancing and finishes at 1. If the selector sends the pulse, B still advances before doubling and finishes at 2. The selector's pulse has changed sides relative to the order prescribed for actual uptake. The rule about timely delivery continues to hold for the acceptance-driven construction. A copy made at the instant of actual uptake could survive this test. This is a proposed comparison on paper.
