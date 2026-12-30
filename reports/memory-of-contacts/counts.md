# How many of the differences matter?

[Start](README.md) · [The first two responses](two-pictures.md) · [Proof for any number of pictures](../../papers/an-exact-memory-bound.md)

Take any two histories of ten pictures. Give both fields exactly the same further pictures, for as long as we like. Can we make their first responses differ at least once? If so, they have to occupy different groups for the first use. Do the same for the second use. Then allow a difference in either response to count. Those are three different comparisons of **the very same arrangements**.

| What we keep apart at ten pictures | Number |
| --- | ---: |
| All possible earlier picture sequences | 1,024 |
| Earlier records of both responses together with the number of each picture | 558 |
| Physically different arrangements at the end | 56 |
| Different possible futures of the first response | 3 |
| Different possible futures of the second response | 6 |
| Different possible futures of the two taken together | 7 |

The table counts possible conditions at a given age. There are only three for the first response here because the beginning is long past. We can already see why 558 records might leave so few physical differences. Start with 15. Then 13 followed by 15, or 15 followed by 13, will call out the first pulse on different occasions. They make exactly the same total changes. After those three pictures **the complete states coincide**. Replaying either record as a memory would give the examiner information the field itself has lost.

## Why seven?

* If ten 13s have occurred, the next 13 produces the first response alone.
* If the first picture was 15, the next 13 produces both.
* Otherwise the first response is lost. There can still be **0, 2, 4, 6 or 8** quiet pictures left before the second response begins. These five possibilities matter whatever pictures follow.

The last five and the first two give seven. For the second response alone the protected case and zero remaining wait amount to the same thing. All further pictures elicit it. This is why there are six. And for the first response alone the five waits make no difference.

## Why is it quicker to look at both?

Imagine giving only 13 from here on. Watching the second response alone we cannot tell eight remaining quiet pictures from a history of all 13s until we reach the **ninth** picture. This delay cannot be shortened by a cleverer choice of pictures. With ten earlier 13s the second response cannot arise in the next eight blocks, even if we introduce a 15 immediately.

Watching both, the **first** new 13 already tells us whether the first response was lost. Among the histories where it was lost we need only separate a wait of six from a wait of eight. The **seventh** picture does that. So seven identical pictures separate all seven groups, and no shorter sequence can do it.

There is a further distinction here. The seven pictures do not separate the ordinary and protected states by the first response **on its own**. Both give a first pulse on each of the seven. If we want to see each distinction through its own response alone, give 15 then 13 as well. After this the ordinary history has lost the first response, the protected history still gives it, and the two longest second-response records have separated.

Nothing in the field selected a test. These are possible ways for us to tell what differences might still matter. [What the field changes in a further recipient](during-silence.md) is a different question.

[Recorded memberships](../../experiments/memory-of-contacts/evidence/classes.json) · [Earlier calculation and competing interpretations](../../agenda/memory-of-contacts/counting.md)
