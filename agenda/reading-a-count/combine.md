# Which combinations can one actual response provide?

30 December 2026 · Proposed extension of [the one-site result](levels.md). Before trials. The following treats the case of **one bounded destination**, with no bounds on any other count. No extra site is required.

Fix a recipient J with an unknown count r_J between zero and R. Include every allowed history. Select any desired binary function of r_J and the truncated counts tᵢ=min(rᵢ,Lᵢ) of the other recipients. At one designated intermediate response of J can the field give that bit and nevertheless retain all ordinary subsequent responses?

## Encode exactly the required finite alternatives

Choose integers wᵢ so the sums `u=sum_i wᵢ tᵢ` range uniquely over 0,…,N−1, using consecutive place values starting at one and multiplying by Lᵢ+1 for each next place. N is the product of these sizes. The labels here are chosen by the investigator.

Use the [scalar construction](levels.md) with f(r_J)=Nr_J and e=0. It gives the same number of SJ gains for every r_J and a variable number of JC gains. W there contains all the other recipients and C. Apply fixed corrections for its known increases at their inputs on S. Such a correction at site i uses a forced Si, m−1 forced iC to lower its number by one. It influences no other recipient's row. This leaves `z_J=Nr_J` with all the other zᵢ at rᵢ. Here `z_i=T_i−(m+1)Q_iS+1/m` uses the signed numerator.

For each other i take the thresholds h=Lᵢ−1 down through zero. Shift zᵢ by −h, give `S, J?i` exactly wᵢ times and reverse the shift. If rᵢ>h the first response and all its repetitions are positive. Otherwise no earlier higher threshold elicited a response, and these are silent. All the shifts are by forced Si and iC as above. Each iJ gain raises both zᵢ and z_J by one. No other recipient's integer changes. At the end z_J=Nr_J+u and zᵢ=rᵢ+wᵢtᵢ. There was no external reading of any of these integers.

Apply the finite scalar construction at J to the integers 0,…,N(R+1)−1. Give the prescribed bit at the one designated contact. Require the final integer for that construction to equal the starting integer, with e=0. Its fixed contributions to other recipients can be offset as above. It leaves neither a variable SJ count nor a variable JC count. The initial scalar change to JC from the expansion still needs correction.

## Complete the remaining increases without measuring them

Suppose we tried to return the combined integer z_J to r_J by the same finite construction, with e=0. Its SJ count is common. Its JC count varies by `r_J−(Nr_J+u)`. Together with the first expansion the residual variable part on JC is −u. This is a difference relative to a fixed planned total, never a negative physical gain. One cannot simply discard u, because the variable iJ writes also remain.

Use the final assignment `Nr_J+u ↦ r_J+u`. This cancels the variable JC increases exactly, apart from fixed totals. Merging different labels at this point is allowed. The separate zᵢ have not been merged. Correct each known uniform shift of the others. After that, all that remains variable in the added strengths is the separate iJ counts wᵢtᵢ.

Process one i at a time. A cue Wᵢ consisting of every site except i and S gives the opposite input at i. Use `Wᵢ, J?i` to increase iJ by one exactly on the lower side of a threshold. For h=0,…,Lᵢ−1 in **increasing** order, use wᵢ repetitions with translated thresholds

`h + wᵢh + k,    k=0,…,wᵢ−1.`

Before repetition k at this h, an initial rᵢ≤h has current zᵢ=rᵢ+wᵢh+k and responds. For rᵢ>h its value is at least `h+1+wᵢ(h+1)`, so it cannot respond. Reverse each threshold translation. Wᵢ touches all other recipients, including J, in a fixed way. Correct known offsets at the next i before processing it, or cancel them after each block. A fixed correction via Si and iC at the chosen site has no effect on J. The two-site group iJ has occurred exactly wᵢLᵢ times independent of the initial history. The strength on the physical pair also contains the contribution from every Wⱼ for j distinct from i and J. The total gain there before completion is therefore

`wᵢLᵢ + (sum over j other than i,J of wⱼLⱼ)/(m−1).`

At m=3, L_A=L_B=1, w_A=1, w_B=2, AJ gains two in total, including one from the AJ group alone. This corrects the gain description at 783625d. All groups contributing increases now have fixed counts. Singletons need not. Equalise the gains and give the original forced restart.

## Claim and its limits

If correct, on any domain 0≤r_J≤R with all other counts unrestricted this gives the same exact classification for a **single actual response at J** as the [finite threshold restriction](ceilings.md) gives to the outside reader. The proof requires checking the dependence of every added pair, even the pairs unrelated to the final response. The choice of table of answers is fully supplied. Forming the scalar through the varying iJ gains and using it in a designated response are distinct from choosing the table.

No conclusion on a single response at an unbounded destination with other varying counts follows from this construction. It is also not a proof that a fixed response reaches anyone after its next forced replacement. A further effect requires its own intervention.
