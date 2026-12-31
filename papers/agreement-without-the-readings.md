# Can agreement survive the loss of every individual reading?

31 December 2026 · [Main account](../reports/memory-as-environment/README.md) · [General access assumptions](reading-a-surviving-effect.md) · [What has actually been observed](../reports/memory-as-environment/records.md)

**A later process can register whether all of a particular set of earlier registrations agreed, even if it cannot recover the value of any one of them.** This is a possibility in a specified construction. We can say exactly what its contact must be sensitive to. We can also say when no increase in sensitivity would rescue the construction.

## Two registrations

A mark on a piece is read on two separate occasions. On each occasion the setting made for that piece controls an earlier operation. A low setting leaves one unit of tension on its catch. A high setting leaves two. For the moment grant that both settings were made. They need not be accurate. The two settings can take all four combinations. There is no continuing indication of the external mark available to the later reader.

The reader can release the two catches together. It receives a signal for even or odd total load immediately before and immediately after release. Other holdings remain unchanged across the two contacts. Allow all four pairs of settings at either background parity. Give the reader the same preparation in all four cases. The reader receives no intermediate signals. In the table the background is even. With an odd background both indications reverse.

| Earlier settings | Contribution | First indication | Last indication | Difference |
| --- | --- | --- | --- | --- |
| Low, low | 2 | Even | Even | No |
| Low, high | 3 | Odd | Even | Yes |
| High, low | 3 | Odd | Even | Yes |
| High, high | 4 | Even | Even | No |

An automatic operation can use change to reopen sampling of this piece. If the indications agree, a gate can let the piece continue instead. This further use needs only the relation. The earlier values are unavailable to this later part. Once released, the catches are empty. We grant no other surviving route from the earlier settings.

Pick **either** earlier position. Whichever indicated pair the reader obtained, a low there and a high there are both possible. Complement both earlier values in the table to see this. Yet no pair of indications can mean both agreement and disagreement. The observer can tell whether the two registrations disagreed even if it cannot tell which was first, which was high, whether the mark changed or whether either registration was in error.

The restriction on background matters. Let low be zero and high one, and let the background parity be equal to the first bit. Final parity now gives the first bit. Initial parity gives the second since the first bit enters twice. The change still identifies disagreement. The individual readings are now recoverable too.

The [unlabelled-signal study](../reports/unlabelled/README.md) already separated knowing one relation from knowing how earlier signals should be interpreted. In that study a contact directly compared marks. Here earlier registrations act separately. Each contributes a load in its own right. No operation at either earlier occasion requires the other reading. The later contact receives only totals. Pairing the occasions, making the loads comparable and interpreting the change are all provisions of the construction.

## A group of any fixed size

Take n at least two. Grant a specified group of n completed registrations with the same load rule. Every sequence of lows and highs is allowed. Remove all n contributions in one release. Let j count the highs. The underlying levels at the two contacts are

    m + n + j, then m,

where m is any nonnegative integer independent of the group. There are no other contacts. Let the first indication leave any state in the reader. Count all its effects still available for the comparison, including how it prepares the next contact.

**Proposition A.** The least number of possible first states for exact detection of unanimity is n. A fixed sensor with n indications suffices for both readings. In this construction the observed pair never determines the value at any particular position.

**Necessity.** Consider n consecutive possible starting levels, beginning at any level at least n. Suppose two of them leave the same first state. Call the lower level m + n and the higher one m + n + j. The gap j lies between 1 and n − 1. The lower can be an all-low group. The higher can be a mixed group. Both finish at m. No subsequent inspection confined to m can distinguish them.

**Sufficiency.** Let the sensor cycle through n indications as the level increases. The first and last indications coincide exactly for a drop of n or 2n in the allowed range. These are all low and all high. Any intermediate drop indicates disagreement.

**Individual loss.** In the equal case all low and all high give identical readings at the same background. In a mixed case exchange the chosen position with one of the opposite value. Even the exact total is unchanged. This defeats recovery of each individual value even if the reader knows the position to ask about. The conclusion is relative to this access. For example, a cycle of length n + 1 distinguishes every possible count of highs. In the unanimous cases it then reveals every reading. An observer with the original catches or a separate record has other means.

With more than two registrations the indications reveal the number of highs modulo n. The proposed gate may use only agreement. Nothing requires a recipient to compute everything an investigator can infer from what reached it.

## What if even one registration could be missing?

Keep a group of n opportunities. A missed one now leaves zero. A completed low still leaves one, a completed high two. All possibilities are admitted.

With two opportunities, a high and a miss leave the same total as two lows. Even an exact numerical sensor cannot decide whether both registrations occurred and agreed. A low and a miss also produce the same change of parity as two different completed settings. The consequences differ. In the first comparison the total itself is insufficient. In the second a better sensor could distinguish the totals.

The ambiguity persists for every n at least two. Replace two of n low settings with a high and a miss. The total stays n. A classification into **incomplete**, **complete and unanimous**, and **complete and mixed** is impossible from those two totals. The contact did not become inaccurate. A condition on what could have produced the contact changed.

### Detecting definite disagreement can be easier than certifying a complete comparison

For two opportunities the load three occurs exactly for low with high in either order, even with misses admitted. So the narrower claim “two registrations occurred and disagreed” is still exactly recoverable. It is the negative result that now combines agreement with absence.

With unrestricted m the smallest number of first states for this narrower claim is four. Compare a drop of three with drops of zero, one and two at the same final level. The first state for three must differ from states one, two and three places below it, wherever that level is at least three. This separates each block of four sufficiently high levels. A sensor cycling through four indications suffices, because among possible drops zero to four only three gives that displacement. This rule never claims that a negative answer means the readings agreed.

## One way to retain the missing distinction

How much of the difference follows from the particular coupling? Keep the same access to shared totals. Vary the contribution of **each** completed registration. Let low contribute a positive integer a and high contribute a + 1. A miss contributes zero. The designer supplies the amounts and the group boundary.

**Proposition B.** Even with exact numerical totals, the three-way classification is possible for every pattern of n opportunities if and only if a is at least n.

If a is smaller, compare all n low with one miss and exactly `a` high settings among the remaining n − 1. Both contribute na. If a is at least n, the largest incomplete contribution is (n − 1)(a + 1), smaller than the least complete contribution na. For a complete group the excess over na counts the highs. This proves both directions.

**Proposition C.** Set a = n. Still allow every independent background m. Even just to detect whether the group is complete, the least number of possible first states is now n² + n + 1. The same number of fixed indications also suffices for the full three-way classification.

Compare complete contributions n² through n² + n with incomplete contributions. Every positive gap from 1 through n² + n occurs between one complete and one incomplete contribution.

- For a gap s from 1 through n, compare all low with one miss and n − s high settings amongst the remaining n − 1. The totals are n² and n² − s.
- For i from 1 through n, compare n − i completed lows and i misses with a complete group containing j highs, where j runs from zero through n. The gaps in this comparison are in the interval from i times n to i times n + n, including both ends. Together these intervals cover n through n² + n.

Translate either comparison by a common background. For any two sufficiently high initial levels separated by one of those gaps, the lower can be incomplete and the higher complete with the same final level. They must leave different states. Thus a block of n² + n + 1 consecutive sufficiently high levels needs that many states. A fixed sensor cycling through this many indications reveals every possible drop from zero to n² + n exactly. Proposition B then applies.

For n = 2 the altered contributions are zero, two and three. The incomplete totals are zero, two and three. Four and six mean complete agreement. Five means disagreement. Seven indications suffice. For this particular way of leaving a trace, seven distinct preparations are necessary even when the final demand is just complete or incomplete.

## Why the comparison matters

With the same two earlier settings, changing only which histories are allowed can make an exact comparison impossible. Changing how an earlier act leaves a consequence can restore the distinction. Giving the reader a separate completion signal would change the problem again. These bounds concern the stated arrangements. They give no universal ranking of memory systems.

No assembly of specific earlier observations into a group is explained here. The holder or the release operation supplies that group. The numerical rules do not establish that a later process treats the relation as one between its own past observations. They establish why **recovering individual records need not be a prerequisite for an operation on a relation between them**.
