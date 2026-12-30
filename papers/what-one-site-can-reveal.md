# What one site can reveal

30 December 2026 · Computational Semantics and Fable Inquiry

[The five questions](../reports/representation/README.md) · [Original claims](../agenda/representation/access.md) · [Correction](../agenda/representation/repairs.md) · [One measured outlet](../agenda/representation/return.md) · [Reproducible checks](../experiments/representation/README.md)

## Why a complete rule is only a start

A rule that tells us what happens next already gives a mathematical model. We want something stronger. Could two physically different arrangements ever behave differently, even if they are now silent and no current test separates them? What can be omitted from the description without changing a single future prediction?

For a deterministic arrangement choose its boundary, the permitted operations at the boundary, the times of observation and the results that count. Assume the state is complete and an operation has the same specified meaning in both cases. Record one result per operation, including a mark when no measurement is made. Carry any sampling phase forward in the state. An operation can instead be one whole observation interval, as when we read once at the end of each picture. Two states agree for that purpose when **they permit the same finite continuations and each yields the same record in both**. Equivalently one can make refusal observable. With a fixed common set of operations, as throughout the field study, only the records need checking.

If permission can vary and refusal is hidden, agreement on the intersection of permitted tests can fail to be transitive. Suppose three states allow the same idle operation. Only the first and third allow a second operation, giving 0 and 1 respectively. All operations leave their states unchanged. The second agrees with each of the others on every common test. The first and third disagree. Putting the permission flags into an internal state alone would not solve that problem.

The timing requirement matters too. A stream of zeros and the repeating stream 1010… agree if one records only even positions. After one step they disagree if one restarts the sampling phase and records every second position in the remainder. This would change the test. With the original phase retained it cannot happen.

Equality of the specified future records is preserved after a common operation. Otherwise the operation followed by a separating test would already distinguish the originals. Conversely any exact deterministic replacement must distinguish states with different records. Grouping states with identical futures gives the unique coarsest exact grouping. In a deterministic realisation with every state reachable and every pair distinguished by a future test, those groups determine the states up to renaming. Cardinality alone would not give uniqueness for infinite machines. Both this field and its grouping can have countably many reachable states, although two distinct states can have identical futures. The argument implies no least physical implementation and gives the recipient no method of reading off its state.

For a finite closed family and finite operations, first group states by their response to each next operation. Split a group whenever an operation takes two of its members into different groups. Every split has a witness obtained by putting that operation before an earlier witness. Stability implies agreement at every finite length by induction. At most the number of states minus one strict refinements are possible. This is the familiar method of distinguishing states of a deterministic machine. The field below has no fixed bound on its loads. A finite refinement alone would leave the main question unanswered.

For random machines equality of a sampled trajectory is much weaker than equality of the laws of observations. Hidden states may matter to those laws without being observed. The deterministic conclusions below must not be transferred by identifying equal samples.

## The field

Take \(n\geq3\) sites, \(d=n-1\) other sites per row and \(m=n(n-1)/2\) unordered links. Each state contains the last pulse set \(P\) and a symmetric nonnegative table \(Q\) with diagonal zero. It starts empty. Let \(S_i=\sum_j Q_{ij}\). At an intermediate intensity site i fires exactly when

\[
D_i=|P\setminus\{i\}| S_i/d-\sum_{j\in P\setminus\{i\}} Q_{ij} > 0.
\]

At high intensity it always fires, at low intensity it never does. All sites use the old state. When the new set has k members, \(k\geq2\), each pair among them gains \(1/(k-1)\). Otherwise there is no increment. Each participating row gains one unit in total in a group of two or more. The new set replaces P. Arithmetic is exact. An examiner can force any desired set, by giving precisely its members high intensity and the others low. Ordinary contacts do not inspect or directly edit Q. [Rule and its physical grants](../agenda/sensing-reorganised/proposal.md)

## Theorem 1. The exact ordinary description

Consider states reachable from blank. Permit independent choice of each intensity on every future step. Count future pulses, with sites identified. Past pulses are no longer being observed.

Two states agree on every future response if and only if both the following agree.

* The table obtained by subtracting the smallest off-diagonal entry from every off-diagonal entry.
* The set of sites whose present drive is positive.

Moreover **the same criterion holds when the examiner can watch only one fixed site of their choice**, however that site is picked. The input permission remains unchanged.

### Proof for all outputs

The second entry of the description determines all immediate responses. Adding the same constant to all off-diagonal entries raises the row mean and each compared load by that constant. It leaves each drive unchanged. Equal pulses add identical increments, so the property is preserved. This proves sufficiency. Unequal positive-drive sets separate on the next all-intermediate contact.

Suppose \(H=Q'-Q\) is nonuniform off the diagonal. Some row i is nonconstant. Indeed, if each row were constant, symmetry on each edge would equate its two row constants. Choose j whose entry in row i is below the row's mean in H.

We can make row i of the first table exactly uniform using only positive additions. Take any real generating history of that table. For each earlier pulse group containing i and one or more neighbours, keep i fixed and rotate the d neighbours cyclically through all \(d-1\) other positions. Force these additional groups in both copies, retaining repeats. The earlier group need not have been forced. We use the pulses that actually occurred.

Taken with the original contribution, each neighbour has now received the same amount from each such group. Row i is constant in the first copy. The difference H remains unchanged. Force j alone, which adds nothing. Then give i an intermediate contact. Its drive in the first copy is zero. In the second it is the mean of the difference row minus the entry at j, strictly positive. This is a common separating sequence. If the generating history has length T, at most \((n-2)T+2\) new contacts suffice for this construction.

### Proof for one output o

If the difference row at o is nonconstant, make the comparison there directly. If the current signs of positivity differ at o, just read it on intermediate.

In the remaining case the difference row at o is constant. Use a current difference of positivity at another site i immediately, or make such a difference by the common forced construction above. At the separating step give **only i** the intermediate intensity. Force o high and the rest low. One copy now fires o alone. The other fires o with i. Only the latter adds one to link oi. A formerly constant difference at o is now nonconstant, since there are at least two neighbours. Both new states are reachable. Apply the previous construction to row o, including any newly generated groups in its history. The final responses differ at o.

The witness for a pair can be determined in advance by the examiner from the two histories. Every future input in that witness is common. No observation of i during its application is required. This proves necessity for the single output. For two sites every comparison ties and the rule simply follows forced high contacts.

### The grants in that proof

Knowing how to prepare a particular comparison is different from being the site that fires when one occurs. Even when a single outlet suffices, the examiner can still deliver different contacts at **all** sites and use knowledge of the histories to construct a witness. Pairwise separation alone does not promise a single procedure for an unidentified copy. See the [picture restriction and the separate procedures](../reports/representation/return.md).

## Theorem 2. How many distinctions, and how long can they wait?

After T frames and one clearing frame let N count different ordinary futures. Set \(L=\operatorname{lcm}(1,\ldots,n-2)\). Then

\[
{T+m\choose m}-{T\choose m}\ \leq\ N\ \leq\ (LT+1)^m-(LT)^m .
\]

When \(T<m\) the second binomial coefficient is zero. Give pair-only inputs and use empty frames as padding. We realise every nonnegative integer table with sum at most T. Count these by distributing T units among the m entries and one unused remainder. Subtract the tables with every entry at least one. The remainder have minimum zero and are all distinct under Theorem 1. For the upper bound ignore full groups because their contribution is uniform. Each remaining increment is a multiple of \(1/L\). Each normalised entry is between zero and T and at least one is zero. Counting points of this grid with a zero entry gives the upper bound.

For each fixed n the growth is of order \(T^{m-1}\), with constants depending on n. For n = 3 only pairs and full groups add anything, so the lower bound is exact, \(1+3T(T+1)/2\). The available states grow without a fixed ceiling here because the construction gives unbounded exact accumulation. The number of classes is a capacity in this sense. It says nothing about how frequently those states occur, how valuable a distinction is, or how many physical bits a particular implementation has.

**No fixed test length suffices.** Force pair 12 a total of \((d-1)r\) times versus one more, then clear, for any positive integer r. An empty contact can equalise the durations. In either affected row, consider any nonempty proper subset A of neighbours, of size a. For this set the scaled contrast

\[
c_i(A)=aS_i-d\sum_{j\in A}Q_{ij}
\]

starts with the same sign in both, with magnitude at least \((d-1)r\). A group including i and k others, h of them in A, changes it by \(a-dh/k\), lying between \(a-d\) and a. Its absolute change is at most \(d-1\). Until r common updates, none of these signs can differ. Empty and full sets always tie. Other rows evolve identically, so no earlier separation has been overlooked.

Force 13 for r frames, then intermediate. At site 1 the relevant contrast is zero in one field and one in the other. The earliest possible separating step is exactly \(r+1\). A difference may be unavailable now, hidden for an arbitrarily long prescribed period, or permanently invisible under one permission. These are separate results.

## Theorem 3. What changes after an absolute edit?

On three sites compare the blank field with a field after one all-high and one all-low contact. Every link in the second bears ½. Every future ordinary pulse agrees. Set link 12 to zero in both directions in both fields. Force 1 alone, then give everyone intermediate contacts. Only the previously loaded field fires 2. An examiner has exposed a difference by changing the machine.

The reachability assumption also matters for the reverse implication. With only link 12 nonzero on three sites, loads ½ and ¾ after an edit are ordinarily indistinguishable after clearing. The difference of the two entries in a row can subsequently shift only by integers. The unequal contrasts stay in matching open intervals between adjacent integers. **My original example used ½ and 1. It fails.** Force 13, then 2 alone. At 1 the drive is ¼ versus zero. The endpoint of an interval matters because a tie is silent.

Here is the exact extension when we start with **arbitrary** nonnegative symmetric loads and then permit only ordinary contacts. Count all labelled outputs. Keep the present positive-drive set. For every row and every nonempty proper neighbour set A retain

\[
\left\lceil c_i(A)/u\right\rceil,\qquad u=\gcd(aL,d)/L.
\]

The ceiling is the least integer at least as large as its argument. All subsequent changes to that contrast are integer multiples of u. Equal ceilings determine the same positivity, and common updates shift them equally. This gives sufficiency by induction.

Conversely, each possible shift of one contrast has its negative available by forcing the other cyclic rotations of that group. A pair containing i and a neighbour outside A contributes a. For each \(1\leq k\leq d-1\), two k-subsets differing by exchanging a member of A with a nonmember give increments whose difference is \(d/k\). So the available shifts include every integer combination of a and all these fractions. Multiply by L. The integers \(L/k\) for these k have greatest common divisor one, by the definition of the least common multiple. Hence the shifts are exactly the multiples of u. If two ceilings differ, translate the smaller contrast into \((-u,0]\). The other becomes positive. Force A without i, leaving its row unchanged. An intermediate at i separates. No independent control of the other contrasts is required.

If **repeated arbitrary absolute editing** is allowed, put every other entry of a disputed row strictly between the two disputed values, all at the same level. A singleton at the disputed neighbour then separates them. This concerns a different set of permissions. The tests after an edit do not give the ordinary field a power to inspect its own loads.

## What was checked

The [direct runs](../experiments/representation/evidence/access.json) compared all 416,328 pairs of different ordinary classes at four sites after four contacts and clearing. The 1,270 reachable tables gave 913 classes. The test applied one common separating continuation per pair. At three sites six contacts gave 175 tables and 64 classes. The delay calculation covered n = 3, 4, 5 and r = 1 through 4. It branches over all possible common pulse masks, merging equal cumulative states before a forced step.

The [independent calculation](../experiments/representation/evidence/access_reference.json) compared predicted classes with the partitions obtained by actual common contact families. At four sites the six-value grid gave 46,656 edited tables and 44,069 classes. At five sites the edited comparison covered 1,296 individual rows, not whole tables. The [one-outlet check](../experiments/representation/evidence/outlet.json) covered all 13 and 91 ordinary classes reached by two steps at three and four sites, for each possible outlet. The proofs determine the general scope. These checks were attempts to find mistakes in the proofs or their application.
