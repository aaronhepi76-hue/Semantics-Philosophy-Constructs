# What can another contact with the same place reveal?

1 January 2027 · [Plain account](../reports/which-completion/README.md) · [Starting question](../agenda/which-completion.md) · [The full state](first-and-all-the-others.md)

We have n continuing activities and n equal completed comparisons. At each completion one activity takes the result. All n! orders in which each activity takes one are possible from every common initial state x. The local parts are identical. An ordinary change U acts at each activity that does not take the result. A change V acts where it is taken. U and V are permutations of the same finite set of m states. The first transfer is turn 0, the last turn n − 1.

The [full-state argument](first-and-all-the-others.md) established that if we can always use the first recipient, **the whole order** is determined by the final array. At one site by itself any state could have followed any turn. Now distinguish the actual state from what another part can contact.

## 1. Just one binary sense at each site

A fixed function h of one local state gives 0 or 1. It is the same at each activity. After the transfers a service part gets one such reading per site in fixed activity positions. It has no access to any other information about the passage. Access must cover every common initial state with every assignment. Its one required use is to deliver service to the first recipient via an outlet that obeys the command.

Let Fᵢ(x) be the state of the site accepting on turn i. Then

**Fᵢ(x) = Uⁿ⁻¹⁻ⁱ V Uⁱ(x).**

At a given start x write g(x) for the bit at the first recipient. Every other recipient has to give the **opposite bit**. If even one gave the same bit, exchanging those two turns would defeat the service requirement on identical readings.

Thus for n ≥ 3 the necessary and sufficient pattern is a single exception. An ordinary gate can combine the comparisons of its bit with each other bit. It gives the instruction to its own outlet when it differs from all of them. A binary contact array alone cannot distinguish any permutation of the remaining n − 1 recipients. All those orders give the identical readings at that same start.

For n = 2 no such binary sense can do the job. Each turn can finish in any state because U and V are reversible. The first can read either 0 or 1 if h is nonconstant. Under the required opposition, the same array 0,1 can thus have either site first. A constant sense also fails. With three states, direct access to all three indications can work as in [the full-state construction](first-and-all-the-others.md).

## 2. Why the binary sense imposes a larger demand on the parts

For n ≥ 3 the least number of local states compatible with this fixed binary contact and exact first service is **2 raised to the power n − 1**. The count concerns the local states *before* sensing, with every common start admitted. No aim of making Ada small is involved.

Set k = n − 1. List **all** m possible starts once each, allowing each resulting word its actual multiplicity. We use no frequencies from an experiment. For each x write a word of k + 1 bits

    h(U^k Vx), h(U^(k−1) Vx), ..., h(Vx).

We can describe its first k places and its last k places in two ways.

1. As x runs through the starts, the first k and last k places give the same collection of words including repetitions. Indeed Vx visits every state once and U Vx does too. Dropping the last place just shifts the observation of that state by one U.
2. The first bit is g(x). For i > 0 the bit at position i is the opposite of g(U⁻ⁱx). The reason is that a site accepting on turn i from start U⁻ⁱx has the state Uᵏ⁻ⁱ Vx. That is a later recipient, so its reading must be the opposite of the first one at that start.

Consider therefore the k-bit words

    g(x), g(U⁻¹x), ..., g(U⁻⁽ᵏ⁻¹⁾x).

The first k places in the earlier display are these words with all bits except the first reversed. The last k places give these same words with **all** bits reversed, since U⁻¹x runs through the starts once each. The collections agree. Undo the common reversals. The collection of k-bit words and their multiplicities is therefore unchanged by flipping just the first bit.

This holds for every shorter prefix too. At every length up to k, the suffix obtained by dropping the first bit occurs with exactly the multiplicities of a prefix one place shorter, by shifting x through U⁻¹. Each such suffix occurs equally often with either preceding bit. Starting with the empty word, it follows that every binary word of each length occurs equally often. At length k, each occurs m divided by 2ᵏ times. In particular **2ᵏ divides m**.

The count applies even though neither the service part nor any individual site needs to register a turn number. We derived it from a change at one place on actual acceptance, an ordinary change at every other one, and what must happen on exchanges.

## 3. An arrangement meeting the bound

Give each site k bits written a₁ through aₖ. The common starting word can be anything. Ordinary change takes the first two bits, writes their difference at the front, shifts a₃ through aₖ left by one position, and writes the old first bit at the end. In symbols, where ⊕ is addition with pairs of 1s cancelling,

    U(a₁, a₂, a₃, …, aₖ) = (a₁ ⊕ a₂, a₃, …, aₖ, a₁).

For k = 2 this is just (a₁ ⊕ a₂, a₁). The old first bit is at the end. Using it with the new first bit gives the old second bit. All other bits are copied. So U is reversible. For V do this same ordinary change **and then** reverse the new first bit. That too is reversible. Contact h reads just the first bit.

Let eᵢ denote the word with just bit i high. The only departure from n ordinary changes at a site is the extra e₁ on its turn. U preserves ⊕. There are k − i ordinary changes after turn i. So the state there is the common word Uⁿx combined with Uᵏ⁻ⁱ e₁.

Start with e₁. Each of the first k − 1 ordinary changes adds a further 1 to a growing run at the right, keeping the first bit high. The words run from e₁ through e₁ ⊕ eₖ and on to all 1s. The kth change sends all 1s to a word starting with 0 and followed by 1s. This follows directly from the displayed rule. Hence **only the first recipient**, with k later changes, has the exceptional first bit. This proves sufficiency using exactly 2ᵏ local states. Each activity has the same number of changes, the same amount of contact and the same two rules.

### Three activities

For two local bits a complete sequence of three ordinary changes returns the starting word. In the table the columns refer to the order of actual acceptance. An outside reader sees the words at A, B and C in their physical positions.

| Common start | First | Second | Third | First bits in turn order |
| --- | --- | --- | --- | --- |
| 00 | 01 | 11 | 10 | 0,1,1 |
| 01 | 00 | 10 | 11 | 0,1,1 |
| 10 | 11 | 01 | 00 | 1,0,0 |
| 11 | 10 | 00 | 01 | 1,0,0 |

Each column uses every state. The absence of one word from a row identifies the start. The three full words together identify the order. The three first bits identify only the first recipient among the turns. Either polarity can accompany each order.

## 4. Another contact through the same sense

Here is a **new physical grant**. Between readings a common stroke can now apply U at every site without a further acceptance, no new comparison and no feedback from service. Each contact reads h at all the sites. It leaves the state as it found it. The change U between contacts is important. Repeatedly observing an unchanged state through an unchanged sense would add nothing.

Suppose the local store has **exactly 2ᵏ states** and the single binary reading can always direct the first service. Then **k consecutive readings, including the initial one, suffice to recover the entire order in any such arrangement**. Fewer consecutive readings cannot guarantee it. This necessity also holds at larger sizes. Sufficiency at larger sizes is a separate matter.

**Why k suffice at equality.** The proof in section 2 says that the first k bits of its long display run through every k-bit word once at equality. Removing the fixed bit reversals does not affect this conclusion. Read those first k bits backwards. They are

    h(z), h(Uz), ..., h(U^(k−1)z)     for z = U Vx.

Since z runs through every state once, these k readings identify the initial state of the inspection, whatever it was. Make the contacts in parallel at each site, retaining their replies. They identify the full final array that existed before inspection. The [full-state theorem](first-and-all-the-others.md) then gives all turns. This shows what a suitably prepared later reader could do. The single-contact gate in section 1 has no such memory of successive replies.

**Why fewer cannot guarantee it.** After p strokes, a site that took turn i ≥ p is in exactly the state it would have had on turn i − p from common start Uᵖx. For i > p that contact gives the common later bit of this shifted start. At contacts p = 0 through n − 3, the last two recipients are both still later. Exchange them. Every reply to all n − 2 initial contacts agrees. The order differs.

This lower bound counts consecutive readings from the original endpoint. It makes no claim about a different sensor, jumps to chosen future stages, direct interventions at particular locations, or a part already informed of the original order.

### A simple use in the exhibited arrangement

For three sites, start at 00 and let A, B, C take the results in that order. The endpoint words are 01, 11, 10. Reading their first bits gives 0,1,1. Apply U once to all of them. The words become 10, 01, 11. The same contact now gives 1,0,1. The first inspection singled out A. The second singles out B. C is left over.

Exchange B and C in the assignments. The first reading still gives 0,1,1. The second now gives 1,1,0. A receiver could direct one further use by just the exception in the second set of replies. It need never have read the entire order at the first contact.

### Exactly what could still be missing at a larger size?

At contact p, put aside every activity identified on earlier contacts. Among the remaining sites those from turn i ≥ p respond just as they would on turn i − p from the common start Uᵖx. As long as at least three are left, exactly one is exceptional. It took turn p. Thus for **every** size the first n − 2 contacts identify the first n − 2 recipients, using the earlier identifications to restrict the later comparison.

Only the last two can remain in doubt. At contact n − 2 they give opposite indications. If the common initial state x is given, the required polarity at that contact is known from the rules. More generally at any fixed start two different orders necessarily separate by contact n − 2, counting the initial one as contact 0. Without knowledge of x, even the whole previous record need not identify that polarity. The histories in the next section have **different starts**.

## 5. Can all further readings miss something still present?

Yes. The guarantee in section 4 used the smallest local capacity. Here is a family of larger reversible arrangements. The first reading still gives exact first service from every common start. Yet exchanging the last two recipients can leave **all the binary readings, however often repeated with ordinary strokes, unchanged**. The full states still settle the order. This is a limit on the permitted contacts, not a disappearance of the distinction.

### The three-site case in full

Give each site three circular rows of five bits, called a, b and c. Number the columns 0,1,2,3,4. Every site starts with the same arbitrary contents. The ordinary operation U shifts all rows one step so that column 1 moves into column 0, and so on. Column 0 moves around to column 4. The contact h always reads b at column 0.

On acceptance, V replaces the ordinary stroke. Its output row b, in column order, is

    opposite of a₃, opposite of a₄, a₀, c₀, b₄.

These subscripts start at **zero** throughout section 5. Implement the first four assignments by exchanging each indicated a or c bit with the corresponding b bit, then complementing the first two b bits. Leave every other bit alone. V is reversible, as is U.

If the site takes turn 0, the initial contact reads column 2 of V's output, namely a₀. For turn 1 it reads column 1 of V's output after one preceding shift, namely the opposite of a₀. For turn 2 it reads column 0 after two preceding shifts, again the opposite of a₀. So the first service works for every start.

Compare these two allowed common starts.

| | a | b | c |
| --- | --- | --- | --- |
| First | 00000 | 11111 | 11111 |
| Second | 01100 | 11111 | 10111 |

For each start here are the five successive replies at the three roles, including the initial contact. After five they cycle.

| | First recipient | Second recipient | Third recipient |
| --- | --- | --- | --- |
| First start | 01111 | 10111 | 11011 |
| Second start | 01111 | 11011 | 10111 |

For instance, at the second start with one preceding ordinary stroke the two inputs before complementing are the original a₄ and a₀, both zero. The other three inputs are the original a₁, c₁ and b₀. The acceptance writes 1,1,1,0,1 to b. One subsequent ordinary shift gives 1,1,0,1,1.

Use A, B, C in order at the first start and A, C, B at the second. At the three named positions every binary contact now agrees indefinitely. An inspector allowed to choose when to pause or resume those same ordinary changes can receive no further distinction from b. The other rows are still present. Access to them or a different way of acting on the store is outside this impossibility.

### A family for every n ≥ 3

Let k = n − 1 and take row length L = 2k + 1. All subscripts on the rows are taken around the circle. Use the same U and h. At acceptance write row b as follows using distinct input positions, exchanging the indicated bits first as in the three-site case.

- At columns j from 0 to k − 1 take the opposite of a at j − k.
- At column k take a at 0.
- At column k + 1 take c at 0.
- Leave the remaining columns of b as they were.

The exchanges and complements are reversible. On turn i the initial reply uses column k − i written after i preceding shifts. This is a₀ if i = 0 and its opposite otherwise. Every common start works.

After p additional ordinary shifts, the reply for turn i uses column j = p + k − i modulo L of the row written on acceptance. For j ≤ k it depends on the original a at p, complemented for j < k. For j = k + 1 it uses the original c at i. Otherwise it uses the original b at j + i.

Start with a all zero, b and c all one. Over a period of L readings each recipient has just one zero, at p = i. For a second common start, change a at k − 1 and k to 1 and c at k − 1 to 0. The changed a bits can affect only p = k − 1 or k in one period. At p = k − 1 the last two recipients use j = k and k − 1. Both bits reverse. At p = k only the last recipient still uses a, at j = k. The penultimate one uses c at k − 1. Both reverse. Earlier recipients at both contacts use columns beyond k and encounter no changed c. No wraparound interferes since p + k ≤ 2k at these contacts. Thus the two last patterns exchange and the others remain unchanged. Exchanging assignments of the last two sites now hides the change in order for all future readings.

This construction does not show that adding unused storage destroys an ability. One could add independent unused bits to the exact small design and preserve its readable order. What fails at larger sizes is an **implication** from successful first selection alone.

## 6. What would count against the proposed use?

Keep the actual deliveries and final states fixed. In the three-activity example with order A,B,C, withhold the extra stroke before the second contact in section 4. A second direct reading then repeats the first. An independent device consulting a kept schedule could still send the second instruction to B. Alternatively apply the stroke and keep the first readings in place at the receiving wires. That distinguishes a second use of the sensor from a fresh calculation on stored full states, provided the alternative has no dependence on those wires.

This would be a change in the **access to an existing record**. It supplies neither the order of actual data transfer nor grounds for interpreting the instruction as a claim about the observer's own past. The first-gate rule can be described entirely as a response to a present difference. The new contacts can be ordinary automatic operations. No proposed intervention or new Ada trial has been run.

## 7. If both ordinary change and acceptance are available again

Section 5 might suggest that the later observer could **never** recover the order. It could never do so through the stipulated sequence of ordinary changes alone. Allowing something else to happen makes a decisive difference.

In the three-site example, inspect A, the first recipient in both histories. Immediately after the original passage the row a there is 01110 in the first history and 11111 in the second. This follows by exchanging the four pairs in V and then shifting twice. Grant a fresh acceptance at A and an ordinary change there on the next completion, with another activity receiving that result. The sense now reads the complement of the former a₄. It gives 1 in the first case and 0 in the second. The same sense that could keep reading forever without distinguishing these histories has a way to distinguish them after two other events. This is one separating pair. It does not by itself give one procedure for every possible past.

### A general result, without assuming the smallest store

Keep the finite, reversible, common-start family, with n ≥ 2. Allow any fixed local reading h, including a binary one when feasible. Suppose the first set of readings at the end of the passage always suffices for exact service of the first recipient. For inspection we can now obtain fresh completions with the same operations as before. Each time we may direct acceptance to **any one** of the sites. Repetitions are allowed. Every other site makes its ordinary change. We can read the same h after steps, retain the replies and specify the schedule. No copy of the original passage, independently resettable memory or new local sense is provided.

**Then there exists one finite sequence of such completions, the same for all pasts, whose replies together with the original readings suffice to recover the entire earlier order.** The local array can be restored exactly at the end. The supply of later events, control of their destinations and the ability to keep the replies are extra conditions. These are operations available to an inspector in the proposed construction.

**First remove differences the sense could never find.** Group two local states together if the same h is obtained from them after every finite sequence of U and V, including no change. Applying either operation to states in the same group leaves them in the same group as each other. Any proposed distinguishing continuation could have been prefixed with that operation. Each induced operation on the groups is reversible. A finite permutation has an inverse obtained by applying it some more times, so equivalence of its outputs also implies equivalence of its inputs.

The groups therefore form another machine of the kind in [the full-state theorem](first-and-all-the-others.md). Every common starting group is possible with every assignment. The present readings still distinguish the first recipient. Hence **the groups at the activities determine the whole order**. If it were possible to lose the order even in these groups, that would contradict the theorem applied to them. The result need not identify the exact starting state inside a group.

**Then make those distinctions on one actual passage.** For each pair of different groups choose one local sequence giving different final readings. The list is finite. At a particular site each sequence is possible. For V direct the next acceptance there. For U direct it to a different site. The other sites will have changed too.

After recording the answer, repeat that **whole schedule** enough times to restore the prior array. Each individual site's composite operation over the schedule is a permutation of m states. A total of m! repetitions of the schedule, counting the first, certainly restores all of them. Use the initial contact directly for an empty local sequence. Repeat for all chosen tests and sites. The schedule can be fixed before seeing any replies. No restoration erases the separately retained replies. They identify the groups in the original array, hence the order.

There is no suggestion that m! repetitions are necessary. Finiteness and reversibility are what allow a single procedure in the proof. The argument reuses the [earlier continuation result](two-continuations.md) about reversible effects on distinguishable groups and the concern about [separate tests on one preparation](one-chance-to-tell.md). The new step is that the first service alone forces even these groups to retain the entire order.

### The two futures

The two conclusions have different quantifiers. One pair agrees for **all** future contacts made solely through U. In the larger family of allowed operations **one** common schedule can distinguish every two histories requiring different orders. Restoration concerns the specified local memories. It makes no claim to undo the new work elsewhere or erase the inspector's record. Neither conclusion says that a passive recipient will obtain the necessary events, that an unobserved external process will supply them, or that the recipient invented the schedule. If an old distinction had vanished from every permitted future contact, extending the calculation alone could do nothing. Here extending the range of contacts does something.
