# Can a change leave one use untouched in every future?

30 December 2026 · Computational Semantics and Fable Inquiry

[Question](../agenda/coexisting-uses/scope-question.md) · [Underlying field and earlier equivalence proof](what-one-site-can-reveal.md) · [The repeated picture exercise](../agenda/coexisting-uses/exercise.md)

## The problem

Take two versions of the same arrangement, perhaps with and without a particular experience. We want the change to make a difference to one of its operations without making any difference to another. For how wide a range of conditions can the latter promise be kept?

The order of the quantifiers matters. Fix **one** ordinary operation, down to the contacts in it and the result that we read. In each of the two versions give the same further contacts, then apply that fixed operation. Compare only the result of the operation. Ignore every response on the way to it. Demand equality for every permitted preceding sequence, including the empty sequence.

This does not demand that the operation keep producing its original result. Both versions could change in exactly the same way. Nor does it establish that a signal which once mattered still matters. The [seventeenth repetition](../reports/coexisting-uses/continuing.md) separates those questions.

There is a sharp answer in this field. When all preceding pulses are fixed externally, some real changes can be hidden from a chosen operation however many such contacts are inserted. When only **one** preceding contact can condition a write on what the field already holds, no ordinary difference in future behaviour can be kept hidden in that way. The result holds even if the fixed operation is chosen before we are told which two histories to compare. The preceding contacts can still depend on that pair.

## Assumptions

There are n ≥ 3 labelled sites and d = n−1. The complete state consists of the previous set P of active sites and an exact symmetric table Q of nonnegative strengths with zero diagonal. States are reachable by finite ordinary histories from blank. Write Sᵢ for the sum of row i. For a set A of neighbours define

`Dᵢ(A,Q) = |A| Sᵢ / d − ∑(j in A) Qᵢⱼ.`

High input gives a pulse, low input gives none. At intermediate intensity i fires precisely when Dᵢ(P without i,Q) is positive. All sites respond before any change is written. When the new active set G has at least two members, add 1/(|G|−1) to every unordered pair in G. Write M(G) for this increment, zero for empty or singleton sets. Replace P with G. There is no decay, capacity limit, noise or absolute edit.

A **forced** frame prescribes high and low input only. A **conditional** frame here permits exactly one site at intermediate intensity, one different site high and all others low. Either it writes one unit to that pair or it writes nothing. The two sites and the position of this frame can be chosen freely. Any finite number of forced frames may precede and follow it.

A **test** is a fixed finite nonempty sequence of ordinary contacts with a specified deterministic result calculated solely from pulses produced during that sequence. It may itself contain any intensities. It may read only one site at its final step. It does not see the incoming P directly, a copy of Q, the length of the preceding history or which case was supplied. The test must have different results on at least two reachable states. Without this assumption a constant report would conceal every change.

## Theorem 1. One conditional frame

For any such fixed test, the following three conditions on two reachable states are equivalent.

1. The test agrees after every common finite sequence of forced frames with at most one conditional frame anywhere among them.
2. The two states give identical labelled pulses on **all** common future ordinary inputs.
3. The tables differ only by one constant on every off-diagonal entry and the sets of sites with positive present drive are identical.

In particular no alteration which changes even one ordinary future pulse can be guaranteed harmless to this fixed use against all the circumstances in condition 1.

### A. Which tables can be added?

A uniform increase in all off-diagonal entries cancels in every drive. The same future pulses imply the same future increments. We therefore work modulo such uniform differences. This is an equality of response predictions. An absolute measurement of a connection could distinguish them.

Every reachable table is a sum of M(G) over actual pulse groups. Force those groups again to add the same table to any other. To subtract one M(G), force every group of that size except G once. The sum over the whole size class is uniform by permutation, so the net effect is subtraction modulo a uniform addition. This works even for a full set whose increment is itself uniform. Hence table classes form a group under addition, and any translation of the classes by a reachable sum or difference is achievable by a common forced sequence. A physical subtraction is never needed.

### B. A fixed beginning costs no extra freedom

First assume the test begins with a forced frame. Its result is then a function f of the incoming table class. The incoming P is overwritten. For any two tables with difference H, agreement after all forced prefixes is equivalent to

`f(X + H) = f(X) for every reachable table class X.`

Indeed translate the first table to any X and the other becomes X+H. Call such an H a period of f. Periods are closed under addition and subtraction by substituting the translated X in this equation.

If the original test has no forced beginning, consider first adjoining one forced frame P₀ just before it and ignoring that frame's result. For some P₀ the enlarged test is nonconstant. To see this, after forcing any P₀ every table class is possible, since we may first prepare that class minus M(P₀). In particular a uniform table with that final pulse set is possible. At a uniform table every intermediate drive initially ties for every P₀, so the original test gives the same result on all these uniform cases. If for each P₀ its result were constant across tables, all these constants would agree. This contradicts nonconstancy on reachable states. Use one P₀ making the enlarged test nonconstant. Condition 1 for the original test includes these enlarged tests because the extra contact is forced.

### C. Some incident pair must matter to any nonconstant test

Fix any site i. Write Eᵢᵦ for one unit on a single symmetric edge between i and b. For a finite, nonconstant, forced-start pulse test **at least one Eᵢᵦ is not a period**, even if the test never reads site i.

Suppose all were periods. Choose a table W supported on pairs incident to i. Give one pair weight d+1 and every other incident pair weight one. All other weights are zero. Every nonempty proper set of neighbours in *every* row gives a nonzero drive on W. In row i the mean is two. A subset of size m excluding the exceptional neighbour has sum m. A subset containing it has sum d+m. Neither equals 2m for 0 < m < d. In another row the single nonzero entry is positive and a proper nonempty subset contains either all or none of its weight.

Take two tables on which the test differs. Add N copies of W to both, for a sufficiently large integer N. The test is finite. There are finitely many possible partial pulse histories, hence a finite bound on all contributions to all drives from the starting tables and the additional writes during the test. Whenever the cue is proper and nonempty, N times the nonzero W drive dominates. Full or empty neighbour sets always tie. The first forced frame gives both the same pulses. Induction gives the same pulses at every subsequent frame. The two results now agree.

But each copy of W consists entirely of supposed periods. Neither original result could have changed. This contradiction proves the assertion. Equivalently walk from the two original tables by individual incident pair increases until their tests agree. Somewhere an individual increase changed one result.

### D. Turning a difference into one write

If condition 3 fails, we can arrange different present signs of positivity at some site i by forced inputs alone, possibly none. If they differ already, use that difference immediately. Otherwise the table difference is nonuniform. Some row of the difference is nonconstant, since symmetry equates any two constant rows' common entries. Take a neighbour below the difference row's mean. By A, cancel the first table up to uniformity in both copies using the same additions. Then force the neighbour alone. The first drive at i ties and the second is positive.

Suppose condition 1 held. By B the original table difference H is a period of f. The forced sequence just used does not change H. Now make i intermediate and b high, all others low. Exactly one copy writes Eᵢᵦ. This works for every choice b distinct from i because the intermediate decision precedes the new pulses. Any forced suffix is still permitted. Applying B again, the new table difference H plus or minus Eᵢᵦ must be a period. Subtract H. Every Eᵢᵦ at i would be a period, contradicting C.

This proves 1 implies 3. Under 3, present positivity determines the same immediate responses, and the table difference stays uniform. Induction proves 2. Finally 2 implies 1 since the test uses only ordinary pulses.

The proof concerns existence of a common input witness for each pair. It does not bound the number of forced contacts independently of the histories. The earlier [unbounded delay example](what-one-site-can-reveal.md) rules out a general fixed horizon for exposing arbitrary differences in this field.

## Theorem 2. When no conditional frame is allowed

Choose a nonempty forced cue A, a nonempty disjoint set B of potential senders, and a recipient j outside both. The test is exactly the following.

1. Force A.
2. All sites in B get intermediate input, all others low.
3. Give j intermediate input and read its pulse. Other simultaneous inputs at that last frame are immaterial.

This includes the joint picture exercise, with A = {1,3}, B = {2,o} and either j or 4 read. Here is the equivalence. The test results agree in the two states **after all fully forced preceding sequences** if and only if the following 2|B| numbers agree between the tables, taking both numbers for every x in B.

* The drive at x on cue A.
* The drive at j on the single neighbour x.

A fixed test that reads only one bit can thus require comparison of many exact quantities if we ask about all possible preceding conditions. The quantities are a way for an examiner to compare states. They are not extra registers given to the field.

### Proof

For sufficiency, common forced additions shift each number by the same amount in both copies. Forcing A leaves the sender rows alone. The same senders respond and their joint increment misses j. At j the drive is the sum of the corresponding singleton drives. If none fires it is zero. This proves agreement regardless of the incoming pulses.

For necessity, suppose a sender x's first number differs. Cancel the table in which this drive is smaller as in A above, giving a tie versus a positive drive. For each other sender y, repeatedly force a pair between y and a member of A. The shift per pair at y on its cue is |A|/d − 1 < 0. Enough pairs keep y quiet in both copies. None touches x or j. Finally give enough forced pairs between j and a member of A to make the drive at j on x positive in both. These pairs leave the senders alone. One run now gives j no input and the other gives it x.

If the second number for x differs, cancel the lower table to make that drive tie in one copy and positive in the other. Repeatedly force j with each of its neighbours in turn, using complete sets of these pairs. A complete set raises every entry of row j equally and leaves its drives unchanged. At x the only new entry is to j outside A, so its first number rises by |A|/d each time. Make x positive in both copies. Then suppress each other sender by its own pairs with A as before. The same x alone now acts in both and j distinguishes them. These constructions establish necessity even in the absence of spare sites.

### A real change invisible to the protected operation

Use the original three picture histories after one joint K. In one version add one 24 contact, one 23 contact and four 26 contacts. Compare to a version without the additions. In the protected test measuring j, the sender 2 on cue 13 gains 6/6 − 1 = 0. None of the other three quantities changes. Theorem 2 therefore protects the result at j after every common forced sequence.

In B the other recipient 4 receives 2. Its drive falls from 11/60 by 11/12 because of the 24 contact. It goes quiet. The A/B comparison there is lost. By Theorem 1 this real change cannot remain invisible even to the fixed j test if the preceding activity may contain one suitable conditional write. This is a claim about a changed outcome somewhere. Even a universally equal j response under forced additions could become uninformative about the original pictures in both versions. Repeated forced contacts between each sender and a member of the cue will silence both senders.

### Limits on the extra permission

* **The location of the conditional frame can matter.** On three sites force 12 twice. Finish with 2 alone versus 3 alone. Only the pulses differ. Any first forced frame before the conditional one loses that difference. For a fixed test force 2 then read 1 at intermediate. If no forced frames are allowed *after* the conditional one, a single extra pair cannot move the start from Q12 = 2, Q13 = 0 to Q13 > Q12. Yet an immediate frame with 1 intermediate and 3 high, followed by two further forced 13 pairs, separates these cases.
* **The connected partner can matter.** On five sites compare blank with one 34 increment. Finish both in silence. Force 2 then read 1 at intermediate as the test. If the only possible high companion in a conditional frame is 5, no difference at 3 or 4 can reach row 1 via that single write. Intermediate 1 sees identical conditions. All other writes are common. The fixed test agrees. Allow a high 1 and a responsive 3 instead. One can expose a difference.
* **The quantifier is over preceding contacts.** To defeat a guarantee for all permitted circumstances the examiner need find only one continuation. To protect a particular repeated activity one need protect only the circumstances it actually enters. The two results coexist.
* The theorem requires the allowed operations, the exact symmetric rule, and a nonconstant finite result of **new pulses**. An absolute load comparison, a test returning the incoming pulse set directly, or a physically limited set of forced contacts changes the problem. It says nothing about a machine inventing a test or explaining a failure.

The underlying one-site theorem allowed an arbitrary continuation with a fixed site observed. Stopping at a differing pulse would already suffice if only the time of reading changed. The new restriction is that the terminal activity and the reported consequence can be prescribed in full. The new permission sufficient to defeat perfect protection is a single earlier conditional writing opportunity with the stated freedom around it.

## Corollary. Every permitted direction can matter

Fix an ordered choice i intermediate and b high. For the universal claim over pairs and tests, **removing even this one choice can suffice to break Theorem 1**. This concerns the protocol with at most one conditional frame. It is no claim that every test requires every choice.

Choose a third site c. From blank force ib once, then every unordered pair once ending with ic. Compare this state with the same history followed by silence. Both tables contain one everywhere off the diagonal and one extra unit at ib. In the first state the previous active sites are i,c. Site i sees c and has drive 1/d. Site b sees i and c and has drive 2/d−1 ≤ 0. The other rows are uniform. In the second state all sites tie. Hence **only i** differs in present positivity.

Take as the fixed test a forced c followed by reading b at intermediate. Any first forced frame makes the two copies identical. If the first frame is conditional, the only way for a different write to affect row b is to have i intermediate and b high. Without it all subsequent forced frames leave row b in agreement. The test cannot separate the cases.

Restore that choice as the first frame. Force each pair bk with k other than b and i once. In the second copy all entries of row b now equal two. In the first, ib has one extra unit. Thus our fixed test gives drives 1/d and zero and produces different pulses. This construction is valid for every n ≥ 3 and every ordered choice.

## An explicit separating procedure

The proof can be checked without an unbounded search for a distinguishing continuation. Assume condition 3 fails. Supply any two reachable witnesses on which the fixed test differs. If needed take the forced beginning in B above, using the incoming mask of a witness whose result differs from the uniform result. Prepare the two classes *before* that extra forced frame.

1. Expose the different positivity at i as in D. Order the copies so the second one would write. Their difference in this order is H.
2. Find an edge E at i and a table Y with f(Y) different from f(Y+E) by the two walks in C. Each step is a single unit edge, including the steps that make up each W. For any nonnegative physical witness tables let T be the maximum of their initial row sums plus the length of the enlarged test. All residual drive magnitudes are at most T. All nontrivial W contrasts have magnitude at least 1/d. Hence more than dT copies of W suffice to reach agreement on the walks.
3. By forced additions translate the second exposed table to Y. The first reaches Y−H. If the results on these two tables differ, that gives the separator. Otherwise insert the conditional write **before that same translation**. The first still reaches Y−H and the second now reaches Y+E. Its result must differ.

The whole sequence can be specified before replay given the histories, the test and the two witnesses of nonconstancy. The construction makes no claim that its chosen sequences are shortest. The field only receives contacts.

**In the thirteen-site example** force 2 after the two versions of B. Now allow 4 intermediate with o high. Only the unchanged version writes 4o. The next K has a drive of 1/6 at o in this version, against zero in the other. With both senders versus only 2, the result at j differs. This takes two preparatory frames. The early pattern of pulses was deliberately equalised by the first. Without this opportunity, simply repeating K in B would keep j quiet in both versions indefinitely.

[Recorded challenges and pretrial counts](../agenda/coexisting-uses/scope-prediction.md) · [Constructed checks](../experiments/sharing-and-loss/evidence/protection.py) · [Results](../experiments/sharing-and-loss/evidence/protection.json)
