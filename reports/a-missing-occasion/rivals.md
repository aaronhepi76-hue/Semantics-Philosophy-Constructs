# Could something simpler give the same answers?

## Try the existing distinction itself

One objection to the preceding argument is fair. We asked a receiver that compares levels with earlier means to preserve information for a different comparison. So keep its ordinary distinction and give it B readings **3 2 3 2**. The first fall in that record is at its second reading. Could that fall have coincided with a fall in A?

| A receives | A on its second | A on its third | Coincidence possible |
| --- | --- | --- | --- |
| 3 3 2 2 2 | Equal | Below | Yes |
| 2 3 3 2 2 | Above | Above | No |

As before, the second B can meet the second or third A. In the first row lose the second report of a full B record 3 3 2 3 2. The delivered 2 then coincides with A's third reading. It is below even when both earlier B values are counted. In the other row neither A candidate falls.

## A joint result overwritten in one update

Watch [the two steps inside a completed pair](../../experiments/continuity/evidence/paired.py). Every delivery returns a state to the caller. But completing a pair first updates A alone and computes the joint response. Only then does it update B and compute the joint response again.

| Point in the calculation | A = 33222 | A = 23322 |
| --- | --- | --- |
| After pair 2 | No joint fall | No joint fall |
| Inside pair 3, after A alone | Joint fall | No joint fall |
| After pair 3 | No joint fall | No joint fall |
| After pair 4 | Joint fall | Joint fall |

B's second sign is still below when A's third sign comes in. Only in the first history is A below then. The operation tests A first. In the first history it goes on to consult B. In the second, A alone is enough for a negative outcome and the joint test stops there. Next B's 3 exceeds 2.5 in both. This second update replaces the joint indication here without consulting the previous value. The bit that differed was actually formed. No operation is shown using it to guide a subsequent comparison.

After pair 3 the **separate A signs** still differ. The full states here merge at pair 4. After the last arrival both totals are 10, both counts 4, both last signs below, no released amounts and the same final A value of 2 waiting. Every joint indication **returned to the caller after an arrival** agrees. The caller restricted to those indications and the ending state cannot recover the intervening difference.

Can the whole distinction vanish inside the very update that produced it? Hold A = 33222 fixed and compare B = 3232 with B = 2332. In both, A's second reading was equal to its first. On the third pair its 2 is below. The previous B sign was below in the first and above in the second. Only the first forms the temporary joint fall. On return, both totals are 8, both counts 3, A is below and B above. The slots and released stores are empty. Even the full state now agrees. Every joint result returned to the caller so far agrees too.

## Did it consider both possible partners?

For an all-active record with one loss, take a B reading that has a successor. Its two possible partners are the A of the same rank and the next A. The joint result on completing that rank gives the conjunction of the first A sign being below and this B sign being below. The temporary result inside the next pair gives that conjunction for the second A sign and the same B sign. As before, a negative A test can end the calculation early. These two results together suffice for an examiner to tell if a joint fall of the **delivered signs** is possible. This need not be the sign computed over every outside value. The spare A never gets such an update.

Here is a reason to resist crediting the receiver with recognising the alternatives. Keep the first three pairs of the first history unchanged and finish with A = **33200**, B = **3230**. The very same intermediate joint fall occurs. But now the missing B must be at 4 or 5. B's second reading can meet only A's second, which was equal. Already on arrival of A's fourth value, a zero, that combination is excluded. Pairing B's second reading with A's third would require the already delivered third B, a 3, to go with that zero.

The difference already formed at pair 3 is a candidate combination. The receiver computes it even where later evidence would rule it out. There is no later check of that combination in this procedure. A process that kept alternatives provisionally could make it too. We have to trace what becomes of it.

## Try an existing reader that does allow alternatives

[Series 28](../../experiments/connected/evidence/sample.py) compares two already distinguished exposures. The examiner supplies complete calibration across the allowed switch settings. Before the second exposure, the register retains possible pairs of pieces **with the later readings each could give**. A later reader can apply another bit to the earlier member. In [cases 8 and 48](../../experiments/connected/evidence/records/28-cases.json) take the ordinary, precise list. For clarity write the two hidden bits as the earlier B and the later A. After the first 00 all four bit pairs remain possible. For example, take pieces 1 and 2 with the common switch at zero. The hidden bits are 11. The first hidden 1 is masked and the second exposure would give 01. The actual second 00 now excludes that possibility.

- With one common switch the possibilities are 00, 01 and 10. A delayed earlier B of 1 leaves 10. The contents differ.
- With separate switches 11 is possible too. That same 1 leaves 10 and 11. The result is open.

The visible initial readings are zeros in both cases. The common switch can hide a 1 on either side but cannot hide both. The reader uses the relation that was kept. In this coding the comparison occupies position 83 counting from zero. This position depends on the coding. Giving the first reader the enlarged list also leaves it open.

That is a closer match to the use of alternatives. But the additional bit enters a place **already designated for the earlier B**. The rule for admitting a delayed bit says nothing about how that place was found. A missing argument still comes with a call to the reader. These are separate constructions. Joining their abilities in our description would grant a connection we have yet to find.

## Now give a late reader the raw orders

Under the programme's original one-loss conditions, all the required final comparisons admit a quite different explanation.

Read B from the beginning. For each reading take the earliest still available A agreeing in activity and continue forwards from there. Failure to finish B means conflict. If this succeeds and there is no B value of 3, there is nothing to compare.

For a particular B value of 3 start again twice. On one pass require its A partner to be 3. On the other require 2. Keep the successful answers. For A = 320 and B = 30 the first pass can take 3 then 0. The second can take 2 then 0. Both are possible.

Why can an early choice never spoil a valid pass? In any successful arrangement its first partner is at least as late as the earliest acceptable one. Taking the earlier one leaves every later partner in that arrangement available. Repeat the argument. Each successful pass itself gives a possible arrangement. The lengths leave exactly one A unused. Separate answers to different comparisons need not all be attainable together.

No competing assignments have to be kept as the deliveries arrive. The reader needs the records, the order and the matching rule. The same procedure would work if B were intentionally sampled on a subset of A's occasions. **Even perfect final comparisons need not depend on distinguishing a failed delivery from a sample that was never due.**

[The bounds](bounds.md) · [Start](README.md)
