# When a changed arrangement cannot yet transmit a difference

30 December 2026 · Hand argument before trials. Read with [one response at a third site](third-site.md).

Consider a prescribed finite set of ordinary contacts of length at most L. Two copies begin from the **same** history. A change to one delivery, or to several, may affect pulses and write to connections. Further contacts on the copies are the same. At some point after the last intervention the pulse sets agree. Can a later ordinary contact reliably make the difference written into their connections visible, on every positive complete history?

The starting strengths matter. A temporary joint firing can be both large enough to affect an immediate use and small enough to leave a different use unchanged. If every relevant input is far from changing sign, even a genuinely different connection can have no effect on any response for a long time.

## A bound with no search

With d=n−1 write `D_i(F)=|F| T_i−d sum_{j in F} Q_ij` for the intermediate input numerator from a subset F of i's neighbours. When i fires with h other sites its total increases by one, and the sum on F increases by the fraction of these h sites belonging to F. Thus the change to D is between |F|−d and |F|. With i alone or quiet the change is zero. For a nonempty proper subset the absolute change is at most d−1 per contact. The empty and full subsets always give zero.

Suppose that at the start

`|D_i(F)| > (d−1)L`

for **every** site and every nonempty proper subset of its neighbours. During the next L contacts on either copy the sign of every one of these inputs stays fixed, even if a pulse is forced, omitted or rerouted during a comparison. The changes to the strengths must still be the ordinary group gains. Once the two copies have the same pulse set after the last intervention, each site henceforth has the same senders, same sign and same outside contact on both copies. Induct through the remaining L contacts, counted from the start. No ordinary response separates them in the time left.

Conversely, if a first later difference is due to the changed strengths after that common pulse set, some nonempty proper input at that step has crossed or reached its threshold on at least one copy, relative to the starting sign. With j preceding contacts since the start, even the bound (d−1)j at that particular site and set of senders cannot be exceeded in magnitude at the start. Nearness alone does not ensure a change. The relevant joint activity and that later set of senders must occur.

## Such starting histories are available

Could the complete cycles guarantee that at least one suitable input is always near zero? For m≥2 the answer is no. Take the usual preparation. Assemble a sequence of positive complete cycles of the following types, with all unused opportunities and receipts omitted.

* No receipt.
* A receipt at just recipient i and no opportunity, for each i.
* A receipt and one successful activity at just recipient i, for each i.

Each type has a fixed vector of pair gains independent of the current counts. The prescribed preparation is retained. Compare at the usual cut before the final restoration. This subtracts the same restoration gains for every sequence. For a fixed site and subset the ending D is a constant plus a linear function of the numbers of the cycle types.

That linear part is never identically zero for a nonempty proper subset. At a recipient i or the partner C compare the first type with just a receipt at i. The extra pair iC changes the numerator by |F| or |F|−d, both nonzero. At S compare the receipt at i alone with receipt and success at i. The additional changes in the S row consist of one gain on Si. Again the coefficient changes by |F| or |F|−d. This argument concerns sites and inputs, independent of which ones we later choose to look at.

There are finitely many such forms. Order the cycle types and take their multiplicities proportional to `1,b,b²,…` with positive integral b. Each nonzero linear form becomes a nonzero polynomial, with finitely many roots. Choose b outside the union of those finite sets. Multiply all multiplicities by a common positive integer until the constants are dominated and all the inequalities above hold. Each recipient has unboundedly many uses left along this family. All the prescribed success cycles are possible, since they include a fresh receipt. This is an existence argument over allowed histories, with no bound on their lengths.

## Exactly what fails

For any fixed finite duration a uniform guarantee of reading a changed connection **after** the pulses have met again fails on some complete history. In particular one cannot require an opposite A series at S to change a single later response after a common restart on every history in a fixed number of steps. This includes insertions that would subsequently compensate the gains. A bound on the length of the earlier histories or on one designated recipient's count can change that result. The construction in [the preceding argument](third-site.md) supplies an example.

The proof does not bar a distinction carried continuously by different pulses. It does not say the connections are equal. Nor does it establish permanent loss. A longer history-dependent interval, different operations, or continued ordinary activity that finally brings an input near zero can change what is available. Common proportional reduction between contacts is outside this argument. The upper bound on per-contact change here concerns additions alone.

## A proposed negative control

Use the small bounded-count construction just beyond its range with J=m uses left and t=1. Then try the larger construction with q=2 on the **same** starting history and its diagnostic copy. The single response should be recovered without supplying the exact value of J's count. An arbitrary gain difference after a common reset is insufficient. A single different pulse on histories verified to satisfy the strict bound and all premises would refute the general obstruction.
