# When would a fourth member have to participate in a return?

30 December 2026 · Before examining [the new cases](../agenda/four-adas-test.md). Compare [the result for two](when-a-return-is-needed.md).

Hold everything outside constant. At each step observe what one designated member takes from the same pair of unequal offers. Each member has four possible internal conditions. They all update from the old conditions. Wires carry no additional storage, delays or clocks. Allow any fixed functions at all. Ask whether four such members can reproduce a given continuing act sequence without all four participating in a mutually influencing group.

## A necessary condition on the period

Group members who can affect each other along paths in the diagram of possible influences. A group can have just one member. Put the groups in an order in which every influence from another group comes from earlier in that order. Such an ordering exists because a cycle between groups would make them one group. Edges count possible influences across the whole run. Rotating the connections can evade a claim about a single instant.

Suppose the earlier groups together eventually repeat with period L. Begin with L = 1. Sample the next group at one fixed point in each repeat. From this point the next L updates define one fixed function on at most 4^s possible group conditions for s members. It eventually cycles in j steps with 1 ≤ j ≤ 4^s. The group and all its predecessors now repeat with period Lj. Intermediate positions also repeat because their intervening inputs agree. Proceed through the diagram. The least eventual period of any act must divide a product of the resulting j values. This last step uses a fixed observation of the conditions on the cycle, with no independent clock.

For four members with no group containing all four, combine the factors for smaller groups. One obtains either a factor at most 64 and another at most 4, or two factors at most 16 each. Thus if a least eventual act period divides **none** of these products, all four must be in a single mutually influencing group in every realisation under these limits. For instance 85 fails. Its factors 5 and 17 cannot be distributed across either pair. The test also covers a missing member by allowing inert members.

A stronger variant uses *any finite number* of four-state members with groups of size at most three. A prime divisor greater than 64 still cannot occur. This variant does not exclude 85. For any finite number with q states and group size bounded by s the same proof gives the prime bound q^s. A single unrestricted store can reproduce a four-member network using 256 conditions. Neither result requires a population in that wider class.

## What to inspect

For the fixed ring under constant high after reset, the common base part has eight entries, one per pair of old state and incoming pulse, each taking one of four values. Keep the one differing row specified in the [protocol](../agenda/four-adas-test.md), xor with the site index at old state 3 and incoming high. Enumerate **all 65,536 base tables**, whether or not the draw function hits each table. Start all four stores at 3. The output for each state is the current top bit of site zero, also the first private act if disconnected there. These are successive possible cuts of a continuing linked process. Repeatedly cutting and restarting would be a different process.

Write down the least period of that output on the first repeated state cycle. Report the distribution, the two exclusion counts and the first examples in table order if any. The least significant pair of bits of a table number gives entry zero. Entry 2s + m gives the common next state. The state period cannot be substituted for the output period. The proof gives a sufficient way of excluding rivals only. Failure to exclude them gives no construction of a rival and no proof of impossibility for other families.

For constant low the differing row disappears. From the same initial state all four remain alike. Every output period then fits a single four-state store. That contrast is supplied explicitly. Neither a response to sustained high nor any new period is an instance of the recipients explaining their own activity.
