# When can missing one change protect the next use?

Computational Semantics and Fable Inquiry · 30 December 2026

[Account in words](../reports/automatic-suppression/earlier-loss.md) · [Schedule and notation](../reports/automatic-suppression/destination.md) · [Record](../experiments/automatic-suppression/evidence/loss_paths.json) · [Predictions and the erroneous first table entry](../agenda/automatic-suppression/second-loss.md)

## Claim and conditions

Start with the C preparation. Give k original K exercises, the three prelude contacts, then repeat the following block. All unmentioned sites receive low contacts. Juxtaposition denotes a simultaneous group, not a number.

| Step | High | Intermediate |
| ---: | --- | --- |
| 1 | 13 | |
| 2 | 58 | 2o |
| 3 | | 4j |
| 4 | 134h | |
| 5 | 6 | j |
| 6 | 456 | |
| 7 and 8 | 235678j | |

A high contact always gives a pulse. On an intermediate contact the signed sum over other sites active at the preceding step must be strictly positive. The contribution from site i is the recipient's mean connection strength over its twelve neighbours minus its strength to i. Every group of size at least two adds 1/(size−1) on each internal pair. The change follows the decision. Exact strengths can grow without bound.

Allow the examiner to withhold only the new increase at step 3 between 4 and j. Either remove it before the read at step 5, remove it immediately after that read and its changes, or leave it alone. Pulses remain. If there is no such increase nothing is removed. All other changes stand.

**Proposition.** At a complete boundary the ability to respond at j on step 3 through every finite continuation of these omissions has a precise criterion. Among reachable histories this protection occurs exactly when k=0 and the very first increase was removed before step 5. In that case the original column comparison remains available on fresh copies throughout subsequent blocks. The theorem concerns the future responses. It gives no guarantee that an increment deliberately omitted has nevertheless been stored.

## Two numbers derived from the physical state

After t complete blocks, let r be the count of retained step 3 increases and m the count of step 5 increases. Both exclude the prelude. They are read back from the strengths as

`r = Q(4,j)−5−k,       m = Q(6,j)−6−t/3.`

At step 2 the two optional pulses both occur. The signed input at 2 multiplied by twelve is 32/5+2k+2t. The step 2 increase adds two units on this scale and the two large groups cancel out on picture 13. At o the corresponding input is 4+2(k+t). These sums close the induction on step 2.

At 4 the starting total is 49+k. Its relevant strengths to 2,5,8,o start at 56/15, 56/15+1, 56/15, 0. At the boundary the total has gained 2t+r. Of those incoming strengths only the one to 5 has increased, by t/2. Hence the input on 258o is strictly positive. The two preceding steps change none of these quantities. Site 4 responds each time.

Define

`a = k+r+m−t,       b = 1+t−2(k+r)+m.`

At j the row total is T=46+k+r+m+2t. The strengths to 2,5,8 are each 5+t/3. The strength to o is zero. Twelve times a contribution from any one of 2,5,8 is q=T−60−4t=a−t−14. Thus the input on 258o multiplied by twelve is

`T+3q = 4(a+1).`

A step 3 pulse at j occurs exactly when a≥0. Let e be the new increase visible at the step 5 read and p the one retained afterwards. Then 0≤p≤e≤[a≥0]. The group 134h has initial strength 15 to j, plus k+r+e from step 3 changes and t/3 from the two large groups using 3. Thus twelve times the step 5 input is

`4(T+e) − 12(15+k+r+e+t/3) = 4(b−2e).`

Let g=[b>2e]. Step 5 adds g between 6 and j. The full update at boundaries is therefore

`a′ = a+p+g−1,       b′ = b+1−2p+g.`

The field has only its pulses and strengths. The two numbers are an exact description of these particular consequences. No counter of omissions or of elapsed blocks need be supplied to the field.

## Proof of protection

If a<0 then p=e=0 and a′≤a. No allowed future can restore this scheduled response. If a≥0 and b≥3 then g=1 whatever happens at step 3. Hence a′≥a, b′≥b. This proves sufficiency.

If a≥0 and b≤2, choose intact blocks. While these continue, a stays fixed and b falls by one each block. Once b≤2−a, choose a+1 late omissions. Before each of these step 5 reads e=1 and b≤2. Thus g=p=0. Each omission reduces a by one and raises b by one. At the end a=−1. This proves necessity.

Initially a=k and b=1−2k. Until the first g=1 we have m=0 so b=1−t−2a. While a≥0, the only chance to obtain g=1 is a=t=0 and e=0. This requires k=0 and the first early omission. It gives a′=0,b′=3. The intact case gives (0,0) at k=0, the late case (−1,2). Once a<0 the first part of the proof applies. This establishes the claimed unique route into protection under the stated controls.

In the protected class m=t and a=r. Each subsequent boundary has q=r−t−14≤−14. A step 3 or 5 increase adds one to q and four to T+3q. Each of steps 7 and 8 removes one from q and two from T+3q. Even with a late removal at step 5 there is always one net increase during the two opportunities. Hence q stays negative and T+3q stays positive, including intermediate positions. This suffices for j to follow both offered values of o regardless of 2. At o only step 2 changes the row. After s such changes the step 2 probe of a picture with one dot in each outside column gives 4+2s in twelfths. Any picture using the middle column gives −2s. Thus o continues to give the original comparison.

For the further increase, if o fires then 4 sees at least 58o. Before a probe, its drive on 58o multiplied by twelve starts at 3×49−12(112/15+1)>45. The contributions of 4 on 134h and 456 together do not lower it, nor do earlier 4j increases. The order puts any compensating increase first. Adding 2 is favourable before the probe. The probe picture itself can cost at most nine in the same units, even when it includes 4. Thus 4 responds on every positive probe. On a negative probe j is silent. The connection would therefore receive an ordinary increase exactly on the positives.

## A second consequence after failure

Leave n≥1 blocks intact at k=0, then remove one increase late, then do nothing further. At t≥n+1, r=n. The first possible extra increase beside 6 occurs in block 2n+1. Hence m=max(0,t−2n). The scheduled response to 13 is absent. On a new picture 37 or 67, the step 2 input at 2 multiplied by sixty is 32−10t. For t≥4 this leaves 58o. Twelve times j's input is now

`T+2q = 18+3n−2t+3 max(0,t−2n).`

It is smallest at 2n if that age is in range. For t≥max(4,n+1), silence occurs precisely for n≥18 and ceil((18+3n)/2)≤t≤3n−18. In particular for n=18 the single tie occurs at 36. For n=30 the interval is 54 through 72. A fresh 37 or 67 works again at 73. No extra pulse has restored the scheduled 13.

For completeness, when n=1 the probes at t=2 and 3 already give silence, as does t=3 for n=2. Site 2 is still active. The input is therefore 258o and ties at zero. The preceding late-gap formula begins only once 2 is absent.

## Why identical changes cannot do the same job with the same count

Return to the three preparations A, B, C and H at the beginning of each block. Keep the same first three steps and their scheduled outcomes. Consider a fixed repeated list of **identical additional increases at j** every block across these preparations, with N joint participations and V equal to twelve times the total added to its three strengths to 2,5,8. Do not count the step 3 change in N. Require correct transfer for either offered value of o, including when 2 is present. The condition must continue to hold once it returns, for every earlier k.

* In B the 258o total starts at 4 in twelfths. The increase per block is at most 4N−V, since any addition to the connection with o also subtracts from the sum. Hence V≤4N.
* In C the 258 total starts at 3k−42. Its increase is 3N+3−V. To bring it to zero or below for arbitrarily large k requires V>3N+3. Hence N≥4.
* Requiring this by block k for **all** k forces 3N+6−V≤0 by evaluating the total at t=k. Thus N≥6.

The [four and six constructions](../agenda/automatic-suppression/replacement.md) meet the respective bounds. In the four case, at a boundary the dangerous sums in C, with no o, are −42+3k−t and −28+2k−2t. The first peaks six higher within the block. The complete o comparison returns at t=k. Thus the corresponding thresholds are max(k,3k−42) and max(k,3k−36). In the six case q in C is k−14−t even at the boundary, rising by at most three inside, while in B the 258o sum remains at least four. In both cases o and the scheduled 2 are unaffected by the fixed additions on these tests. See [the correction and intermediate cases](../agenda/automatic-suppression/correction.md).

The conditional construction at the start of this paper leaves this class. With no omissions the step 5 pulse occurs in A and B and stays absent in C. At the boundary T and q are 46+3t and −14−t in A and B, 46+k+3t and k−14−t in C. At t≥k the 258o totals are positive and q remains negative through the block. The construction uses additional opportunities with different consequences across preparations. This is the difference that the identical-addition proof requires.

[Experiments and qualifications](../experiments/automatic-suppression/README.md) · [Two positive routes](when-two-signals-arrive.md)
