# What kept firing?

31 December 2026 · [Interactive reader](Lights.html) · [What two pictures can tell us](../../papers/how-far-can-agreement-depend.md) · [Why the pulses continued](../../papers/what-kept-firing.md) · [Experiments and reproduction](../../experiments/simultaneous-lights/README.md)

Show Ada two lights side by side. Move them one step together. Leave the pictures off and let every visual position continue to respond to the others.

On a ring of fifteen positions the activity stops. On a ring of sixteen it can continue indefinitely.

Now move the lights the opposite way, across the same three places. **The continuing pulses are identical.** So are the increases made on each return. Different earlier changes remain in the connections.

I think that last distinction matters most. Watching a pattern persist does not tell us which aspects of the original movement are still available. To find out we have to say who could use them and how.

## What we gave Ada

Imagine the numbered positions going round in a circle. On seven places, 6 and 0 are neighbours. A picture written 603 means the three places 6, 0 and 3 are lit together. The order of the digits in a picture has no significance. In 603→012 the arrow separates the earlier picture from the later one.

We arranged for each light to move exactly one place to one side or the other. No lights appeared or vanished. Two could exchange places. Two could never occupy the same place in one picture. Ada got the pictures without the arrows showing the actual steps. We retained the arrows for checking.

We supplied the spatial arrangement, the difference between the two picture times, a succession of opportunities for particular sites to respond, and the starting strengths of their connections. This is a substantial part of the construction. In particular we gave the visual sites a way of distinguishing their neighbours from more distant sites.

Each site has the same rule.

1. A high input forces a pulse. A low input prevents one.
2. With an intermediate input the site compares the connections to the **other** sites that just fired with its connections to all other sites. It fires if the former are weaker on average. A tie or no arrivals leaves it quiet.
3. Once every response has been determined, each site firing with others gains one unit in total. It divides that unit equally among the connections to the others that fired. Firing alone changes no connection.

A stronger connection to someone who fires can therefore *reduce* the next response to them. The same change raises the average over the whole row and can *increase* the response to somebody else.

## The question we started with

When two neighbouring lights finish moving, can the movement change **which neighbour's later signal affects a particular place**?

Consider 603→012. On seven positions the only possible moves are

```text
6 to 0    0 to 1    3 to 2
 right     right      left
```

The arrivals at 0 and 1 moved the same way. The arrivals at 1 and 2 went opposite ways. We constructed a field in which a later pulse at either end of the first gap can reach the other end. A pulse cannot get across the second gap in either direction. There is no later signal until the field has already changed. We can then use separate copies of that same state to send from different places.

Keep the last picture fixed at 012. Ask which sender can now make place 1 fire.

| Earlier picture | From 0 | From 2 |
| --- | --- | --- |
| 601 | Yes | Yes |
| 603 | Yes | No |
| 623 | No | Yes |
| 612 | No | No |

In the middle two cases place 1 was dark and then lit. Its personal history of light is identical. So is the last picture. Even the number of senders that can affect it is the same. What has changed is **which** sender can affect it. This was the difference the earlier work with separate presentations of movement could leave open.

The same four cases also work in reverse. Send from 1 and look at 0 and 2. The film establishes the two directions across any particular gap together. This is one limited meaning of a boundary. It can prevent this transmission across that gap. It does not establish a contour around an object or that every adjoining pair with common movement belongs to one object.

## Why the final response is insufficient to say how it happened

We built three arrangements with the same final responses on the three-light comparison.

* In one, a site at each gap that will be closed fires with every possible sender. This increases the strengths on those connections. The later signal cannot get through.
* In another, the site at each gap that will be open fires with a common helper. This changes its average connection strength. **No connection to a sender has to increase.**
* In a third, the visual sites themselves can send and receive. They use twelve further sites in total, however many positions there are. Whether they fired together on earlier visits can now matter directly on the connection between them.

A fourth calculation keeps both pictures and waits for the sender before working out any of this. It too gives the same final answers. It is a comparison made by the investigator.

We checked what each field actually used. For example, after 612→012 in the first field no gap lets a later pulse through. Make the site at gap 01 fire twice with sender 1 and clear the pulses. A pulse from 0 can now affect 1. The link from 0 to the gap has not changed. The other direction still fails. The increase with one partner altered the effect of the other. This was a further intervention we supplied.

In the third arrangement, after 603→012, we increased the strength between visual sites 0 and 1 while holding every row total fixed by balancing other connections. The response across that gap disappeared. Restoring the entries restored the response. With the original entries intact, withholding an actual arrival can also remove a response. These are ways of distinguishing what the mechanism used under those particular conditions.

## How much of the film did the arrangement keep?

On seven positions there are 210 legal three-light films. In the third arrangement, just the marks left on neighbouring visual connections, together with a record of the last picture, let us reconstruct all 210. Erasing many distant changes while preserving specified row totals left the film recoverable.

We then did something more severe. Keep the marks for the last picture, specified totals, and the new strengths between neighbouring visual places that were **both lit in the last picture**. Restore the other changes to their starting values, compensating through a quiet site. Now the 210 films leave 112 distinct states. For the later signal there are only 15 distinct patterns of answers across all places. At place 1 alone there are just the four above.

Take 603→014 and 123→014. The lights arriving at 0 and 1 went right together in one film and left together in the other. After the second edit the *entire states* are equal. In both, the signal still crosses 01. Whatever that use needs can survive loss of the common direction. By contrast 601→012 and 123→012 leave different edited states and still give the same later answers.

The reductions were our edits. We did not observe Ada deciding which information to discard. Equality of the complete edited states is stronger than equality of one set of responses. Neither prevents fresh information from supplying a distinction later.

## What we had missed when specifying three lights

We tried two lights on the third arrangement and left out the later sender. The arrangement still produced pulses. It had been designed for a different number of lights. We investigated this exception in its own right.

A visit below is one opportunity for the sites to respond and change their connections. There are 28 in the original construction. The pictures occur on visits 1 and 2. The rest are the same for every film when there is no sender. After visit 28 we kept all visual sites at the same intermediate input, and every additional site low. The uniform stimulation is part of the conditions.

Take 01→12. Both lights moved right. Compare the places that fired.

| Visit | Fifteen positions | Sixteen positions |
| --- | --- | --- |
| 9, after the first picture is brought back | 0 and 1 | 0 and 1 |
| 14, when the second is brought back | 1 and 2 | 0, 1 and 2 |
| 15 | 1 and 2 | 1 |
| 28, end of the original sequence | 1 and 2 | 1 |
| 29 | 1 and 2 | 0 and 2 |
| 30 | 1 and 2 | 1 |
| 31 | None | 0 and 2 |
| 32 | None | 1 |

At 9, places 0 and 1 fired together. Place 0's average rose. On 14 a signal representing the later picture reaches 0. The earlier change makes the difference between a tie on fifteen positions and a small positive amount on sixteen. So on sixteen, place 0 joins 1 and 2. This extra place is close to 1 and distant from 2. Only the centre fires next. One place firing alone leaves no new increase.

**One change has prevented another change from happening.** We can distinguish this from simply adding up the increases at the end.

| Sixteen places, 01→12 | Who fires at 28? |
| --- | --- |
| Leave all changes in place | 1 |
| Allow the pulses at 9 but prevent their increase | 1 and 2 |
| Allow that increase, then remove it just before 28 | Nobody |

In the last case the opportunity for the pair to write together on 15 has already passed. Removing the change that prevented them doing so cannot restore that opportunity. We subtracted the single unit added at 9. Returning the whole connection to an earlier strength would also erase later changes and can give a different result.

[Keeping the two gains separately](../../experiments/simultaneous-lights/evidence/row_effects.json) reveals another distinction. Move the increase onto a connection between 0 and an always quiet place. The extra response at 14 still happens, but nobody fires at 28. Keep the increase only at 1 instead, using a connection to the same quiet place. Now both 1 and 2 fire at 28. Keep both separate gains and every pulse through 34 agrees with the original film. In these conditions it matters which two rows changed. The particular connection between 0 and 1 did not have to carry the increase.

## Why the pulses can go on indefinitely

When just 1 fires on 28 it can excite both its neighbours. Those neighbours fire together. They are too far from one another to respond to one another, but both can excite 1.

Each time this happens only the strength between 0 and 2 increases. This moves their input from one another farther below the firing threshold. It raises each one's response to 1. The connections used by 1 stay the same. Every repetition preserves all the signs needed for the next repetition. That gives an argument for any number of returns, beyond the number we could run.

By contrast, when two neighbours keep firing together their shared connection grows faster than their averages. The very activity that keeps the pair going soon stops it.

The [derivation](../../papers/what-kept-firing.md) gives the full conditions. Separated endings give silence at 28. An exchange stops at 29. Arrival from opposite outsides stops by 31. Only a common shift of neighbours on sixteen or more positions gives continuing activity under the stated conditions. Exact strengths can grow without bound. We have assumed neither decay nor a limit on them.

## Did another part of Ada use it?

Yes, in a restricted sense. On a copy we gave one existing site, p, an opportunity to respond at 32. If any visual pulse from 31 reached it, it fired. Either of the two pulses was enough. Clearing the pulses can prevent that response with the table still present. Restoring p's own initial connections leaves the ordinary result intact.

On the specified films with at least sixteen places this late response separates a common shift of neighbours from every other outcome. The following checks explain why I would stop there.

* Give p an earlier opportunity on 29. It responds to any adjacent ending, including an exchange.
* With no film at all, impose a single pulse and the alternation can start. Impose two neighbouring pulses instead. Then p can respond on 32 although the uninterrupted activity stops on 33.
* After the lights came in from outside, keep one position quiet on 29 only. A later response can now be present. Freezing the connections after 28 can also keep a pair going that should have stopped.
* For the two lights ending next to each other, the common shift is exactly the case in which one place was lit twice. A comparison of overlap would give the same category without working out two individual directions.

On smaller rings that same late response is always absent under the original conditions. The visual sites use the changed connections. The late site uses a pulse. We are the ones who relate the response to a movement in the world. A judgement about why the activity occurred, how long it will last or what individual moved would require further evidence.

## What follows for a primitive visual system?

The most general result here concerns the pictures before we decide how to build a receiver. For up to K moving lights on at least 2K−1 positions, the relation between two adjacent arrivals can depend on readings as far out as **K−2 places from the pair**. That distance always suffices and can be necessary. For three lights we need just one further place on either side. On densely lit even rings there are films for which both complete pictures leave the answer open.

There is also a difference between information absent from the pictures and information lost by the receiver. On eight positions, for example, two particular films each have only one possible assignment. Yet they have identical totals of visits at every position. In one the two arrivals agree and in the other they are opposed. We can say [exactly when adding the visits can do this](../../papers/how-far-can-agreement-depend.md), and how many of their times might have to be recovered.

We have an example of a boundary in the operations of the field. We also have an example of a continuing activity whose pulses and new changes agree even though earlier changes still differ. Neither requires Ada to have a question about the film. The question of an object's identity remains ours.

**Next.** In 01→12 and 12→01 on sixteen positions, can an ordinary subsequent process affect the newly reached place in each case, without our naming that place for it? A recipient need not call either direction “right” or “left” to act differently at the two locations. The first thing to check is whether a record of the final picture alone, or of the starting picture alone, would already do the work attributed to movement.

## Reproduce or challenge it

* [Reader for a phone or desktop](Lights.html). Switch the size, withhold an increase or remove it later, and try films with no shift. The displayed pulses come from the field. The arrows in the fully lit example belong to the external record.
* [What can be deduced from the pictures](../../papers/how-far-can-agreement-depend.md) and [the persistence argument](../../papers/what-kept-firing.md).
* [Methods, earlier conjectures, failed expectations, programs and results](../../experiments/simultaneous-lights/README.md). The three-light tests of the twelve-helper arrangement included 3,030 films over seven to eleven places. The continuation checks included 4,251 two-light histories per preparation over seven to nineteen places, with additional larger examples. These counts describe coverage.
* [Build the reader](../../tools/read_lights.py) and [compare it to the independent reconstruction](../../tools/check_lights.py). The proofs and finite comparisons here did not require a GPU. The separate evolving-groups survey concerns a different machine.
