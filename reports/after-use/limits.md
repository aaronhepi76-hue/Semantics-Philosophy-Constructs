# How much of the past is needed for this operation?

28 December 2026 · Further calculation after the study

[Main argument](README.md) · [First count](../../experiments/after-use/evidence/counts.txt) · [Second calculation](../../experiments/after-use/evidence/independent.txt) · [Further prediction](../../experiments/after-use/evidence/before-bridge.md) · [Calculation](../../experiments/after-use/evidence/bridge.py) · [Results](../../experiments/after-use/evidence/bridge.txt)

The first test concerned a single old pairing. This page asks what would be required to reproduce **every admitted set**, including ages unrelated to that old pairing. The distinction matters. We can reduce the information needed by a later activity if we know which differences can ever matter to it.

## Why the number 58 appeared twice

Write X, Y and Z for the three most recent pairs of observed ages in one group, in order. Only the last three examples count. Suppose the next demand always comes **after another example for this group**.

| When asked | Ages still possible | Which part of the old history matters |
| --- | --- | --- |
| After T | Those in Y, Z and T | What Y and Z share |
| After T then U | Those in Z, T and U | Z |
| After T, U and V | Those in T, U and V | Nothing from the original three |

So retaining what Y and Z share, and Z itself, suffices. Is it necessary to distinguish different values of either?

* Suppose two records differ about whether a particular age was shared by Y and Z. Choose an allowed T containing that age. The next answers differ about it.
* Suppose the records differ about whether that age was in Z. Present the same T twice. The next pair of additions makes the difference visible.

Every age in the earlier collection occurs in at least one allowable pair. Repetition is permitted. These arguments identify exactly what the old histories must distinguish. They do not require the recipient to store two explicit sets.

In the [earlier comparison](../creative-review/README.md) an examiner could probe Y and Z together and could also set Y aside and probe Z alone. The same two distinctions were sufficient and necessary there. We have checked the correspondence in both directions on all 225 ordered pairs of the original 15 different sets. There are 58 different patterns of answers. The two operations still differ. In one, an examiner specifies an omission. In the other, an assigned rule displaces the oldest example when another arrives.

Permit an immediate demand and the equivalence fails. A means {4,5}, B means {5,6}, C means {4,6}. For **A,A,B** the answer now is 5. For **C,A,B** it is empty. The last two pairs agree, as do all answers after further inputs.

## A bound for any fixed number of recent examples

Assume a full window of **w** examples in one group, with w at least one. Use the 15 actual pairs in [the old table](../../experiments/after-use/evidence/starts.csv), in any order with repetitions. The process must be able to give the complete common set now and after any continuation. No fresh access to old inputs is available.

For each age, count consecutive examples containing it, working back from the latest example and stopping at w. Only the two ages in the latest pair can have positive counts.

**Sufficiency.** At each new example drop absent ages. For each present age increase its previous count by one, up to w. A missing count starts at zero. Admit an age exactly when its count is w. This reproduces the rule indefinitely.

**Necessity.** Suppose two such records differ. For an age with different counts let h be the larger. Give both histories exactly w minus h further copies of an allowed pair containing it. It now appears throughout the last w examples of only one history. If h already equals w, the immediate response separates them. Any exact deterministic process must keep these records distinguishable somewhere.

**Reachability.** There are 15 possible latest pairs. For each, the two counts can range from one through w. A longer count for one age needs a pair containing that age without its current partner. This is impossible for 1 in {1,4} and for 9 in {6,9}. In each case precisely w times (w minus one) divided by two assignments are excluded.

There are no other exclusions. Each latest pair has an allowed disjoint pair. Put copies of that disjoint pair at the beginning to fill the time before either run. If the counts differ, put in enough copies containing the longer-running age with another partner to make up the difference. End with as many copies of the latest pair as the shorter count requires. This constructs every assignment just described.

Thus the number of different states required under these assumptions is **14w² + w**. The proof holds for all positive w. The calculation [checked the constructions](../../experiments/after-use/evidence/bridge.txt) up to ten, and directly enumerated every ordered history only up to four.

| Recent examples counted | Possible ordered histories | Distinct states for every admitted set, now and later | States for five alone |
| ---: | ---: | ---: | ---: |
| 1 | 15 | 15 | 2 |
| 2 | 225 | 58 | 3 |
| 3 | 3,375 | 129 | 4 |
| 4 | 50,625 | 228 | 5 |
| 10 | 576,650,390,625 | 1,410 | 11 |

For five alone, the same reasoning gives w plus one cases. We can realise any of them with a sufficient number of examples missing five followed by the desired number containing it. These numbers count possible internal situations. The storage cells and work required to implement such a process are separate questions.

## Which demand changes the answer?

For three recent examples the direct [second calculation](../../experiments/after-use/evidence/independent.py) began with histories grouped by their present answer. It separated two histories whenever some next example led to different groups. Repeating this until no new difference appeared gave 23, 73, 129, then 129 again. For five alone the counts were 2, 3, 4, then 4. This calculation did not assume a counter.

With no immediate demand and at least one new example for this group required, the two largest counts for five may be combined. On receiving an example the process can emit the answer at once. If it must also keep that answer for a later separate reading, the last distinction has to be available again. An example sent only to **another** group does not remove the distinction either. See [the schedule tests](../../experiments/after-use/evidence/qualifications.txt).

### What this does and does not settle

An enormous number of histories can agree under every permitted continuation for this particular operation. We can give an exact reason for keeping a difference or forgetting it here. A later process asking which earlier contact made the difference, setting aside an arbitrary example, changing the grouping rule, or reconstructing the sender has a different demand. Nor does the formula combine independently varying pulse groups, include assignments to destinations, or say how the rule arose. A universal explainer cannot be assumed to have only the demands fixed in advance by this designer.
