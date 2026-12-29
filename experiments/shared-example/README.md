# Which reports can be used together?

28 December 2026 · An extension of the two lamp histories

[Argument](../../reports/shared-example/README.md) · [Plan](../../agenda/before-shared-example.md) · [Previous calculation](../../reports/passage/cases.md) · [Other studies](../README.md) · [Inventory](SHA256SUMS)

## First case

Read **24 24 25 47 47 57** in [the recorded comparisons](evidence/deliveries.csv). Each two-digit entry gives the ages of the two openings when a value arrived. The first three entries share only age 2. The last three share only age 7. The lamp should stay off because those reports have no age in common. The short rule gives 2 and 7 the same message and lights the lamp. Why does this failure occur only after all three earlier examples have expired?

| Additions between the two readings, including the one at the second reading | Possible ordered report pairs | Message values needed per occasion | Extra values if the signal for five is free |
| --- | ---: | ---: | ---: |
| One or two | 149 | 6 | 5 |
| Three or more | 529 | 21 | 14 |

## Exact claim

Take three consecutive examples from the fifteen allowed age pairs, with repetitions unrestricted. Form their intersection S. After d additions form the new intersection R of the latest three. There are d minus one unobserved additions strictly between receipts. The duty is to indicate whether S and R share at least one age. Both reports arrive. Each message is a deterministic function only of the common ages on its own occasion. The recipient has no earlier history or route to the examples, time taken, internal state or unseen reports. Message boundaries and alignment of age units are given.

The primary comparison counts the distinct possible messages needed for either occasion. The optional comparison counts the additional possible values on a separate channel when the yes or no signal for five is already delivered on each occasion. The first message must be fixed before any later example arrives. In both cases the recipient starts fresh. We require the result for every permitted sequence at the stated separation. The argument even allows separately designed first and second mappings. The constructions use the same one twice. The lower bound is also a bound on distinguishable states just after a first receipt if no other route to it remains, counting any retained free signal as part of the state.

## What makes the two reports compatible?

The allowed pairs, with the older age first, are

| | | |
| --- | --- | --- |
| 4,1 | 4,2 | 4,3 |
| 5,2 | 5,3 | 5,4 |
| 6,3 | 6,4 | 6,5 |
| 7,4 | 7,5 | 7,6 |
| 8,5 | 8,6 | 9,6 |

Any pair can repeat three times. Disjoint examples yield an empty intersection. Each age from two to eight has two different possible companions, so can occur by itself as the common age. One has only four as companion, nine only six. Thus there are exactly 23 possible reports.

For d of one or two, the two windows share at least one example P. Both endpoint reports must be subsets of P. This condition is sufficient too. Fill all shared positions with P. At each end separately choose one outside example whose intersection with P is the desired report. To yield a double repeat P. To yield a single, choose a different companion for that member. To yield nothing choose a disjoint example, which exists for each listed P. Fill any remaining position with P. These histories realise all 149 compatible ordered pairs at either separation.

For d at least three, pick two triples independently and fill the space between them arbitrarily. All 529 ordered pairs are possible. The replay enumerates d equal to one, two and three. Larger d follows by inserting any necessary intervening examples, with no change to either endpoint.

## Upper and lower bounds

**While a shared example remains.** A double report contains every age the other endpoint could report. Either empty means no overlap. Otherwise a comparison between two singles is sufficient. Distinguish singles four, five and six, with all remaining singles in one class. No two distinct ages in that last class occur in a permitted pair. This gives six message values in total.

Take six actual first reports — empty, three, four, five, six, and the pair four with six. The four singles occur pairwise in allowed examples. Any two of them can be separated by a common later report equal to one of the two singles. Empty can be separated from any nonempty report in this list by a single member of that report. To distinguish the double from any of these singles, use a later four or six different from that single. The compatibility condition ensures the two histories exist at each separation. Same first message and identical second report would force identical results, a contradiction. Thus all six first messages are necessary. Reversing sequences exchanges the two occasions, so the same lower bound applies at the other end.

With a free signal for five, use the same class for five alone and the other unnamed singles. The signal resolves this ambiguity. Five first reports from the separating family all lack five, so at least five extra values are necessary.

**After the last shared example expires.** Erase one and nine, whose appearance in any report entails that their respective companions occur. Dropping them preserves the outcome of every overlap comparison. It merges 4,1 with four alone and 9,6 with six alone. This gives 21 possible remaining sets. Any two differ by a member that is available alone. A common second singleton consisting of that member separates them. Thus 21 are necessary. With a free signal for five, also erase five before sending the set. Restore it from the free signal or use the fact that both flags are on. The seven reports containing five reduce to empty or a single already available without five. The remaining 14 sets that lack five still require distinct messages.

**Scope.** A sender given both sets can compute the lamp directly. A recipient revisiting the earlier histories has different access. If an unknown gap could exceed the span of shared examples, a short first message cannot be rescued merely by later learning the gap. The counts are properties of this family, this access and this use. They make no demand on the number of senses and supply no method of discovering what a subsequent inquiry will need.

## Evidence

* [Initial plan](../../agenda/before-shared-example.md). [Input contacts](evidence/starts.csv), [two histories](evidence/before.json) and [earlier ordinary outcomes and interventions](evidence/lamp.csv) are unchanged copies of the corresponding files from [one-path](../one-path/README.md). The new restricted reconstruction checks the ordinary outcomes.
* [First messages](evidence/first.csv) recorded with [the two proposals](evidence/first.py). All 3,375 first triples appear. No subsequent report enters either message function. A dash means empty. D means two ages and O a single from the combined class. The suffix extra marks the variant with the free signal. In the far variant a dash can also be the residual message with five already conveyed separately.
* [Comparison](evidence/compare.py) joins the triples on shared examples, preserving multiplicity. [All possible endpoint pairs](evidence/deliveries.csv) give one real sequence and the number of sequences for each. Each two-digit token is a single example with its ages sorted, so 25 denotes the pair 5 and 2. Zero, one or two under skipped counts intervening additions. Required means a shared age. Near and far are the proposed comparisons with and without a common example.
* [Necessary distinctions](evidence/forced.csv) supply two histories with the same second report and unequal required results, for every pair in each separating family. The final column flags the subfamilies used with the free signal. [Independent enumeration](evidence/verify.py) gets ages from spacing and transit duration instead of arrival marks. It checks every sequence and both earlier histories of every separation witness. It checks that equal pairs of messages cannot require different results in the claimed range.
* [Earlier case](evidence/restricted.py) checks what happens if each age report is a subset of four and five. A flag for five and a flag for exactly one age determine whether four is present. The flags differ exactly when four is present. A flag for a nonempty report in place of exactly one does not suffice. [Recorded results](evidence/checked.txt)

## Which mergers are forced?

The [follow-up plan](evidence/before-classes.md) asks whether any two single ages must share a message when only six values are allowed. The [calculation](evidence/classes.py) takes the six separating reports as labels, tries all assignments for the remaining singles and checks that each surviving assignment extends to a complete rule. [Four assignments work](evidence/classes.txt). Only three and seven share a message in all four. A seventh value can separate them.

In the first case above another six-value rule correctly leaves the lamp off. For 2 followed by 6 the roles reverse. For 3 followed by 7 both rules make the false match after expiry. All three examples appear in [the calculation](evidence/classes.txt).

The [additional replay](evidence/audit_replay.py) derives the endpoint counts from the lengths of the shared and unshared parts of the windows. It checks the older lamp records, the separating families, the four single-age groupings and the joint messages with the five signal retained. The number of joint messages is seven at short separation and 21 after expiry. When the five signal is free the extra channel alone needs five and fourteen values respectively.

## Replay

From the repository root use `python3 -ISB tools/replay.py -v shared-example` for the initial calculation and further checks. Use Python 3.11 or newer, standard library only, with assertions enabled. In the evidence directory the initial comparison runs as follows.

```sh
python3 -ISB first.py
python3 -ISB compare.py
python3 -ISB restricted.py
python3 -ISB verify.py
```

The concatenated output is [checked.txt](evidence/checked.txt). The [replay helper](evidence/repeat.py) combines the four outputs. For the subsequent checks run `python3 -ISB classes.py` and compare with [classes.txt](evidence/classes.txt), then run `python3 -ISB audit_replay.py`. The first two commands of the initial comparison compare the generated tables with the deposited files. Their original recording mode creates new files only and is unnecessary for replay.
