# What a fixed sequence cannot distinguish uniformly

30 December 2026 · Hand conjecture. [Scope](scope.md) · [Positive construction for one site](levels.md)

Take m recipients with m≥2, and d=m+1 neighbours per site. A contact is one simultaneous application of the ordinary rule with prescribed high, intermediate and low intensities. After any earlier positive complete history, give a fixed word of L≥1 contacts at the cut before restoration. Suppose that a chosen bit of its pulse record depends only on the counts `r=(r₁,…,r_m)`. This could be one actual response, or even the result of applying an outside function to the entire labelled pulse record. In either case require correctness on **every** history with those counts.

**Claim.** The bit depends only on the vector obtained by replacing each rᵢ greater than `B=m(L−1)+1` by B. This is a necessary condition. A particular rule may admit a much smaller bound. It does not imply every function of those bounded integers fits into L contacts. It holds even without requiring preservation.

## Proof

For a set F of neighbouring pulses at i let `D_i(F)=|F|T_i−d sum_{j in F} Q_ij`. An intermediate contact fires exactly for a strictly positive number. In one step with i and h other sites active, D changes by `|F|−d k/h` where k is the number of those h sites in F. The empty or complete set of neighbours always ties. Every nonempty proper F therefore has change at most m in magnitude, also when there is no joint increase.

Realise any two input vectors with identical bounded vectors by separate histories. Each count can be built from receipts without opportunities. We are free to give both histories arbitrarily many further cycles that do not change any count. We will make every other potentially distinguishing input at the start of the word have the same sign and arbitrarily large magnitude on those two histories.

Consider one **empty** cycle from a boundary through restoration. It adds one to each pair between S and a recipient, one to SC, and m/(m−1) to each pair of recipients. Other gains are zero. Thus at recipient i a set F containing c copies of C (c is zero or one) and j of the other m−1 recipients has change

`d(c−j/(m−1)).`

In a proper nonempty set this vanishes only on S alone or the complementary set of all other neighbours. The change at C is `|F|−d [S in F]`, always nonzero on proper nonempty F. At S an empty cycle makes a uniform increase, giving zero on every set.

Add one further cycle with only A receiving and taking one opportunity. This also leaves all counts unchanged. Its difference on the S row from an empty cycle is a single extra SA increase. For every nontrivial F at S this changes the numerator by `|F|−d [A in F]`, which is nonzero. Repeat blocks of sufficiently many empty cycles and one such success. There are only finitely many sites and F. The empty cycles can dominate the fixed additional gain wherever their coefficient was nonzero. The block therefore has nonzero effect in all the required directions. Cutting before a fixed final restoration subtracts the same constant table. The last pulses can be made identical by ending with an additional empty cycle. Earlier lengths can be matched by adding empty initial cycles as necessary.

Now at every position except the recipient on S and its complement, all nontrivial input signs can be kept identical throughout the L contacts. Take enough common blocks for their initial magnitudes to exceed m(L−1). At a recipient on S the initial value is exactly rᵢ−1/m. If the two counts agree, so do those inputs. If they differ and both are at least B, both are strictly positive even after L−1 adverse changes. Complementary inputs have opposite signs. By induction the pulse sets agree at every step, so the gains are also common. Every promised function of the counts has to give the same bit on these two histories.

This selects inconvenient allowed histories. It says nothing about whether some other histories with the same counts can be distinguished for a different reason. Absolute readings of a strength, access to the earlier record, a finite limit on permissible histories, decay, or a contact list whose length depends on the history are different conditions.

## Consequences if the argument holds

* On one coordinate, exactly the predicates that are eventually constant can be supplied at a single fixed response, with all ordinary later uses preserved. Necessity follows from this argument. Sufficiency follows from the [scalar construction](levels.md). Parity on an unrestricted count fails. A finite list of exceptional integers is permitted.
* On arbitrary vectors, exactly functions of some finite coordinatewise truncation are available to the **external interpreter** of a finite pulse record. For sufficiency read the finite set of thresholds for each count using separately compensated fixed contacts. The rule assigning an answer to those pulse records remains external.
* In particular unrestricted equality of two counts fails uniformly at this access, even if any finite combination of pulses can be interpreted after the fact. Compare (B,B) and (B,B+1) and vary no other count. Equality of the entire ordinary field is a different issue.
* A designation of some internal J response actually depending on two counts was already possible. The proof above does not by itself say which multivariate predicates a single internal response can supply.

## A boundary of the restriction

If L counts contacts **through the designated read**, the bound is attained for L≥2. Force SJ for L−1 steps, then give J its intermediate contact alone. J sees S from the last pair and ignores itself. The threshold is `r_J≥m(L−1)+1` at this read. The preceding pair contacts were fixed and their increments can be equalised later. Including that completion in the L-step budget would be a different claim. L=1 alone may still be affected by the previous pulse set.
