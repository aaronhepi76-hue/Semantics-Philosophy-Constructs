# Why did the other place have to fire?

31 December 2026 · [Step through two films](../reports/directed-return/A-direction.html) · [First effect](an-effect-with-no-fixed-deadline.md) · [Proposed argument](../agenda/directed-return/order.md) · [Replay](../experiments/directed-return/README.md#follow-up-after-the-first-effect)

A pulse occurs at 2. Then 1 and 3 fire together. It is possible for 3 to be next on its own, but only if something else fired with it earlier. The response at 1 can make this possible even though 1 itself does not continue. This property gives an ordered passage in a field where the initial visual connections have no preference for clockwise or anticlockwise.

## The condition for continuing

Use the [ring, two pictures and waiting conditions](an-effect-with-no-fixed-deadline.md#conditions). There are n≥16 visual positions, twelve other sites and \(d=n+11\) connections per site. Two neighbours o and i become i and u. Label the remaining positions \(x_1,\ldots,x_{n-3}\), beginning just beyond u and ending immediately before o. The number k≥1 counts the later returns of the pair o and u before the following sequence starts.

1. Force a alone. This helper fired with the first picture.
2. Force a and let all visual places respond. Call this the middle visit.
3. Let the visual places respond to the preceding activity. Keep a and every other helper quiet.

Repeat these same contacts. A place's response to a alone can be calculated from

\[
 z_j=\sum_{\ell\ne j} Q_{j\ell}-d Q_{ja}.
\]

Here \(Q_{j\ell}\) is the current strength on the connection between j and ℓ. Site j fires in the middle precisely for \(z_j>0\). The expression z is our way of measuring what happens to its ordinary rule.

* On a middle visit with m visual responders each responder gains one in the sum and \(1/m\) in its connection to a. Its z decreases by \(d/m-1\).
* On a third visit a is silent. Every participant in a group of two or more gains one in the sum and nothing on that connection. Its z **increases by one**, whatever the size of the group. A place firing alone gains nothing.

This gives a precise test. After a middle visit suppose nobody has positive z. Among the visual places that respond on the third visit, those with \(z\in(-1,0]\) just before the increase are exactly the ones that will fire in the next middle, provided at least two sites fire together on the third visit. If only one fires, none continue. A fresh first visit erases any immediate pulse difference.

## The first two solitary responses at every finite wait

The [first calculation](an-effect-with-no-fixed-deadline.md#can-it-affect-a-place-beyond-the-final-light) gives a middle with just u among the visual places, then a third response at i and \(x_1\). After this middle all z are nonpositive. At each outside position \(z=-\delta\) where \(0\le\delta<13/(n-2)<1\). Indeed all those positions last responded together in a group with u and possibly o. The decrement that took them to zero or below was at most \(13/(n-2)\). At i the value is \(6-d+\eta\), where \(\eta\) is zero on the ideal preparation and has absolute value below \(1/d\) on the specified rounded one. These values put only the forward member of the pair in the interval above. Consequently \(x_1\) is the next solitary visual middle response. This part holds for **every k≥1**.

Omit the single delivery from u to i for this third visit. On a alone i stays quiet. Place \(x_1\) still responds and now does so alone. No increase occurs. The next middle has no visual response. Its third visit receives only a and again has no visual response. This state repeats. The forward pulse has been preserved while its ability to continue has been removed.

A copy with just the increase removed has the same failure. Clearing the third pulses while retaining the increase preserves the continuation. A quiet helper p can replace i on this one third visit by being forced high. It then gives \(x_1\) the same increase in z. Thus the response at i is necessary under the specified unaltered alternatives, and replaceable under others.

## How far the order extends

**Claim.** For \(1\le k\le d-2\), beginning at the first solitary visual middle, the successive middle responses are
\[
 u,\ x_1,\ldots,x_{n-3},\quad\text{possibly }o,\quad\text{then visual silence}.
\]
Each listed solitary response is followed on the third visit by **both** its neighbours. The last optional position occurs exactly when \(k+6-d+\eta>-1\). On the ideal table this is \(k\ge d-6\). The rounded endpoint formula here extends the original prediction **after** seeing the three endpoint differences in the [sample](../experiments/directed-return/evidence/orders.json). It follows from the same argument.

**Starting values.** The initial offset from a at every visual site was \((1+\eta)/d\). Before the repetitions the values at the outside positions, u, o and i are respectively \(5+\eta,\ k+5+\eta,\ k+6-d+\eta,\ 6-d+\eta\). While the outside positions respond, the decrease is less than one. If both o and the outside positions respond, o starts at least one lower. It therefore stops before the outside positions. After the solitary u its value at u is \(k-\delta-(d-1)\le-1\). The value at o either remains its initial nonpositive value or has crossed to the interval \((-1,0]\) in a large group. This proves the endpoint criterion once the pairs are established.

**Which places can join the pairs?** Suppose all solitary positions so far form the claimed initial segment. For a third visit following the solitary y, another position j receives
\[
 W_{jy}-g_{jy}+(1+\eta)/d-g_{ja}+2r_j/d,
\]
where W is initially 4 between neighbours and −16 otherwise, g is the total increase on a link since the preparation and r is the total increase in a row. These quantities include the latest middle visit. Site y receives just its own nonpositive entry for a.

Write \(J=\lceil5(n-1)/12\rceil+1\). There have been at most J large middle groups because the smallest decrease was \(12/(n-1)\) and \(|\eta|<1/d\). A position has at most five earlier increases, k waiting increases, J increases in large groups, one solitary middle and two visits as a neighbour. Thus \(r_j\le5+(d-2)+J+3<2d\). No distant place can fire.

For near places the following bounds use the [earlier group memberships](what-kept-firing.md) and the fact that a pair of neighbours of y are two steps apart. Their joint increase never adds to a nearest-neighbour link.

* On each adjacent link other than o to i and i to u the gain is at most \(3/(n-2)+1/(n-3)+J/(n-2)<1\). The first four shares bound the two complements of the first picture, the complement of the second and the later complement of the triple. A link touching a side has fewer such contributions. The bound is largest near the smallest size and follows directly by replacing J with \(5(n-1)/12+2\). For this comparison the receiving neighbour j has gained less than two on its connection to a. At o this includes the original unit and at most \(J/(n-2)\) before it could be a singleton. It receives a neighbour only before that last optional singleton. As a sender then it may have gained two or more on a. Its own drive is already covered by the nonpositive z rule. At u and the outside positions the bound includes their own possible solitary middle. Thus the drive is positive.
* At i receiving o or u the visual gains are respectively \(7/3\) and \(5/6\), and the link to a gained one. Both drives are positive. Site i itself never occurs as a solitary middle in the proposed segment.

So precisely the two neighbours fire. A new outside place crosses zero on this pair. A place that has just had a solitary middle loses \(d-1\) there and cannot cross back on one further pair. For u use the special bound of −1 above. Even with two gains i stays negative. The last outside place can therefore be followed only by o, under the stated condition. Once a middle is visually quiet, the first and third visits cannot change this conclusion. This closes the induction. In particular a slight shift of the initial entry at \(k=d-7\) can matter when the ideal value is exactly −1.

## Separating the order from the pulses of a pair

On sixteen places compare 01→12 with 34→23 at k=1. Both have the same solitary 2 and the same pair 1,3. After the pair, the two values \((z_1,z_3)\) are \((-20,3/7)\) and \((3/7,-20)\). The next solitary response goes in opposite directions.

On another copy of the first shift, k=21, the same values occur. Decrease \(Q_{1a}\) and \(Q_{3p}\) by \(143/189\) and increase \(Q_{3a}\) and \(Q_{1p}\) by that amount, respecting symmetry. Every row total, all visual connections and the pulse set stay fixed. Since \(27(143/189)=20+3/7\), the two values exchange. The [continuation](../experiments/directed-return/evidence/redirect.json) changes from 2,3,…,15,0 to 2,1,0,15,…,4. This edit is made by the investigator. The field can arrive at the relevant contrast from two real input sequences without this edit.

## How the claim can fail

At k=25,26,27 on the same sixteen-place preparation the first two solitary middle responses are 2 and 3, followed respectively by pairs 1,3 and 2,4. Just before this latter pair changes anything, the three values at 2 are \(-13/7,-3/5,-121/10\). Adding one revives 2 only in the middle case. Thus the third middle responses at the three waits are 4, {2,4} and 4 respectively. A longer wait need not shorten an ordered passage.

At k=414 the third response after the solitary 3 includes 0 as well as 2 and 4. Preventing the delivery from 3 to 2 leaves 0 and 4, so 4 continues. Preventing delivery to 0 as well leaves 4 alone, and it stops. At k=290 supplying p at every third visit changes earlier writes at i. The comparison with the single substitution therefore fails at an earlier time. [All three contrasts](../experiments/directed-return/evidence/later.json) concern the same rules. No general classification of all longer passages is assumed.

## What has been made effective?

An asymmetry in readiness to respond to a can direct the passage. The [construction without pictures](../agenda/directed-return/substitute.md) supplies that asymmetry directly. In the cases checked it reproduces the entire aligned suffix of visual and helper pulses including the quiet ending, while the strengths differ. The artificial start, the choice of alignment and the identification of a direction belong to the investigator. Replacing moving objects with switched lamps displaying the same pictures would also leave the actual contacts identical.

What the original field achieved was to create the difference from the earlier stimulation and use it to continue around one side. Recognising a particular thing across a change of position would require a further distinction. The decisive case would retain the same onset with the same immediate alternatives and alter which one of those alternatives could have led to it.
