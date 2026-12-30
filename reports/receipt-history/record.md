# What can the investigator safely forget?

The ordinary [activity](../../papers/what-the-recipients-retain.md#sufficiency-with-continued-use) is a supplied sequence of contacts in which a recipient gives a set of pulses together or remains quiet on all of them. A successful activity uses one of the remaining possibilities for doing that again. A receipt adds one such possibility. A failed opportunity uses none.

The count can be calculated from the strengths. If there were two left, another arrived and an opportunity occurred, two would remain. We can use this rule to analyse the earlier example even though the receiver is updating connections and reacting to pulses.

## One omission

Follow an original history and a copy missing just one signal. Until the first time the original count reaches zero after that delivery there is one less on the copy. Once the original reaches zero both are at zero, and from there on the remaining counts agree. A delivery used up immediately may therefore affect its own cycle while having no effect on subsequent complete activities.

If the investigator will name an actual delivery, we need just the final count and the first arrival after the last zero. All actual deliveries from there on have the effect. If any position can be named, we need to identify exactly which positions **after the last zero** contained a delivery. Whether a delivery occurred earlier can be immaterial. For example, give A one opportunity on the first cycle and none in the second. Deliver on both cycles or only on the second. Removing the first delivery leaves one remaining use in both histories. Only removing the second can reduce that count.

| Five cycles at one recipient | Record values needed with no table |
| --- | ---: |
| Predict further complete activities with no past changes | 6 |
| Allow up to one omission of an actual delivery | 16 |
| Allow up to one named position, even if empty | 81 |
| Allow any number of actual deliveries to be omitted | 32 |
| Allow any set of named positions, even empty ones | 122 |

These numbers count alternative records. Four binary digits can name 16 alternatives. It takes seven binary digits to name 81.

## Removing two or more together

Give A three arrivals. In one history she has one opportunity on cycle two. In the other she has it on cycle three. She uses it in either case. Two further uses remain. Every **single** omission leaves one use in either history.

Remove the first two together. The earlier opportunity passes in silence. The later opportunity consumes the third arrival. There is one use left in the first history and none in the second. No set of answers to just the single omissions would have told us that in these histories.

This example changes the timing of the opportunity. In the [analysis of fixed opportunities](../../agenda/receipt-history/different-grants.md), single omissions at **arbitrary** positions and the ordinary answer settle every larger omission. But if the investigator can name only receipts common to the histories, an effect can first appear on two, three or any specified number of omissions, even with the opportunities fixed. The legal questions matter to the comparison.

For up to p omissions of actual receipts, keep **the final count** and a short list. Record the first time the original count rises to one and never falls below it again **within this history**, the first time this holds for two, and so on up to p or the final count, whichever is smaller. The [proof](../../agenda/receipt-history/omissions.md) shows why the count and this list suffice and gives a matching lower bound. To see why the count matters, take p=2. Deliver on all three cycles. Give no opportunities, or give just one at the end. Both lists start with cycles 1 and 2. Withhold those two deliveries. The remaining counts are one and zero respectively.

If the single change has no remaining effect on this activity, an effect on a different activity can still be present. Only equality of the **full** original states in the opening example justifies the conclusion there for every ordinary continuation.
