# What can an empty place contribute?

[Main report](README.md) · [Programme](programme.md)

## A deduction about one bounded sense

This is a way to criticise the theory on paper. No scanner has been built or run. Use a **line** of seven places, 0 through 6. The only contact samples one known place per beat. A working scan gives zero for an empty place or the light's strength, 1, 2 or 3. A known failure to sample advances time with no exclusion. No names or complete displays arrive.

Grant two persistent lights, one place of movement at most per beat, no shared place on a beat and arbitrary changes of strength. They may stay put or pass each other between beats. Also grant the scan schedule, a reliable indication of missed scans, a common scale and the update rule. Begin with every admissible pair of positions. Extend by allowable movements and reject continuations that disagree with the scan. For a positive reading compare with the mean of earlier **sampled positive readings of this light** on that continuation before adding this one. With none earlier, register a first reading.

| Beat | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Place scanned | 1 | 5 | 3 | 3 | 0 | 6 | 3 |
| A | 1 | 3 | 0 | 2 | 2 | 0 | 2 |
| B | 1 | 3 | 0 | 2 | 0 | 2 | 2 |

The first two readings must be of different lights. The second place is four steps from the first and only one beat has passed. At beat 3 either light can account for the central 2. The two rows share all the contacts up to that point.

**A.** Only the first light can reach place 0 at beat 4. From place 5 at beat 1 the other would need five moves in three beats. The light at 0 cannot supply either central 2, three places away with one or two beats to travel. Both central readings therefore belong to the second light. The final 2 is below the mean of 3 and 2.

**B.** For the first light to reach 6 at beat 5 it would need every step from 1 to 6. This puts it at 3 at beat 2. That place was empty. So the second light is at 6 at beat 5. It cannot have supplied either central 2. The final 2 belongs to the first light and is above the mean of 1 and 2.

Witnesses in order of first detection follow. Each digit gives a place at one beat.

| Circumstance | First light | Second light | Final comparison on these paths |
| --- | --- | --- | --- |
| A | 1111000 | 5543333 | Below |
| B | 1123333 | 5555566 | Above |
| B with beat 2 unsampled | 1234566 | 5543333 | Below |
| B with one extra step allowed | 1224566 | 5543333 | Below |

## What would defeat a simpler account?

- Erase only the sample at beat 2. A still forces below. B now permits the second and third rows of the witness table, so both directions remain possible. Treating a missed scan as an observed zero would conceal this difference.
- With beat 2 still missing in B, make the last reading 3. The endpoint again leaves both central readings to the other light. Its previous mean is either 1.5 or 2.5. An increase follows without identifying that light. Requiring unique identity before every comparison fails.
- Exchange just the opening strengths in the full A and B histories. The directions reverse. A fixed instruction to report a rise or a fall according to which end lit up fails. A rule consulting both the end and the earlier strengths remains possible.
- Make both endpoints positive at beats 4 and 5. They require different lights. Neither could have been at the centre at beat 3. Two lights cannot supply these readings. No continuation survives. An apparatus might send the same silence for this conflict and for indecision. Silence alone would not tell us which happened.

The agreement up to beat 3 and the two possible endings defeat a rule that attaches that reading irrevocably to a single starter if it must preserve the exact assignment in both cases. They leave open waiting for the endpoint, revising the attachment or calculating afresh. The change concerns what can be done **later** with the reading. Nothing changes a signal already sent.

## A fallible organisation

The last witness allows a single move from 2 to 4 in the outside world. The place scanned at beat 2 really is empty. All the B readings agree. The actual central light is the second one. A recipient still applying the original one-step rule excludes that history and gives only above. A different fault, a false zero on the third witness, could produce the same deliveries. If the two histories have identical effects on the recipient, their cause cannot be distinguished from these effects alone.

This separates a wrong attachment from a conflict the recipient can register. A perfectly consistent arrangement inside the recipient may be false of the world. The failure of our explanation of a recipient and the recipient's failure to follow a light are different events.

## What a further sense could change

Remove the fixed number of lights. Retain a constant population and strengths of at least 1. A simultaneous whole-line sum of 2 at beat 0 bounds the population by two. The first two focal readings require at least two. Together they recover the former restriction without sending a name.

A sum of 3 at beat 0 allows two lights in A with initial strengths 1 and 2. It also allows three, initially all at 1, with paths 1123333, 5555555 and 0000000. The third supplies the 2 at place 0 at beat 4. The first now accounts for both central readings. Both comparisons are possible.

Now replace the whole-line sum with two partial readings. A sum for places 3 to 6 at beat 0 and a sum for 0 to 2 at beat 3 can each be 1 in the three-light history. The moving light misses both parts. Two-light A can also give those two sums of 1. Treating these partial readings as a simultaneous complete total would falsely exclude the third light.

This argument works for any number of channels by specifying which variations can reach which use together, at what time, and under what conditions. An independently available extra record can be ignored if every old contact and route remains intact. A working device may instead combine it incorrectly, reset a counter or change its next contact. The count of senses by itself predicts none of this.
