# How did one pulse change a later response?

30 December 2026 · [Follow all four sites](Follow.html) · [A short path through the reasoning](why.md) · [Argument](../../papers/preserving-a-later-use.md) · [Reproduce the records](../../experiments/reading-a-use/README.md)

**One real signal can prevent a pulse now, change a connection a step later, reverse a subsequent response and leave no difference in any use after the activity resumes.** We have a four-site construction in which we know exactly which connection carries the difference. It also exposed a way we could easily have attributed too much to an earlier signal.

The sites S, A, J and C form one Ada. This is the [changing network of sites](../ada-parts/README.md), separate from the groups running in Colab. Every site uses the same rule. A joint pulse increases a connection. A pulse can also have an effect simply by reaching a recipient. These effects can occur at different places and times.

## Start with the copy where A normally keeps S quiet

In the [opening example](Follow.html), A previously received one signal and had no opportunity to use it. J received none. We supply the same sequence of contacts to two copies of this field. The only difference is that one pulse from A fails to reach S in the second copy.

| Step | Ordinary delivery | One delivery missed |
| --- | --- | --- |
| 13 | A, J and C fire. | The same three fire. |
| 14 | S receives all three signals. Their effects cancel. S stays quiet. | S receives J and C. S fires. |
| 15 | C fires alone. | J responds to S. C also fires. The strength between J and C increases by one. |
| 21 | S fires alone. | S fires alone. |
| 22 | J receives S and stays quiet. | J receives S and fires. |
| 27 | All six connections agree across the two copies. J fires here. | The same strengths. J stays quiet. |
| 28 | The pulses now agree too. | The two copies are now in exactly the same state. |

At 22 the only incoming pulse is from S. The rule at J for that input is simple. Add the strengths to A and C. Subtract twice the strength to S. Fire if the result is above zero.

* With the delivery, J gets 9 + 3½ − 2 × 6½ = **−½**.
* With the delivery missed, J gets 9 + 4½ − 2 × 6½ = **+½**.

At that point the only earlier difference J can use is the strength to C. Exchanging just that increase exchanges the response. The pulse which eventually elicits the response comes from S. The change that lets J respond to it is on a different connection.

## Why did we continue beyond step 28?

Two copies agreeing again does not settle whether we have destroyed an older use in **both**. We compared a third copy in which all 66 contacts were omitted.

By step 66 every strength in each of the first two copies has increased by eight. When the ordinary activity resumes, a fixed contact replaces the preceding pulse set. Adding eight to every connection cancels in every ordinary input calculation. From then on the three copies give exactly the same pulses on any common sequence of ordinary contacts.

We supplied the sequence that makes this possible. Nothing here shows that the field worked out how to recover, or that an arbitrary interruption would be harmless.

## How much of the example generalises?

There is an argument for any number of recipients from two upwards, including the example with four sites in total. It requires J to have **no use left** when we insert the contacts. It can have had a long history. In 1,828 of the 2,412 eligible short histories J had already responded successfully at least once.

For the four-site case there are four ways the signal can matter. The example above is the third row. Here the sign at S describes what a pulse from A alone would do there. The table covers one to three complete cycles with at most one opportunity per recipient per cycle, A before J when both have one. Of the 4,368 histories enumerated, 2,412 had zero uses left at J. The general argument also allows repeated opportunities and different orders.

| A has a use left | A alone could activate S | Delivery missed at | Connection changed | Histories |
| --- | --- | ---: | --- | ---: |
| No | Yes | 7 | JC falls by one relative to intact | 84 |
| Yes | Yes | 11 | SJ falls by one | 124 |
| Yes | No | 14 | JC rises by one | 954 |
| No | No | 18 | SJ rises by one | 1,250 |

In every row, removing the indicated delivery reverses J at step 22. The other actual marked delivery can be lost with no such effect. A fixed rule blocking all four marked positions also reverses J. Two of the four positions have no A pulse in the first place. The rule therefore needs no access to the history.

A reversal still lets a reader tell the same two conditions apart by interpreting the pulse the other way round. A particular later activity can nevertheless depend on getting the usual response.

The direct opening contributions from A to J matter too. In those 954 histories, removing just one opening AJ increase prevents the later reversal even though J can still copy the pulse from S on step 15. The case concerns the combined work of the earlier preparation and the later route through S. [What the comparisons exclude](why.md) explains why that qualification matters.

## What happens if J has one use left?

Let A and J each receive once with no opportunity to use it. Apply the same 66 contacts, with all deliveries intact. J now fires at step 22 despite A having a use left. JC gains seven and the other five pairs gain eight. Give both this field and the field without the insertion the same restart. At contact 11 of the next test cycle, C and J fire together without the insertion. With it, only C fires. Here we have changed a subsequent activity as well as giving the wrong response at 22. This case defeats the extension of these particular 66 contacts to all starting counts.
