# How one site can affect another without changing any subsequent ordinary response

30 December 2026 · Hand conjecture and proof before new trials. [The terms](scope.md) · [The stronger preservation condition](no-change.md)

Let X, A and B be sites in an ordinary field with n≥3. A is the site receiving a cue from X. B is any other designated site, including X itself. X and B both differ from A. There is no new memory or comparison device in the field. Use d=n−1 and write

`a = T_A − d Q_AX,     y = T_B − d Q_BA.`

A would respond to X alone exactly when a>0. We want this distinction, x=1 for positive and x=0 otherwise, to affect B automatically. The contact sequence is to be the same for every allowed past. No inspection of the strengths, elapsed cycle count, or intermediate result is permitted when arranging the sequence. The investigator knows which site is which and supplies fixed high, low or intermediate contacts. This is a possibility result about such a sequence, not an account of how it could be invented.

## Claim

Starting at any reachable state from blank, a finite insertion depending only on n and the three sites satisfies the following.

1. The pulses of B at four specified positions are sufficient to distinguish x. A local withholding of one actual pulse of A at B changes at least one of those B pulses on each history. The affected position can depend on the history. All four tests can be made separately on diagnostic copies.
2. At the end every pair has received exactly the same total addition. A common forced contact then replaces the old pulses. If the original continuation begins with such a forced contact, no further ordinary pulse differs from the history with no insertion. This covers the restoration contacts in the [complete cycles](../../papers/what-the-recipients-retain.md). With no specified next contact, equalise the last pulse set separately on both copies before comparing.
3. For the positive complete cycles, at the point before restoration, take X=S. Then a=r−1/m. The x bit tells whether a use remains. The construction also extends to any fixed finite list of thresholds on r.

The result concerns a code in B's responses over time and a real effect on at least one of them. It does not say B combines the four positions into a single judgement. All four reads occur **during** the insertion. After the final replacement its presence is undetectable from subsequent pulses. The absolute strengths have increased.

## How to supply the opposite test

If the previous pulses are all the sites except A and X, the signed input at A is −a, because summing over all of A's neighbours gives zero. Write V for that set of n−2 sites, W for all sites except A and U for all sites. Forcing V touches neither A nor X. Forcing X alone touches no pair. If a can never tie, testing A on X and testing it on V produce complementary pulses.

To include ties in the general case, put L=lcm(1,…,d) and g=d/L. In the ordinary field every row total is integral, and each strength is an integer multiple of 1/L. Thus a is a multiple of g. A fixed change of −g converts the test on V to

`−(a−g)>0    exactly when a≤0.`

We can produce this change and its inverse with fixed groups. A pair consisting of A and any site other than X adds one to a. A group consisting of A and k others including X adds 1−d/k, for k=1,…,d. The greatest common divisor of these numbers multiplied by L is d. Indeed adjoining L makes this the gcd of L and all dL/k, with gcd of all L/k equal to one. Signed integer combinations therefore yield ±g. They can use nonnegative multiplicities. For a negative coefficient on a change 1−d/k with k<d, add k copies of that change and d−k positive units as often as needed. Their sum is zero. To cure a remaining negative coefficient on the positive unit use the same zero sum with k=1. A zero change need not be included. None of these groups depends on the state. Write F₋ and F₊ for chosen shifts down and up. For the complete-cycle sign, no tie occurs and both can be empty.

## A sequence independent of the signs

`H?A` means force H high, give A an intermediate contact and all others low. `?B` gives B intermediate alone. Commas mark successive contacts. Choose J distinct from A and B. A forced BJ pair increases y by one and leaves a unchanged. It is available even for n=3. The inserted shifts cover only the changes specified in the table. W and U will each fire once in the first two rows.

| Part | Ordinary contacts in order | Role of the final lone B opportunity |
| --- | --- | --- |
| I | X, W?A, ?B | On x=1 all sites fired at the middle step. On x=0 all except A fired. |
| II | F₋, some BJ, V, W?A, ?B | A now responds exactly on x=0. |
| III | some BJ, V, ?A, ?B | This is the same opposite test with A alone. |
| IV | F₊, some BJ, X, ?A, ?B | A now responds alone exactly on x=1. |

Forcing V raises y by one if B is in V and the group has at least two sites. Otherwise its effect on y is zero. Include enough copies of BJ to make the following shifts all strictly positive.

* c is the total change to y from F₋, BJ and V in II, excluding the conditional and the final read.
* e is the change to y from BJ and V in III.
* f is the change to y from F₊ and BJ in IV.

Each of c, e and f can be made at least one. These shifts are calculated from the contact list alone. In I and II an active A joins everyone, making the change uniform. A quiet A leaves W acting without it. This increases y by one while leaving a unchanged. Each of these two groups occurs exactly once. In III and IV all conditional changes have at most one active site. The only shifts of a have been F₋ and F₊.

Put w=y+1+c. If all sites have just fired, the next B read is silent by a tie. If all except A fired, B's previous input is minus its current single-A numerator. If only A fired, it is that numerator itself. The four B responses therefore satisfy

| Read | Condition for B to fire |
| --- | --- |
| I | x=0 and y+1<0 |
| II | x=1 and w<0 |
| III | x=0 and w+e>0 |
| IV | x=1 and w+e+f>0 |

On x=1 at least one of II and IV fires, and neither I nor III fires. On x=0 at least one of I and III fires, and neither II nor IV fires. To check the second statement, if y+1≥0 then w+e>0. This distinguishes the two answers even at y+1=0 or w=0. The four positions may show more than one pulse. Only the interpreter groups their times.

## Did A's own pulse make a difference?

On x=1, if IV fires, withholding the signal of A there silences B. If IV is quiet, then w+e+f≤0, so y<0. Withhold A locally at read I. All sites had fired together. The input at B changes from zero to −y>0. B fires. On x=0, if III fires, withhold A there. Otherwise w+e≤0, so w<0. Withhold A at read II. B's input changes from zero to −w>0 and B fires. In each case an actual transmission was tested. No connection changes at these B reads, since B alone has the opportunity. The next forced contact removes any effect of its altered pulse. In the last position use the beginning of the fixed completion.

A positive B pulse can thus require an **absence** in one part while an A pulse demonstrably suppressed B in another. The mere presence of a correct indicator at another time would not establish this actual effect.

## Removing all later effects on ordinary pulses

The groups that changed strengths have a known multiset independent of the history. Each fixed group is counted as many times as used. In addition count W once and U once. For each such occurrence of a group of size h≥2 append h−2 copies of that group, forcing it high with the others low. The original and the new copies now give one unit on every included pair. Count the resulting integer totals for each unordered pair and let M be the greatest. Force each pair as many times as needed to reach M. All of these contacts are known in advance. There is at least one completion contact since U has at least three members.

All pairs have gained M. The gain cancels from every ordinary input on a common preceding pulse set. Subsequent response and gain histories therefore agree by induction, even for contacts outside the family of complete cycles. A forced common next step is needed when comparing against the original prefix, whose last pulses might differ. An absolute read of a strength, or a different rule with a saturation limit, need not give agreement.

For r≥j at the cycle cut, first shift a by −(j−1) using ordinary groups. Use the same construction. Include in the final equalisation the groups used for this initial shift. The new test is strict since r is an integer and 0<1/m<1. The resulting B responses make the threshold available. Concatenating fully compensated tests for j=1,…,p gives the capped count at designated response times. The next test starts with a fixed contact, so the previous pulse never contaminates it. The originally supplied timing and positions of those tests are substantial provisions. There is no running external account of the past in the construction.
