# Where did the red go?

31 December 2026 · [Try changing a colour](Earlier-colours.html) · [The argument](../../papers/earlier-colours.md) · [Records and replay](../../experiments/earlier-colour/README.md)

Three lights occupy places 1, 3 and 5. Their colours are blue, red and blue. In the next picture places 0, 2 and 4 are bright. The second picture contains **no colour**.

Each light moved one place. No two could occupy the same place, and no light appeared or disappeared.

Where could the red have gone? Either 2 or 4 is close enough to 3. But 1 was the only earlier light that could reach 0. So 1 is unavailable for 2. Only 3 is left. Consequently the red had to go to 2.

That was our deduction. We wanted to know what a particular arrangement would do before we read its responses.

## What happened in Ada

An earlier red contact at 3 changed the connections there. At the second picture, a common signal allowed the earlier colours to become active again, along with the newly bright places. The prepared field allows movements between neighbouring places at those two times. Some movements were ruled out immediately because one end had been dark.

Two further signals mattered. One was associated with the only way to reach 0. It prevented the early blue at 1 from reaching 2. The other was associated with 5 having only 4 available. It prevented the red at 3 from reaching 4.

Only red then reached 2. Only blue reached 4. Red could already reach 2 before those two signals. What they changed was which **other colours** could get through.

The arrangement includes a site that can fire when 3 has to go to 2. **It had never fired.** We had expected the two processes to finish together. Before running the test we found a flaw in that expectation. In a separate copy we allowed an extra round **before** reading the colours. Only then did the site fire. The same colours got through on both schedules. Across all 2,116 films on eight places, with one colouring per film, an extra round added one such signal in 608 films, two in 64 and none in the rest. Every delivery stayed the same.

A system can use the result of removing alternatives before a separate part of that system has registered the surviving possibility as compulsory. Here the connection for the surviving possibility had been available from the start. What the field had to form was a change to the alternatives.

## What we changed

These comparisons start from the same two pictures. The first and last were ordinary continuations. The interventions in between were made by us on separate copies.

| Condition | Response at 2 | Response at 4 |
| --- | --- | --- |
| Usual opportunity for competing signals to act | Red | Blue |
| Read before that opportunity | Red and blue | Red and blue |
| Interrupt just the influence of the movement into 0 on the route from 1 to 2 | Red and blue | Blue |
| Exchange which of the two routes into 2 is blocked at the read | Blue | Blue |
| Restore that exchange | Red | Blue |

We varied the earlier colours independently too. With both pictures of brightness fixed, changing the early colour at 3 changed what was received at 2. After the exchange it was the early colour at 1 that mattered there. Changing the colour at 5 still affected 4. The two roles could be changed separately even though, in the unaltered film, all three movements had to have the same direction.

There is an important difference between missing a signal and changing a connection. The response at a site depends in part on the average strength of all its connections. Altering just one of those strengths changes that average too. In the example, withholding the particular signal gave an input of zero and the blocking site stayed quiet. Changing the strength by the seemingly corresponding amount left a small positive input, 1/36, and the site still fired. Compensating the change on another connection restored the zero.

## A distinction that depends on a distant change

On sixteen places try these two early pictures. In each film, exactly the places that were dark in the first picture light up in the second.

| First picture | What reaches 2 | What reaches 9 |
| --- | --- | --- |
| 1, 3, 5, 6, 8, 10, 12, 15 | From 3 | From 8 |
| 1, 3, 5, 8, 10, 12, 14, 15 | From 1 | From 10 |

Each place is lit once in either film. Four lights move one way and four move the other way. At 2 and 9 the pictures agree for two places on each side. Nevertheless, each receives a different earlier contribution. The field gave the corresponding effects in all 256 allocations of red and blue in each film.

A single common direction could not explain both responses. A direction for each separate chain of possibilities is still a serious alternative. The local exchange above shows what the actual arrangement used. It leaves open what another arrangement could do with a much shorter record.

## How much would have to be retained?

Return to places 1, 3 and 5. Their possible later places are 0, 2, 4 and 6. Exactly one must stay empty. Once we know which one, the movements follow. We can apply the same argument to sequences of any length with a vacant earlier place at each end.

Suppose we only care what can reach 2 and 4, which must both be bright later. Then the vacancy is either at 0 or at 6. **One distinction suffices for both movements.** Given the earlier colours, a circuit keeping a single record of that distinction could reproduce both ordinary responses. A separate route in the field for each potential movement was our provision. Its presence is no argument for its necessity in every other design.

We can also bound how many uses could vary together. Hold the earlier picture fixed. Select any set of places newly lit between two earlier lights, and require every one of them to be lit in all the films being compared. A ring with nine places permits up to eight different patterns of where the earlier contributions came from at those places. With ten places the largest number is only six. Allowing an extra position forces two of the formerly independent regions to compete if we try to keep three such independent distinctions. The [general calculation](../../agenda/which-neighbour/vacancies.md) gives the exact bound for every size from seven up.

## What remains unresolved?

Put a fourth early light at 7 on the eight-place ring. Let every even place be bright later. There are two complete movements. All four lights go one way or they all go the other. Either early neighbour can contribute at 2. There is no local response in this field that tells us which movement actually occurred in the world.

The receiving colours at 2 and 4 do not on their own settle whether two contributions can occur together. For instance, 1 going to 2 and 5 going to 4 would leave nowhere for 3. Both movements are individually possible. The distinction between what can be received separately and what a single history allows has survived the transfer of colour.

We supplied the two picture times, a site for each available type of contact, the potential movements, the colour channels, the initial strengths and the sequence of opportunities. The arrangement made the particular restrictions before the final responses and used them. We read those effects as the transfer of an earlier property. Nothing in the construction asks a question, justifies a conclusion or establishes that the light belonged to one enduring object.

The next issue concerns the [shape of the possible connections](../../agenda/moving-square/topology-question.md). On a line the empty place can determine all the movements. In two dimensions there may be no light with only one option, yet a whole group can still exclude an otherwise possible movement. Which features of the arrangement could allow that exclusion to affect a later place?
