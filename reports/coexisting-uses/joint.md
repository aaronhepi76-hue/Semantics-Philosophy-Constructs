# Can two individually possible changes be made together?

[Earlier predictions](../../agenda/coexisting-uses/joint.md) · [Additional controls](../../agenda/coexisting-uses/repairs.md) · [Four-site record](../../experiments/sharing-and-loss/evidence/joint.json) · [Independent check](../../experiments/sharing-and-loss/evidence/joint_reference.json)

Suppose one contact history makes an earlier distinction effective at one site. Another history makes the same distinction effective at a second site. Can we get both effects at the same time? We found a small case in which it is impossible, followed by an ordinary way of changing the circumstances so it becomes possible.

## The obstruction

The field has four sites. In S, force 13 twice and 23 twice. In T, force 123 once, 13 three times and 23 twice. Pad S with silence. Then test both by forcing 12, after which 4 is high and 1 and 2 are intermediate. The drives below have been multiplied by three for convenience. Only their signs matter.

| Earlier preparation | At 1 | At 2 |
| --- | ---: | ---: |
| S | 0 | 0 |
| T | ½ | −½ |

Site 1 already separates the cases. Site 2 does not. Before the test apply any common history consisting entirely of prescribed pulses. Name the resulting shifts in the two columns h and k.

1. Each shift is a multiple of ½. A pair adds one per included edge, a triple adds ½ and the full group produces no change of drive.
2. The difference h−k has to be an integer. Each scaled drive is the row total minus three times the connection between 1 and 2. Each participating row gains a whole unit in a joint increment, and the common term cancels on subtraction.
3. To separate the rows at 1 requires −½ < h ≤ 0. Thus h must be zero. At 2 we need 0 < k ≤ ½. Thus k must be ½. Their difference cannot be an integer.

This holds for arbitrarily long forced histories. We also tried all 8,008 unordered collections of up to six pair or triple contacts. In 810 only site 1 distinguished the cases. In 640 only site 2 did. In 6,558 neither did. There were no joint distinctions.

There is another warning in the same records. On the subsequent probe at 4 after a lone 3, only 59 of those 810 and 41 of those 640 differences still appeared. Inserting 34 alone, for example, preserves the 1 difference, yet both drives at 4 on 3 are negative. The sender's difference does not establish its use at that destination.

## Change the way the next connection is formed

Allow the first exercise itself. In S only 4 fires. In T both 1 and 4 fire. This gives the two cases a different change between 1 and 4. Let that change affect the response at 4 to a lone 3. Then apply the same additional contacts in both cases. Two 13 and two 23 contacts cancel the direct effect of the previous 12 in the tested drives. One 23 and one 123 shift those drives by −½ and ½.

Now exercise the field again. S gives 24. T gives 14. Each site now makes the distinction, with opposite responses. At 4 a lone 1 then has an effect only in S and a lone 2 only in T. Without the earlier increase in 14 the responses would be 24 and 4. Giving both copies that increase yields 124 and 14. Both checks lose one of the distinctions.

This is a change in the available operation. A common external history now allows an earlier difference to affect what is added. That is what the impossibility argument excluded. The two sites are making opposite discriminations of the **same** pair of cases. We have not constructed two independent quantities from one bit.

## Keeping a transmission and using a fresh change

Two more contacts of each kind 13 and 23 before every next test keep the two contributions from the 12 contact cancelled. Without those balancing contacts the next exercise fails immediately. With them both differences persist.

There is a surprisingly weak reading of that last sentence. Once 14 has been written in T and 24 in S, we can keep getting both singleton responses at 4 even if an examiner prevents all subsequent additions to those links. The old writes suffice.

To test for fresh dependence we changed the direct probes at 4. On the first joint split and each successive one, present 13 then let 4 respond. Force 43 twice. Present 23 then let 4 respond again. Give just one extra 13 and 23 before the next exercise because the probes supply the other two pairs. Number these joint splits from r = 1.

* In S, connection 42 has strength r. On the first probe 43 has strength 2r−2. The drive at 4 times three is 2r−(2r−2) = 2.
* In T, connection 41 has strength r+1. On the second probe 43 now has strength 2r. The corresponding drive is 2(r+1)−2r = 2.

Each other case has a negative drive. Remove only the current relevant increment on a copy and the positive drive ties. Each new change makes a difference again. Forty omissions over twenty rounds checked these two formulas. The probe sequence was supplied.

## Why we can predict indefinite repetition

Fix a proposed sequence of contacts beginning with a forced frame, and the complete pattern of pulses it gives on its first run. For as long as the same pattern recurs, each block adds exactly the same table. The next drive at any given position therefore has the form

`first drive + number of completed blocks × change per block.`

This gives a necessary and sufficient condition for the **entire proposed pulse pattern** to repeat forever. Every intermediate response that fires must have a nonnegative change per block. Every one that stays quiet must have a nonpositive change. A tie stays quiet. If a change goes the other way, take the first repetition on which it forces a different response, and the first such frame in that repetition. Induction gives the claimed pattern up to that moment. This argument does not require the strengths themselves ever to repeat.

We checked all 5,832 three-frame schedules starting with a forced frame on three sites under each of three initial arrangements. The numbers with a predicted first failure were 90, 252 and 1,127. Every predicted failure occurred at its predicted repetition and frame. All others were checked for twenty repetitions. A separate fourth preparation gave 610 failures, also as predicted. [Direct record](../../experiments/sharing-and-loss/evidence/cycles.json).

The rule does not extend unchanged to a periodic **output alone** when unobserved pulses can change. That is precisely why we checked the whole activity.

## More than four sites

For any given finite list of starting states and any fixed finite continuation beginning with a forced contact, there is a general way to decide which pulse outcomes can be obtained together by a common forced insertion of unrestricted length. Give each possible pulse group a nonnegative integer count. Its effect on the table is fixed, so its order among the inserted groups does not matter. The forced beginning removes any effect of the previous pulse mask.

Consider each possible subsequent pattern of pulses. With the pattern fixed, every later increment is fixed as well. At every intermediate site require the drive to be positive for a pulse, zero or negative otherwise. Each condition is a linear inequality in the counts. Discard patterns incompatible with high and low intensities or with the intended consequences. For reachable rational starts, after clearing denominators a strict positive integer expression must be at least one. Existence of counts in any surviving system is decidable by ordinary integer linear feasibility. Any such solution gives a real sequence by forcing the groups that many times, and induction verifies the proposed pattern. Every actual sequence provides one of these solutions.

There may be very many patterns and groups. This is an existence test for an investigator. The field simply responds to each contact. The [stronger protection question](scope.md) admits a more direct answer when the form of the activity is fixed.
