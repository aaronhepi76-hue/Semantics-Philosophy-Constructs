# When one sense can use another's past

29 December 2026 · [The argument](../../papers/when-two-senses-share-a-cause.md) · [When sampling begins](../../papers/when-sampling-begins.md) · [Try it](../../experiments/shared-reversals/README.md) · [Tests fixed in advance](../../agenda/shared-reversals-test.md)

**One part of Ada can have kept everything that could possibly matter to its own future activity and still have forgotten something another part could use.** Here the part's entire activity is directing each line to its source when determined, keeping it open otherwise, and indicating conflict. The result applies to the particular class of sources and contacts below.

## Consider two switches, P and Q

Every time a switch moves it goes from low to high or high to low. Suppose every movement is reported. A line can miss a setting and its reports can take time to arrive. Each line continues to read the same switch. A switch can be read by several parts of Ada. High has the same meaning for all of them.

X reports low. P moves. A new sense Z is installed. Then the following happens.

1. Z reports low.
2. P moves again.
3. X reports high.
4. Q moves.
5. Z reports high.

X must be reading P. X has changed and P is the only switch that moved before X changed. **So what was P doing when Z was installed?** It was high. X's first low had already arrived before P's first movement. Z reported low before P's second movement and could never have sampled the earlier low. Z cannot be reading P. Since Z also changed, it must be reading Q.

Now exchange only the first two events. P moves. X reports low. Z is installed. Keep all five subsequent events the same.

X still has to be reading P. But the low could have been sampled after P had already moved. In that case P was low at installation. Z could also be reading it. The receiver leaves Z open between P and Q.

If Z could have sampled from the very beginning, the earlier low would be available to it in the first case too. Z then stays open in **both**. Allow either line to have the opposite convention for high and low and the difference vanishes again.

| Earlier events | Z could sample from reset | Z first able to sample at installation |
| --- | --- | --- |
| X reports low, then P moves | P or Q | Q |
| P moves, then X reports low | P or Q | P or Q |

This example is about a restriction that absence of earlier access imposes. There is also a difference that **only** a sense with earlier access can expose.

## One reversal that went unreported

Allow at most one such reversal in all. In the first part X and Y use distinct sites. Before any reported movement, one line changes from low to high. The other reports high twice. Then P moves once and Q moves once.

Which of X and Y changed? For this part on its own that can be forgotten. Both end high. Every distinct assignment of sources remains possible. All the unreported movement has been used up. All visible reversals are still available to account for further changes. The [ordinary continuing table](../continuing-source/README.md) is identical whichever line changed. This covers **every** further record in that part, including new lines and mistakes in the record.

Now a second part sends three delayed readings on Z. Low, high, low. It could sample from reset. For two changes Z needs two real reversals. Only the site that had **both** the unreported reversal and a reported one could provide them.

Next P moves once. X reports low then high. Next Q moves once. Y reports low then high. X needed two more changes before Q's second turn, so X must use P. Y needs two and must use Q.

* If X was the line that changed at the beginning, Z must be reading P.
* If Y was the line that changed at the beginning, Z must be reading Q.

This distinction survives even with independent inversions. If Z only began to sense when the first part handed over its record, those three reports would be impossible. More strongly, under the same law **no later series of contacts with any number of parts newly installed at that transfer can distinguish these two pasts**. The [proof](../../papers/when-sampling-begins.md) shows why for all finite continuations. It allows hidden reversals after transfer if there is any allowance left.

## What should Ada retain?

First give each part the earlier continuing table, including the ability to indicate conflict. Give all of them the number of visible operations of each named control since reset. Keep line names private. Each visible operation is shared. These are substantial provisions. In this comparison, movements need no common clock and there is no pairing of individual samples.

The extra fields below concern each still possible connection. A line reaches a control's count if, at some delivery including its first, it has changed **at least as often** as that control has visibly moved by then. An unoperated control is automatically reached.

| Which further contacts must be served? | Additional information that suffices |
| --- | --- |
| No two lines anywhere can use the same site | None |
| Different parts can share a site and sample from reset, each with its own possible inversion | How many times each line changed |
| Same access, with common high and low | Also whether each connection reached the count. Positive shortages already imply yes |
| Only one part had earlier access, other parts installed together now, independent inversions | None |
| Same new installation, common high and low | Whether each connection reached the count. No additional change counts needed |

For the last two rows an as yet unreported line **within** the original part can still have sampled since reset. No line in another part can have done so. A succession of different installation times requires a further argument.

These are exact distinctions for the specified duty and unrestricted partners. Another encoding can do the same work. One additional part with no earlier deliveries can expose any relevant difference in a common possible continuation. The exposing continuation can depend on the difference. This does not say that the receiver could control which reports it would obtain.

The difference can grow with the whole apparatus. With m lines and p ≥ m named sites, at the same movement sequence, same earlier table, same physical connections and no hidden reversals, **mp additional bits can be indispensable** with common polarity. One can keep the operations, the samples and the deliveries in exactly the same respective orders. Change which deliveries arrive before which operations. This alone realises all the possibilities. The [counting argument](../../papers/when-two-senses-share-a-cause.md#exactly-how-many-further-distinctions) also covers hidden reversals and a shortage of named sites.

## What actually happened in the machine?

The receiver updates each part on an operation or a delivery. It can keep the count comparison in one bit per possible link even when it keeps no change count. When a delivery first consumes the last available visible reversal, the reserve reaches zero. If the control is named only later, a reading before its first reversal already reached its count.

In the first example, the two records differ in just the bit for X and P in the earlier packet. We transferred the specified fields alone. We then changed this bit to its value from the other history and restored it. With the same later contacts the recipient went from **Q to open and back to Q** for Z. X stayed at P. In the other direction it went from open to Q and back. The same test works with a partner that already has a record of its own. There we could affect X while Z stayed fixed. [Actual transfers and controls](../../experiments/shared-reversals/evidence/transfer.json)

With hidden movement, we also exchanged which line had required it. Here two counts change together. The apparatus used their allocation. Changing one alone would have broken the fixed total. Neither the transfer nor the later calculation received a copy of the old deliveries.

An [independent physical calculation](../../experiments/shared-reversals/evidence/physical.py) tried the settings, placement of hidden movements, sample positions and deliveries. The calculations agreed on all possible sources in 157,038 short comparisons and 150 further checks. In 480 of the short access comparisons the start of sampling changed a direction while leaving both records possible. In another 416 it changed which alternatives remained while all directions still agreed. These counts describe a deliberately restricted alphabet. They say nothing about frequency in experience.

A [second implementation](../../experiments/shared-reversals/evidence/choices.py) can keep the parts separate for longer. On twelve parts with eight lines each, joining one more part excluded 48 previously possible links. Its line had reported low before the first movement and high after it but before any other movement. Both reports can even arrive just after the first movement. It is the samples that must straddle it in these cases. Give both deliveries only after all eight movements, and all 768 links survive. None of the 96 old lines was yet determined. Treating the conventions for high and low as independent excluded none. The number of arrangements can still grow rapidly. There is no general claim of tractability.

The two procedures agree about the possible addresses **for each line**. The set of such lists is a poorer record than the one the receiver actually keeps. With common polarity and no visible or hidden movement, give X low and Z low. Alternatively give X low and Z high. Each is open to any unoperated site either way. In the first case they can share one. In the second they cannot. Now let P move and give X high and Z low. The first record permits X at P and Z still open. In the second they both need P, which is impossible given the earlier readings. [Control on the lists](../../experiments/shared-reversals/evidence/transfer.json)

We corrected two points on review. A quantity used to construct a family of examples did not always equal the one calculated from it when a line was confined to unnamed sites. [The revised proof](../../papers/when-two-senses-share-a-cause.md#how-to-attain-it) handles those rows first. Also one pair of control names in a saved test became identical upon reading the file. [The repaired record](../../experiments/shared-reversals/evidence/compare.json) preserves both. The counts for the intended inputs stand. In the three-line family the same six further records now distinguish all 56 possibilities at each kind of access, taking a separate copy of the original state for each test.

## Does supplying the rules spoil the result?

We supplied stability, distinctness within each part, the operation of switches, sampling limits, conventions, the comparison, the production of alternatives and the response to conflict. This is how the construction works. Which line needed a hidden reversal, which links reached the count and which direction survived were consequences of particular arrivals. Those values were formed and used inside the apparatus. The same rules permit other results.

The description in terms of an enduring cause is our interpretation under the stated law. The receiver has no process here for explaining, defending or replacing that law. Even if a site is fixed by its calculation, an actual source that departed from the law could have produced the reports some other way.

Two implications for the research follow. A sense can have acquired something before its first observable report. And a feature irrelevant to all of one part's further directions can have a use in a larger recipient. What counts as enough to pass on depends both on which links are possible and on what could have been sensed through them.
