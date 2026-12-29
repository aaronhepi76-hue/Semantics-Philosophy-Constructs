# How a use could stop without losing a reading

29 December 2026 · Construction proposed before the trials · [Question](question.md) · [Outside conditions](theory.md) · [Several connections](stretches.md)

## What has to reach the comparison?

Consider the two-connection case.

> L → X₁ &nbsp;&nbsp;&nbsp; Y₁ → X₂ &nbsp;&nbsp;&nbsp; Y₂ → R

A strength of 1 enters at the source of the first passage. Another of 3 enters at the source of the middle passage. These are independently supplied readings, as in the earlier example. Their actual deliveries can precede or follow either passage. Neither amount announces how the pulses belong together.

Suppose both readings reach the end of the line. A new strength of 2, compared with their average, gives equality. A comparison at the end of the first connection uses just 1 and gives an increase.

Two additional passage reports link Y₂ to a separate place N and N to X₁. Suppose the connections are used on the condition that each entrance closes by the time its exit opens. The application across both connections has become impossible. The two short applications still work. Only 3 can now enter the comparison at R. A new 2 gives a decrease there. The comparison at the earlier place can still give an increase. Which short connection was wrong? The reports do not decide that.

This is a conjecture about the next automatic operations of a specified device. It has no rule for deciding which thing outside is trustworthy. The order constraints in the [previous argument](stretches.md) would still hold in a room without this device.

## What I supplied

- One bounded inlet for each available directed report. Each arrival can activate one gate. The gates start closed. A repeated activation can have no further effect. No common sample, packet identifying a partner, delay limit or report of termination.
- Physical places Xᵢ and Yᵢ. An arranged line of **possible** continuations. The particular incoming and outgoing passages that could be used along the line are specified in the wiring. The assignment of an incoming contact to a particular candidate is a substantial grant. The actual sharing of a change, if any, is withheld. This is no explanation of how Ada acquires these candidates.
- Separate lines carrying earlier strengths. A strength at Yᵢ₋₁ can take the designated primary passage Pᵢ₋₁ and is then available at Xᵢ. The copies on this line can continue through the tentative connection and the next open primary gate. A later arrival of a strength can use an earlier opening. Each destination has room for one copy per origin. A transferred amount is held until the end of this preparation. Other directed contacts can affect the conditions of use without being routes for an amount. Circumventing a gate by a different numerical route is a separate control.
- A second, independent effect of each directed report. A mark local to a place can propagate along any activated reported arrow, and an arriving mark can propagate further. Each place can hold at most one such mark per origin, including its own initial mark. These origins are internal lines in the apparatus. The arriving pulses carry no names. No proposal to limit the number of lines independently of the size of the construction.
- The rule by which marks restrict applications. At a receipt of the mark from Yⱼ at Xᵢ with i ≤ j, send a blocking signal to the application [i,j]. This is the closing requirement. For a receiver sensitive to a shared rise add the opposite test at each individual connection. For a receiver sensitive only to succession use the mark from Xⱼ₊₁ at Yᵢ₋₁ instead. Each blocking signal can spread one step towards an earlier beginning and one step towards a later end, repeatedly. It stays in place. Those local wires implement the asymmetry of a longer application requiring every part it crosses.
- A local comparison with each fresh sample. At end b the input is all amounts that reached this comparator from beginnings a ≤ b while the corresponding read of [a,b] is currently unblocked. The branch is checked **at use**. A blocked contribution remains stored. A local total and count enter the [old contrast](../../experiments/continuity/evidence/receiving.py). If none is readable the device makes no numerical comparison. A separate tap can read a strength before it crosses the first connection.

The positions, different lines of influence, condition on each receiver, arithmetic, test opportunities and local indivisible read are all supplied. There is no command that names a connection to withdraw when a pulse arrives. In particular the two reports involving N can each affect a great many destinations. Their significance to a particular read depends on what has already passed. The recipients operate on arrivals and retained effects. They are never given a list of possible outside histories. The calculated obstructions are still part of the explanation of **our design**.

## Why this can work without a completion signal

A gate opens once. A mark, a copied amount or a block can arrive at a given place only once on its line. Each transfer preserves its input. In a finite preparation, if every enabled transfer is eventually allowed, the marks at rest give exactly the directed paths. Every mark that travelled has its series of gates. Induction on path length gives the converse. The same argument on a line gives the amount copies. Induction on extensions of an interval gives exactly the blocked applications from the marked intervals. All three effects accumulate independently. The comparator receives no notification of rest.

At rest, for an occupied contribution all the primary reports of its stretch must already be present. So the [stretch result](stretches.md) applies even if other primary reports are missing. Several admitted beginnings at one end can be used together. The earliest admitted stretch at that end contains all the shorter ones, and its possible history works for all. Different ends may rely on conflicting possibilities. Before propagation finishes even that local guarantee about the reported set need not hold.

### What if a further operation needs two separated stretches?

Supply one further operation whose two inputs are the amounts from the first and the third short applications. Give it another copy of the mark mechanism. Here we examine only the closing requirement. Include a one-way internal passage from Xᵢ to Yᵢ for each connection required by this operation. A mark returning from Yᵢ to Xᵢ for any required i blocks the joint use. A circuit must contain a real reported step, since these internal passages alone are disjoint. Conversely any new circuit must use an internal passage. This reasoning presumes the reported background is consistent.

These are prearranged destinations. A local test there uses both amounts or neither. A device that accepts the pair whenever the two short applications work will disagree on the proposed case. The difference concerns this extra activity. No claim that every recipient must be prepared for it.

## What can never be guaranteed just by waiting?

A pulse passes X and one from Y passes Right. Compare an ordinary single Middle with a split history Y, Right, Left, X. In the latter a successful return from Right through Left can be held back. All the earlier deliveries, internal transfers and any finite number of tests can be identical. Whenever an automatic recipient makes a definite use after a finite wait in the first case, it can have made the same use in the second before that report arrives.

Consequently no rule with this access can both act eventually on the silent history and guarantee that a further admissible delivery will never defeat this continuation. Even an additional delivery to a distant inlet can be too late to affect the current sample. There is no claim against a system able to inspect the connection independently, or one given a deadline on arrivals. A later effect can alter a new use. It cannot retract an act already made.

## Why the output alone is insufficient

1. After the first use a strength might have been erased from one branch. With no more admissions on that branch, erasure could mimic every ordinary later comparison. Isolate the occupied cell from refill. Interrupt just the block and test it before making any change to a value. The original amount must return. Only then vary that occupied amount. Otherwise the intervention itself might refill an empty store. The original edit-only proposal is preserved at 16e2f70.
2. The circuit might turn off one short connection permanently. The two short uses distinguish this account from blocking only their conjunction.
3. A procedure might store all the arrows and recalculate at every sample. It could give every settled answer. Identify an actual earlier change at the read, then prevent access to those arrows while retaining that change. Check the contrary manipulation too.
4. A receiver wired to the last conspicuous report can imitate the triangle. Keep that report and change an earlier link somewhere else. Check also for a direct numerical route and for a policy that merely favours the competing amount.

The [plan](../../agenda/one-or-two.md) sets out the limits and predictions. Testing a procedure built to use this rule can expose errors in our sufficiency argument or implementation. Its success would give no independent reason for attributing the rule to a different recipient.
