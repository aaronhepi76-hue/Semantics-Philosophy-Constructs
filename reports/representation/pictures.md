# How much of a picture can it recognise?

[Main report](README.md) · [Comparison formed by the field](two-pictures.md) · [Plan](../../agenda/representation/images.md) · [Trials](../../experiments/representation/evidence/images.json) · [Independent calculation](../../experiments/representation/evidence/visual_reference.json)

Begin with completely interchangeable sites. Numbering them as a grid does nothing by itself. Swap two sites consistently in every input. All the connections and responses swap with them. A fixed observer seeing just the number that fired cannot recover a shape from a single blank-field exposure. Suppose an exchange fixing a particular site and every earlier contact transforms one picture into the other. Responses at that site must agree **as long as the intervening contacts are fixed by that exchange too**. On three sites, give 12 versus 13, then everyone intermediate. Both fields fall silent. Now give 2 alone in both, then intermediate again. The drive at 1 is −½ versus ½. Giving the same input in both fields can break the symmetry, since exchanging 2 and 3 would move that input.

So where could spatial order come from?

## The same picture in another place

Use the nine positions below. In these examples 12 means that 1 and 2 are lit simultaneously.

```text
1  2  3
4  5  6
7  8  9
```

Give the field 64 pictures. In each column choose either no dot or any pair. Use each combination once. The world we made already has a distinction between columns. Every site is lit 32 times and every pair together 16 times, including pairs in different columns. Counting these occurrences alone loses the distinction.

The field shares one unit between a site's active partners whenever it has any. Two sites lit together when few others are lit therefore have a different effect from two lit together in a crowd. In a single column their shared load is 24/5. Across columns it is 56/15. The difference is 16/15. For subsequent pulses we may subtract the common part, by [the general result](../../papers/what-one-site-can-reveal.md).

Now give 12 twice and clear the pulses. In a second field use 13 instead. Show a fresh pair in the lower two rows followed by two occasions on which every site gets the intermediate intensity. Read site 1 on the second. Each test starts from its own copy.

| Example | Pairs that made 1 pulse, out of all 15 |
| --- | --- |
| 12 | 45, 47, 48, 57, 58, 78 |
| 13 | 46, 47, 49, 67, 69, 79 |

Consider 45 after the example 12. The first response is the omitted column 369. Those were the only sites without a sufficiently loaded connection to the new pair. Now look at 1. Its earlier partner 2 is absent from that response. The three contacts from 369 all fall below its average load. It fires. With 46 the omitted column is 258. The earlier partner is present and its contribution suppresses the response at 1.

We could describe 45 and 78 as the relocated 12. But diagonal 48 works too. Vertical 47 works after **either** example, and the horizontal shift 56 fails after both. The field differentiates the two permitted placements in a narrower family. It has no demonstrated general sensitivity to horizontal pairs.

Exchange 5 and 6 only during the early preparation. The middle-row preferences exchange. The bottom ones stay put. Assign every coactive pair one full unit during those 64 exposures and all alignment information disappears from the subsequent responses. These controls locate a regularity in the history and a means of using it in the machine.

### How it can be used again

Give only the top row intermediate contacts on the first response, then only site 1 on the second. Hold the other sites low. For a pair spanning two columns, only the omitted top site fires first. Site 1 then fires or stays quiet according to the earlier partner. If it was itself the omitted site it has no active neighbour and stays quiet. Substituting the other first response exchanges the effects of 45 and 46. Removing it silences the final response.

Here each response involves at most one site. Hence neither changes a connection. The new picture changes only connections between lower sites. The upper rows of the connection table stay intact. The restricted discrimination therefore persists for arbitrarily many such applications. We checked every ordered pair of applications, 144 for each example. The independence from duration follows from the argument. This timed restriction is supplied. The [two-picture study](two-pictures.md) uses a different arrangement and removes that restriction.

## A single site outside the picture

Use three rows of five, a site o and two further silent sites. Present each within-column pair once. Give o one joint exposure with an example pair in the top row. Then present any of the 1,024 pictures on the ten sites in the lower two rows. Give two uniform intermediate contacts. A fresh copy is required for each comparison.

**Across all ten examples the second response at o occurred exactly when the picture occupied the two example columns and no others.** The nine ways per example are easy to count. Each of the two columns can have its upper dot, lower dot or both lit. Other columns are empty. The field grouped 90 presentations in the ten separate settings. It received no statement of how many columns a picture occupied.

Here is the actual test taking place. On a nonempty picture, o responds first. Let M be the number of visual sites that respond alongside it, e the number of these that were in the example. If M is positive, the next drive at o is

`2M/17 − 1 − e/2`.

The unit shared with this new group accounts for the 1. Its earlier connection to each example site accounts for the half. If M is zero the drive ties. The case split in [the review](../../agenda/representation/repairs.md) matters. With two occupied columns the nine sites in the empty columns respond. Only the correct pair of columns has e = 0. With one occupied column M is 12 but at least one earlier partner responds. With three or more, at most six visual sites respond. An empty picture produces nothing.

A surprising contribution comes from the two sites that never fire. Give both dots in a single example column. With two, one or zero silent sites, the drive at o is respectively −3/34, zero or 1/10. The last arrangement admits the picture. **A site can affect a distinction solely by being included in the average.** No information passed from it. The operation defining that average was supplied.

## Does anything survive genuine shifts?

A separate construction does distinguish one distance round a ring under *every* shift. On seven visual sites indexed from zero we used only larger pictures and contacts with two helpers during preparation. No visual pair appeared by itself. Each visual site fired 25 times, each visual pair together eight times. The three circular distances acquired loads 3, 10/3 and 11/3. Present a pair. On an intermediate visual contact the only possible response is at a site whose two immediate neighbours were lit. Its two loads must sum to less than 25/4. A fixed helper responds on the next contact precisely when this occurred.

All seven pairs at distance two passed. Renaming i to twice i modulo seven **during preparation only** selected the seven pairs at distance three instead. Removing the contact between the helpers suppressed the report. Giving equal pair increments during preparation suppressed the intervening response. The [exact preparation](../../agenda/representation/images.md) specifies the spatial regularities and the timed helper contacts.

And there is a limit. On a ring of twelve, present every shift of one of these figures and then clear.

| Lit sites | Gaps in cyclic order |
| --- | --- |
| 0, 1, 4, 6 | 1, 3, 2, 6 |
| 0, 1, 3, 7 | 1, 2, 4, 5 |

No shift or reflection turns one into the other. Yet both have every unordered separation from one to six exactly once. A link accumulates the number of directed differences between lit sites matching its displacement, divided by three. At distance six both directions coincide, equally for the two figures. The complete states coincide. Among all 495 four-dot pictures we found 29 shapes up to shift and reflection but 28 resulting tables. This was the sole merger of distinct shapes.

After a single placement the tables differ. After all shifts, no later ordinary common contact can tell us which figure was used. A further encounter with the source might supply that difference anew. The conclusion concerns what this history left behind.
