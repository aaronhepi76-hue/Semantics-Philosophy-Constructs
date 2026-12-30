# Can the same lights move together?

30 December 2026 · [Try the example](Together.html) · [Proof](../../papers/when-all-the-single-answers-agree.md) · [Replay](../../experiments/joint-releases/README.md) · [Plain text](Together.txt)

Suppose Ada works out, for every light she sees, every place it could have gone. Could she discard the pictures and still pass on which movements could have happened together?

Sometimes she would lose something. **She can even keep all the possible pairs of movements and still lose which three could occur together.** We can say exactly what the missing information is in one small world. This lets us test whether a subsequent operation actually depends on it.

## Try three

Here are two films. They have the same first picture. A star is a bright square and a dot is a dark square. The last two pictures each contain one extra light.

```text
First picture        Later in A        Later in B
* * * . . .          * * * . * .       * * * . . .
* * * . . .          * * * . . .       * * * . * .
```

A light may stay or take one step, including diagonally. More than one light may be present in a square. Lights may enter or leave the picture. For the moment allow three different movements across the entire film. Staying still counts as one. A hundred lights going straight up use only one.

Consider three movements to the upper middle of the six bright squares.

1. The light already there stays.
2. The one below goes up.
3. The one on the left goes right.

Together they use the entire allowance. Can the extra light appear?

In B it can. A light can enter from below by going up. We already have that movement. Rest supplies the rest of the original block. In A a light would have to come down from above. No old light is near enough to reach the extra square, and no downward movement is available.

Remove **any one** of the three. Both films now work. One spare movement can serve the whole picture. In A, for example, let lights move down from the upper row, leave from the lower row and enter from above. Add the two selected paths wherever required. Overlap is permitted.

This works for every pair of permitted routes from different earlier squares. Each film offers exactly the same 50 individual routes from the six earlier squares, including exits. There are no compulsory individual paths in either film. A second version with different destinations for every selected movement gives the same result.

## Where the information went

The list starts with **what was visible earlier**. It contains no route for a new light that could only have come from outside. That light can still rule out a whole combination of movements inside the picture.

We already possess its position while both pictures are present. The problem arises when we choose what to retain. If Ada keeps all later light locations as well, the loss disappears. If she is only going to use combinations of routes, she can often keep much less extra information.

On a picture at least two rows high, a light that has to enter along the top edge away from a corner requires some downward movement. A light entering at the top left corner may instead enter from the left. Ten lights requiring downward movement make the same demand as one. One rule requiring downward movement already covers both top corners. This works because the law limits kinds of movements and lets any number of paths use each kind.

There are four sides and four corners. After removing repetitions and requirements that already follow, there are at most 47 different descriptions. Some cease to matter when more kinds of movement are available. With seven allowed, any set of seven out of the nine must already include at least one of the three ways to move down. The same holds for every other side.

## How much more must she keep?

Grant her the complete list of individual possibilities from the earlier visible squares. For each movement limit, the last column is the smallest fixed number of **additional yes-or-no places** sufficient in the worst case, on rectangular pictures of any size.

| Movement limit | Largest group we need to check to recover all groupings | Different results possible with the same individual list | Extra places |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 43 | 6 |
| 3 or 4 | 3 or 4 respectively | 47 | 6 |
| 5 or 6 | 5 or 6 respectively | 16 | 4 |
| 7, 8 or 9 | 1 | 1 | 0 |

Why six? Five yes-or-no places can only distinguish 32 cases. We constructed 47 films with the same individual list at a limit of three. Each pair of those films differs over at least one group of movements. Give any two of those films the same record and a later operation must fail on some group. Six places distinguish up to 64 cases. The proof gives a way to use them.

**Six is the price of a particular omission.** It would be misleading to describe this as six places for the whole image. Our implementation spends nine places per earlier square on the individual list. The two original pictures together cost only two places per square. Keeping the pictures and recalculating remains a serious alternative.

## Did anything inside the device use the difference?

We supplied the laws, the camera and an operation which passes several signals together only if their assigned paths could occur in one history. We gave the device pictures without actual paths. It formed the individual list and the extra record before the signals were applied. Its next operation received that record without the pictures.

We held the first list and incoming signals fixed. We selected a group on which two ordinary films differed. We exchanged just the extra record, applied signals and then restored the record. The joint output changed and returned. The first check covered 4,208 pairs. Extending it to the two smaller sets we had left out brought that number to 4,220. In 514 of those pairs just one yes-or-no place changed. Each position of the code mattered somewhere. A second device that kept the pictures and calculated afresh gave the same answer before, during and after a change to its displayed record.

**Does the record always matter?** On a different picture we could make it take all 47 values without changing a single release. The visible paths already forced one step diagonally down and right and another diagonally up and left. Together they covered all four entry directions. Nothing a new boundary light could demand was missing. Yet two other movements were still possible separately and impossible together. We would have missed this difference between a record changing and its change having an effect by examining the record alone.

There is a further difference from our previous study. We found pictures on which both of the earlier operations remain unchanged, yet the new joint release changes. A device can use the possible directions separately while losing the restriction on using them together.

## What it establishes about understanding

One precise thing a process could make available to the next is **which combinations of movements remain possible after accounting for everything seen**. That content can make a difference before the machine settles who moved. Its usefulness depends on what the next process does.

The visible border here belongs to the camera. We supplied the common allowance and permitted overlap. We have not explained how a system finds an object's boundary, how it comes to apply a common law, or how it recognises the same individual later. The changing network of four sites has yet to be shown to form this record. An explanation of that would have to leave it something to form.

[Earlier comparison](../field-of-view/README.md) · [The separate changing arrangement](../returning-use/README.md) · [Study design](../../agenda/visible-catalogues/design.md)
