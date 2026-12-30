# The record and what must later be reproduced

30 December 2026 · Revised [question after review](../field-of-view/catalogue-question.md). Before trials. Follow [the two-exposure law](../../papers/how-much-of-the-picture.md). Camera h×w, h,w≥1, binary pictures X,Y, no wrapping, exterior unread, at most k distinct velocities in {−1,0,1}² across a film including rest, 1≤k≤9. Contributions have no capacity limit and any compatible set of paths can coexist within the movement allowance. Films here are guaranteed possible and all in-camera readings are measured.

## What is given to the next operation?

The camera, the law and k are common. Give a fixed table of yes or no answers for **every** measured position as a possible earlier source, paired with each velocity. Include departures. Yes means that this path appears in at least one legal realisation of this movie. The receiver gets this table at a defined time after the measurements. No data are supplied through the order, length or omission of questions. No later light addresses, time of computation, histograms or other internal states are available unless stated. In particular this is not a claim that the earlier two-operation device discarded its list of all later lights.

A family specifies at most one velocity per earlier position in the field. Is there one realisation containing them all? Include all such families, even when obviously impossible because they require too many velocities or begin in darkness. The empty family passes. Families may include exits. The table of order d gives all answers for families of size at most d. The full table is just one mathematical specification of an operation. A separate circuit test must elicit an actual change in later activity. There is no question-asking act inside the sensory arrangement.

## Two different minimum problems

1. For fixed k, what least d suffices across all rectangles and all compatible pairs to determine the full table from the table of order d? Sufficient means any two equal input tables for the same size and k give equal full tables.
2. Given the order-one table, what least number of **additional binary places** suffices in the worst case across all rectangles at that k? Any exact, deterministic encoding before use and decoding afterwards is allowed. No external readings. For each size and one-table count distinct **full answers** over the compatible pairs sharing it. A b-place bound is possible exactly when every such count is at most 2^b. The upper direction may use a separate fixed code for each input table, agreed in advance. It cannot supply which actual code word to use. Require a construction or proof and examples exceeding 2^(b−1) when b>0.

## First hand bounds to check

One representative per different requested velocity suffices once each endpoint passes. Hence d≤k. Singles determine X and at least the later lights with some possible inside supplier. A remaining Y light can only come from outside in any realisation. Its entry requirement depends only on which sides meet at its position. For h,w≥2 those types give four possible single-side requirements and four possible corner requirements. At a corner either of two adjacent sides suffices. Delete a corner clause when an incident side is already required. The proposed number of descriptions is at most 16+16+10+4+1=47 by the number of individual side requirements. For a single strip there are at most the two ends and the interior, with coincident sides included. For k≥5 a k-element set automatically meets a corner's five possible velocities. For k≥7 this holds for all the exterior clauses.

The k=2 case deserves a separate examination. Two different singleton answers constrain which sets of two velocities can remain. It may be impossible for all 47 descriptions to be distinguished at a fixed order-one table. Distinguish an upper bound using arbitrary lists from one actually realisable in pictures. Consider what happens when all possible exterior arrivals are also recorded. An answer to the storage question alone gives no evidence of an actual computation.

## External controls

A comparison of two pictures with different numbers of detected late lights leaves an easy alternative. Try one with the same number. Vary outside entries separately from missing bright observations. Distinguish the case where a recipient has all later addresses, the list of all feasible entry paths, or just the compulsory visible-source paths in addition to the specified record. No training or objective. A pair of different full tables with the same proposed sufficient record defeats the corresponding upper bound. A hidden difference in a free input defeats a claimed lower example.
