# Where the waits fall

30 December 2026 · [Question](../agenda/return-after-time/question.md) · [Scope](../agenda/return-after-time/scope.md) · [Strict construction](../agenda/return-after-time/strict.md) · [Minimum](../agenda/return-after-time/minimum.md) · [Challenges](../agenda/return-after-time/tests.md)

**Can two preparations produce all the same pulses in contact order and even the same final state, yet leave different effects of a particular earlier delivery?** Yes. Compare what would have happened if the delivery had been withheld on a separate copy of each history. The copies can still differ indefinitely in a fixed activity. The only difference between preparations can be the order of the very same waits. An outside observer with timestamps can of course distinguish the waits.

This is a property of two comparisons of histories. Once the complete intact states agree, no common continuation can reveal to either machine which preparation occurred.

## 1. Four sites and four comparisons

Use the [existing field](which-intervals-can-matter.md). Its state is a symmetric table Q of nonnegative strengths with zero diagonal and the preceding set of pulses. All sites respond simultaneously. High contact forces a pulse and low contact prevents one. At an intermediate contact a site i responds if its signed input from its previously pulsing neighbours J is strictly positive. For four sites write the input in units three times the unnormalised drive.

```text
dᵢ(J) = |J| sumⱼ Qᵢⱼ − 3 sum over j in J of Qᵢⱼ
dᵢ(j) = dᵢ({j})
```

A site excludes itself. A group with m≥2 pulses adds 1/(m−1) to each strength between two of its members. A wait multiplies every strength by the same c with 0<c≤1. No new pulse is produced. The previous pulse set remains available. Each round begins with a forced group, so clearing these pulses at round boundaries alone would give the same readings in the repetition. The exposure tests specify their own beginning. The model supplies no judgement of time.

A letter denotes a high contact, a letter after ? an intermediate one. All others are low. Begin at zero and give

```text
ABC    SC    A    ?S    S?AB
```

S responds to A at contact four. At five S is forced and the previous S pulse can affect A and B. On four copies allow this delivery at both, at A only, at B only or at neither. Denote them AB, A, B and Ø. Remove an omitted delivery **only at that receiver for that response**. Later pulses and changes obey the original rule throughout. AB against A and AB against B address the effects of the original receipt at B and A respectively. A against Ø and B against Ø test each receipt in the absence of the other.

In the first round give the following ten contacts. In every ordinary round afterwards replace the sixth contact AB by SAB. The designer changes that first round to keep the crucial comparisons clear of ties.

```text
Contact    1     2    3     4    5    6    7     8    9    10
First      C    C?B   C    S?A   BC   AB   A    S?B   SAB   AC
Later      C    C?B   C    S?A   BC  SAB   A    S?B   SAB   AC
Read             b          u                    g
```

Retain a fraction cⱼ after round j. Compare schedules with the same contacts on every copy. We ask for equal pulses on the two AB histories through round N, equal complete AB states after retention N, and different continuing effects of the original B receipt at the early B response b. After N use the same repetitions with arbitrary common factors in (0,1]. There is no further intervention on these histories.

## 2. Why the early and late responses differ

At the start of a round put x=d_B(C), z=d_B(A), a=d_A(C). The first-round inputs at the three tests and the resulting triples before the first retention follow from the pair increases.

| Received | At b | At u | At g | x after | z after | a after |
|---|---|---|---|---|---|---|
| AB | 1/2 | 1/2 | −1 | −3/2 | −3/2 | 3/2 |
| A | −1/2 | 1/2 | −3/2 | −1/2 | −2 | 3/2 |
| B | 1/2 | −1/2 | 1/2 | −1/2 | 1 | −1/2 |
| Ø | −1/2 | −1/2 | −3/2 | −1/2 | −2 | −1/2 |

In an ordinary round square brackets denote 1 when true and 0 otherwise. With c the following retention,

```text
b = [x>0]     u = [a>0]     g = [z+b+1/2>0]
(x,z,a) next = c (x−2b+g, z+b+g, a+u).
```

At step two B joining C increases BC by one. That lowers x by two and raises z by one. At eight B joining S increases BS by one, raising x and z by one. The forced BC and first SAB together have added 1/2 to z before that read. Over the entire round the two SAB and forced BC have zero net effect on both B contrasts. Similarly the two SAB and AC have zero net effect on a. A joining S at four adds one to a.

The sign of a never changes. Every u responds to the receipt at A and is independent of the receipt at B. The converse independence need not hold. At the first g, withholding A alone changes silence to a pulse. On the B-only history every ordinary g is positive. On A and Ø all B responses agree. Thus the effect of withholding A at the later B read already depends on whether B received the original delivery.

### First ordinary release

Put Pⱼ=c₁⋯cⱼ. Let R be the first j with Pⱼ<1/3 and K the first with Pⱼ<1/4. Use infinity if the threshold is never crossed. Before the first ordinary g, ordinary b is silent. At the start of round j+1 the two pairs (x,z) on AB and A, each up to its own first release, are

```text
AB   (−3Pⱼ/2, −3Pⱼ/2)
A    (−Pⱼ/2, −2Pⱼ).
```

Hence the first ordinary g occurs in rounds R+1 and K+1 respectively. Equality at the threshold gives silence. At release, g adds one to both negative numbers, each already greater than −1. From the following round z stays positive. The new x is strictly between zero and one. Each further round maps x in (0,1) to c(x−1) in (−1,0) and x in (−1,0) to c(x+1) in (0,1). Thus b alternates forever. It starts pulsing in rounds R+2 or K+2.

The first ordinary release determines the phase under this activity. With the same intact pulses and same product by N, two distinct continuing effects occur exactly when the two K values by N have opposite parity. If neither has crossed by N, the missed copies have the same x and z then, and a common future cannot split their B responses in this repetition. The statement concerns b. Both later g responses can have long since become identical.

## 3. Same intact state, different continuing dependence

Write the entries in order AB, AC, AS, BC, BS, CS. Let D be the unit vector on BC and F the unit vector on BS. The intact table before the first retention is T. From ordinary round j≥2 its increase is Gⱼ.

```text
T = (5/2,3/2,2,5/2,1,1)
E = (1,1,2,1,2,0)
Gⱼ = E + bⱼD − (1−gⱼ)F
Uⱼ = cⱼ⋯c_N
Q after retention N = U₁T + sum from j=2 to N of UⱼGⱼ .
```

Each increase is multiplied once for every subsequent gap including the one after its own round. CS already equals the whole product U₁ since it never receives another increase. The other three vectors are linearly independent. With equal pulses and product the two intact tables therefore agree **if and only if** the following three sums agree, all over j=2 through N.

1. The sum of all Uⱼ.
2. The sum at rounds with b present.
3. The sum at rounds with g absent.

The most recent pulses are AC. The product and the first crossing R determine all intact responses in this repetition. Conversely if all those pulses and products agree, R must agree up to N. The last crossing opportunity at N is settled by the product even if the next round has yet to run.

Consider `p=1/5, q=3/10, s=1/2, t=10/21` and use the two orders

```text
Left    p q s t             Right    q p t s
```

Both intact copies cross at 1. On the missed copies K is 1 on the left and 2 on the right. Both products are 1/70. Both totals are 11/14, both b sums 5/21 and both silent g sums zero. Only the total requires calculation beyond permutation of common factors. Its difference is `st(q−p)+t−s`, here zero. The intact table at entry to round five is

`(23/28,113/140,8/5,89/84,111/70,1/70).`

At this very point x on the two missed copies is 127/420 and −113/420. The signs will remain opposite, changing places every round. Every intermediate test from the start of round one on these four histories is strict. Directly suppressing the preceding original delivery can itself give zero. That intervention is excluded from the strictness claim.

```text
                              Early b             Late g
Intact, either order          10101010 …          01111111 …
Missed, left                  00101010 …          01111111 …
Missed, right                 00010101 …          00111111 …
```

Consequently from round three on, withholding B has no effect at b on the left. On the right it changes every b. It has no further effect at g on either. A still depends on A's original receipt at u throughout. This is one way a use can disappear while another persists.

**The opposite use remains.** At entry to round five replace the next contacts on fresh copies by BC, AB, ?B. The first two contacts add one then subtract two from d_B(A). In both intact histories it starts at 421/420. On the missed copies it starts at 209/210 in the first order and 127/105 in the second. The read therefore gives 1/420 in both intact histories and −1/210 or 22/105 on their respective copies. This time blocking B matters only in the first order. It is the very same pair of comparisons for which the repeated early response depends on receipt only in the second. A particular response can have lost its dependence while ordinary further activity can still expose the effect of that delivery.

### Three ways to weaken the result

* In the [original unmodified repetition](../agenda/returning-use/same-cue.md), with B missed the signed input at g initially ties. The first retention below one after round j changes this input to (1−cⱼ)/2 in the next round. That releases g and b alternates starting at j+2. Any reduction would have done. For example `(1,1/2,1/2,2/3)` and `(1/2,1,2/3,1/2)` give the same intact state and a split using these ties. The strict construction depends on the cumulative amount. Changing contact nine alone still leaves the initial tie.
* At the strict transition set k=9/10, v=30/91 and w=273/880. The orders `p,k,v,w,q` and `q,k,p,v,w` give equal intact states. The missed first ordinary g pulses occur in rounds 2 and 4. The early response b differs between missed copies only at 3. The late response g differs in 2 and 3. The initial extra expectation that b would also differ at 4 failed. Both early pulses are absent then.
* For `p,q,5/9` and `q,p,5/9` the two intact pulse histories agree but the tables differ. On copies, force CS, then S, then give S?C. The two inputs at C are 1/15 and −2/45. In the other direction, [two seven-boundary lists](../experiments/wait-placement/evidence/minima.json) end in equal intact states despite R=3 and 5. Equal final states alone cannot certify the pulses on the way.

### Limits of indefinite persistence

These signs are exact. After release |x next|=c(1−|x|). If every subsequent c lies between m>0 and M<1, after two more updates |x| lies between m(1−M) and M. If unity is allowed, the alternating retentions c=1 then 1/2 repeatedly halve the starting magnitude every two rounds. An indefinite sign distinction need have no uniform margin. The theorem does not assume a particular numerical implementation or establish tolerance to biological noise.

## 4. How many waits?

The following minima are for the specified first round, repetition and comparison, with full reunion and an indefinite split. Count all boundaries including c=1, and separately count actual reductions.

**At least four boundaries.** If a split occurs, both missed crossings have happened by N and R≤N−1. With at most two boundaries the product and total suffix sum already determine every factor. With N=3 and R=1 only round 3 of the two ordinary rounds has b present. Its suffix is fixed separately. With R=2 only round 2 has g silent. Its suffix is fixed separately. The total then gives the other. Equal suffix products recover the same factors by successive division. No split follows.

**At least three actual reductions on a common list.** A single reduction at R makes Uⱼ exactly the product for j≤R and one thereafter. The silent g sum and the remaining sum then attain their opposite extremes. These force all suffix products to agree even if the second list could have more reductions. This uses the intact crossing. Before any crossing the example `(1,1/2,1)` versus `(2/3,1,3/4)` shows why that condition matters.

Suppose both schedules have two reductions. For a then b at i<l the sum of losses 1−Uⱼ over all suffixes is

`b(1−a)i + (1−b)l.`

Dividing by 1−ab gives a strict weighted average of the two indices. The common R must be one of the two. It cannot be first on one list and last on the other because the averages would be on opposite sides of R. If R is last in both, K is also last in both.

Otherwise i=R on both. Put d=l−R. The total suffix sum now fixes (1−b)d. The b-pulse sum fixes (1−b) floor(d/2), since pulses are at R+2, R+4 and so on. Here b in the products denotes the **second retention**. The ratio floor(d/2)/d is one half at all even lengths and strictly increasing below one half over odd lengths. Two odd lengths must agree, and then the two factors agree as well. With even lengths, K can only be at R or at an even distance from it. All possibilities exclude an indefinite split.

These bounds hold simultaneously. Set s=1 and t=10/11 in the four-boundary example. If equal product is required without equal multisets, the larger number of reductions still needs to be at least three. The smaller can be two. For instance

```text
1/5    1     1     3/4
3/10   2/3   3/4   1
```

Both products are 3/20, both totals 9/4, both U₃=3/4. R=1, while K is 1 then 2.

## 5. One rate per unit time

If c=rᵐ for integer durations m≥0 at a common rate 0<r<1, the sums are polynomials in r. Exact reunion of distinct schedules at fixed durations cannot persist over an open interval of rates. Knowing all the multiplicities in the total polynomial gives the ordered suffix durations, since they decrease weakly. With the total duration these give each individual duration. Thus distinct schedules of equal total have different total polynomials. For strictly positive durations, each coefficient of the difference is zero or ±1. The rational root theorem then excludes every rational r in (0,1).

**Even with zero durations a lasting phase split at full reunion is impossible at any rational rate**, assuming common intact pulses. Suppose the missed crossings have occurred. Remove the silent g sum from the total, then subtract twice the b sum. This gives equal alternating sums

`U_(R+1) − U_(R+2) + U_(R+3) − …`

for both schedules. Runs of equal exponents of even length cancel. Each odd run contributes the next alternating sign, starting with plus in descending exponent order. If these two polynomials differ, their highest differing coefficient differs by exactly one in magnitude. After common nonzero coefficients the next nonzero sign is prescribed. The rational root theorem again excludes a rational root in (0,1).

If the polynomials agree, at every exponent cut the two numbers of terms above the cut in the original lists have the same parity. In particular Uⱼ≤4P_N is equivalent to P_(j−1)≥1/4. Among j=R+1 through N the number satisfying this is K−R, including ties. Hence K has the same parity on both schedules. The argument does not forbid equal intact tables alone, or a temporary difference. It concerns one common rational rate raised to integer powers. It places no such restriction on independent rational **factors**.

At r=1/2, for instance, the schedules `(3,0,0,0,0,1,1,0,0,0)` and `(3,1,0,0,0,0,0,0,1,0)` yield exact reunion. The three sums are 19/4, 2 and zero. Both R and K equal 1.

**An exact non-rational example.** Let r be the unique positive root of

`f(r) = r²⁵ + r²⁴ + r²³ + r²² − 1.`

The polynomial increases through zero between 471/500 and 943/1000. Take the durations `(24,20,1,2)` and `(20,24,2,1)`. In the same four-boundary construction p=r²⁴, q=r²⁰, s=r, t=r². The total-sum difference is r(1−r)f(r). The product and the b sum already agree. The bounds on the root put p below 1/4, q strictly between 1/4 and 1/3, and pq below 1/4. Thus R agrees and K differs by one. The same rate and total duration work at the three-reduction minimum with `(25,21,0,1)` and `(21,25,1,0)`. Now the difference is (1−r)f(r). The [exact calculation](../experiments/wait-placement/evidence/clock.py) divides all six table differences by the same polynomial.

An exponential decrease over arbitrary real waits can realise any positive factors at most one and equal products represent equal total time under a common rate. The integer case tests an additional restriction. The gap law itself is supplied. Dividing every table through by the accumulated retention yields the same signs if later increases are scaled up reciprocally instead. Observing the pulses alone cannot resolve that alternative.

## 6. Can unequal present states be indistinguishable?

Keep p=1/5, q=3/10 and s=1/2. Vary t in (0,1] in both orders of section 3. Write t₀=10/21. The crossing indices remain fixed. At entry to round five AC is still the most recent group. At this point the two intact tables differ by `(21/20)(t−t₀)E`. What can the two machines still distinguish under a common continuation?

For every further ordinary sequence **without another gap**, all labelled pulses coincide exactly on the following two open intervals.

```text
50/109 < t < 100/211         or          200/421 < t < 100/193
```

Only t₀ gives equal tables. This is an exact statement about every continuation allowed here, including contacts very different from the repeated block.

### Finite proof covering an infinite set of continuations

1. On four sites, every ordinary update changes a singleton signed number by a multiple of 1/2. A neighbour pair gives its complementary singleton with opposite sign. All or none give zero. While pulses agree the updates coincide.
2. For a common previous set, having both values in the same open half-unit interval or both on the same half-unit boundary is sufficient for all later signs to agree. Conversely any chosen singleton number can be moved by +1 with a forced pair of the recipient and a different neighbour. It can be moved by −1/2 with a forced triple of the recipient, the named neighbour and a third site. All half-unit shifts can therefore be made. Force the singleton or its complement without the recipient, so the recipient's row does not change, and test it next. Distinct classes can always be exposed. This is the four-site form of the [general interval result](which-intervals-can-matter.md).
3. The table after four rounds is `(3t/100)T + (t/2)D + hE`, where h=33t/20 on the left and h=1/2+3t/5 on the right. The twelve singleton contrasts follow. In each row divide the indicated expression by 200. The first letter gives the recipient.

```text
          Left              Right
SA       −672t             −200−252t
SB       −654t             −200−234t
SC       1326t              400+486t
AS       −660t             −200−240t
AB        321t              100+111t
AC        339t              100+129t
BS       −542t             −200−122t
BA        421t              100+211t
BC        121t              100−89t
CS        772t              200+352t
CA       −227t             −100−17t
CB       −545t             −100−335t
```

4. Insert zero, one, and every t in (0,1] where either expression in a row is a multiple of 100. There are 83 distinct cuts including zero. On each of the 82 open cells both half-unit classes in each row are constant. Test the midpoint using exact fractions, and test all 82 included cuts separately. The two intervals above pass. No boundary passes. The [partition calculation](../experiments/wait-placement/evidence/exposure.py) regenerates the lines from the original machine, checks them against its actual states on the partition, and computes each comparison.

The following ordinary contacts expose the four boundaries. At the final read the two signed numbers need only differ on positivity. Always start on a fresh copy.

| t | Contacts | Left | Right |
|---|---|---|---|
| 50/109 | SA, SA, SAB, AC, ?S | 0 | 4/109 |
| 100/211 | SAB, SAB, SC, ?B | 1/422 | 0 |
| 200/421 | SAB, SAB, A, ?B | 0 | 1/842 |
| 100/193 | CS, AB, ?C | 0 | 17/193 |

The interval about t₀ extends by 10/8841 downward and 170/4053 upward. Our original perturbations of ±1/10000 lie well inside. At the positive perturbation a new common retention of 394/395 followed by SAB, SAB, A, ?B gives 441677/8295000000 and −427093/8295000000. A shorter exposure is possible.

## 7. Who supplies the distinguishing activity?

These continuations are fixed from outside. Count contacts and waits separately. The device has no way of selecting its own future. The two minima answer different questions.

### Choose an activity for a given pair

For **every** t≠t₀ two contacts suffice with a suitable common retention. At entry the S-on-C numbers are X=663t/100 and Y=2+243t/100. Retain

`min(1, 4/(X+Y))`

and force SC, then ?S. The first contact subtracts two from the scaled numbers. If the factor is below one they fall strictly on opposite sides of two before subtraction since X≠Y. If capped at one, Y>2 and X+Y≤4 give the same separation. One contact cannot suffice. With AC as previous group the initial signs in A,B,C,S order are +,+,−,+ in both preparations for every allowed t. Any positive scaling preserves these signs.

### Choose one activity for the whole family

One fixed wait and three contacts work for **all** t≠t₀ with no adjustment to t.

```text
BC       retain 420/719       SAB       ?B
```

At entry x=d_B(C) equals 121t/200 or (100−89t)/200. The two lines meet at x₀=121/420 when t=t₀. BC subtracts two. The gap scales the difference. SAB adds one and leaves B with the two neighbours complementary to C. Thus the last response reads

`−1−(420/719)(x−2) = (420/719)(x₀−x).`

The two slopes have opposite signs, so the last pulses differ throughout the punctured family. At t₀ both final inputs are zero. There is no difference of intact states to recover. Changing the retention to c moves the crossing value to 2−1/c. For any c≠420/719 there is an interval about t₀ where this activity gives equal pulses. This is a precise limitation on the construction.

**Why two fixed contacts fail.** Consider any one fixed continuation of length two, allowing arbitrarily many fixed positive retentions. Combine those before the first contact into a single factor c. Any subsequent wait before the second contact preserves the sign. The first pulse set is fixed across both preparations and every t. Force that same set and the result is unchanged. At the second response each nonconstant signed input is, up to positive rescaling and complement, a row of the table multiplied by c and shifted by a common amount. For signs to differ arbitrarily near t₀ it must vanish there and the slopes must have opposite signs. Same-sign slopes stay on the same side even at a shared crossing.

Only BC has opposite slopes. A second response testing it or its complement needs the preceding group C, BC, AS or SAB. The respective shifts to c x₀ are 0, −2, 0 and 1. None can make it zero. Each fixed two-contact sequence therefore fails on a neighbourhood of t₀, as does any finite collection of them. This still permits a different wait for each pair.

**Why that wait in that position?** Consider three contacts and exactly one wait. Work on one side sufficiently near t₀ so the first two pulse sets are constant and shared, as just proved. If the gap is before both shifts, the positive c x₀ below 1/2 cannot be cancelled by half-unit shifts. A final gap only scales. With the gap between shifts the first change to x can be −2, −1/2, 0 or 1. The last change must be 0, −2 or 1 to leave the necessary cue. Only the choice −2 then 1 permits `c(x₀−2)+1=0` with 0<c≤1. This forces the pulse groups BC, SAB and the factor 420/719. The contacts need only produce those groups. The proof does not require that every one of their pulses be forced high.

### The other interval

Even on the interval (50/109,100/211), which is separated from t₀, one fixed two-contact exposure cannot suffice. Use t=23/50 and 473/1000. For each of the sixteen first pulse sets, test all sites at the second step. This includes every possible witness because a forced site would agree. Each signed number is affine in the first retention. Check the zeros in (0,1] and one point per intervening open interval. The [eighty resulting group and factor cases](../experiments/wait-placement/evidence/exposure.json) include twelve separating the first t and twelve separating the second. None separates both.

Two fixed tests on fresh copies do suffice there. First retain 1000/1279 on one pair of copies and 500/643 on the other. Then give ABC and finally ?B on both pairs. The response uses `−(1+c d_B(S))`. The first test separates up to and including 1279/2710. The second separates above 143/305. These ranges overlap across the middle and cover the interval.

## 8. Two additional results from the comparisons

### Rational time units without a lasting split

The [enumeration](../experiments/wait-placement/evidence/clock.json) suggested sharper questions. If the intact schedules are distinct, have common intact pulses and reunite, how many boundaries can suffice at **any** one fixed rational rate? Here the rates may be chosen to exhibit a minimum. We now allow a temporary difference or none at all on the missed copy.

Take r=a/b in lowest terms. A nonzero difference of two equal-length sums of powers, vanishing at r, has total positive coefficient mass at least b+1. Orient it with positive leading coefficient. The leading coefficient is divisible by b. If it were the only positive term, the negative coefficients would have the same mass but lie at smaller exponents, so would outweigh it at r.

Use the silent g part of the suffix sum, j from 2 through R, stopping at N if no crossing. Use the remaining suffixes separately. Both parts are equal between the schedules by section 3. For the **remaining** part the alternating-polynomial result in section 5 shows equal multiplicities modulo two at each exponent. A nonzero difference there must therefore have at least 2(b+1)≥6 positive terms counted with multiplicity. Since this part begins no earlier than j=2, any such difference takes at least seven boundaries. If the two missed crossings differ, this part must differ, by the same count at Uⱼ≤4P_N.

For a nonzero difference restricted to the **first** part, b≥4 already requires at least five positions in addition to the first boundary. At rates 1/2 and 1/3 the preceding accumulated duration before each such position is at most one since the intact threshold has not been crossed. Thus only two consecutive suffix exponents are possible. Two equal-length sums at these exponents cannot differ in multiplicity while giving the same value. At 2/3 there are at most three consecutive possibilities. After shifting exponents the difference has degree at most two and vanishes at 1 and 2/3. It must be an integer multiple of `3r²−5r+2`, requiring at least five positions. If neither part differs, the two ordered lists of suffixes and the product determine identical schedules.

Thus six boundaries are necessary even without a difference in missed crossing, and seven with one. Both are attained by permutations. At rate 2/3 use `(0,0,0,2,0,1)` and `(1,0,0,0,0,2)`. Both have R=6 and neither K yet. At 1/2 use `(2,0,0,0,3,0,1)` and `(3,0,1,0,0,0,2)`. Both have R=1 and their K values are 5 and 1. This second example uses ties. It gives a temporary difference only.

### Applying the calculation beyond four sites

For an arbitrary **fixed finite** contact sequence of this type, freeze a proposed complete pulse sequence on each history. Given these pulses every pair increase is fixed, including any dependence on group size. Suppose a common retention follows each block. Allow a factor of one. The final table is a fixed linear combination of the suffix retentions. To check a proposed intermediate pulse in block j, multiply the signed input by the positive product of the factors from j through the end. Each earlier contribution then has its final suffix coefficient. Increases earlier in the current block carry the coefficient Uⱼ. The first table carries U₁. The set of incoming pulses is fixed by the proposed sequence. Consequently each pulse condition is a linear inequality in those same coefficients, strict for a pulse, weak for silence.

Conversely any solution satisfying `0<U₁≤…≤U_N≤1` determines actual retentions by successive ratios, setting U_(N+1)=1. Induction over contacts recovers the proposed pulses. Several controlled copies can share the same variables. Requiring equal final tables adds linear equalities and comparing complete states also requires the same last pulses. With free positive factors, the existence of a particular finite response sequence with these properties is thus a question about linear inequalities. Prescribing a permutation of the same **factors** or a common rate with integer waits is an additional restriction. Searching all response sequences can still be large. The indefinite result needed a separate invariant for the chosen activity.

This reduces one part of the examiner's problem. It gives the machine no extra operations. A pulse, an available difference, and the historical effect of withholding a pulse are three different claims.
