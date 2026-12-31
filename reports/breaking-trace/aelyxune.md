# What does Trace have to check again?

31 December 2026 · [Main account](README.md) · [Earlier work on contact and search](../../experiments/contact-survey/evidence/theory/Ada-combinations.md) · [Reproduce the checks](replay.md)

**Sometimes three group checks are enough where Trace currently examines 195 groups.** The first number assumes we already have a particular earlier result and know exactly how the task could have changed. The second is part of constructing that result from scratch. This is a difference in the question asked. It is no claim about elapsed time or an improvement already implemented.

## 1. What I used from Aelyxune

I checked the supplied Aelyxune Research Package against the earlier upload. They are identical. The archive digest is `a2ac0e9452d248ba5e8e178dfe9f5e56c2fc33d2a3fe18d4b7458ca51b0b13ec`. All 62 listed checksums matched. That list does not cover the separate image in the verification directory. I read the relevant arguments in `source/manuscript.md`, especially sections 21, 25, 27, 28 and 38, and looked at the later work on choosing investigations in sections 41 and 43. This is a selective reading. I did not run the archive's programs or reverify the whole manuscript. The earlier project already discussed the dangers of overlap in sections 5 and 6 of the linked study.

Aelyxune's apparatus answers a question about a set of switches. It says yes if they include a complete hidden group. The groups are minimal. None contains another. In the first result they are also disjoint.

There is an exact counterpart in Trace. Take one use, one fixed set of earlier cases and fixed permissions for reading. Mark a group **bad** if no single message can serve the whole group. Once a group fails, any larger group must fail. Otherwise a procedure for the larger group could be used on the smaller one. So a group fails exactly when it contains a whole minimal failure. This is the one-bit question. Trace also has direct access to the rows and can inspect a reason for failure. It has more information than this one bit.

Another counterpart occurs in [the ordinary comparison](../../tools/ada_trace/reason.js). With complete rows and a fixed required result, list the fields on which each pair requiring different answers differs. Withhold some fields. A collision occurs exactly when the withheld set includes an entire list. An empty list is already a collision with everything visible. This second calculation concerns fields, whereas the first concerns groups of early cases. Neither rule allows us to treat a hidden value as an actual observation of absence.

## 2. An apparently excellent test that fails

Section 25 gives an exact check of a previously supplied rule. If it has m disjoint groups of maximum size D at least two, and *the new minimal groups must also be disjoint*, m + D yes-or-no replies suffice and are necessary on the unchanged path under its stated conditions.

Try Trace's [six rows](../../tools/ada_trace/examples.js) with both centre rows absent. A and D clash on left. B and C clash on right. Those are the two minimal failures.

| Check | Without the centre rows | Restore both |
| --- | --- | --- |
| A D | Fail | Fail |
| B C | Fail | Fail |
| A C | Work | Work |
| B D | Work | Work |
| **C D** | **Work** | **Fail** |

The first four checks are one valid choice under the disjointness rule. They all give the expected replies. Restoring both centre rows introduces C D, which overlaps both old groups. The guarantee has ceased to apply. Restoring either row by itself makes no difference to which groups work. This is also an example of two individually harmless additions failing together.

The other choice of checks, A B and C D, would catch either of those pairs. It would miss a new A C or B D. Indeed, add a row to the four-row task giving A the reply 1 on right. Now A C fails, while A B and C D still work. The problem is the missing restriction on the family of possible changes. Sections 28 and 38 study overlapping groups with further conditions. Their guarantees depend on the pattern of overlap and the type of query. We have no general right to small overlap here.

## 3. What can be checked exactly without disjointness?

For any finite list of cases and a fixed question of this form, take a previously supplied complete account.

1. Check that each **inclusion-minimal failure** still fails. This means removing any member would make it work, whatever the size of other failures. Every set containing one of these is then accounted for.
2. Check that each **largest success by inclusion** still works. That means no further case could be added to that particular success under the old rule. Every previously working set lies inside such a set.

These suffice. Each check is also indispensable if we admit *all* rules closed under taking subsets and can learn only by asking about one group at a time. If we omit one inclusion-minimal failure, make that set alone work. Every proper subset already worked. If we omit one maximal success, make it alone fail. Every proper superset already failed. These rivals preserve the restriction on subsets. Assume the status of the empty group is already fixed and omit any other independently settled cases. Trace's supplied rows or extra constraints may exclude such rivals.

When the only change is **adding requirements** to the same early types under the same permissions, the old failures are guaranteed. Only the maximal successes need checking. When requirements can only be withdrawn and all types remain, the old successes are guaranteed. Check just the minimal failures. If we need only the earlier minimum number after adding requirements, finding that one entire old minimum division still works can already decide it. If one division fails, we need to know whether there was another. With both centre rows restored, A C with B D is the unique two-message division up to renaming. Add a row giving A the reply 0 on centre. A C now fails, so two messages are impossible. A, C and D are pairwise incompatible, and A with B can still share. Three suffice. Nothing comparable followed when one of two alternative divisions failed.

These are certificates for a previous account. They say nothing by themselves about the cost of finding that account, finding the groups on its boundary, or revising it after a failed check.

## 4. The numbers for a real Trace example

The [144-row table](../../tools/ada_trace/examples.js) has nine early cases. Picture three rows and three columns. The row tells which one of three late A readings may be unreliable. The column does the same for B. The other two readings in each trio give the required value for that use. The two trios vary independently. A message goes out. Then the reader learns whether to give the A or B value and may take one reading.

For A a group works exactly when it misses an entire row of the square. Read the position which none of its cases exempts. If all three rows occur, any A position we choose can be unreliable in some case, and that reading alone permits opposite answers there. A B reading cannot help because the two values vary independently. Exchange rows with columns for B.

For A alone this gives the following counts.

- **27 minimal failures.** Choose one of three cells in each row. Each triple intersects 18 of the other 26, since exactly eight choose a different cell in all three rows.
- **3 maximal successes.** Take any two whole rows. There are 168 nonempty successful groups in total. Of the 512 subsets, 7 × 7 × 7 meet all three rows. Discard the empty set as well.
- **195 nonempty group decisions per use** in the initial feasibility calculation. [Keep](../../tools/ada_trace/carry.js) checks the nine singletons and then visits subsets in increasing numerical mask order, skipping supersets of known failures. Every proper subset precedes its supersets. The 168 successes and the 27 first failures therefore reach the reader test. This count excludes the work inside a test, walking past skipped sets, finding divisions and displaying examples.
- **30 group replies** certify this proposed rule against arbitrary changes preserving the subset condition. **3** suffice under additions alone. These are counts for one use. The [independent check](checks/crosscheck.py) compared both sets of 512 subsets with Trace's lists of minimal failures.

The actual table requires two messages if the use is known early and three for a single message prepared before that choice. For the latter, any working group fits inside two rows and two columns, at most four cases. Two such groups cannot cover nine. Three suffice by omitting the same numbered row and column for each group in turn. Each cell occurs in at least one group. Send any one of its available messages. [Earlier derivation](../../papers/keeping-the-use.md)

## 5. Where the explosion comes back

With one permitted reading chosen from m fields a failure can be witnessed on at most 2m early cases. [Proof and sharp example](../../papers/one-more-group.md). Thus for fixed m we could determine all minimal failures by looking only at groups of at most that size. This is a bound on what needs to be ruled out. It neither makes the number of partitions small nor shows that listing the witnesses is always a good way to proceed.

Even disjoint conflicts can have many different minimal remedies. In the [nine-field question](questions/three-triples.json) a baseline of nine zeros requires 0. Three other rows require 1. The first changes only the first three fields, the next only the next three, the last only the last three. Any minimal sufficient selection takes exactly one field from each triple. Trace returned all 27. With k disjoint triples we would have 3 to the power k different minimal selections. A compact rule and a long list of its consequences can both be exact.

There is a further limit in the [one extra group](../../papers/one-more-group.md) argument. Every count for groups up to k, and even every smallest full division, can remain identical while the room needed to change between divisions differs. Compressing an account down to those answers loses the distinction of interest. Checking only a destination can leave the route unexamined. It need not save any checks. From AB with C and D separate to AB with CD, testing CD already settles both questions, since moving D to C suffices when CD works.

Project memory asks yet another question. A recorded discrepancy can be followed to named dependent conclusions while recording a route to each. It need not list every possible route. A missing comparison between a derived claim and its own evidence cannot be recovered by following more links.

**My assessment.** Aelyxune is useful for distinguishing what must be rediscovered from what can be challenged selectively. The direct transfer is strongest when the old account, permissions and permitted changes are explicit. I would keep the harder question about access and intermediate uses separate. Neither the author's choice of acquisition policy nor any search criterion has been installed in Ada or Trace.
