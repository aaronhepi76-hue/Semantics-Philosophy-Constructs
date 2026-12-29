# What did another reading need from the past?

29 December 2026 · [Try the receiver](../../experiments/ongoing-lines/README.md) · [Argument for necessity](../../papers/what-another-reading-needs.md) · [How to avoid listing every combination](../../papers/a-table-instead-of-the-list.md)

**Suppose Ada could report every way the readings might be connected, and even how many exceptions each arrangement needed. Would that be enough to continue perceiving?**

No, even in a world with just two controls, two lights and one possible unreported reversal. The missing distinction can be which earlier operations could still account for a reading arriving now.

## What is still available?

Imagine a line X reporting low, then high. If the relevant switch has already turned twice, the high could have been sampled after the first turn and waited for delivery. Its next report could be low even if nothing else has turned.

Now suppose the high arrived **before** either reported turn. It already needed an unreported turn. Both later reported turns might still matter.

This is why keeping the latest setting cannot in general do the job. The distinction concerns what the whole earlier sequence could still supply to a later contact. It need not be a list of the actual waiting samples. Ada has no access to that list.

## Two histories

Let X0 mean that low arrived at X. Let P mean that P was reversed. There may have been **one** unreported reversal in the whole history. Each line has a different stable source. The receiving part has this rule. It does not have the actual source names for the lines.

| | First deliveries | Remaining operations and deliveries in order |
| --- | --- | --- |
| A | X0 Y0 | X1 P Q Y1 P Q Y0 X0 |
| B | X0 Y0 | P Q X1 Y1 Y0 P Q X0 |

Both lines changed twice. Each control was operated twice. X and Y could be P and Q or Q and P. A control that never operated could not have changed twice using only one unreported reversal. Both assignments need the whole allowance in both histories.

In A, X changed before P or Q operated. In B, Y changed twice before P or Q operated twice. So the exception is already needed at X in A and at Y in B. The receiver retained the following differences before the next contact.

| More changes that could arrive without another reversal | A | B |
| --- | --- | --- |
| At X | 1 | 0 |
| At Y | 0 | 1 |

**Operate P. Receive high at X.** In A the change could still have come from P or Q. In B it must have come from P. Both extensions are possible with the same actual wiring. In the working receivers the two directions were open and P. We rebuilt the two receivers from their stored fields. Each then continued according to the fields it received. [What was stored and used](../../experiments/ongoing-lines/evidence/links.json)

The key comparison is now sharper. Even the **entire list of current arrangements with the remaining allowance on each** would have been inadequate for continuing to receive these very same kinds of contact.

## Exactly what is enough?

For each possible connection, retain how many further changes could arrive without another reversal or a new charge to the allowance. Call this its reserve. A reversal increases the reserve. A changed reading consumes one where there is one. Where there is none, the change must count against the shared allowance. This procedure never asks what to investigate.

Under the stated law the following distinctions suffice and each difference in the full description can matter to some permitted continuation.

1. Which assignments can still hold together and how much of the allowance each has left.
2. How many reversals occurred at each control that could still be free. A new line could later be connected to it.
3. The reserve of each possible link and the last bit on its line.

There is **one exception**. If every assignment has spent the entire allowance, and every one gives a particular line the same source, that line can lose its reserve and last bit when only truthful future records require a response. Its connection must stay. If conflict must be registered as well, keep those distinctions.

The reason is simple. No further possible record can separate that line from its only remaining source. But what happens if we receive another change which could not have happened? For that we need to know if the opportunities for a change had already run out.

Take W low, then a reversal at P, then W high, with no unreported reversals allowed. Compare an extra P reversal with none. W must be P in both cases. Receiving W low next can expose a conflict only in the history without the extra reversal. These two histories actually left identical records in the version restricted to truthful inputs. They left different records in the version with an alarm.

The [proof](../../papers/what-another-reading-needs.md#why-less-can-fail) supplies ordinary further contacts that can expose **any difference** in the retained description. It matters that the examiner can compare arbitrary finite histories, allow new names, and observe directions on any line. The examiner may construct an informative continuation in a comparison that Ada could never arrange for herself.

## So do we need the list of arrangements?

**No.** The list is one way to describe the distinctions. The receiver actually keeps a table with one row per line, marking the possible connections. It records which sites must be occupied, the other sites' counts, the reserves and bits that still matter, and one signed number shared by the table.

To see what the number contributes, take two states in which P and Q must both be occupied. Both possible assignments remain. Each reserve is zero. Each line last reported low. In one history the two assignments can each accommodate one further hidden reversal. In the other they can accommodate none. The only differing entry in these tables is the shared number.

A new line Z reports low. A new site R operates. Z reports high. Can Z be elsewhere? In one history, yes. In the other, R is the only possible source. Changing that single entry to its value in the other legal state changed the direction. Restoring it restored the original answer. The direction for X stayed open. [The exact two histories](../../agenda/the-source-continues-test.md#corrections-before-construction-after-7150abf)

In a larger case the working table had **1,600 possible connections** between forty lines and forty controls. All 40 factorial different placements were possible. That is a number with 48 digits. We then operated P0 and received one change on X0. The table forced X0 to P0 and left the other 39 lines open. The remaining table held 1,522 links, one plus 39 squared. The large placement counts follow by arithmetic. The machine did not generate those lists. [The record](../../experiments/ongoing-lines/evidence/bursts.json)

One assignment calculation and one calculation of how connections can be exchanged decide which links to keep. A lightest assignment is used temporarily to check whether each link can occur within the allowance. All compatible links survive. A particular assignment need never be taken as true. [Construction, costs and general lower bound](../../papers/a-table-instead-of-the-list.md)

## What the checks could have defeated

* The compact update and a separate reconstruction agreed for all 9,331 short records at each of three allowances. This includes impossible records in the alarm comparison. The directions-only comparison was restricted to lawful cases.
* Of 3,646 pairs of distinct alarm descriptions examined, further contacts possible in both histories exposed a difference of direction in 3,638 pairs. The remaining eight needed the alarm. These were pairs of representatives reached on two lines through four events. The claims beyond these cases depend on the proof.
* The independent-entry construction gave 729 different continuing states on three lines and four controls with one hidden reversal allowed. Actual wiring, samples and each stream considered separately were the same. Current directions were all open. This gives a reason the table itself may have to grow.

Our first proposed intervention confused a single difference in a mathematical description with a single entry in the working device. When P was compulsory, changing one reserve without the corresponding change to the shared number could create a state impossible in any history. We replaced that intervention before running it. The single-entry comparisons used reachable states. An additional check showed that with allowance left, even a forced line's last bit can affect the direction for a newly arriving line. [First plan and corrections](../../agenda/the-source-continues-test.md)

### What the first check missed

The first examiner could lose the very distinction it was supposed to find. It treated one unnamed site as enough when only one line was present. Consider X low versus X high. Operate P and receive high at X. With no unreported reversals, the change in the first case forces P. In the second there might be **another** site. The receiver gave both answers correctly. The old examiner failed to construct the separating continuation.

We allowed the examiner an additional fresh alternative, then included the cases with one registered line and with none. The enlarged comparison covered 10,613 pairs. In 10,573 a difference of direction could occur with both records still possible. The remaining 40 required an alarm. [Corrected comparisons](../../experiments/ongoing-lines/evidence/distinguish.json)

## Why supplying a rule matters

Giving the receiver the rule that a change requires a reversal makes it possible to explain how a connection to P can form before a later reading. If the question were how it came by the rule itself, that design would already supply what we sought to explain. If we had simply handed it the connection to P, even the first claim would fail.

The important limitation is the range of the law. A reliable relay can convey a change at a distant site. Identifying which control can cause the reading then does not identify the physical position of the indicator. A changing connection, a new source of hidden change, or a bounded delay can each alter the result. No general demand to collect every possible distinction follows.

This is a result about automatic organisation. The entries describe possibilities for an interpreter. The machine's actual work was to change links and register directions or conflict. The reason it might have to criticise the rule governing those changes is a different issue.
