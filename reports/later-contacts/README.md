# Why keep a report that made no difference?

29 December 2026 · [Try the machine](../../experiments/later-contacts/README.md) · [General result](../../papers/what-a-later-sense-can-use.md) · [How many points?](../../papers/after-the-sources-close.md) · [Decision before testing](../../agenda/later-contacts-test.md)

Suppose a movement took P to Q. There are only two places. We do not yet know whether Q stays put or goes back to P. In another vocabulary, W leads to X. If Q stays put, W must be P. If P and Q exchange, W could be either.

Now two new parts arrive. Each has two local names. Each says v leads to u. One of them also says u stays put. This last report rules out exchange. W must be P.

The other part now adds that its u also stays put. What does this change?

It changes **nothing in the current arrangement**. It can change what must happen if the first part is withdrawn. The second part now independently rules out exchange. Without that last report, the direction would have to become open again.

## What has to survive?

Change which of the two parts originally gave the extra report. Withdraw exactly the same part in both cases.

| Which parts said u stays | Where W points before withdrawal | After withdrawing the first part |
| --- | --- | --- |
| Neither | Open | Open |
| First only | P | Open |
| Second only | P | P |
| Both | P | P |

The middle two histories agree on every current match, including where each part's **own** names go. Even a complete account of the arrangement loses the difference. Counting reports loses it too. Retaining which restrictions can still be made by which part suffices here.

With m parts, the same argument requires at least **one bit per part** in the worst case, somewhere in the whole available state. Choose a part on which two histories differ. Withdraw all the others, naming them without repeating their contents. The resulting directions have to differ. This is a proof for any finite m. It does not require that the machine use one particular format. Giving the machine the withdrawn contents again changes what it has to remember.

We ran [all histories through six parts](../../experiments/later-contacts/evidence/withdraw.json). With six, 63 of the 64 histories ended at a single identical arrangement. Each of the 2,016 pairs of histories could still be distinguished by identical withdrawals in the two histories. In 430 pairs even the number of extra reports agreed.

## What a third sense can do to the original two

A different difficulty arises with only two places. In one history W leads to X. In another X leads to W. P leads to Q in both. Both possible matches still fit both histories. The same two kinds of movement are possible in both. Yet a new report that one place stays put requires W at P in the first and W at Q in the second.

The old part can lose something important even if it remembers **every entire match** and every possible movement separately. It needs the connection between them, or some other means that can do the same work.

What if all Ada can do is go to one place at a time? How much of a whole match can this expose? **For the following three comparisons, points and directions are confined to the two original parts.** The extra sense constrains the movement. Its entries are inaccessible to the act.

* With just two partial tables of one movement, no further restrictions on the missing rows, and conflict visible, one point at a time suffices to expose any difference between the sets of matches. If a proposed match fails, some row gives incompatible results. Identify its starting point. The discrepancy then appears as conflict or as a different forced destination.
* Give a third part the means to restrict which **whole movement** is possible. With six places we obtained two histories in which even three compatible points could never expose the difference. With four particular points one history forced the direction to 6 and the other left it open.
* The [argument for n places](../../papers/after-the-sources-close.md#one-additional-sense-can-make-the-bound-grow-with-the-whole-arrangement) gives n − 2 points in this family when both histories must remain possible. It gives half the number of places, rounded down, when points causing conflict count as a test too. Without a sufficiently informative test, different complete matches can even agree on **every** such continuation both admit. See the [nine-entry cases](../../experiments/later-contacts/evidence/loops.json).

An earlier version of this report did not make that restriction explicit enough. The receiver we built actually has further possibilities. With access to the late instrument's named mover, the four-point statement no longer holds. The [scope check](../../agenda/later-contacts-test.md#where-a-point-may-land) identifies the exact comparisons.

In the six-place receiver the common movement type was supplied. [A separate check](../../experiments/later-contacts/evidence/loops.py) placed the late table in all orientations to test how that constraint arises. We did not ask the six-place receiver to work out where its common law came from.

## How did the recipient work?

We let each part close after considering its own rows. For each possible movement up to a change of names, it kept the possible positions of **pairs** of its entries. In smaller examples fewer entries suffice. No later operation could fetch the earlier rows from it. The continuing receiver kept these records separately. It joined them under the current contacts and installed the direction for every name, or left it open or in conflict. A reader had access only to the installation.

More simultaneous points may be needed to expose a difference than entries in the individual records used to calculate it. The common types, the names of the entries and the positions in the pairs matter. Merely recording that two properties sometimes go together would not suffice.

For operations taking several arguments the [general construction](../../papers/what-a-later-sense-can-use.md#when-any-two-parts-may-be-brought-into-relation) specifies how much to keep together in each part. It accepts any changing finite number of views in the same declared language. Some retained information can be as informative as the original rows. The number of records can become large. This is an exact small construction.

## Did the installation do anything?

The earlier [movement, word and calculation instruments](../without-a-dictionary/README.md) ran separately. The old instruments were removed after delivery. Before any direction was requested, the following changes were visible at the reader.

| New delivery | W | X | Z |
| --- | --- | --- | --- |
| Physical and word reports only | Open | Open | Open |
| Add calculator returning 556 | P | Q | R |
| Also add calculator returning 566 | Conflict | Conflict | Conflict |
| Withdraw the first calculator | Q | R | P |
| Withdraw the other | Open | Open | Open |

In the [direct intervention](../../experiments/later-contacts/evidence/route.json) we altered just the X cell after installation. A calculation over the unchanged original reports still selected the former place. The reader looked at the replacement place, while W continued to reach its own place. In 16 of the 32 changes the two places gave the same final reading. Omitting the X cell from a new installation left no X delivery. Withholding the entire installation let the previous directions continue to act. Restoring the update made them open. These rule out a reader deciding solely from the original reports in this apparatus.

The physical contact left one movement untested. A forced direction can be physically mistaken. In particular the intervention series used the same actual movement at the untested place for both calculator settings. Acting at a place is not a test that the place is right.

In the calculator examples a fixed translation of 456 to PQR also fits. We spotted this in the plan. In a [separate control](../../experiments/later-contacts/evidence/checking.json), two local tables, 556 and 446, have identical structure. The point identifying W with 4 sends it to P and Q respectively. Both histories remain possible. The second table was entered directly, outside the two calculator settings. This separates a record of the particular later connections from simply knowing the kind of movement and using a fixed translation.

## What changed when we let the acts use the new names?

We [repeated the calculation](../../experiments/later-contacts/evidence/access.json) with additional contacts between parts. Number the six entries from 1. Point words 4 and 5 at places 4 and 5. With the full history, words 1 through 5 are fixed, so the sole moving entry in the late table has to be word 6. With the dropped report it may be 3 or 6. Two points suffice here if the act can address the **late mover**. Add the point equating the mover to place 3. Now the old request for word 6 gives place 3 versus open, with just three points. If an incompatible point counts, identifying word 3 with the mover by itself exposes a difference.

Even a **blank view** can change what is possible if its entries can be used in points. Take five places. The first two lead to place 5. The remaining three stay put. In one word list the first two words lead to word 5. In another it is the third and fourth. No old point compatible with both settles the first word. Attach the first word to one blank entry and the first place to a **different** blank entry. They must therefore differ. In the first history only place 2 remains for word 1. In the second both 3 and 4 remain. Removing either point makes the first word open again. The blank view supplied no movement reports. It supplied **distinct positions we could use**. The pointing contacts themselves were supplied. This is a new ability to constrain a match, not stronger evidence from the blank view alone.

## Where this leaves the inquiry

The designer supplied a shared vocabulary of operations, a means to compare them under renaming, the local report boundaries, the meaning of points, withdrawal handles, and the means of installing and using an address. The receiver constructed which simultaneous placements remained possible as needed and which directions to issue. It neither labelled a report untrustworthy nor decided to remove it. We chose the withdrawals.

A future explainer could need access to differences that the currently accepted arrangement has already lost. Which differences depends on what the explainer can later do. This demonstrates a specific need for recoverable contribution under changes. It does not show that every learner needs explicit copies of the past, that the roles refer to enduring physical objects, or that being able to withdraw a restriction amounts to criticising an explanation.
