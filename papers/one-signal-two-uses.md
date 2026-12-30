# What can change independently after one signal?

30 December 2026 · [Report](../reports/two-receipts/README.md) · [Earlier predictions](../agenda/two-receipts/refutations.md) · [Evidence](../experiments/two-uses/README.md)

There are two ways to read “this use continues”. The response can still occur. Or the response can continue to require the same earlier contribution. The second statement is about at least two histories. Even equality of every final internal variable on the ordinary histories does not guarantee it.

## The rule and the comparison

The state of the [ordinary field](../experiments/two-uses/evidence/field.py) is a symmetric connection table Q with zero diagonal and the set of sites that pulsed last. Let Tᵢ be the sum of row i. A high contact forces a pulse, a low contact prevents one. With an intermediate contact and incoming set P of last active neighbours, i pulses precisely when

`Dᵢ(P,Q) = |P| Tᵢ/(n−1) − sum over j in P of Qᵢⱼ > 0.`

Reads are simultaneous. The site itself is excluded from P. If the new active set has size g≥2, increase every pair within it by 1/(g−1). Each participant's row total therefore rises by one. For a singleton input v write dᵢ(v)=Tᵢ−(n−1)Qᵢᵥ. This is the signed numerator, a positive multiple of D. A string of letters means those sites are high. After `?` come intermediate sites. The rest are low.

An earlier delivery to i is decisive for a specified later response if withholding only that delivery while continuing with the same contacts changes that response. Removing one increase after the receipt, with all pulses preserved, is a different comparison. For a present cue, withhold that cue at its intended recipient on that step alone. There is no need for any of these interventions in the ordinary computation.

## A test valid for any number of sites

Fix finitely many finite sequences of contacts, each starting with a forced active set independent of the previous pulses. Call each sequence an activity. For a given initial state stipulate the **complete pulse sequence** for each activity every time it occurs. Test each diagnostic history separately. Assume ordinary additive changes, or precisely specified changes whose amounts depend only on the stipulated sequence and position. The increases over a whole activity U then sum to a fixed table M(U).

For an intermediate contact in V let b be its D during a first V including the increases at earlier steps in V. If earlier activities have the specified pulses, the same contact after kᵤ occurrences of each U has input

`b + sum over U of kᵤ Dᵢ(P,M(U)).`

This follows from linearity at the stipulated incoming set. The set is fixed because each activity begins by replacing the previous pulses. The prediction holds for **all finite concatenations** exactly when both conditions hold.

* every b gives the required answer initially, and
* every individual slope Dᵢ(P,M(U)) is nonnegative for a prescribed pulse and nonpositive for a prescribed silence.

Sufficiency follows by induction through the contacts. For necessity consider repeated U followed by V. A slope of the wrong sign must eventually overturn the initial answer, unless another prediction has failed already. Zero is silent. For restricted orders apply the inequalities to the attainable prefixes. For claims only about selected outputs the full-sequence criterion need no longer be necessary. In particular, the criterion allows no unrecorded variation of an intermediate pulse.

## One shared change and two separate ones

Use four sites S,A,B,C. From blank give `ABC, SC, A, ?S, S?AB`. The first S response has dₛ(A)=1, and with the preceding SC replaced by a blank contact it has zero. Although S is high at the last contact, A and B both read its **previous** pulse. Each responds only when reached. If both respond, SA, SB and AB increase by a half each. At each recipient i, dᵢ(C) was −1/2 before this receipt. It is now +1/2 if reached and −1/2 otherwise.

Offer `C, S?i` to either. Success raises just that recipient's d on C by one, failure changes neither. Thus in every order each response requires its own original delivery. Removing just the original half on SA or SB puts the corresponding d at zero. Removing just the half on AB puts both at zero. That a common change is necessary says nothing against separate variation of the two other contributions. In this first example QᵢC is fixed. The two row totals suffice to predict these two uses.

## Make the two activities affect one another

From blank use `SAB, AB, AB, SC, A, ?S, C?AB, AS, BS`. Replace SC with a blank for the negative preparation. S's conditional response has numerator ±1/2. Each recipient gets 3/2 on delivery and zero otherwise at the receipt. The later AS and BS reduce their respective numerators on S by two. For either recipient i let δᵢ denote this final dᵢ(S). It is 1/2 if reached and −1/2 if missed. Losing either of i's two new halves after an intact receipt leaves δᵢ=0.

For i and the other recipient j set

* Rᵢ to `S, jC?i`. This tests dᵢ(S)>0. It raises dᵢ by one on success, by zero on failure, and always raises dⱼ by one.
* Kᵢ to `iSC`. It reduces dᵢ by 1/2 and does not affect dⱼ.
* Uᵢ to Rᵢ Kⱼ Kⱼ. At completion the effect on dⱼ cancels. A positive dᵢ has increased by one. A nonpositive one has stayed unchanged.

Hence the prediction continues in every order of complete U activities. Intermediate contacts actually take place and the associated increases are made in succession. The distinct sites are coupled during each activity even though their relevant numbers are independent at its end.

### Exact limit for other orders

Before the k-th Rᵢ let hᵢ be the number of prior Rⱼ minus half the number of prior Kᵢ. Then dᵢ equals δᵢ+hᵢ plus the number of previous successful Rᵢ. Preserving every specified answer in the positive, missed and deleted cases requires at every read

`1−k ≤ hᵢ ≤ 0.`

Indeed the positive case needs 1/2+hᵢ+k−1>0 and hᵢ is half-integral. The deletion case requires hᵢ≤0. Without the deletion cases, the missed case needs only hᵢ≤1/2. Induction up to a first violation proves both directions. This predicts the [finite classification](../experiments/two-uses/evidence/order.json) without trying the orders on the field.

After U_A U_B R_A, do 2, 1 or 0 of the usual K_B before R_B. Finish the two K_B and two K_A afterwards. Here are the three actual R_B numerators.

| Earlier history | Both early | One early | Neither early |
| --- | ---: | ---: | ---: |
| Both received | 3/2 | 2 | 5/2 |
| After receipt remove BC half | 0 | 1/2 | 1 |
| Withhold at B | −1/2 | 0 | 1/2 |

The next complete activities preserve the resulting sign classes. For the ordinary path all three orders have the same additions, since B responds in all three. Their last pulses also coincide. This proves that the final ordinary state need not distinguish the past dependence. It makes no claim of equality between the altered histories. Nor would the field respond identically to all possible changes of order. In a different sequence, start just after U_A U_B. Give three K_B **before any further R_A**, then U_B, R_A, R_A, K_B. Intact B ties at 3/2−3/2=0. Retaining the earlier R_A would instead give 5/2−3/2=1. Ordinary complete controls U_B U_A U_A and U_A U_A U_B have the same three readings by site and occurrence, with B at 3/2. [That comparison](../experiments/two-uses/evidence/moving.json) supplies the interruption externally.

A sharper limit follows directly from the first comparison above. After the neither-early order the intact, deleted BC and withheld B numerators are 5/2, 1 and 1/2. In a continuation U_B U_A, bring one or both K_B of U_A ahead of U_B. These triples become (2,1/2,0) or (3/2,0,−1/2) at R_B. This restores the earlier delivery contrast, then also the deletion contrast without changing which contacts occur or the order of the reads. The complete activities have been broken up.

## A later consequence when even participation matches

Use P=`BS, AC` and Q=`AS, BC`. After the coupled preparation and U_A U_B U_B, compare P U_B Q AB with Q U_B P AB. Each site has gained one in its total from P or Q before R_B. P reduces d_B by two, Q raises it by one. With B missed but A reached at receipt, B now reads −5/2 or +1/2. With both reached it reads 1/2 or 7/2. Only the former history gives two different ordinary outcomes under these orders.

Add `AB` three times, `AS` twice, `BS` twice and `ABC` once. Each of A and B gains six in total and two on its connection to S. The signed numerators on S are unchanged. Force B, then give `SC?A`. With just A reached originally, its total is 24 and AB is 15/2 or 8. Hence d_A(B) is 3/2 or 0. Only the former gains an additional AC half. With neither reached, the corresponding values are 22 and 7 or 15/2. With both reached the numerator is −9/2 either way. With both reached and the initial BC half removed, P still keeps B silent but A now sees zero. The link to the earlier [amendment](../agenda/two-receipts/amendments.md) matters because the absence of B on its own does not explain the subsequent response.

This is a way a missing event can enable another use. It gives no rule that an investigator or an agent should aim at silence. The [many-recipient construction](what-the-recipients-retain.md) concerns what remains when the ordinary activities no longer expose an earlier distinction.
