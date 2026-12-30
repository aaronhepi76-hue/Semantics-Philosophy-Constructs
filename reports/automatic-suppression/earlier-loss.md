# What was missing on the first occasion?

[Start](README.md) · [The picture exercise](destination.md) · [Proof](../../papers/when-a-lost-change-protects.md)

There are thirteen sites. Each can be active or quiet. A high contact makes it active, a low one leaves it quiet. On an intermediate contact the other sites active on the preceding step can make the difference. Whenever several sites are active together each adds one unit in total to its connections, shared equally among its active partners.

A site can be made **less** responsive to a particular partner by increasing its connection to that partner. It is sensitive to the difference between the mean strength of its connections and the strength to the particular sender. Each active sender contributes that difference. A positive total makes the site respond. A tie leaves it quiet. We stipulated this rule. It is the same throughout.

## The two occasions in a block

Picture 13 means two dots at positions 1 and 3. Use the same first picture, 13, in all the histories here. The [preparation and schedule](destination.md) give j two occasions to respond in every block.

* First, a signal from o can make j respond. Another site, 4, responds at the same time. This adds one to the connection between 4 and j.
* Later, j may respond to a group which includes 4. If j responds, it does so alongside 6. This adds one to a **different** connection, between 6 and j.

The two changes have exactly the same effect on j's next reception of the scheduled picture signal. Neither 4 nor 6 is then sending. Either change raises j's mean by the same amount.

But on the later occasion **4 is sending and 6 is absent from the preceding group**. Increasing the connection with 4 makes j less likely to respond to this group. Increasing the connection with 6 makes j more responsive to it. This is the whole reason a difference hidden by the picture comparison can affect what j does next.

## Try missing one increase at two different times

Keep the pulses. Delete only the new increase between 4 and j, either before or after the later occasion. Keep the substantial older connection between them. Start with no intervening exercises before this series, called k = 0.

| First block | New increase between 4 and j left at the end | Extra increase between 6 and j | Next 13 at j | Incorrect pictures at j out of 27 |
| --- | ---: | ---: | --- | ---: |
| Leave it alone | 1 | 0 | Pulse | 0 |
| Remove it before the later occasion | 0 | 1 | Pulse | 0 |
| Remove it afterwards | 0 | 0 | Quiet | 9 |

The first two produce exactly the same four signed inputs to j when we offer all four combinations of the two optional senders. We cannot separate them by a finer measurement of **these** four sums. We can separate them by looking at which partners contributed to the mean.

Now prevent the new 4 and j increase in the **second** block, always after the later opportunity. Read j on 13 again. Here are the actual signed totals multiplied by twelve. Remember that zero gives silence.

| First block | Second left alone | Second increase removed late |
| --- | ---: | ---: |
| Left alone | 4 | 0 |
| First increase removed early | 8 | 4 |

The second loss costs four in both rows. What changed was how much could be removed while still leaving a positive result. To check this, let j and 6 respond together in the second row but withhold just the increase between them on the second occasion. Four falls to zero. Restoring that increase restores the exact state.

## How far does it hold?

Under this schedule, once the first increase is removed early, j can continue to respond beside 6 every time. Each missed 4 and j increase then leaves enough for the next scheduled picture response. This holds for **every sequence** of these further omissions. The proof is a short calculation of what each change does to the two signed totals. We also tried every sequence of eight intact, early and late requests, including requests made when there was nothing left to remove.

| Number of earlier original exercises | Histories after eight blocks | Would respond on the next 13 | Protected against all later omissions of this kind |
| ---: | ---: | ---: | ---: |
| 0 | 6,561 | 2,188 | 2,187 |
| 1 | 6,561 | 17 | 0 |
| 2 | 6,561 | 129 | 0 |

These are counts of possible histories. The field was given no distribution over them. The one unprotected response in the top row comes from leaving everything intact.

## A rescue can last only one use

Take the history with the first increase intact and the second removed late. Temporarily move one unit away from the connection with 4 only while j receives the later group in the second block. Put it back immediately, retaining the actual increase with 6 which this permits. Now the picture responses are again exactly as in the protected history. Moving the unit to a different absent site also works.

Remove the third increase late. The temporary intervention gives a tie on the third opportunity beside 6. The protected history gives a positive total. The next 13 now separates the cases. One restored response and durable protection are distinct achievements.

[First two losses and the third test](../../experiments/automatic-suppression/evidence/loss_paths.json) · [Why the calculation works](../../papers/when-a-lost-change-protects.md) · [What happened on other pictures](limits.md)
