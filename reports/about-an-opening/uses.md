# What changed hands?

[Opening question](README.md) · [Two explanations](preparation.md) · [Check the record](sources.md)

## Keep even the two items fixed

Each item has two properties. Write **01** for an item with first property 0 and second property 1. At each of two openings the first property reaches Ada immediately. Just one opening sends its second property down a path. We can inspect the shutter that let it through. Ada cannot.

Take items **01** and **11**. The first opening occurs at tick 0 and the second at tick 2. Either can send a 1 that arrives at tick 6. From the first it takes six ticks. From the second it takes four. The journey over, Ada sends a pulse. The duration of this new trip can differ from the old one.

On arrival of the delayed 1, the two records are six and four ticks old. Their ages are held there. Use the earlier table in which journeys of four, five and six ticks were each followed by an equally long pulse. So a pulse of four admits the second record and a pulse of six admits the first.

| Saved case | Opening that sent the 1 | Pulse in ticks | Record used | Values joined |
| --- | --- | --- | --- | --- |
| 0805 | First | 4 | Second | 11 |
| 0811 | Second | 4 | Second | 11 |
| 0809 | First | 6 | First | 01 |
| 0815 | Second | 6 | First | 01 |

Read the first two rows. The path length changes with the source to preserve delivery. Every input, including the silent intervals, and the outgoing pulse agree. There is no way to recover which opening sent the 1 from those signals alone. Read the first and third rows. The source stays fixed and only the new journey changes. A different earlier record enters the act.

It would be too strong to conclude that the source can never affect the address. Compare 0793 with 0811. Keep both journeys at four ticks. Switching the shutter delays delivery by two ticks. The address moves from first to second. The source can matter through time even though time can mislead.

## Which operation used which difference?

There are two separate routes into the expression in 0805.

1. Change just the second property of the **first** item. What arrives changes. Altering the second item's second property leaves it alone.
2. Once the address is made, change just the **second** immediate value in the copy used for composition. The expression changes. Altering the first value there leaves it alone.

In 0805 with the equal table, changing the first item's delayed property turns 11 into 10. Changing the second copied immediate value turns 11 into 01. Both changes leave the address fixed.

The recipient passes the address and delayed value to a procedure with a copy of both immediate values. It reads the indicated entry. The procedure has no access to durations, the shutter or the earlier table. An exchange of addresses alone changes the expression here. In a separate comparison the investigator disconnects the pulse on a different copy. That copy's two addresses never enter the completed act.

So we can locate the two contributions before evaluation. A later reconstruction from the timing log could reproduce the expression. The recorded procedure gives us a reason to reject that reconstruction as an account of **this composition**. We still have only one such use. There is no demonstration here of one early arrangement doing work for two independent subsequent activities.

## What survived in the result?

Repeat the comparison on the page with **01** at both openings. In order, the four saved cases are 0589, 0595, 0593 and 0599. The columns for source, pulse and record used stay exactly as above. **Every expression is now the same**, asking for the equality of 0 and 1.

- In 0589 and 0595 the address stays fixed while the source changes.
- In 0589 and 0593 the source stays fixed while the address changes. Editing the second immediate value changes the expression only in 0589. Editing the first changes it only in 0593.

The expression alone cannot even tell us which address was used. In 0589 with the equal table the wrong address by our standard still gives the correct pair for the sender. In 0805 it gives the other item's pair. In the original example 0697, with items 01 and 10, the same combination 11 describes neither item. The equality of 1 with 1 remains true in all uses of that expression. Only the separate examiner evaluates it.

## Did using a record mean settling on it?

Keep 0805. The equal table passes the second address. Reversing the earlier pairing of four and six passes the first. Allowing every pair passes both. In that last case the recipient prepares the first expression followed by **exactly the second expression it prepared when the second address stood alone**.

This follows for every ordinary case. The composer takes each address in turn and uses the same delayed value with the immediate value at that address. Two addresses give the two individual results in order, even when they coincide. An empty list gives no expression.

The list as a whole distinguishes none, one and two. No individual expression is made differently on account of being the sole survivor. An earlier operation could treat a lone address as decisive. A further operation could exploit the length of the list. The individual expression alone does not establish either use.
