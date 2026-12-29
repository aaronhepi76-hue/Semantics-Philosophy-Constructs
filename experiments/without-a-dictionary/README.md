# A movement, an utterance and a calculation

[Read the result](../../reports/without-a-dictionary/README.md) · [Deduction](../../papers/without-a-dictionary.md) · [Plan and corrections](../../agenda/without-shared-names-test.md)

## Try the receiver

Run the [demo](evidence/demo.py) from this directory. Use Python 3.11 or later, standard library only, with assertions enabled. Preserve the location of [the same interpreter](../one-machine/evidence/host.py).

```sh
python3 -ISB evidence/demo.py
python3 -ISB evidence/demo.py --calculator 1
python3 -ISB evidence/demo.py --calculator 1 --omit 4
python3 -ISB evidence/demo.py --calculator 1 --actual 0
python3 -ISB evidence/demo.py --cut replace
python3 -ISB evidence/demo.py --cut aim
python3 -ISB evidence/demo.py --cut write
python3 -ISB evidence/demo.py --cut math
```

Compare the first and second sets of numbers. Then watch what the third run leaves open. In the fourth the earlier records still fit together, but the movement from W fails to reach X. The next two runs expose the same sites. Only the first changes the answer to the movement comparison. The last two distinguish an entry that has never received a delivery from a delivered report of several available places.

## Two independent calculations

[Program](evidence/structures.py) · [Record](evidence/structures.json)

1. List all functions consistent with each partial table. Classify them by common form under all renamings. Retain all placements into a representative. Each old word placement is supported by the common forms it permits.
2. Use the physical alphabet as coordinates. For each possible word arrangement translate just the actual arrows, and then do the same for the third table. Test for incompatible successors. Any still unspecified successor can take an arbitrary value.

These agree for all 262,881 ordered triples of partial tables on one, two and three sites. They also agree for all 524,944 combinations of an old pair and an arbitrary subset of the possible common forms. On three sites there are seven such forms. Some of their 128 subsets cannot be expressed by one additional partial table. The stronger subset comparison includes those as well.

The three-site count concerns 4,096 labelled pairs of physical and word records. In 90 of them there is a name which different compatible third tables can force to **different unique sites**. After enumeration these 90 pairs fell into three classes up to independent renaming. There were 36 instances of the worked example, 36 with the two tables interchanged and 18 corresponding to the all-partial Dax example. With the set of issued number arguments fixed, one changed return sufficed in the first 72 and required a complete third table. Two changed returns on an incomplete third table could do it in all 90. These are finite counts. The [minimality of three](../../papers/without-a-dictionary.md) has a separate argument.

## An actual use

The [shared definitions](evidence/parts.py) load the [unchanged interpreter](../one-machine/evidence/host.py) and check its source identity. The two alphabets of names and places and the arithmetic arguments are indexed locally as digits 0, 1, 2. Reusing a digit carries no equality requirement across presentations. A placement is a three-digit list of physical indices in word order W X Z. A six-bit set marks which placements remain, in order 012, 021, 102, 120, 201, 210.

| Part | What the designer supplies | What is settled in operation |
| --- | --- | --- |
| [Contacts](evidence/contacts.py) | Three local alphabets, grammar, movement table, expression syntax and arithmetic instrument | Which local arrows the receiving processes enter under the actual deliveries |
| [Placement](evidence/placement.py) | Collection and combination of partial maps, enumeration of the possible orders of three positions, a six-position set | Which word arrangements have at least one compatible arrangement of numbers |
| [Readers](evidence/readers.py) | Initially empty entries, one whole relation store, addressing and movement comparison | What is installed, which record a later directive reads, the destination and any registered disagreement |
| [Examiner](evidence/episode.py) | Outside request sequence, timing of closure and isolation, declared interventions | The recorded before and after states, actual deliveries and paths to the outcome |

The old presentation and matching procedures are cut off after installation. The external motor remains available to the later reader at another inlet. A later act cannot change the stored entries in this version. The exposure ends with a contact. No further uptake of the colour or the comparison is claimed.

### How to read the evidence

[Systematic comparisons](evidence/acting.py) · [Operation record](evidence/acting.json)

* `full` covers 2,304 preparations crossing two calculator settings, six presentation orders, both movement orders, both sentence orders, six argument orders and eight contents of the three sites. There are two old movements, two three-token assertions, and three numerical contacts. The requester composes F(n) from a supplied argument. The setting is private to the evaluator. Each matching phase uses six candidate placements and six number arrangements per candidate. Every preparation undergoes repeated uses without new installation.
* `renamings` checks 72 independent word and physical renamings including both settings, with normal arithmetic. Another 432 checks relabel the numerical entries as well and feed the local numerical edges directly. No evaluation is attributed to those controls.
* `omissions` leaves out individual operations or disconnects the edges from the calculator. `changes` includes a new statement, a replaced movement report, the two all-partial examples and a contradiction. A direct numerical presentation used in these cases is identified in the program by `extra`, with `terms` empty.
* `limits` compares installations when one source is mismatched. In separate cases the examiner replaces only the numerical return or the operand in a delivered expression. Replacing 5 at the structural contact does not change the argument retained by the requester. The first draft of the examiner assumed the operand was alone in the queue. It was part of a whole received term. The examiner now waits until the operand reaches the front and checks preservation of the tail.
* `writes` compares an intact address, a change on the way to exposure, a change to installation and the absence of a delivery for X on all eight site contents. It also suppresses the sole surviving proposal in each of the two main settings. `cyclic` tests 864 point-and-look directives on two orientations, intact and replaced joint records, all site contents and all 27 choices of anchor, position and target. This 864 counts a different set of cases from the 864 triples in the static table comparison.
* `rival` was added after inspection. It contrasts equal counts of fixed places with full matching on the two main rows and two additional direct numerical presentations. It also changes only one token and checks that a request to change an unavailable exposure leaves the status intact.
* In examples, `local` uses a dash for an unobserved successor and ! for conflicting local arrows. `sent` shows the actual published reports before delivery changes. `installed` gives the subsequent local states, nonblank tape cells and pending queues. Each entry in `edits` includes the count of steps before the edit. One example includes every step of the 36 placement comparisons. Others retain the final combination steps only, as indicated by `contains_all_matching_steps`.

From the repository root, `python3 -ISB tools/replay.py -v without-a-dictionary` compares both new records with fresh output in a temporary directory. [Study inventory](SHA256SUMS)
