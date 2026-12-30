# What can a moving light tell Ada?

30 December 2026 · [Five interactive comparisons](Watch.html) · [Plain text](Watch.txt) · [The argument](../../papers/what-must-travel-with-a-moving-light.md) · [Tests](../../experiments/video/README.md) · [Colab](../../experiments/video-grid/README.md)

**A boundary earns its place in this account when changing it changes which earlier reading enters a later comparison.** This is one specific contribution a boundary can make. A line between different colours need never have that effect. Two equally bright places may need to be separated.

Here is the most direct case. The same brightness reading is an increase in one film and a decrease in the other. Everything in the last two pictures is identical. The difference in the first picture has already altered which rows the receiver keeps together.

## 1. Establishing a division

Read the three rows of each picture across. A dot means dark. A number gives the brightness. Follow the **right-hand 2** in the last middle row.

```text
                     First      Second      Third
           Top       ·1··        ··1·        ···1
Film 1     Middle    1·3·        ·1·3        2·2·
           Bottom    ···1        ··1·        ·1··

           Top       ···1        ··1·        ···1
Film 2     Middle    1·3·        ·1·3        2·2·
           Bottom    ·1··        ··1·        ·1··
```

We supplied unusually strong conditions. Each row moves one place left or right. A light can change one brightness level per step. It cannot disappear. Opposite edges join. There can be at most one fixed horizontal division. Rows on the same side move together. The whole arrangement can change direction between pictures. Ada receives the pictures and the rules. We withhold which division, if any, is present.

1. The 3 in the first middle row can only have gone right. Going left would put it where there is now a 1. That would require a change of two levels.
2. In film 1 only the top row goes right with it. The division must be below the middle row. In film 2 only the bottom row goes right with it. The division must be above.
3. From the second picture to the third, the top goes right and the bottom goes left. The middle row alone permits both directions.
4. In film 1 the recipient compares the highlighted 2 with the earlier 1. It got brighter. In film 2 the recipient compares the same 2 with the earlier 3. It got dimmer.

[Exchange just the stored divisions](Watch.html). Both comparisons reverse. Returning the divisions restores the original outcomes. This exchange deliberately gives each recipient a state inconsistent with its own first picture. It identifies a cause of the subsequent operation in that implementation. A second machine can keep the pictures, recalculate and ignore the same exchange.

The division in this example is well defined by our supplied law. The receiver formed which one survived and used it. We still owe an account of where such a law would come from in a system whose development we wanted to explain. The [earlier picture study](../coexisting-uses/pictures.md) had quite different internal parts. We have not assumed that wiring runs the new calculation.

## 2. Movement can require a division

Now change the rules. Use a fixed camera looking at a square of sixteen sites. A light can stay put or move to any of the eight neighbouring squares in one step. Opposite edges join. A path keeps its velocity for the whole film. In one film at most two different velocities are used. Any number of lights may share each motion and they may coincide. A place reads bright when at least one light reaches it.

Begin with a light at the left end of each of the first two rows. The rest of the picture is dark. Each light can go right twice, or left twice. In either case it finishes in column three. The second picture tells which route it took. In one movie both went right. In another they went opposite ways. They finish next to one another with **no difference in brightness**. Under these rules, only in the second movie is a common movement excluded.

A receiver kept the distinction between common and opposed motion. Given the first row's direction separately, it used the distinction to send a fresh mark to the second row's next location. A mark is an independent signal we use to follow the effect of a reading. It is never visible in the movie. A machine retaining the second direction could have done the same job.

This gives two orders of dependence. A division can determine a subsequent movement comparison. An earlier movement can determine a division between equally bright places. Our decision to investigate boundaries first puts no obligation on every machine to settle them first.

## 3. The separate possibilities can agree while the combinations differ

Stay with the second camera. Take the two leftmost squares of the top row in the middle image. Call them p and q. We use three pictures. Each entry below says which movements of contributions at p and q can occur together in some account of a film.

| At p | At q in film 1 | At q in film 2 |
| --- | --- | --- |
| Up and right | Left | Right |
| Left | Left | Left |
| Right | Right | Right |

At p the same three directions are possible in the two films. At q the same two directions are possible. The difference is in the first row of the table.

In the [direction comparison](Watch.html) turn on a new reading. For these particular pictures, a light there requires an up-right contribution at p. By then the receiver has already constructed the table. The new input activates just that row for this use. The recipient sends a mark from q to opposite destinations in the two films. The previous observation and the new one have changed what can happen elsewhere.

Two steps in this argument need different information. Looking only at the middle and third pictures, a down-left path also appears able to supply the new light. The rest of those pictures and the motion limit exclude it. If we keep the first picture too, the down-left path would have had to start in a dark square. The first picture alone supplies that particular exclusion.

What [changes with a third permitted movement](../../experiments/video/evidence/permissions.json) is the conclusion at q. We added a rightward contribution at q in film 1 and a leftward one in film 2. All five pictures remained identical to their originals. Both directions were now possible in each. The first implementation of the broken-law check also changed the first picture. We have separated those two changes.

The Direction and Overlap displays illustrate the result by filtering the complete possibilities saved for those examples. The [receiver's own calculation](../../experiments/video/evidence/contact.py) forms the relation from the pictures. The receiver needs only the up-right row when the contact is positive. The reader highlights every pair remaining in a possible history.

For the two examples a single switch is enough. A comparison of the two marked destinations alone cannot establish that a machine kept the full table. Across a wider set of movies a candidate record of all earlier movement choices, both local lists, all local counts and every neighbouring sharing class **provably fails**. The [four-by-four comparison](../../experiments/video-grid/README.md) found 25,034 occasions for disagreement even after both updated local lists agreed. The counting unit is an earlier class with one last picture. Classes can contain more than two films.


## 4. What can happen without something else?

Here the entire table fails. Use the [overlap comparison](Watch.html). Two other films allow the same three pairs.

| Contribution at p | Contribution at q |
| --- | --- |
| Up and left | Up |
| Up and left | Down |
| Down | Down |

The trap is to read these as three mutually exclusive histories. **Two rows can refer to the same history.** Two lights can pass through p at once.

One further square now reads dark. A downward contribution from p would have lit it. We can therefore remove the last row. What happens to the row above it?

- In film 1, every history in which q moves down also contains a downward contribution at p. The middle row goes too. Only upward motion survives at q.
- In film 2, the middle row can occur without the last row. Up and down are still possible at q.

Why? Consider the light just below p in the third picture. With only down and up-left paths allowed in this alternative, it needs one of two earlier suppliers. One comes down from p. The other comes up and left through the second column of the third row of the middle picture. This second path starts at the one extra light in film 2. That is what frees the first path to be absent. We checked [all 8,685 assignments](../../experiments/video/evidence/dark.json) to the five lit sites in that middle picture.

This locates a precise omission. A list of which movements **can occur together** may lose which can occur **without another contribution**. This does not make all negative observations harder. When exactly one contribution at p is guaranteed, and a new reading tests that contribution alone, deleting the excluded row works. When several are allowed, a row may depend on another one it appears to exclude.

## 5. How to construct a receiver

Here is one working construction. It keeps the alternatives separated by the two permitted velocities. In this calculation a velocity is allowed to go unused.

1. For each velocity pair, lay out the possible paths through the camera. A sampled zero removes every path passing through it. An earlier light requires at least one of its paths to survive.
2. For every earlier light, establish where its remaining suppliers could land in the next picture. If it has none, this velocity pair fails. If every supplier lands at the same place, that place must light. Even two different paths can land on the same square.
3. Keep the places that **can** light, the places that **must** light, and the paths still able to carry the mark. Keep that information separately for each possible pair of velocities.
4. A new light requires an available supplier. A new dark reading excludes a case which needs light there. It also cuts off any marked path through that square. Silence leaves the possibilities alone. Only now combine the surviving destinations. If nothing fits the readings, signal a conflict.

This rule suffices for **any one** further square, with its address withheld during preparation. Its sufficiency depends on a permissive law. All surviving lights may coexist. A ban on overlap would require a fresh argument.

We built a version whose sites speak only to their immediate neighbours. They send and receive on supplied parallel connections. In the overlap films, exchanging the surviving supplier signals at the third-picture light changes whether one particular destination can receive the mark. Restoring the signals restores the response. In a control, another surviving velocity pair already permits the same destination. Changing one route then makes no visible difference there. The [tests](../../experiments/video/evidence/neighbor.json) separate those cases.

The changing internal contents here are paths, requirements and permissions. The instructions which change them are fixed. This is another experimental architecture. Neither the [evolving group on Colab](../ada-parts/README.md) nor the [four-site network](../returning-use/README.md) has been shown to construct these records.

## 6. How soon could the change matter?

The new reading in section 3 is two columns and two rows away from a particular destination. Both values of that reading are physically possible after the same three images. On dark the destination must receive the mark. On light it must remain closed.

Suppose a signal crosses at most one horizontal or vertical link per step. After three steps that destination has exactly the same available information in the two cases. A correct response cannot yet differ. After four, the signal can arrive. The prepared receiver actually delivers the correct result then. Add diagonal links and the same argument gives two steps, which also suffice.

**The lower bound concerns communication after preparation.** We allowed two steps for delivering each of the three ordinary images to their path records, then eight more steps to prepare the outputs. Each link has room for all the specified messages. These are logical signal steps. They give neither the duration of a biological response nor the speed of an object in the picture.

## 7. Even every single answer can leave something out

In the last comparison of the [interactive reader](Watch.html) the first film begins with every site bright. The second has just one dark site in the upper right. The next two views are entirely bright in both.

We checked a light at any one of the 16 sites of the fourth image, a dark reading at any one, and no reading. The two films agree every time on conflict and on all destinations of the mark three steps after the middle image. That is 33 agreements, including the two sites highlighted in the reader when sampled individually.

Now let both highlighted sites be dark together. One film still allows all nine movements from q. The other allows seven. Both movies remain possible. A record of the final answers to **every** individual sample cannot be sufficient here. A second pair of films gives an even sharper contrast. Two dark readings together make one of the movies impossible.

The more interesting result concerns the construction in section 5. It has already retained enough to handle these combinations, provided the velocity cases are still distinct and the new calculation uses their geometry. In this four-by-four camera the last three complete views bring the two possible movements through all the relative positions needed for the calculation. We can determine exactly which pairs of possible dark sites would jointly destroy an earlier light. The [proof](../../papers/what-must-travel-with-a-moving-light.md) explains the result and gives a failure when earlier sites go unobserved. The extra test was run on the records. The explicit timed network above was built for a single signal.

## 8. What this amounts to

**Sensing** gives a bounded reading at a place. We supplied the positions, common exposure and order. Seeing no light at a sampled place is different from having no reading.

**Observation** in these constructions includes the automatic comparison that a proposed shift could or could not preserve a row, or that a path would cross a sampled zero. An observation can also depend on an earlier arrangement. The brightness comparison is an example.

**Perception** here is the proposed role of keeping the relevant contributions organised across such comparisons, so an incoming distinction can change another activity. The reusable contents include a surviving division, a set of possible partners and, in the new case, a dependence on an alternative supplier. These are functional distinctions. There is no requirement that separate devices carry them out in this order.

The experiments tell us where a difference matters in a supplied construction. A table that the investigator can calculate from a film is weaker evidence of a role than an intervention on the table a receiver actually uses. Even that intervention leaves open the origin of its rule. A recipient that just remembers the one differing pixel can pass both of the named darkness trials.

**What is moving?** A visible edge travels to the right. A white sheet may be advancing. A black sheet may be withdrawing. A single sheet painted in two colours may be moving. The film alone need not settle which surface ends at that line. Moreover, translation along a uniform straight edge can leave it unchanged. This limits the claim about direction and individuals even with perfect readouts.

I would call the demonstrated capacity a primitive contribution to understanding a film. It can change what goes with what, preserve alternatives and use later information elsewhere. It has no demonstrated account of why the thing moved, no independent discovery of the law and no automatic right to identify a moving person or object. The distinction between [what follows from a rule and who made it](../sensing-observing-perceiving/07-semantics.md) survives.

The next issue is how much of this survives when the scene has a real end to the field of view and lights can enter or leave it. A correction for that comparison is important. Leaving the camera does not disqualify a path. It can still supply a light inside. Only a sampled zero on the path, or an additional rule, can disqualify it here. [Revised question](../../agenda/camera-edges/scope.md)
