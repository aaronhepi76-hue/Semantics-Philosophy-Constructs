# When can a further interval restore a lost response?

Theoretical proposal before trials · 30 December 2026 · [Question and limiting cases](question.md) at e0bd0ac · [Pre-existing arbitrary-table criterion](../../papers/what-one-site-can-reveal.md#theorem-3-what-changes-after-an-absolute-edit)

## What is already known

The earlier paper treated altered initial strengths followed by ordinary contacts. Let d=n−1, L=lcm(1,…,d−1), let A be any nonempty proper set of a neighbours of i, let S be the sum of row i, and define

```
u = gcd(aL,d)/L
x = (aS − d sum over A of Qij) / u.
```

The ordinary drive has the sign of x. The old proof shows that every ordinary update shifts any such x by an integer, and all integer shifts of any **one** x can be forced. A neighbour set A can be forced without i immediately afterwards without changing that row. An intermediate i can then distinguish positive x from zero or negative. The complement has the same u and the opposite x. The previous exact criterion for agreement of all ordinary future pulses is agreement of the present positivity set and of every ceil(x). It already covers the comparison of quarter and half on one link. We use that result.

## Proposed extension

Specify a finite list of positive gap factors c₁,…,cₖ. Allow arbitrary ordinary blocks, including empty, before, between and after those gaps. There are no other elapsed-time changes. Put C₀=1, Cⱼ=c₁⋯cⱼ. Keep the previous pulse mask through each gap. Label every future pulse at its own contact. Inside the gap nothing emits. Earlier activity can have used any gap law since the two initial tables are arbitrary. All grants to the two cases from here on are the same.

I conjecture that the earlier criterion extends exactly. For each x and its counterpart y in the two states, compare their strict positivity after shifting them by any common value in

`H = Z + Z/C₁ + ⋯ + Z/Cₖ.`

Here Z denotes the integers and the sum means all integer combinations. For x<y, a difference in strict positivity requires a threshold in [x,y). Using the complementary cue as well allows the closed interval [x,y]. Check present positive drives separately if incoming masks differ. For a choice among lists, use the **union** of their H sets, without combining timings from mutually exclusive alternatives.

Until a pulse differs the changes in the two cases are common. At the end of segment j the current contrast equals Cⱼ times its starting value plus the scaled contributions of the intervening changes. Dividing it by Cⱼ gives x plus an integer combination of 1/C₀ through 1/Cⱼ. All are in H. Conversely each required integer contribution can be forced separately using the old single-row construction. Combine in chronological order, force A and let i respond alone. Either an incorrect separation or an inaccessible asserted threshold defeats the claim.

For rational Cⱼ write h for the least common multiple of their numerators after reduction, including 1. The subgroup is (1/h)Z by the integer combination rule. If any Cⱼ is irrational the subgroup is dense. One route to the latter claim is to take many fractional parts of the multiples of that reciprocal. Two are within any prescribed positive tolerance, yielding a nonzero increment that small by subtraction. Its integer multiples meet any longer open interval. This proves existence with no uniform bound on the number of contacts. A single rational list has the ceiling test with hx replacing x.

A repeated fixed gap p/q in lowest terms gives h=p^k. Therefore no new distinctions become available by any finite number of future gaps of size 1/q with arbitrary ordinary contacts. Every nonuniform difference in strengths becomes available somewhere if p>1 and arbitrary repetition is allowed. Indeed the attainable thresholds then become dense. Equality of all singleton row contrasts forces one constant difference across all off-diagonal entries by symmetry. The same conclusion follows if the permitted lengths admit even one irrational factor or rational lists with unbounded h. These are exact claims about a choice of future contacts and gaps, with no decision about the timing made by the field.

## Specific checks which might fail

Use just three sites, x=Q12−Q13. Apply a preparatory gap c to one versus two earlier 12s after equalising lengths and clearing. The other varying row has the same possibilities, and the third agrees. The test is forced 13 then intermediate 1 with others low. Read site 1 on the preceding 3. Spell out what changes in the following cases.

1. With c=1/4 no ordinary future can distinguish 1/4 and 1/2. Force 12 once then give a further gap of 3/4. The test should now see x=−1/16 versus 1/8, distinguishing the histories without any exact tie. Using 2/3 instead yields −1/6 and zero. Cue 2 alone sees a difference there. For a different test that reports whether 1 responds differently to cues 2 and 3, repeated 3/4 gaps should never suffice. After k such gaps, 4^k x equals 3^k times the original x plus an integer. Neither starting value can reach zero.
2. With c=1/8 the alternatives of **either** one 2/3 **or** one 3/4 gap cannot reveal 1/8 versus 1/4. Neither grid meets the closed interval. Closing their union under addition would wrongly grant 1/6. If both gaps are permitted in a specified order inspect the actual products again.
3. With c=1/5 take further factors 3/4 then 2/3, total 1/2. Force 13, clear, first gap, two forced 12s, clear, second gap, then the fixed test. The final contrasts should be −1/15 and 1/30. Reverse the two factors with identical contacts. They should become 1/10 and 1/5. The forward order has h=3. The reverse order has h=2 and therefore **no other ordinary activity** with this one reversed gap list should ever separate the prepared pair. A single 1/2 also cannot. The same elapsed total can thus have quite different consequences under exponential decrease.
4. In the separating histories add two forced 23s just before the final 13. They do not affect x. At the subsequent 1 response keep all others low. Then give 3 an intermediate opportunity beside high 2. Its relevant row and incoming contacts except for 1 are identical across the two histories. Arrival from 1 gives drive (Q23−Q31)/2, positive in the first comparison. Absence gives zero. Withhold that pulse locally after the signal was formed or change the recipient's earlier strength with 2. Check the consequent increase.

A finite computation should compare actual pulses with the proposed criteria, include negative shifts, ties and ordered pairs of different factors, and check the quality of the complementary cue argument independently. Finds of indistinguishability from the calculation alone must be labelled finite unless proved. The forced constructions and the small examples above predate the proposed trials.
