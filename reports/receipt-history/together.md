# Which groups disappear from the record?

Whenever several sites fire together, each pair gains strength. Can the same final collection of pair strengths be produced by genuinely different groups?

With just two recipients and their common partner C, the connection between the two recipients tells us how many times they jointly received. We know the contribution from the other prescribed contacts. We can account for that first. Then the connections to C tell us how many times each received alone. The order can still disappear.

## A group of three

Let A, B and D be three recipients. At every receipt C also fires. Offer one complete activity to every recipient each cycle so no remaining uses accumulate.

| Six cycles in one history | Six in the other |
| --- | --- |
| A, B and D together three times | A and B twice |
| A alone once | A and D twice |
| B alone once | B and D twice |
| D alone once | |

Each recipient was involved four times in either history. On one side A and B joined each other on three occasions, gaining one third each time. On the other they joined twice, gaining one half each time. Both produce one full unit. The same holds for A with D and B with D. Each connection to C gains two units. The additional contributions to the table from the subsequent activities also agree.

Each history finishes with exactly the same state. One included three joint arrivals of all the recipients. The other included none. Even that difference is lost from this arrangement unless some other record was made while the histories differed.

## How many cycles does the loss take?

Count differences in **which groups occurred and how often**, ignoring order. Two recipients never lose this information at known length. With three through five recipients the earliest loss requires six cycles. With six or more it takes only four. The proof uses the [pair table](../../agenda/receipt-history/pairings.md) and the [four and five recipient restriction](../../agenda/receipt-history/five.md). An independent calculation compared [459,459 unordered lists](../../experiments/receipt-history/evidence/multisets.json) at small sizes.

This cannot be inferred just from the ordinary responses afterwards. With one activity per recipient every cycle all counts return to zero. Under further complete cycles those different tables give the same responses. Yet the number of distinct tables possible at that point grows as a power of the number of cycles. At fixed m recipients the exponent is m(m+1)/2. A different set of contacts can [expose each of these differences](../../papers/what-one-site-can-reveal.md).

There is a useful qualification in the other direction. Equal contributions from the groups alone need not produce the same **complete** state. In a comparison with six recipients we gave just one opportunity at a particular recipient in the first cycle. It succeeded in one history alone. One remaining use in one history and two in the other were visible on the common continuation. The investigator must include what happened after the groups formed.
