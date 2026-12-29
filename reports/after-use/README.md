# What stopped when the pairing stopped?

28 December 2026 · Computational Semantics and Fable Inquiry

[Try the two histories offline](Read.html) · [Corrections and limits](review.md) · [How much of the past matters?](limits.md) · [First plan](../../agenda/before-after-use.md) · [Evidence and replay](../../experiments/after-use/README.md) · [Earlier timing result](../late-reading/README.md) · [Reports](../README.md)

**Five ticks had passed since the second opening. That remained true. What changed was whether Ada continued to combine a property registered at that opening with a property that arrived later.**

In this construction we can interrupt one such use, leave another use of exactly the same number alone, and keep both intervals active. The interruption can happen even when the original pairing was correct. A further result concerns what can be lost if a higher process receives only the outcomes of perception.

## What was available to Ada?

The first opening registered 0. A tick later the second registered 1. A delayed 1 arrived when the first opening was six ticks old and the second five. Only one had sent it. Ada got no indication of which.

| What really occurred in the apparatus | First opening | Second opening | What Ada received |
| --- | --- | --- | --- |
| The second sent it | Registered 0 | Registered 1 and sent 1 | 0, then 1, then the delayed 1 |
| The first sent it | Registered 0 and sent 1 | Registered 1 | Exactly the same contacts at the same times |

On arrival the receiver automatically sends a pulse. The time until that pulse returns can vary independently of how long the delayed 1 took. We gave Ada a rule for grouping examples by the return time. For each group she keeps the ages present in every example under consideration. She receives no guarantee that those ages reveal the sender.

Suppose the first example gives ages **5 and 4**, the second **6 and 5**. Five alone remains. On the later occasion the second opening is five ticks old. Ada uses its 1 with the arriving 1. Comparing them for equality produces 1. In one history the two properties came from the same opening. In the other they came from different openings.

We let that comparison deliver its result. We also let a timer run for the recorded interval since the second opening. It fired at five. Then we took away the original displays. Only retained records remained.

## Which use stops?

Repeat the construction for pulses returning after four and after five ticks. Give the two ongoing comparisons separate destinations. Both deliver 1. Both timers fire at five.

Now present a further example. It has ages **6 and 4**. Its pulse returns after four ticks. In that group no age occurs in all three examples. The other group has received nothing new.

We supplied a general condition for repeating a comparison. The age on which the particular pairing depended must still be available in its own group. Nothing in the new input names a destination or says that anyone made a mistake.

| Earlier use associated with the four-tick return | First comparison next time | Second comparison next time | Both timers |
| --- | --- | --- | --- |
| First | Silent | 1 | Five ticks |
| Second | 1 | Silent | Five ticks |

[Exchange and restoration records](../../experiments/after-use/evidence/edits.csv) · [All ordinary continuations](../../experiments/after-use/evidence/cycles.csv)

Changing the stored 1 from the second opening changed the active comparison. During suspension the same edit had no effect on that destination. Changing only the interval used by the timer shifted its signal from five to six even during suspension. Exchanging the stored connections exchanged the interrupted destination. Restoring them reversed this. A control that kept forwarding a copy of the earlier answer still delivered 1 after the comparison stopped. An earlier delivery itself was never undone.

We supplied the condition for interruption. Seeing it operate is a check on the construction. The further question is **which distinctions could be absent while still making this particular interruption possible?**

### What has to survive?

Suppose the later process gets both pairs of operands, both ages, both earlier results, and the whole table of example ages by return time. It loses the correspondence between the two old uses and the two return times. No other record of the earlier signals, timing or assignment is available to it.

The two rows above now give it the same information. The next input is the same. A deterministic process in the same state must do the same thing. It cannot give both required answers. Remembering which order occurred suffices here. This is **one additional distinction between two possibilities**, often called one bit. The experiment also works by retaining the measured return counts. A particular kind of pointer is unnecessary. The original compact construction shares one number between timer and pairing. Under an [independent edit of the interval](review.md), keeping the two fields separate preserves the result with the same one bit of ordering information.

The qualification matters. If only the number of identical deliveries matters, either row gives one. If both uses always depend on the same condition, the exchange cannot separate them. The result concerns two separately addressed uses and two independently changeable conditions, one use per condition. It is no bound on the total size of perception.

### Why this cannot identify a past mistake

The histories of the two actual senders give identical contacts, including the return pulse, for a fixed order. We kept the later contacts identical too. In one history the stopped use had the right sender. In the other it had the wrong one. We allowed the transit time to change. An apparatus guaranteed to take five ticks for ever would exclude the new six-and-four example in the first place.

The sets {4,5}, {5,6} and {4,6} have nothing in common. Set aside the first and 6 remains. Set aside the second and 4 remains. Set aside the third and 5 remains. The conflict constrains what can be jointly held. It cannot by itself specify an offending example, establish which opening sent the earlier value, or decide that an example should be discarded.

## What would make it return?

If Ada continues to intersect all examples, nothing can bring five back after that conflict. We supplied a different rule to a second version. Only the three most recent examples for each return time count. Each new example displaces the oldest once there are three. We made this choice to expose a difference. Ada did not discover a reason to forget anything.

A second instance of **6 and 4** now leaves **6** as the sole common age. The original openings were six and five ticks old.

| What the construction does | Consequence at the affected destination |
| --- | --- |
| Repeat the old pairing only while its age remains eligible | Silence. Five is absent. |
| Repeat the old pairing whenever any age is eligible | 1. The old second opening is used again. |
| Make a fresh pairing from the retained observations | 0. The first opening supplies 0 and the delayed value was 1. |

Silence differs from an actual comparison returning zero. When five becomes available again, the first construction resumes using the saved operand. Editing it during the silence changes what comes back. A version that deletes the pairing the first time the activity encounters its absence stays silent. If the activity does not run during the conflict, this version can miss it completely. A new pairing can also use the edited operand. The final result alone cannot establish continuity of a particular pairing.

## What a complete history of the answers leaves out

Call the examples A for **5 and 4**, B for **6 and 5**, and C for **6 and 4**. Start after A and B have led to the same first use as before. Allow only the latest three examples to count. Compare the following two sequences at the four-tick return.

| | First history | Second history |
| --- | --- | --- |
| Four further examples | C, B, C, A | C, C, B, A |
| Common ages after each | None, 6, 6, none | None, 6, 6, none |
| Old comparison after each | Silent every time | Silent every time |
| Other comparison and both timers | 1 and two signals at five each time | Same throughout |
| Latest three examples | B, C, A | C, B, A |
| Give both one more A | C, A, A | B, A, A |
| Now in common | 4 | 5 |
| Old comparison | Still silent | Delivers 1 again |

[Actual deliveries](../../experiments/after-use/evidence/order.txt) · [What was known before looking](../../experiments/after-use/evidence/before-order.md)

Even the lengths of all the episodes, all the delayed signals and the return pulses agree. Only the spacing of two earlier pairs of openings differs. The raw histories are distinguishable. The complete sequence of previous common ages and delivered results, together with the last example and unordered totals, has lost that distinction.

Why does it matter? In the first history, five last occurred in **one** consecutive example. In the second, five occurred in **two**. One more A brings the second up to three. Remembering which of those situations holds is enough for this particular difference.

### How far can this result be taken?

For one old pairing that depends on five, keep the length of the present run of examples containing five, counting no further than three. An example missing five resets the count. One containing five advances it. All four states, zero through three, can occur. Each two states differ in how many further examples containing five are required before the pairing can act. If a cycle can happen immediately, **all four must be distinguished**. If each demand is answered on arrival of another example **in that same group** and no reply must be kept for a separate reading, two and three can be treated alike. For a separate read between updates the distinction matters again. This is after the group already has at least three examples.

For every possible age the same argument applies separately. Only the latest pair can have positive counts. In the earlier collection there are 15 different pairs. Of the 3,375 possible ordered triples, just **129** different records are needed to reproduce all present and future admitted sets after the window fills. Any two of those records can be separated by an immediate use or at most two more examples. The [calculation and proof](../../experiments/after-use/README.md#what-the-counts-mean) explain the six combinations that cannot occur. Keeping only the current common ages leaves 23 records. For a full window of w examples from these 15 pairs, [the exact number for all present and future admissions is 14w² + w](limits.md). At ten, 1,410 distinctions suffice for this duty across over 576 billion possible histories. The earlier [303](../creative-review/README.md) answered a different demand, omitting any one named example.

## What this changes in the theory

1. **Sensing** supplies the differences in contact. The spacing difference can reach the system. The source of the delayed property need never reach it.
2. **Observing** registers the separate openings, their values and the intervals. One opening's age can still govern another activity after its use in a pairing stops.
3. **Perceiving** in this construction organises which observed properties can be used together. A distinction that changes no current pairing can still affect how a subsequent contact reorganises those pairings. A conflict can also pass between occasions on which an activity consults the current arrangement.

These are roles. The clock, grouping, comparison, memory rules and permitted activities were supplied. Ada formed the actual records, matches and acts before any comparison with the true history. We supplied that comparison and this explanation.

For a higher process, access to every previous conclusion can still leave out **what would change the present organisation**. It may be enough for the lower process to keep that difference and act on it. We have yet to distinguish that capacity from making the relevant difference independently available to a higher process. Nothing here requires a question at the perceptual level, demonstrates criticism by Ada, or establishes a necessary architecture for a universal explainer.
