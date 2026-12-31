# Can Ada rule out a movement without recognising a return?

31 December 2026 · [Interactive diagrams](Routes.html) · [Argument](../../papers/one-number.md) · [Procedures and records](../../experiments/local-permissions/README.md)

**Yes, under a definite condition.** Suppose each light in the earlier picture has to fill one position in the later picture, every position has to be filled once, and there is at least one way of doing it. Give Ada the contacts between possible neighbours in the two pictures. She can rule out every individual step that could not have occurred, without being given the name of any starting point or the ability to recognise that a signal came back to it.

There is a further difficulty. Even when all those exclusions are correct, a local recipient can be unable to distinguish **using exactly one of two alike steps**. It can determine whether both together are possible, and whether both can be omitted. The intermediate case can escape it. We can exhibit two pictures of the same shape where this happens. It matters who can use the arrangement and how.

## Start with the problem we already had

Give three earlier lights on each side. There are three later destinations on each side. One light on the right can reach a destination on the left. No light can go the other way.

If the light on the right crosses, only two destinations on the left are left for the three lights already there. So it cannot cross. Nine complete movements are possible. All nine avoid that step.

Our [previous field](../moving-square/README.md) still let red through that crossing. That field could block a route when some point had only one step available. It could also use a signal that came back to a particular starting point under particular conditions. Neither was effective here. We had given it separate ways of following the signals from different starts.

A natural reaction is to give it a more elaborate way of following those signals. But the question was whether it needed to follow one at all.

## Try doing without that provision

The two pictures are held fixed. At first every place has the same number, zero. Each step between an earlier and later place reports a small amount to both. Each place counts what it gets. A place receiving too little changes its number so that the steps touching it will tend to contribute more. A place receiving too much changes it the other way. The two ends can pull in different directions. The same operation happens everywhere.

Why should this have any bearing on the crossing?

1. Suppose the three earlier lights on the left are contributing a total of three units. They have nowhere to contribute except to the three destinations on the left.
2. Suppose those destinations together receive only three units. Nothing can have been contributed from the right.
3. We require every open step to contribute at least a small amount. So the crossing cannot remain open once the totals are sufficiently close to three. There will be no room even for that small amount.

The difficult part is to get close enough, and in the process **never close a step which could occur in even one complete movement**. It would be easy to retain one possible movement and throw out the rest.

[The argument](../../papers/one-number.md) gives a way of doing it. On **any** finite arrangement under these conditions, each place need retain one whole number, possibly negative. Each step need retain whether it has already closed. The designer supplies a bound on the number of places, enough room for the numbers, a common timing and the rule of change. The argument shows two things separately. Every exclusion is safe from the moment it occurs. By the supplied time every impossible step will have been excluded. A step still open earlier might have to close later.

Ada never receives the numbers three and three for the particular group above. She is never given a list of which places are in that group. The addition in the example is ours. Her operation counts only at each place. What makes it work is that a contribution along a step is registered at **both** ends. The same facts that restrict what can be contributed are effective in the local changes.

Two control cases matter. If we remove the minimum contribution but retain the rest of the calculation, a crossing between two small squares stays open. If we treat a negative difference as sufficient reason for exclusion, a different case with five lights loses a step that could occur. The amount on a step is no estimate of how often something really moved that way.

## The cause can cease while its effect continues

Use the two groups of three again. Here are the actual numbers on the crossing for the version which remembers a closure. An earlier number minus a later number of −15,552 or less closes the step.

| After how many changes of the whole arrangement | Earlier | Later | Difference | Crossing |
| ---: | ---: | ---: | ---: | --- |
| 4,561 | −7,775 | 7,775 | −15,550 | Open |
| 4,562 | −7,777 | 7,777 | −15,554 | Closes |
| 4,563 | −7,767 | 7,767 | −15,534 | Closed |
| 4,573 | −7,748 | 7,748 | −15,496 | Closed |

At round 4,562 either end changing on its own would have brought the difference exactly to the threshold. We checked by restoring each earlier number separately at that same round. Only restoring both prevented the exclusion there.

The two ends have now stopped receiving the small contribution from that step. This changes both numbers. **The very next time, the condition that closed the crossing no longer holds.**

Does the remembered closure actually affect the next use? At the colour read we left the pictures and the final numbers unchanged and erased just that closure on a copy. Red went through. Restoring the original state stopped it. If we instead prevented the closure for only the first round when it would have happened, it occurred a round later.

There is a complication. The same destination could also receive red from another source. We made that neighbour red. Now the destination received red in both cases. Yet changing the closure still changed whether the first source contributed. The last response alone would have missed the difference.

We also tried an arrangement with a different rule of change that continued to use the numbers alone. It excluded the same crossing without needing a record of a previous closure. So we can be quite specific. The first effect persisted and did work in one of the constructions. That does not make that particular means of remembering a requirement for every machine. [Detailed comparisons](../../experiments/local-permissions/evidence/cause.json)

## What did the ordinary changing connections do?

There are two different constructions here. The preceding examples ran the integer rules. We can show how to give the pulse field enough fresh sites and enough preparation to perform a bounded number of such operations. We have not run that enormous field. Instead we tried a smaller rule on the actual pulse and connection equations we had been using.

Follow [the second diagram](Routes.html#earlier). This field has 284 sites. The place marked R has two neighbours. Each of those has at least three neighbours. Another place S lacks that condition. A response to R helps another site U store a condition that later keeps its red signal from reaching V. Each of these letters is a label on our drawing. No contact supplies the letters.

How do we know which part does the work? Just exchanging what was stored at U and W affected the two later routes in the predicted way. Yet there were two other local ways to form those stored responses that would have had exactly that effect. Neither needed the earlier pulse at R.

We made two further comparisons.

* We withheld R's pulse when it was to be used, leaving the already written condition at R intact. The crossing opened. Suppressing S, already silent, left the entire field unchanged. On a copy R was still able to respond when recalled again. We had prevented a use without erasing its source.
* We gave the same apparatus a filled two-by-four rectangle. In this picture the two substitutes would stop four possible steps. The field passed all of them. There are five possible complete movements.

We let earlier places be red or unmarked in every combination, after the routes had already formed. On the main two rectangles this gave 64 colourings.

| What we changed | Colourings where a contribution changed | Colourings where the receiving response changed |
| --- | ---: | ---: |
| Withheld the silent S | 0 | 0 |
| Withheld R during the earlier recall | 32 | 8 |
| Exchanged the stored responses at R and S | 48 | 16 |
| Exchanged the later responses at U and W | 48 | 16 |

Those last two changes had the same effect on the routes. They left different conditions inside. The first exchange changed four of the later responses at the point of storage. The second changed two. Conversely when we directly produced the two changed responses as they were being written, the entire state after the next clearing pulse agreed with the exchange of their gains. A different past need not leave a detectable difference everywhere.

We then tried the earlier response on the opposite side of the same crossing. Call that place T. Withholding T alone gave exactly the same deliveries as withholding R alone, in all 64 colourings. Yet it removed a different pair of later responses. Could we put back the one response that mattered?

* After withholding R, restoring the response at U blocked the crossing again. Restoring only the other affected response did nothing to the crossing.
* After withholding T, it took a response at V to restore the block.
* After withholding both, we had to restore both U and V. Restoring the lost use need never restore the entire earlier state of the connections.

[The new checks](../../experiments/local-permissions/evidence/restore.json) include every subset of the four responses restored, and losing one response directly. The same change in the signal delivered can have different causes and require different corrections.

[The full record](../../experiments/local-permissions/evidence/physical.json) covers the three geometrically distinct ways the rectangles can meet. But the small rule fails on a simpler arrangement of two joined unit squares. The earlier field which followed returns could deal with those. The integer rules cover both. We cannot transfer an ability from one of these constructions to the others by calling all three Ada.

## Something the whole arrangement contains but a place in it cannot tell

Now draw a large square loop with one little square attached by a single link at each of two opposite corners. No movement can use either of the two joining links. The three loops can each move in two ways. That gives eight movements. Make two identical marks on steps in this drawing.

* In the first case put one mark on each little square.
* In the second put the two marks on opposite steps of the large loop. Exchange the earlier and later roles of the lights as shown in [the third diagram](Routes.html#together).

Each marked step is possible in each case. Both together are possible. Both absent are possible. **Could exactly one occur?** On two different squares it could. One can change which steps are used on one square without changing the other. Around a single loop, one step forces the next to be omitted, then the next to be used. By the time we reach the opposite mark, its use has been settled. Here the marks must agree.

Why can a place inside Ada miss this? Turn on the letters in the diagram. Each occurs twice in each picture. Compare the contacts made at any A. In both pictures they include one B along a marked step, one D and one E. The same agreement holds for each of the other letters. The places have no access to these letters, positions or headings. They can count equal reports separately. They begin with the same earlier or later role at corresponding places. They receive the same kinds of reports over the same kinds of contacts. So they change together. This remains true however often the reports are exchanged. [Each movement and each contact](../../experiments/local-permissions/evidence/projection.json) can be checked.

The arrangement does contain the relation. Someone able to trace who is joined to whom can recover it. What we have shown is that the particular **means of access** of each place cannot distinguish those relations. This is a reason to consider the arrangement itself when asking what information a representation contains. It is equally a reason to specify what can have an effect on which part of the machine.

## Why a bound on size matters

A step of a four-point square is possible. If we look instead at the middle of a straight path with four, eight, twelve or any multiple of four points, that middle step is impossible. The ends have to be paired inwards. Until a signal from an end has reached the middle, its two places have all the local reports they would have received on the square.

There is a reverse example. A step joining two square perimeters is impossible. Replace the figure by a long ladder with successive stretches of rail that have the contacts of the perimeters. The corresponding step is a possible rung. No fixed time of deciding against the first step works for every such ladder. The longest pair we checked had the same local records at the two ends of the step for 128 rounds. [Both families](../../papers/one-number.md#what-the-clock-gives) can be extended as far as desired.

So there is a distinction between **getting to an answer that will no longer change** and **having a way of recognising that no further change is needed**. In a film of unknown size, Ada could run the rule again under successively larger assumed bounds. Eventually all subsequent answers would agree with the individual possibilities. This need never tell her which read was the first safe one. The limitation concerns these local inputs. Size information, access to further relations or a signal announcing completion would change what is available.

## What we checked, and a small surprise

For the two arithmetic rules, we tested all simple graphs with up to four lights on each side. For the largest size we ran one representative of each way of renaming the lights and checked the correspondence with every labelled movement list. For the smaller sizes we ran all the legal cases including the empty pair. This gave 405 calculations per rule. There were another 633 on connected grid shapes with two or more contacts at each place and up to seven lights on each side. Rotations, reflections and translations were identified. The two families can overlap. On every executed case each possible step remained available throughout. Every impossible one was excluded by the final read. [The record](../../experiments/local-permissions/evidence/survey.json) is a check of the procedures. The general reason is in the proof.

One detail prompted a closer look. In the grid family, one possible step ended with a negative difference under each rule. It was the same step. Take a four-by-four square and remove the two right-hand corners. The step between the middle two rows in column three occurs in one of twelve movements. [Try finding it](Routes.html#sign). It remains possible even though both of these rules **must** end with a negative difference there, however much we increase the provision for precision. [The argument](../../papers/negative-step.md) uses three neighbouring steps to bound what can happen on the fourth. The negative number is part of the process of changing the arrangement. It cannot be read as evidence against that particular movement.

## What this contributes to the theory

We can now separate at least four things.

1. Which differences the contacts can convey. One example is whether a place can be affected twice when identical reports arrive. If it can receive only the set of different reports, with no other way to know how many contacts it has, a four-point path already defeats the task.
2. Which differences are made in the process. One earlier threshold crossing creates a lasting condition. It need not still be occurring when its effect matters.
3. Which relations are preserved by the arrangement of those conditions. Even after impossible steps have been removed, every permissible complete movement can be reconstructed by a reader that retains their incidence.
4. Which of those relations another part can actually use. For the two identically marked steps, every local recipient has a counterpart with the same history in the other film. No uniform local read can therefore be relied upon to indicate the difference. Looking up a fixed coordinate would be a different provision. And the red signal gives a case in which an actual change of use leaves the final response alone.

These differences matter for the relation between sensing, observation and perception. None of the local mechanisms needs to ask whether a movement is justified. We supplied the rules, a way of distinguishing times, and a way of preserving a meeting at the same place. Under those provisions an automatic restriction about several places can arise and change a later contribution. Giving a name to what happened comes afterwards. We have no reason to assign every such restriction to a separate organ or to say that the full work of perception has appeared.

We already have a sufficient extra provision in the marked example. Give one of the two marks a different kind. Omit that mark's step and examine the second. Four movements remain in each film. Two use the second mark in the first film, none in the other. This follows from the recorded movements. It is not a new pulse trial. [The general reason](../../papers/one-number.md#when-the-marks-can-be-told-apart) also covers cases where deleting a step would have made a movement impossible.

We had restricted the senses even further by denying them a way of telling a straight continuation from a turn. [Could a local distinction of direction](../../agenda/relative-turn/question.md) make the joint difference available without giving the two marks different names? That is a question about the contents available to an ongoing activity. Whether an unseen object really persisted, and whether Ada could criticise her way of identifying it, are further issues.
