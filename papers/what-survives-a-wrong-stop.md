# What survives when every stop is wrong?

1 January 2027 · [Plain account](../reports/which-activity/README.md) · [Starting questions](../agenda/which-activity.md) · [Recovering a setting from other contacts](stopping-without-the-setting.md)

We started with a reason to doubt our own interpretation. In the square, a part could use the record of the earlier settings to direct a stop. After stopping, another part could use the stop and the returned contacts to reconstruct that very record. Which activity was interrupted could itself be a source of information.

Here we remove the records used there. We can also allow the interruptions to reach the **wrong** activities. This leads to a connection with an older result about the [possibility of a third reading](remembering-a-mistake.md). A distinction between sensors that mattered for a single earlier act also determines which connections between acts can disappear.

## 1. What can the interruption contribute?

Let an even number n of sites each have an earlier setting s, 0 for Same and 1 for Different. The first reading everywhere is 0. Half the n old second readings y are 1. Every balanced array is possible. At first each gate receives the right old reading. Its veto, which interrupts a drive, is 1 exactly when s differs from y there. Let E be the set of vetoes, identified by their sites. Allow any family of sets E independent of y. For each such E and y the settings are obtained by reversing the bits of y in E. Hence these are statements about permitted histories, without a claim that errors were caused by vetoes.

A later demand can select any site j. The service part can inspect every actual setting **except** the one at j. It can also receive a signal depending on the set E alone. All other records are closed. It must give the actual earlier setting at j.

**Exact requirement.** Two possible sets E can have the same signal if they contain evenly many vetoes or both contain oddly many. A signal allowing a pair of opposite parity to look the same cannot suffice for this family.

Take ⊕ to mean addition with pairs of ones cancelling. Since each veto reverses one reading, the parity of all the settings equals the parity of n/2 combined by ⊕ with the parity of the number of vetoes. Remove the contributions from the other n − 1 settings to recover the one at j.

To prove necessity, suppose two sets E and F of opposite parity give the same signal. Write △ for membership in only one of two sets. Choose any j. Form D by taking E △ F and then toggling membership of j. The size of D is even. Put 1s at half the positions in D and at half its complement. Use this balanced y with E. Reverse y throughout D to give a second balanced array and use it with F. The two arrays of settings now differ **only at j**. The signal and every available contact agree. The service requirements are opposite.

Thus the signal can lose all information about *which* activity stopped. When zero or one veto is possible, the occurrence of a veto alone suffices. If exactly one is guaranteed the signal can be dispensed with entirely. The promise is already doing its work. This is why the no-mistake case mattered.

If the number of old 1s can have either parity, the argument for sufficiency no longer applies without another restriction. With arbitrary contents even the whole set E can fail. Reverse both s and y at j. Every veto stays the same, as does each other setting.

## 2. Remove the balance and allow wrong delivery

Use a different arrangement. There are n ≥ 2 sites, with first readings still 0. All arrays of earlier settings and stored bits are permitted. There may be any number of mistakes. On return every stored bit reaches one gate, and every gate gets one bit. **Any permutation is allowed.** It can be unrelated to the original delivery. A gate vetoes if the bit reaching it differs from its earlier setting. The intended requirement for correct interruption still concerns the old reading from **that gate's own earlier comparison**.

Suppose sending a 1 expends one unit from a common supply. Sending 0 expends none. Each veto expends one further unit. There are no other expenditures in this interval. The amount expended is M. A service part can sense just one fixed property of M after these operations. Later it can encounter the settings at all but one site and must set a switch for the missing one. The missing site can be chosen after the contact with M. Its position is supplied for service. No individual return, veto or timing information is available to this part.

Here are four possible local contributions. All four are allowed.

| Earlier setting | Bit actually delivered | Units for sending | Units for veto | Total |
| --- | --- | --- | --- | --- |
| Same | 0 | 0 | 0 | 0 |
| Same | 1 | 1 | 1 | 2 |
| Different | 0 | 0 | 1 | 1 |
| Different | 1 | 1 | 0 | 1 |

Wherever a 1 goes it affects the two contributions together. **Each Same contributes an even amount and each Different contributes an odd amount.** Thus the evenness or oddness of the entire expenditure equals that of the number of Different settings. Knowing the setting everywhere else then settles the missing one. This is a property of an aggregate of work already performed. We have supplied the link between work and the two kinds of signal.

### Both activities go wrong

Take two actual settings Same, Same. The original second readings are 0,1. The right gate alone should interrupt. Deliver 1,0. The left gate interrupts instead. **Every gate makes the wrong response for its own earlier comparison.** In either delivery one 1 was sent and there was one veto. The supply lost two units. With either setting still accessible, its partner can be recovered as Same.

The two responses need not even preserve the number of vetoes. Keep the original readings 0,1 and change the settings to Same, Different. Proper delivery gives no vetoes and one unit expended. Reversed delivery gives two vetoes and three units expended. The parity again agrees.

A realisation could use a level that decreases by one unit for each expenditure and an inlet alternating between two indications on successive integer levels. Take one contact before and one after the whole passage, with sufficient reserve. While the level itself can start unknown, a change in indication gives odd expenditure and agreement gives even. The starting indication has to survive until the comparison. No individual expenditure is visible to the later observer. The earlier [release argument](agreement-without-the-readings.md) used a similar contact to settle agreement. Here the later use is an individual service, with additional effects still present at other sites.

### Which property is compulsory?

Every successful sensor of M alone must distinguish **every even amount from every odd amount** in the range 0 through 2n. With only two indications there is a unique division up to naming.

Fix j. Give every other site Same and make delivery direct. With Same also at j, any even total from zero to 2n can be obtained by varying the number of 1s. With Different at j, its one unit and the other sites' contributions give every odd total from 1 to 2n − 1. All the other settings are identical in every case. A common indication on an even and an odd amount would require opposite service. This proof concerns a sensor seeing just the expenditure. Direct access to a particular gate is a different provision.

**How many contacts elsewhere?** Here n − 1 are required in the worst case, even with exact M and contacts selected from previous replies. Take all second readings 0 and just one Different, at j. Each inspected site gives Same. If another site k is left uninspected, relocate the only Different to k. Every inspection is unchanged, including the decisions of where to inspect. M remains 1. Service at j must change. The richer set of initial relations in [the square](stopping-without-the-setting.md) allowed fewer contacts. These are distinct grants.

## 3. Which delivery failures matter to this use?

Allow a fixed pattern of tests, possibly repeating or omitting some of the contacts. Maintain just the even or odd indication of expenditure and access to the other stored settings. Charge once for each old 1 at the supply, independently of how many gates test that piece later. Each subsequent test compares some s with some y and incurs one unit exactly on mismatch. Test patterns are independent of the freely varying contents. The following guarantee is for service at any one site named afterwards.

**Each setting and each reading must participate in an odd number of the tests. This suffices too.**

In the parity of M, each setting enters once per test in which it participates. Each old reading enters once on payment and once per test using it. If every participation count is odd, the readings cancel and the settings each contribute once. The actual pairing can be arbitrary.

If a setting participates evenly, reverse it alone and request service there. No available signal changes. If all settings participate oddly and some reading participates evenly, reverse that reading and the requested setting. Both now toggle the aggregate signal, which stays as it was. Again all other accessible settings agree. These failures occur even with the pattern held fixed and known. The failures concern the parity contact. A more detailed contact has to be analysed on its own terms.

Notice the specific role of payment. If every delivery is charged again on each test, the multiplicity of each reading already cancels. Only the setting requirement remains. This is why simply saying that repetition or loss is harmful obscures what the particular use depends on.

## 4. Does this depend on two possible readings?

What matters is a relation between the **responses of sites to a change of reading**. We can derive it without assuming parity sensing, a common supply or a limit on the number of vetoes.

Give each site i a fixed binary rule fᵢ. On each possible reading v it gives the setting which would fit that reading. For Same and Different with first reading xᵢ, it gives 0 if v equals xᵢ and 1 otherwise. Retain the distinction between this answer and the setting sᵢ the earlier comparison actually entered. Each gate emits 1 for a mismatch between its actual setting and the answer to the reading it gets.

Call two sites equivalent for this purpose if their answers agree on **every** possible reading or disagree on **every** possible reading. In the second case one always gives the opposite answer to the other. In either case the same changes of reading reverse their answers.

### Two places where exactly these classes arise

**A single preparation.** Prepare one gate from the choice of site rule and the actual setting alone, with no other record of either. Later it receives v. It must veto exactly on a mismatch. Every v can occur later. Two preparations can be left identical exactly when their complete reactions to all v coincide. For each class of site rules this gives two different possible preparations, since the actual setting may be either way. Different classes give disjoint pairs of reactions. If there are c classes, **2c** preparations suffice and are required. This recovers the [earlier single-gate result](remembering-a-mistake.md) without requiring the rules to compare for equality.

**Many gates.** Fix the known list of site rules. Every vector of actual settings and every assignment of values to the n returning pieces is allowed. Each piece reaches one gate, each gate receives one piece. A preliminary state can depend only on this delivery route. For the moment grant the later service part the values of **all the pieces in source order**, all the individual vetoes in **gate order**, every setting except the requested one, the site requested and this preliminary state. No other connection tells it which gate tested which piece. Every request can follow every history. We have given it strong access to make a failure decisive.

A state is sufficient precisely when **every particular piece has possible destinations within one class of rules**. It need not identify its destination inside the class. Different pieces can belong to different classes. In effect a delivery to another site is harmless for this later use when those two sites respond alike to changes, even when the delivery is disastrous for the earlier use.

**Why a crossing fails.** Suppose one piece could reach either i or k across two routes with the same state. The sites belong to different classes. There must be values u,v such that changing u to v changes one site's answer and leaves the other's unchanged. Otherwise the two sites would agree on every change, hence always be equal or always opposite. Give just this piece v and every other piece u. The two routes give different fitting answers at exactly one site j. Choose the actual settings in each history to fit what each gate received. All vetoes are zero. The contents of every piece agree across histories, and the settings agree except at j. A request for j now requires opposite service. We could also demand a veto at j in both by reversing its actual setting in both.

**Why all remaining exchanges are harmless to recovery.** In each class choose one reference rule. Write each site rule as its reference or the opposite, using a fixed bit aᵢ to mark the latter. Combine by ⊕ three contributions.

1. Each reference rule's answer on each piece assigned to that class, counted once per piece.
2. The fixed bits aᵢ of all the sites.
3. Every veto bit.

The first two together give the parity of all the fitting answers, since every site gets one piece. Each veto reverses one answer. Thus the result is the parity of all the actual settings. Remove the other settings and the requested one remains. No search for an exact delivery is necessary. The proof of sufficiency uses less information than we granted in the proof of failure.

With all permutations admitted the least number of different final descriptions of the route is **n! divided by the product of the factorials of the class sizes**. A description that gives each piece's class suffices. Descriptions that differ on any piece's class have to stay distinct by the crossing argument. Each assignment of classes allows precisely the independent permutations within those classes. This count is for a summary made from the route alone. If the requested site were fixed in advance, preserving just its supplier would always suffice with the indicated readings and veto. The lower bound used the freedom to ask for the separating site.

### A third possible reading

With two values, comparing for equality against 0 and against 1 gives opposite answers everywhere. There is one class. The first readings can even vary among the sites if their values are available to the service part. All deliveries can be left indistinguishable. In section 2 the first readings were all 0 and the common supply made the calculation available.

With at least three values, two different first readings now give site rules that disagree on either of those two values and agree on a third. The sites are in different classes. **Which first reading the receiving site had** must be preserved for every piece under the many-gate provisions. If all first readings coincide, there is still only one class, however large the alphabet.

Take first readings 0 and 1. The two old pieces carry 0 and 2. No veto occurs.

| | Piece 0 goes to the first site | Piece 0 goes to the second site |
| --- | --- | --- |
| What the first site receives | 0 | 2 |
| What the second site receives | 2 | 0 |
| Actual first setting | Same | Different |
| Actual second setting | Different | Different |

The service part can have both old pieces, both first readings, both vetoes, and the second setting. None of them settles the first setting. This failure survives an exact count of every veto. One way to prevent it is to preserve which **kind of receiving site** handled each piece. This does not necessarily require a name for the individual site.

## 5. What the argument does and does not attribute

A later signal can separate the actual settings even when the activity that produced it was wrongly directed. The incorrect delivery did not improve the service. It destroyed one use while leaving another intact.

In the common supply construction, cross only the deliveries. The later service should be unchanged while individual vetoes can reverse. Divert one unit of expenditure after the actions have completed, holding fixed every actual gate and the other accessible settings. The proposed parity reader will now direct service wrongly. A direct surviving connection to the missing setting could still work. An independent change to a motor **after** the veto expenditure leaves this signal intact. Thus the contact follows the particular expenditure, which might continue even when a motor is jammed. All these comparisons are predictions on paper.

We supplied the preparation of comparisons, the feedback into the common supply, the possibility of inspecting the other sites, reliable separation of passages and the service demand. Under those conditions one part could encounter a consequence of what other parts did, form a fresh distinction and use it after those other contacts close. The parity calculation is automatic. Nothing here requires Ada to have criticised her own conduct, to have understood the sensor's dependence on the past, or to have discovered any rule.
