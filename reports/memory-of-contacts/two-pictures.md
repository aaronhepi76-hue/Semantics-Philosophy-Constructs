# One different picture

[Start](README.md) · [The arithmetic](../../papers/memory-of-two-pulses.md) · [Earlier field](../automatic-suppression/destination.md)

Let Ada receive two dots in a three by three grid. Number the positions by rows, with 1, 2 and 3 on the top row. Picture 13 has dots at 1 and 3. Picture 15 has dots at 1 and 5. Here is the smallest comparison in one of our families.

| Earlier pictures in order | First response to the next 13 | Second response to the next three repetitions of 13 |
| --- | --- | --- |
| 13, 13, 15, 13 | Quiet | Pulse, pulse, pulse |
| 13, 13, 13, 15 | Quiet | Quiet, quiet, pulse |

The number of pictures is identical. The number of each kind is identical. In both cases there has been **no second response yet**. How could putting a single different picture one place earlier bring forward the second response by two occasions?

## What occurs between the pictures?

We gave the field a particular history of contacts which ends in the [preparation called C](../automatic-suppression/destination.md). We then gave the three pairs 45, 46 and j6. They are the same for every history. We do not reset connections during the comparison.

Each picture begins one block of contacts. These are all the opportunities in the ordinary comparison.

| Step | What we supply | What can happen as a result |
| --- | --- | --- |
| 1 | Make the two picture sites active | They change their connection. |
| 2 | Make 5 and 8 active | Sites 2 and o may join them. Both do on 13 and neither does on 15. |
| 3 | Let 4 and j respond | This is the first opportunity of interest at j. If both respond they increase the connection between them. |
| 4 | Make 1, 3, 4 and h active | Their connections to one another increase. |
| 5 | Make 6 active | This is the second opportunity at j. If it responds it increases its connection with 6. |
| 6 | Make 4, 5 and 6 active | Their connections increase. |
| 7 and 8 | Make 2, 3, 5, 6, 7, 8 and j active each time | Each of them divides a unit among six partners each time. |

All other sites are quiet at each step. A site with an opportunity to respond reads the sites active **one step earlier**. Each contributes the receiving site's mean connection strength less the strength of its connection with that particular site. A positive sum gives a pulse. Active sites subsequently share out an increase among their active partners. Equalities are exact. This is the same rule we used before.

## Why two occasions?

Before the different picture, the first opportunity makes 4 and j active together every time. On 15, j receives too little. It misses one increase between 4 and j. Thereafter the ordinary 13 gives too little as well. A later change beside 6 can keep this input from falling further. Under these conditions it cannot make it positive.

At the second opportunity an active 4 contributes to the input. Each earlier increase on 4 and j has made it harder for 4 to make j respond to this group. The other changes in the block act in the opposite direction. Once the picture response has fallen silent they continue acting alone until j responds beside 6.

Moving 15 one place later therefore makes two differences. The increase at 4 and j occurs once more, and the first block without it occurs once later. Under this arrangement both delay the second response. The [calculation](../../papers/memory-of-two-pulses.md) gives the first such response in block 2n+1 when the sole 15 follows n copies of 13. A 15 at the very beginning gives the exceptional protected case from the previous study.

## How much of this past has to survive?

Imagine replacing the field with a device that receives one picture at a time. We only require it to reproduce the first response on every future picture. It cannot look back at what it has seen. It has no clock.

It can do this with just four possibilities.

| Where it is now | On receiving 13 | On receiving 15 |
| --- | --- | --- |
| Beginning | Pulse and enter ordinary | Quiet and enter protected |
| Ordinary | Pulse and stay ordinary | Quiet and enter lost |
| Protected | Pulse and stay protected | Quiet and stay protected |
| Lost | Quiet and stay lost | Quiet and stay lost |

The word “lost” needs a qualification. We mean the first response, under these two pictures, with the same other contacts in each block. We can tell each of the four conditions from every other by what will happen on subsequent pictures. If we give the replacement an external indication of the first block it can dispense with the beginning state. Three possibilities still matter at the very same age.

Now require only the second response. Consider 200 pictures. All are 13 except for a single 15 in one of the last 100 places. There are 100 such sequences. In every case the first response is now lost and the second has yet to occur. Start giving 13 again.

* When 15 was in position 101, the second response occurs on the first further picture.
* In position 102, it occurs on the third.
* In position 200, it occurs on the 199th.

All the intervening odd waits occur as well. These 100 histories must therefore leave at least 100 different conditions in any exact replacement. The replacement could know the age and the number of each picture, and it would still need to make these distinctions. Each initial length of twice as many pictures gives twice as many different waits. **No fixed finite number suffices.** A single number allowed to grow, together with a few fixed rules, suffices.

That number belongs to our explanation. In the field there is a different history of changes between 4 and j. This alters the effects of later contacts. We have not added any counter to the field.

## How permanent is the loss?

On another copy after each block, try a single different picture, 37. Begin with thirty 13s, give a 15 and return to 13. The first response to 13 stays silent. The response to 37 is present after 31 blocks, absent after 54 through 72, then present again from 73 onwards. Nothing was done to restore it. The ordinary contacts continued to change the connections while 13 elicited no first response.

Allow this one extra picture as a last test, after any number of ordinary ones. Now no fixed finite replacement suffices even for the first response. The dates when the silence starts can distinguish arbitrarily many histories. This statement depends on being free to choose the time of the last test. These tests were on copies. We did not return a tested copy to the earlier history.

The earlier result concerned a missing increase imposed by the investigator. Here we get the same change in the response to 37 with **an ordinary different picture**. The two histories are physically different. The agreement on 37 holds from age four onwards in this comparison. At age three we can still see a difference. Give 13, 15, 13. The next 37 elicits a pulse at j. Give 13 each time and prevent the increase with 4 on the second block by holding 4 quiet. Now 37 gives an exact tie at j and no pulse. Site 2 sends in just this latter case.

[What the two responses reveal together](counts.md) · [Record of these comparisons](../../experiments/memory-of-contacts/evidence/ordinary.json)
