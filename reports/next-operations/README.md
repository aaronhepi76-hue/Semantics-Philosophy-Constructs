# What would Ada have to keep if she did not know her next movement?

29 December 2026 · [Why ask this?](../../agenda/next-operations.md) · [Proofs and limits](../../papers/before-the-next-movement.md) · [Try it](../../experiments/movement-words/README.md)

Suppose Ada could start from one of eight positions. Her only means of moving is to take one step to the left, stopping when she reaches the end. A direction is issued when every start that is still possible leads to the same position. Otherwise it stays open.

If the position is already settled, give it to her. If it is open, give her the rightmost possible start. In that case it stays open until **that** start reaches the left end. Then every start has arrived. She needs to distinguish eight settled positions and seven possible times of agreement. Fifteen messages altogether.

Now add the ability to move right and come round again at the end. Pick any position whose presence among the possibilities is in dispute. Move right until that position would be last. Take six steps left. All the other positions have reached the left end. This one has not. Its presence can change the direction.

**With these two movements she must be able to distinguish every one of the 255 nonempty sets of positions.** The possible starts, the sensory apparatus and the requirement for a direction have stayed the same. Only a means of acting changed. Nobody has told her whether to turn, step left or stop, at the time the information must pass.

## What we proved

For n positions, one repeatable movement that takes each site to exactly one site requires at most 2n−1 distinct messages. Two such movements can require 2^n−1. A step that rules out a possibility has different limits. [A counterexample on three sites](../../papers/before-the-next-movement.md#one-movement) Both bounds are attained. The distinction already matters when Ada has only three positions. In contrast any number of reversible rearrangements leaves every uncertain set uncertain if the only report is the final position. A binary report about being at a particular site can change that conclusion.

For an exact final **position** under total deterministic movements we can say when **every** possible start set has to be distinguished. For each position there must be some permitted sequence that brings all the other starts together and leaves that one separate. This gives an exact test of a proposed design. It limits the length of the sequences needed in a design able to make all the distinctions. With two movement rules and eight starts the shortest possible upper bound is four steps. It falls to three if the apparatus has even one further position which could never be a start. For three or more starts the saving is always one step when we are free to design the tables. The original turn and left-step example is different. On eight sites that particular pair needs thirteen steps for full distinction. [Why that further position matters](../../papers/before-the-next-movement.md#how-short-can-the-separating-sequences-be)

There is a qualification. This shorter bound can require more states **during** the subsequent activity. Seven starting messages fit in three binary places. With three starts and two movements capable of revealing every difference within two steps, the same part needs at least nine states to keep serving indefinitely. The short construction therefore needs a fourth binary place. This is a count of alternatives. [The corrected argument](../../papers/before-the-next-movement.md#counting-what-remains-during-use) includes the three-start counterexample to an intermediate claim in the original proof. Our working receiver represents them with a larger number of explicit tests.

## Were the positions supplied?

The procedure for assembling the sets was supplied. The sets themselves came from [the earlier switches](../another-place/README.md). The receiver kept track of which controls could have caused the changes arriving at W. The two input streams could be the same separately. The last reading sometimes reached it before one of the operations and sometimes after. It used that difference.

Take positions named 0, 1 and 3. Both worlds have the same driver 0, samples and operations. Both leave the direction open. If the last delivery comes early, 3 cannot be the driver. It has been reversed only twice when the third change arrives. In the other case the direction can be any of the three. Now cut off the source.

The later part has two commands. Command b sends 0 to 3, 1 to 0 and 3 to 1. Command a leaves 0 alone and sends both others to 3.

| Stage | Late delivery | Early delivery |
| --- | --- | --- |
| Start | 0, 1, 3 | 0, 1 |
| After b | 0, 1, 3 | 0, 3 |
| After another b | 0, 1, 3 | 1, 3 |
| After a | 0, 3 | 3 |

The table is our reconstruction. What passed between parts in this implementation was a series of yes or no registrations. One of them was whether all starts lay within 0 and 1. On each b a fixed connection copied one entry to another. The second copy now specified whether every possible position lay within 1 and 3. The last command actually read that entry to set the register for a definite 3. No new sensory contact entered.

We substituted the other legal value of that one entry just before the final a. The direction changed from open to 3. Restoring it restored open. Following the same two b commands with a third b left both outcomes open. A new conflict induced in the old receiver after transfer had no effect. [Records of the contacts, copies and interventions](../../experiments/movement-words/evidence/delivery.json)

In a follow-up we separated the two uses of that last copy. On the full-set path we changed just the wire to the definite-3 register for one movement. This gave 3 immediately and open after one more a. Changing only the second wire, which updates the pair 1 and 3, left open now and gave 3 on the next a. The two artificially split records cannot arise by normal delivery. The test concerns what each wire did. The receiver now also checks the supplied test pattern at transfer by temporarily reconstructing the largest compatible set. The first version accepted impossible patterns of the right shape.

The test registers collectively identify the entire starting set in the two-command example. An unlimited reader retaining the whole set could reproduce the answers. This comparison establishes a particular way the link operated here. It cannot identify a hidden mechanism from its answers. A rival that chooses any one compatible start to represent the whole set must fail somewhere, even if allowed to choose differently in each history. Four open sets compete for just three representatives. All 24 ways of making those selections had a separating continuation.

## When several parts might use the information

We also kept the wiring, samples, and both component streams fixed in a three-line construction. Every line still had its own possible start, plus a fourth position and possibly one or both of the other two. The interleaving let each of the six optional links vary independently. [All 64 histories](../../experiments/movement-words/evidence/delivery.json)

* With only left steps the same message sufficed throughout.
* With the turn as well, if the particular line was named in advance, only four messages were necessary for it.
* If the line was named **after the transfer**, all 64 messages were needed. For m lines the count grows to 2 raised to m(m−1).

The large count need not mean enumerating histories. Six independent yes or no entries distinguish 64 alternatives. They can be held separately. What cannot be done here is to remove one of those six distinctions from everything the future act can use. The conclusion would change if the source could be consulted again.

## Where the argument stops

Every movement table, the terminal rule and the order of incoming commands were supplied. The recipient chose no test, came up with no explanation and had no reason to defend a result. For other fixed finite movements our [calculation](../../papers/before-the-next-movement.md#from-primitive-acts-to-the-exact-transfer) gives the exact transfer distinctions by reasoning backwards from the means of acting. It includes branching and conflict when a missing continuation has an explicit consequence. The calculation can itself grow exponentially.

It would be a mistake to infer that every possible sense should hand on a complete list, or that a fixed list of things will suffice. The calculation presupposes a known way to continue. It also gives the earlier recipient no opportunity to change its answer on a further contact. [What if the source continues?](../../agenda/the-source-continues.md)
