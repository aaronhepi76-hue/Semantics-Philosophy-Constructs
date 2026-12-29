# When do separate readings suffice for one act?

29 December 2026 · Argument before the construction · [Question](../agenda/one-machine.md) · [Earlier bounds on retention](what-must-survive.md)

## The difference in one example

Two switches direct one detector. If the settings agree it looks left. Otherwise it looks right. One part of the apparatus registers a physical mark, high or low. Another registers a word with one of two uses. Neither receives what the other registered. We supply what the marks, words and settings do.

Suppose the required direction is right when the two registrations **differ**. Let each part simply set its switch according to its own registration. The direction comes out right in exactly those cases. Neither part has had to register a difference *between* them.

Now suppose the required direction is right when **both** registrations are high. We can set the switches for any case we please. We can even give each part a rule of its own covering any three of the four cases. But equal settings in the first three cases compel equal settings in the last.

| Mark | Word | Required settings for the second use |
| --- | --- | --- |
| Low | Low | The low response of the first part equals the low response of the second |
| Low | High | That same first response equals the high response of the second |
| High | Low | The high response of the first equals the low response of the second |
| High | High | The two high responses must differ |

Drop any row. The three remaining requirements connect the four private responses without closing a loop. Start one at low and set the others in turn. All three requirements can be met. Keeping all four gives the classical obstruction in the CHSH game. We use just the elementary argument about local functions.

The whole mechanism can select *differing* contacts while no switch has been given the contents needed to form that comparison by itself. Conversely, every contact needed for the second use arrived somewhere. Even a perfect record in each part can leave the second use impossible. This is why the physical law combining the settings belongs in an account of what makes the use possible.

**The action is specified separately.** Identifying the direction with whatever the switches happen to do would make the test empty. We can vary the contents behind the shutters independently. Opening the wrong shutter can then deprive the next operation of a particular reading. A particular reading might also prove uninformative about which shutter was opened.

## Any number of processes, any finite act

Take a finite, nonempty list of possible circumstances. At its commitment each part can distinguish its own local records. Those records include any timing signal, previous effects, copies or messages it can actually use. For now they are fixed before the commitments. A physical rule combines the settings. Allow arbitrary acceptable results for each circumstance and universal quantification over all uncontrolled outcomes. No part can consult the examiner's list to find out which row it occupies.

1. Write one variable for each **part and distinguishable local record**. The variable ranges over its available settings. If a rule must be shared, identify the corresponding variables. If further restrictions apply to combinations of settings, impose them too.
2. For each circumstance keep just the combinations which, under the physical rule, can give only accepted results, with an actual completed act.
3. A common family of local rules exists exactly when the same assignment can meet all the rows at once.

Indeed each rule fixes all its variables. Conversely the fixed variables give the tables. This is an effective finite test when the tables and constraints are effectively given. The backward direction grants the availability of those tables. If a particular recipient can use only a given table, retain only its entries. The device acquires no ability from a solution on paper. With independent hard guarantees an additional shared random seed with no information about the case cannot help. Fix any value that must work.

### For switches we can say more

Call different settings 1 and equal settings 0. With several switches, the direction is the sum of the settings modulo two, written XOR. An odd number of high settings directs right. The required direction is one bit for each circumstance. Here each setting for a distinct part and record is an **independent unrestricted binary variable**. A repeated occurrence of that same setting is the same variable.

**The exact obstruction.** Choose any group of rows. At *each* part, count separately how often each of its local records occurs in that group. If every such count is even, the required number of rightward directions in that group must be even. This condition on all groups suffices too.

Adding the chosen equations modulo two cancels every local setting when the counts are even. Conversely reduce the finite equations by adding rows and exchanging rows. Failure means a row with all variables cancelled and right side 1. Following the additions back gives the offending group, keeping each original row that occurred an odd number of times. Without such a row set the free variables arbitrarily and substitute back. This argument allows correlations and missing combinations. If two switches are bound to the same table entry, count the combined occurrences of that variable instead. Two identical entries cancel even in one row, so they cannot together give a 1. Move fixed settings to the required side of the equations. Other arbitrary restrictions require the general table test above.

Refine just the records that receive a new message **in time**. The old impossibility disappears exactly when none of the formerly offending groups still has all counts even. Refinement cannot turn an odd old count into all even counts. In the four cases, send the first bit to the second switch. It can now set the entire required result, leaving the first switch low. Send the bit instead to a third switch that previously saw nothing and also contributes by XOR. Each of its two new records occurs twice. The very same obstruction remains. A detector that opens first and reports its setting afterwards cannot use that report to change that opening.

## How large can the first failure be?

Consider independently variable binary contacts. Each part sees a fixed selection of them and may contribute any bit. Write the required function as an XOR of products of distinct bits, combining duplicate terms in pairs. For example, if the target is the XOR of the first pair's product and the third bit, the two terms require access to the first pair together and to the third bit. No part need see all three. Such an expansion always exists uniquely. On the all-zero input we read off the constant. On each input in turn, remove the terms already found on its proper subsets of high bits. The remainder is the term for exactly that set of bits.

A target is possible precisely when **each term can be seen in full by some part**. A local table can contribute only terms on the bits it sees. Conversely assign each term once to a part seeing it and combine that part's terms locally.

If this fails, find a smallest set of bits contained in a required term which no part sees together. Call its size d. **The fewest cases on which *all* local rules can be defeated together is exactly 2^d.** Each smaller collection has some working rules, possibly different for each collection. The statement presumes at least one freely settable switch. The proof below also covers weaker actuators.

Take n bits and n parts. Each part misses just its own bit. Require right only when every bit is high. The first failure needs all 2^n cases. In particular, all seven-case checks for three bits would allow a repair. No single repair serves the eight. This does not require all eight trials to refute one already specified mechanism. One conflicting case can do that.

The [earlier collection bound](what-must-survive.md#when-pair-counts-fail) is for two lists with identical local counts. Here the target to be achieved is given, and a **single list** can defeat every legal way of composing the local contributions.

## Proof for finite contacts and additive contributions

This section extends the binary proof. It can be skipped on first reading.

Let the contacts range over a full product of finite nonempty alphabets. Fix a baseline letter at each. Suppose the final act is a sum in a finite abelian group G, a set with associative and commutative addition, zero and additive inverses. Process i sees coordinates Kᵢ and may freely supply any member of a subgroup Uᵢ. The empty sum is zero. Define

> H(J) = sum of the Uᵢ for which Kᵢ contains every member of J.

For a set S of coordinates and a tuple t of nonbaseline letters there, form a term equal to a group coefficient c(S,t) when all those letters occur and zero otherwise. Include the constant for the empty set. Every function has a unique expansion as a sum of these terms. The same subtraction over proper subsets works, using baseline elsewhere. Equivalently c(S,t) is the alternating sum over the corners obtained by choosing baseline or the specified letter on each coordinate of S. Each change from the specified letter to baseline reverses the sign.

**Possibility.** Every coefficient must belong to H(S). An omitted coordinate cancels that process's contribution in the alternating sum. Every remaining contribution belongs to its subgroup. Conversely split each coefficient among the subgroups in H(S), then supply its parts when the appropriate letters occur. The process can add all the contributions assigned to it.

**Size.** On failure let d be the least size of any J contained in any S for which the corresponding c(S,t) lies outside H(J). There is such a J since S itself works for a failed coefficient.

*At most 2^d.* The failed coefficient is a signed sum of alternating differences over J, one for each setting of the other coordinates in S between baseline and the specified letters. At least one difference lies outside H(J), otherwise their sum would belong. The 2^d rows giving that difference alone defeat the rules by cancellation. For d = 0 some individual row already requires an unreachable group value.

*At least 2^d.* Suppose d is positive and fewer rows are inspected. Take any term with at least d coordinates. Use one binary indicator for each prescribed letter in this term, high when the letter occurs. Choose any d indicators. Some binary pattern on them is absent in the inspected rows. The product of the indicators prescribed high and the factors (1 minus the indicator) prescribed low for that absent pattern is zero on every inspected row. Expand this product over the integers. The term containing all d indicators has coefficient 1 or −1. Thus their product can be replaced on those rows by a combination of products on fewer indicators.

Multiply by the remaining indicators of the original term and repeat until every resulting term uses fewer than d coordinates. Its coefficient is an integer multiple of the original coefficient. For each resulting support J, the original coefficient belongs to H(J) by minimality of d. So does every multiple. Split these contributions as above. We have constructed local tables for those rows. The empty restriction is feasible as well. This proves the bound.

Correlated contacts need not contain the corners of a complete product. Restrictions on local programs can prevent a proposed repair. A different physical coupling can change the answer entirely. A detector that itself opens right when both settings are high would do the work supplied by a joint operation in the previous example.

## How much of an early record must cross?

A holds a finite record x, B has a later record y. Both can act after they learn which use q is required. Before either learns q, A can send a single message chosen from x. There is no other communication and all x, y, q are independently possible. The required result f(q,x,y) is a sum of their two local settings in the same group, both unrestricted. Choose any reference y₀.

For each x list the differences **f(q,x,y) − f(q,x,y₀)** for every q and y. Exactly one message per distinct list is necessary and sufficient. Subtracting the two settings of A cancels its contribution. If two records give the same message B must make the same change under the change in y. Conversely A can supply f(q,x,y₀) and B can supply the listed difference.

Let x contain k bits, q select a bit, and y be one bit. For the XOR of the selected bit and y, no signal is needed. For their product, all 2^k messages are needed. If q is known before sending, only two messages are needed for the product. A still has the entire record throughout. The loss here concerns the opportunity to put a distinction to work where it matters.

These are conditions for one commitment. [A later use](continuing-access.md) may change the local records themselves.
