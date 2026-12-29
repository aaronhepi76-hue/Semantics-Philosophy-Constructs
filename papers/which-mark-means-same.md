# Which mark means the same?

29 December 2026 · A derivation before construction · [The question](../agenda/a-result-of-its-own.md) · [The known correspondence](continuing-access.md)

## Start without an example whose answer is known

A detector compares two contacts. It sends one signal when their hidden marks are the same and the other when they differ. It always observes the same convention. The recipient has **not** been told which signal goes with agreement. No particular pair of different sites is already known to agree or to differ at the start.

There are at most two kinds of hidden mark. Let A, B and C be three places that can be contacted again. Compare A with B, B with C, and C with A.

* If all three signals are alike, they must all mean agreement. Three places cannot all have different marks.
* If one signal occurs once and the other twice, the single one must mean agreement. Exactly two of the three sites carry the same mark. Two agreements and a disagreement would be inconsistent.

No individual input in isolation told the recipient which signal means agreement. Nevertheless, the answer is now forced. For example with returns 1, 1, 0 the agreement signal is 0. With 1, 1, 1 it is 1. Before the last comparison, both answers were possible, including for the very first pair.

If three kinds of mark are allowed, three identical signals can be three differences. The triangle still settles every mixed record. A guarantee about all records has failed while a particular record can still settle the convention. We will also have to ask whether the answer to a particular comparison had become available *before* the apparatus made it.

## Precisely what was supplied?

Take finitely many sites with stable but unknown marks drawn from at most q kinds, q at least two. Every assignment within that bound is allowed. Each comparison concerns two distinct specified sites. We supply the possibility of contacting the same site again, which sites enter each comparison, a stable relation of equality, the bound if used, and the rule that **one common** two-valued convention is in force. The response is exact in this first argument. No contact exposes either mark directly. Each edge in the diagram of comparisons admits both relations on its own.

These are substantial provisions. An unpaired stream of signals, independent conventions on different occasions, or a substance that can change between contacts gives a different problem. Repeating a name alone does not ensure persistence of what it denotes. The proof explains neither how the places came to be separated nor why a receiver uses the same law to interpret several contacts.

Number the two signals 0 and 1. Call the signal for agreement p. For any comparison of u with v we have

> return = p XOR [the two marks differ].

Here brackets give one for true and zero otherwise. XOR gives one when its operands differ. The recipient is given the family of two possible laws. It is the particular law in use that we are trying to recover.

## A condition for any number of sites or kinds

Draw a line for each comparison. Could we assign one of q colours to each site so that the ends of **every** line differ in colour? This is the ordinary graph colouring problem. Its colours here are names used in a mathematical argument.

**The comparison arrangement settles the convention for every possible record exactly when no such colouring exists.**

If there is a colouring, take those colours as the marks. Every pair tested differs. Now give every site the same mark and reverse the convention. All the reports stay the same.

For the other direction, suppose two arrangements give identical reports under opposite conventions. On every line exactly one arrangement has equal marks at its ends. Number each arrangement's kinds by distinct numbers from 0 through q−1. At each site add its two numbers and take the remainder on division by q. Along every line just one summand changes. Its two distinct values have different remainders. So the new numbers colour the entire diagram with different colours across every line. That proves the converse. The numbers and their addition are a proof device. The marks in the world need have no numerical or spatial order.

### Least requirements for a uniform guarantee

Compare all pairs among q+1 sites. They cannot all differ. This requires q(q+1)/2 comparisons. Both the site count and the comparison count are least possible for a fixed list under the grants.

With q or fewer sites a distinct colour for each always works. In any larger diagram which cannot be coloured, choose a smallest uncolourable subset of sites with their mutual lines. Each site in it must have at least q different neighbours. Otherwise colour the rest and give the removed site a colour absent among its neighbours. There are at least q+1 such sites and each line is counted twice. The stated lower bound follows. Repeated exact comparisons of an unchanged pair cannot lower it.

The same worst-case bound applies even when the next contact can depend on the earlier returns. Follow the branch with every report 0. That is a valid history when all marks agree. Until the comparisons on this branch themselves forbid a proper colouring they are consistent with the opposite convention too. This lower bound concerns what can be distinguished, with no objective of improving speed or minimizing an agent's actions.

For a complete set of comparisons there is a simple procedure. Any mixed triangle tells us the convention by its singleton. If none is mixed all lines have the same return, since two lines sharing a site lie in a triangle and disjoint lines can be connected by such lines. Some agreement must occur when there are more sites than kinds. That common return therefore indicates agreement. This is one possible procedure. The proof did not require an interpreter to count colours or try every arrangement.

For two kinds, diagrams admitting a division into two sides with every line crossing between them are precisely those with no closed path of odd length. In each connected piece assign sides alternately starting from one site. A conflicting assignment produces an odd closed walk and hence an odd cycle. Conversely alternation around an odd cycle cannot return to the starting side. A triangle suffices, but so does a circuit of five comparisons with no triangle.

No finite set of comparisons between distinct sites guarantees the convention if there is no bound on the number of kinds. Give every site its own kind for the ambiguity above. This leaves open a great deal about particular records.

## What this particular record allows

Try each possible convention. Join sites connected by lines called agreements, including chains of them. If a line called a difference now lies inside one joined group, this convention fails. Otherwise colour the groups so that the remaining differences cross colours. The convention is possible exactly if this works within q colours. Any genuine assignment would give such a colouring, and a colouring gives the required assignment. With no bound, give the groups distinct colours.

* One surviving convention determines the meanings of all the measured pairs.
* Two leave every individual measured comparison open.
* None means the record and the provisions cannot hold together. This does not single out a false reading, or identify a false provision.

To check a pair that has never been compared, impose either relation on it and repeat the test on the surviving cases. If every compatible assignment gives the same relation it is available in principle. For instance A against B and B against C can settle the relation of A to C with only two kinds, before either measured comparison is settled. With any number of kinds, two different returns on this path imply that A and C differ. One comparison was an agreement and the other was a difference. With three kinds and two identical returns, A and C may still agree or differ.

Even a diagram colourable with two colours can settle a particular record when three marks are possible. A square with successive returns 0,1,1,1 admits 0 for agreement using marks a,a,b,c. Reversing the convention requires an equality chain and a difference between its endpoints. For two kinds the same record has no realization. If a two-colourable diagram has a valid two-kind record, changing the marks on one side and reversing the convention always gives a second realization.

A consistent global renaming of the hidden marks changes none of these reports. Knowing the convention and even every relation need not tell the recipient the intrinsic name of a single mark.

## Did the last contact already have a known answer?

Three conditions are easily conflated.

1. No comparison is settled at the **start**.
2. The particular comparison is still open given all earlier returns **just before it is made**.
3. There is no automatic operation in the recipient that has actually produced the corresponding answer.

A mathematical determination at the second point need never have been made into an operative value at the third. With two hidden kinds, before the first odd cycle closes, the closing pair is joined by an even path of previously tested edges. Adding the differences along that path modulo two cancels the unknown convention. The endpoints agree exactly when the path has an even number of high returns. The final contact can therefore serve as a reference derived from earlier work. That account is a deduction about information. A particular machine need never use the path rule.

With three possible kinds, take the sequence A against B, B against C, C against A. Let the first two returns be 0,0. If 0 means agreement, A and C agree. If 0 means difference, A and C can agree or differ. The closing relation really is still open. A return of 1 then forces 1 to mean agreement. A return of 0 leaves both meanings open. This gives an example of the second condition on a successful history. It does not provide a uniform guarantee.

**An obstruction for any serial method.** At some stage let both conventions still be possible. Under each, form the nonempty set of possible returns for the next comparison. Assume no other information arrives. If the two sets are disjoint, each contains just one of the two signals. Since the conventions are opposite, these different signals then stand for the **same physical relation**. In other words the answer to the comparison was already forced across the remaining circumstances. If it was still open, the two sets must overlap. Follow a return in their intersection. The meaning remains open.

Consequently, on a finite set of sites, no serial procedure guaranteed to settle the convention on all possible histories can insist that every comparison still be open when made. A branch could keep both meanings possible as long as such comparisons continue. Nested nonempty sets of the finitely many possible circumstances have a member in common. Continuing forever on this branch would fail the promised completion. This argument allows the procedure to choose the next comparison according to its own earlier returns. It concerns forced relations, with no assumption that the procedure explicitly registered any of them.

There is a genuine difference between **committing** to all contacts before any answer and choosing a sequence one contact at a time. Three contacts committed together on the two-kind triangle all have open answers at commitment and suffice jointly. If their returns subsequently arrive in order, the relation in the last return can already be forced by then. A larger alphabet of *signals*, additional independent communication, or a less demanding guarantee changes the two-set argument.

## Must the convention be used to get the comparison?

Even after a record determines p, it can sometimes be avoided. Call the three two-kind triangle returns u, v, w in order. Then

* p = u XOR v XOR w.
* The first pair differs exactly when u XOR p is high.
* Substitution gives v XOR w. The first return has cancelled entirely.

The same holds at every edge. The other two readings can settle the first relation without any report of the convention. A procedure which uses p, one which ignores it and one which stores the raw word and recomputes later can agree on **all eight words**, even after changing any of the delivered bits. Each word is compatible with some arrangement and one convention. No further test confined to those old inputs and same outward uses can separate these procedures.

A fresh comparison on two independent sites changes the obligation. Its return can be either bit under either convention. After withdrawing access to the old comparisons, the means of responding correctly to that fresh return must still distinguish the two conventions. The means may be a changed mode of action. Observing the correct act alone gives no reason to posit a separate message. For a claim of transfer, look for the actual use of a delivery at a second recipient with no other access. Being able to withdraw one of the conditions can require more. Here is a sharp qualification.

## What survives a withdrawal?

Take a **valid exact** record. Save the set of possible conventions and the set of possible relations on a designated pair AC. Supply the remaining diagram after withdrawing any specified comparisons. Can we recover both revised sets, without the old bits?

**For two kinds, always.** The original assignment still fits. If the remaining diagram has an odd cycle, the original convention is still forced. Otherwise either convention works. Under one valid assignment change both the convention and the marks on one side of a division with every line crossing between sides. Every return stays put.

If A and C are disconnected, flip every mark in one connected piece alone, keeping the convention fixed. Either relation is possible. If connected, follow any path between them. At a fixed convention each mark change along it is known from the retained bits, so the relation is forced. If the convention can vary, changing it reverses every change on the path. This leaves the endpoint relation unchanged on an even path and reverses it on an odd one. Thus AC remains forced exactly when connected and either the convention is forced or the path is even. Whenever forced it retains its original value, since withdrawal only widens possibilities. This rule uses the diagram and the two old summaries. The argument about the path uses the existence of the bits. The rule need never see them.

**For three or more kinds, sometimes not.** Use comparisons AB BC CA BD DA in that order. The words 01111 and 01100 both require 0 for agreement and A different from C. For example the assignments 0011 and 0010 to ABCD realize them. Withdraw CA from both. In the first word the triangle ABD still has mixed returns and fixes 0. In the second it now has three zeros. With 1 for agreement the marks 0112 also fit the remaining returns. The two old reports and the same diagram no longer suffice. This concerns withdrawing a constraint from the calculation. It does not undo an action or explain how the active parts would do the recalculation.

## What if a report is missing or altered?

Keep a **fixed** set of comparisons with repetitions counted separately. Let D be the fewest lines that must be removed for the remaining diagram to admit a proper q-colouring. Equivalently it is the fewest comparisons whose ends would have the same colour under any assignment of q colours.

**D is exactly the least number of different signals between two complete records with opposite conventions.** On the lines where two such records coincide, the addition argument above gives a proper colouring. So there must be at least D other lines. Conversely compare a colouring attaining D with a constant assignment, using opposite conventions. The reports differ exactly on the monochromatic lines.

Suppose up to s returns can be erased with their positions given and up to t others altered without a notice saying which. The convention is uniformly recoverable exactly when

> D > s + 2t.

Indeed two opposite records producing the same received record can differ only on erased positions and the union of the two sets of altered positions. Conversely take a closest opposite pair. If the bound fails, erase up to s of their differences and split the remainder into two sets of at most t each. On each set use the record from one side and on the other set the record from the other. Both now fit. For a particular received record retain each convention under which some assignment disagrees in at most t measured places.

For example three binary triangles with no shared edge suffice against one arbitrary altered signal under one stable convention. Three triangles all sharing one indispensable edge can fail. Take a common base and three apex sites, with just the base and the lines from its two endpoints to each apex. Delete the base and the remaining two-sided diagram has no odd cycle. The number of complete triangles alone says too little.

These guarantees concern the convention. They need not repair an individual report. For q at least three on a simple graph, assign different marks a,b to two neighbouring sites and c everywhere else. Change b to a. Only that edge's relation changes. A missing reading there can leave its truth open even when the convention is independently forced. The argument assumes individual alterations of **signals**. A common physical change can affect many of them at once. The result is no general guarantee against a change in the detector's law.

## What the proof does not establish

The argument prescribes neither an acquisition of the two candidate meanings nor a set of organs. An equality comparison might concern repeated features in a physical arrangement, the results of calculations held fixed across substitutions or the uses of expressions under a given convention. Establishing that those circumstances really do preserve equality and give the requisite contacts is additional work. The finite constructions can be expensive. A statement about all assignments does not give a particular recipient the operations, time, retention or communication needed to use them.
