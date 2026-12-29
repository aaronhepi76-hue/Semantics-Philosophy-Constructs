# How could one part of Ada get a reading made by another?

29 December 2026 · [Earlier question](../../agenda/one-machine.md) · [The tests](../../experiments/one-machine/README.md) · [How to add a process](interface.md)

**One part can receive a consequence of what both parts did. If it retains its own contribution, it can sometimes work out what the other part supplied.** The new reading can then have a use quite different from the reading that gave rise to it.

Here is the case that made the difference clearest to me.

## First, make the settings

A receives a high mark. Some time afterwards a second part B is added. B also receives a high mark. A and B can each set one switch. Equal settings open the left shutter. Different settings open the right. The detector returns the mark behind the open shutter to B. It does not report which shutter opened. A receives no return.

The word *different* causes each part to put its own mark on its switch. The right shutter therefore opens just when the two marks are different. Neither switch by itself needs to register whether the marks differ.

Place a low mark on the left and a high one on the right. We supply this convention for the first contact. Both switches are high, so the left shutter opens. **B receives low.**

## What can B keep?

B registered high on its own switch. The low return means that the shutter corresponding to agreement opened, given the convention about these sites. Agreement with B's high setting gives high for A. B can therefore keep high while receiving low.

Here is the actual operation. One process receives a pair of marks from B and returns high if they differ, low if they agree. The inputs this time were B's earlier high and the new low. The result was high. B wrote that result in a place on its own tape. The calculation, the interpretation of the first sites and the use of a particular place on the tape were all supplied. B retained the mark it used to set its switch. It has no separate report of the setting that reached the shutter. The two operands in B's calculation each matter with the other held fixed. But change B's initial mark alone in the intact apparatus, with these sites. The detector changes direction and its return reverses too. These two changes cancel. For A high, B low gives a high return and B high gives a low return. **The written result is high in both.** This corrects my earlier description of dependence. The distinction B used is precisely the one its operation removes from the final result.

Now put a high mark behind **both** shutters. Give *different* again. Only A is now high. The right shutter opens. B receives a new high, whichever shutter opens. That makes the current reading independent of the earlier direction. B has kept the result of the first calculation.

The new word *both* calls for the right shutter only when A's old mark and B's current mark are both high. A now sets low. B can set high just when its **saved** and **current** marks are high. With the two high marks B sets high and the right shutter opens.

| Use | A's setting | B's setting | Shutter | Return to B | Kept for A |
| --- | --- | --- | --- | --- | --- |
| Different, sites low and high | High | High | Left | Low | High |
| Different, sites both high | High | Low | Right | High | High |
| Both, sites low and high | Low | High | Right | High | High |

The [record](../../experiments/one-machine/evidence/contacts.json) has this history under `examples_x1_y1`, first pair 01, intervening reading 1. The actual first mark reached A before the program for B was installed.

## Reverse the sites

Reverse just the first pair without altering the supplied convention. Both parts again set high. The left shutter again opens. This time it returns high. B combines two highs, receives low from the calculation and stores low for A.

| Use | A's setting | B's setting | Shutter | Return to B | Kept for A |
| --- | --- | --- | --- | --- | --- |
| Different, first sites reversed | High | High | Left | High | Low |
| Different, sites both high | High | High | Left | High | Low |
| Both, sites low and high | Low | Low | Left | Low | Low |

In the third act the required direction was right. The changed opening follows from ordinary operation throughout. If both final sites are high, even that wrong opening returns the required high. If the intervening reading is low, the third direction is left in both histories and the two openings and the two final readings agree. The term itself still changes from `1&0` to `0&0` in the wired version. An effect on an intermediate act can disappear at the output.

We predicted the mistake before construction. We had to improve the comparison. With *unequal* sites in the middle, the changed direction in the second act can change the mark on which the third is supposed to operate. Comparing final answers across those histories as though the inputs were the same would confound two changes. The [amendment](../../agenda/one-machine-test.md) specifies when to hold that reading fixed.

An ordinary calculation on a fixed correspondence can therefore misdirect an activity. This supplies an analogue of one aspect of an illusion. It does not show that Ada experiences an appearance, understands her own report or considers the correspondence mistaken. A device with a different lawful range could lack this particular effect.

## Why the direction alone leaves so much open

### Could B have obtained the difference any other way?

With no message and no earlier contact of this kind, all four pairs of settings can arise. Can two private switch rules open right only for two highs?

For low and low they must agree. For low and high they must agree too, so B has the same setting for low and high. For high and low they must agree, so A has that same setting for high. That forces agreement on high and high, where difference was required.

A single program with access to both readings can meet the requirement. Giving B a message reporting A's mark in time also works. Giving the same message to an additional part that knows nothing else and merely contributes a third switch to the parity does not. **The destination of the message matters.**

In the actual case it was the first sensory contact that made the difference. The general condition for the stated subsequent activity is that the possible returns at the first two sites must be disjoint, with a usable way of telling which set a return belongs to. Suppose the sites are always unlike, but nobody has told B which is high. Take B initially low.

| A | First sites | Shutter | Return to B |
| --- | --- | --- | --- |
| Low | Low, high | Left | Low |
| High | High, low | Right | Low |

B cannot distinguish the two cases. The next contact can again deliver either fresh value at both sites. The four-case impossibility returns. This is why a guarantee that the marks differ is insufficient. We checked all fifteen nonempty sets of possible first pairs. Only a fixed 01 or a fixed 10 permits the guarantee, **with the appropriate convention**. The built example uses 01 throughout. A later contact with a known orientation could reopen the matter.

### Did the stored value actually enter the third act?

Calculating something before the outcome and seeing a later answer agree with it was insufficient. We supplied three different rules. Each saved the first calculation and also repeated it at the time of the later use. We kept the two original marks available.

* One rule moves the reading head to the early result.
* A second reads the later result instead.
* The third checks both results. On agreement it uses the original marks to get the operand. On disagreement it uses the early result.

All three give the same ordinary directions. Here is what happened for A high, initial B low and a fresh high before *both*. We changed what the calculation delivered, keeping its original operands fixed.

| Change to deliveries | Read early | Read late | Recalculate on agreement |
| --- | --- | --- | --- |
| Neither | Right | Right | Right |
| Early alone | Left | Right | Left |
| Late alone | Right | Left | Right |
| Both | Left | Left | Right |

The third rule could pass either single change as if it were the first. Changing both exposes the difference. The [rules](../../experiments/one-machine/evidence/parts.py) and the [observed operations](../../experiments/one-machine/evidence/contacts.json) also show the actual head movement, cell read, term sent and reply received. The branch using the original marks applies a supplied finite table to them. Calling this *recalculation* makes no claim of a proof search. No finite selection of outward results can identify all possible hidden implementations.

The second mechanism kept the result even when it normally used the other one. A further device that recalculated without having saved anything is another mathematical possibility. Storage, access to a calculation, and actual dependence on that storage have to be separated.

### Did both parts use the word?

When both relevant marks are high, changing *different* to *both* changes only A's switch. The change in the joint action could leave B's use of the word untested. With A low and the fresh mark high, the change affects only B's switch. We made both substitutions at the same position and again one use later. Quoting the word instead caused neither switch to operate. The same participants could respond to a subsequent directive.

The grammar has just two operative words and two ways of presenting them. The wired and internal arithmetic versions agree in their ordinary behaviour. Only the wired version has a separate mathematical return that can be delayed, replaced or restored. In that version changing the term before evaluation could alter the result with the earlier marks held fixed. Altering the answer after evaluation could alter the setting with the term fixed.

### What did the investigator get wrong?

In the first implementation check I treated giving B the first opportunity to move as a guarantee that B committed first. When I withheld a mathematical reply, B had no available step. A could still commit. The shutter then waited for the second setting. The [proposal](../../agenda/one-machine-test.md) called for both orders in ordinary trials. The first examiner in local revision `b906444` went further by imposing that order even during a block. The corrected check requires A to commit before the withheld reply is supplied, even on a schedule that gives B priority. We changed the examiner alone. The same device continued after release. It required no restart. The incident is a small instance of the distinction under investigation.

## What generalises?

1. [When separate readings suffice](../../papers/acting-together.md). For arbitrary finite local views and binary switches coupled by parity, a group of circumstances can defeat every rule in a precise way. If every local record occurs an even number of times in its part and an odd number of right openings is required, that group is impossible. With free independent tables this condition finds every failure. A further proof gives the exact size of a smallest obstruction on independent inputs, including a larger class of additive couplings.
2. [What survives the first use](../../papers/continuing-access.md). For a continuing recipient keep the same local rules, include what each use consumes and check every permitted successor. With finite complete states between uses there is a finite cutoff. Having a working procedure for each future separately does not give a procedure for meeting them as they come. Giving B one permanent copy of A's unchanging mark can suffice for every future product. When information can travel only in the opposite direction, and the sites need not distinguish the openings, a fresh transmission can be required on every such use.
3. [One construction](../../papers/a-machine-for-many-senses.md). A fixed interpreter can realize any finite collection of the specified interacting tape processes with provision for later additions. It keeps private state private under the given local rules. This includes finite procedures and ones requiring more storage with longer inputs. It concerns the computation on available contacts. One finite physical box with no further access cannot retain an arbitrarily long record for every possible future use.

## What did Ada do?

**Sensing.** The independent mark and the bit returned by the detector came through different bounded contacts. The earlier registration and the mode of action could affect what a later contact delivered. A passive receiver can participate in an actively directed episode.

**Observing.** B applied a supplied distinction to these particular contacts. The role ascribed to the first return depended on B's own earlier setting. Its use on later occasions differed from that of the current mark. This gives us a specific application to examine. Whether *every* such use counts as a judgement for its recipient is still open.

**Perceiving.** The construction kept an earlier contribution separate from a succession of later contacts, combined it with the current one and could use the result to direct a fresh contact. Some joint effects required no stored comparison in either part. In the first implementation a particular saved relation made a difference. The correspondence, the enduring identity of A and the operation to apply were supplied.

The categories identify contributions to the activity. They need not pick out separate organs. The current work characterises their availability and use under stated restrictions. It has yet to explain how a previously unavailable *kind* of relation could enter the recipient's work. The distinction between the available parts and the means of combining them makes that a more precise question.
