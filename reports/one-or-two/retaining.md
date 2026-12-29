# What has to survive if the next use is unknown?

29 December 2026 · Further deduction prompted by the ordinary-mark rival at 42f1792 · [Original limits](stretches.md)

In the first construction I gave the new operation a monitor designed for exactly the first and third connections. Another procedure could obtain the same ordinary result from the marks already present. Could a later operation use a combination that was never separately prepared?

There is a mathematical answer for a restricted but general class of uses. It matters **when the reports stop changing**. There is also a difference between keeping enough information to make a comparison and being equipped to make it.

## After the reports have settled

Fix k proposed connections along the same line, with all the primary reports present and consistent. Choose one of the three requirements. Any later operation may require some subset of those connections to hold in one history. Its task here is only to distinguish possible from impossible. The numerical values, their origins and the apparatus for any further observation are separate.

For closing, keep one table. In row i and column j put a mark if the reported arrows lead from exit Yᵢ to entrance Xⱼ. These are ordinary signals the local construction already spreads. The table has k times k places.

**Keep only the rows and columns required by the new use. That use is impossible exactly when the remaining arrows between row numbers form a circuit, including a return to the same number.**

To see why, suppose each selected entrance is required to close by the time its exit opens. Travel from that entrance to its exit along the proposed connection, then follow a path of reports to another selected entrance. A circuit would bring us back to the start with at least one strict step. Conversely any impossibility has such a circuit by the [general comparison](theory.md). It must use proposed connections since the reports alone are consistent. Cut it at successive proposed connections. The pieces between them are precisely marks in the table.

For two connections this is the rival already checked. Both singles must work and the two crossing marks cannot both be present. Testing just the yes or no answers for all pairs would miss longer circuits. The table preserves **which way the restriction runs**.

### The other two requirements

- **Shared rise.** Mark i to j when a nonempty path of reported arrows runs from either site of pair i to either site of pair j. A mark on the diagonal means a nonempty path between the two sites of that pair. Identifying the selected pairs permits entry at either side and departure from either side. Cutting a new circuit at visits to the selected pairs gives exactly the table test. Conversely every table circuit supplies a closed walk with a strict reported step.
- **Succession.** Use the pulse points of the original argument. Mark i to j when the end pulse Pᵢ of connection i can reach the beginning pulse Pⱼ₋₁ of connection j in the diagram **before** adding any proposed successions. Include a zero-step path when they are the same pulse. Equivalently mark j = i + 1, and also every case with a reported path from Xᵢ₊₁ to Yⱼ₋₁. A selected connection adds the strict step Pᵢ₋₁ to Pᵢ. Cutting a circuit at those steps, or joining them through the indicated old paths, proves the same criterion.

A finite operation can now repeatedly remove any remaining index with no incoming mark from the remaining indices. If it removes all, there was no circuit. Otherwise, following predecessors inside the residue eventually revisits one. This is an example of an operation which can be given the required subset later. All candidate indices, input lines, the kind of use and this rule are still supplied. The marks do not supply an instruction about what to ask.

## How much smaller could the table be?

Count distinguishable prior situations when the whole earlier apparatus and all other records can be consulted no more. Give the later reader only the retained message and any requested subset of the fixed k connections. Use a fixed number of two-valued places, each off or on. Assume the response has to be exact on every consistent background of the stated class. We make no claim about the time required, the size of a processor or what must be stored in a particular physical location.

For closing and sharing the [non-neighbouring pair construction](stretches.md) gives at least (k − 1)(k − 2)/2 such places for k ≥ 2. All uninterrupted answers can be held fixed. Each independent earlier arrow changes one possible joint answer. If two of those histories had the same message, the separating later use would receive identical inputs.

For succession take just the odd connection numbers. Let m be their number. To mark odd i to a different odd j, add a report from Xᵢ₊₁ to Yⱼ₋₁, using R and L at the ends. In terms of primary pulses this places the odd pulse Pᵢ before the even pulse Pⱼ₋₁. All additions go from odd pulse blocks to even ones. No two added reports can form a further such path through the primary arrows. The whole diagram stays consistent.

Mark every earlier odd index towards every later odd index. Between successive members of the odd list also mark the reverse. Independently allow either setting of each other reverse mark. On two selected odd indices there is no automatic zero-step connection. Those two uses are incompatible precisely when the reverse mark is present. All uninterrupted answers stay fixed. Any uninterrupted stretch containing both ends of a variable reverse mark already contains two successive odd indices with both directions marked. A stretch missing one of the ends cannot see that variable mark. This gives at least (m − 1)(m − 2)/2 two-valued places for m ≥ 2.

**For each of the three requirements a square table suffices, and in the worst case the amount of information grows at least as a constant times the square of the chain length.** This is an order of growth for the stated range of possible future uses. We have not claimed that every entry must be stored separately or that the leading constant is optimal. With only uninterrupted uses the much smaller record in the earlier proof suffices. The path used in the [counting proof](stretches.md) needs just 2(k + 1) on-or-off places, recording the direction of each step. At least k places can be needed since the k individual prohibitions can be varied independently. Equivalently choose t(b) to stay at its previous value or jump to b at each end b. Every such choice gives a different permitted record.

## While new reports can still arrive

The small table can now fail even with k = 1. All the old A-to-B contacts of the [512 example](stretches.md) give the same one-place table. A later pair of reports can distinguish them. A table giving just the relations between candidate connections is sufficient for new combinations of the *existing* constraints. New evidence is a different demand.

For n fixed physical sites keep all paths between sites, including each site’s path of length zero. When u → v arrives, join each old path ending at u to each old path starting at v. Keep all old paths too. This gives exactly the new reachability relation. A new simple path uses the new arrow once. Conversely each new indicated connection is a genuine walk. We require consistent additions. For a consistency check reject a new arrow if v could already reach u. A positive report of an already implied direction adds no new order restriction.

Thus n times n two-valued places suffice to maintain the necessary information under further insertions on fixed sites, after all primary passages are present. For a fixed single proposed connection let the n − 4 spare sites be divided as evenly as possible between the A sites and B sites. The earlier delayed-contact argument gives the product of those two group sizes as a lower bound. Those independent bits already have to remain distinguishable before the future additions. Here again the worst-case growth is quadratic.

This last construction uses access to the old path table when adding a new contact. The [actual pulse circuit](results.md) traverses earlier gates and can fail when a gate is removed. A procedure updating a table could have kept the old relation in a different way. The two depend on different hardware. Neither establishes that a perceptual system invents its own uses.

[Results, section 7](results.md) · [Revised checks](../../agenda/one-or-two.md) · [Question](question.md)
