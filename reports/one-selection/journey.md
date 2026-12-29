# How the other light makes a difference

[Overview](README.md) · [Conditions](conditions.md) · [Sources](sources.md)

## Before following either use

I picked two things to trace. On one arrival, Ada compares the present strength with the mean of the earlier strengths. On a later arrival, she registers whether a place has been visited before on that journey. I wanted one particular restriction, already made before either comparison, to matter to both. Merely finding the same movement rule in two calculations would fail.

The familiar five-display example failed in this order. On display four a strength comparison at place 0 changes with the journey. On display five place 0 must count as a return in both. The light was there a display ago. Reversing which measurement we take first gives a useful further case. It cannot rescue the original one.

## What enters

There are six places on a ring, numbered 0 through 5. Place 5 is next to 0. On each display the two lights can each stay or move one place. Two places are occupied. Every earlier light must continue exactly once.

Ada receives two views of sums over neighbouring places. If the six levels in order are a, b, c, d, e, f, the views are (a+b, c+d, e+f) and (f+a, b+c, d+e). A zero means no light. A positive level is 1, 2 or 3. Both views are given together. The designer supplies the separation procedure.

For example, the two opening views are both (1, 3, 0). The corresponding levels are (1, 0, 3, 0, 0, 0). Why are there no others? Any change preserving the six sums would have to alternate in sign with the same magnitude around the ring. At least one even place and one odd place are empty whenever there are only two lights. Either direction of change would give a negative level somewhere. This also settles every later display below. The views determine the occupied places here. They give no names to the lights.

## Make one difference on display two

Read each row from left to right. The numbers name places. On display one the light at 0 has strength 1 and the light at 2 has strength 3. Afterwards all strengths are 2.

| Case | First | Second | Third | Fourth |
| --- | --- | --- | --- | --- |
| A | 0 and 2 | 1 and **3** | 1 and 4 | 0 and 4 |
| B | 0 and 2 | 1 and **5** | 1 and 4 | 0 and 4 |

The input sums on display two change. The change is confined to the companion's position in the recovered display. In both cases, considered on its own, **1 can receive either of the two earlier histories**.

In A, only the light at 2 could have reached 3. So 1 takes the past from 0. In B, only the light at 0 could have reached 5. So 1 takes the past from 2.

Ada's procedure tests each proposed assignment as it comes. If a pair uses the same old place twice, the procedure skips that pair. For each pair that passes, the count of readings, their sum and the places visited go into the new entries. Several arrangements can proceed.

The order matters to the explanation. In A, the procedure takes 0 for 1 and 2 for 3 **before** it encounters the proposal to use 2 twice. In B the duplicated 0 comes first. In neither case does the rejection issue an instruction to take the other past. It keeps an additional arrangement out of the next step.

## Two new arrivals

After the second display, the entry at 1 already differs in two respects.

| At 1 | Count | Sum | Places visited |
| --- | --- | --- | --- |
| A | 2 | 1 + 2 = 3 | 0 and 1 |
| B | 2 | 3 + 2 = 5 | 1 and 2 |

**On display three**, only 1 can supply the history at 1. The new 2 is above the earlier mean of 1½ in A and below the mean of 2½ in B. In both it is a return to 1. The procedure separately extends the history using the input. The counts become 3, the sums 5 and 7. Visiting 1 again changes neither set of places.

**On display four**, only 1 can supply the history at 0. The earlier set contains 0 in A and omits it in B. The registration is a return in A and a first visit in B.

The other light goes to 4 and stays there. In both later transitions, distance alone forces every link. Neither comparison needs the later history of the other light. Its position on the **second** display had already done the relevant work.

## Follow the two operations

For each accepted assignment the procedure takes one earlier entry. It uses that entry to register differences and also to prepare the next entry. The register compares before the next entry adds the current reading. When display three arrives, the earlier total enters the strength comparison. The visit information travels through the separate update to the test at display four. The sign of the comparison at three never enters the test at four.

So there are fresh applications of the movement rule on displays three and four. What those applications can draw on has already been restricted. Neither starts from the earlier raw views. The assignment made on display two is no longer available as a separate instruction to consult.

The saved rows are 5855 and 5796 of the [motion record](../../experiments/what-changed/evidence/records/motion.jsonl.gz). They contain the input views and the last reports. The display-three results follow by hand from [the actual update](../../experiments/what-changed/evidence/circle.py) and [the two calculations](../../experiments/what-changed/evidence/course.py). An examiner's separate list of outside journeys plays no part in these calculations.
