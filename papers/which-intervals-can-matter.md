# Which intervals can matter to a later response?

30 December 2026 · [Report](../reports/gaps/README.md) · [Proposed result before trials](../agenda/gaps/intervals.md) · [Comparison for ordinary contacts](what-one-site-can-reveal.md#theorem-3-what-changes-after-an-absolute-edit) · [Replay](../experiments/gaps/README.md)

Suppose the current strengths and pulses have been given. We want to tell whether any allowed common continuation can ever make the labelled pulses of two such fields differ. One must specify **which further intervals and contacts are allowed**. The physical tables can differ while all future pulses agree. The answer can change when future intervals are allowed, even if they only reduce all the strengths in the same proportion.

## The field

There are n ≥ 3 sites and a symmetric table Q of nonnegative strengths with zero diagonal. At each step a low contact prevents a pulse, a high one requires it and an intermediate contact allows site i to pulse just when its input is strictly positive. All read the preceding pulse set simultaneously. With A the previously active neighbours of i, a their number, d=n−1 and S the sum of row i, the input is

`a S / d − sum of Qij for j in A.`

An empty or full set of neighbours gives zero. After a pulse set P with k≥2 members, every distinct pair in P gains 1/(k−1). Otherwise no strength changes. The new P replaces the old one.

In this extension a gap multiplies every strength by the same prescribed c, with 0<c≤1. The old pulses remain available at the next contact. This is a separate assumption about their duration. No site emits or counts anything during the interval. A step clearing all the pulses would be a different operation. An initial difference in pulse sets matters only through the set of sites with positive input at the first ordinary contact.

## The arithmetic of an ordinary contact

For a nonempty proper A use the earlier units

```
L = lcm(1, …, d−1)
u = gcd(aL,d) / L
x = (a S − d sum of Qij for j in A) / u .
```

The sign agrees with the input. The complement of A gives −x with the same u. Every ordinary update shifts this x by an integer, and any signed integer shift of **one chosen x** can be forced with high and low contacts. The [earlier proof](what-one-site-can-reveal.md#theorem-3-what-changes-after-an-absolute-edit) established this for arbitrary starting tables.

To see the step size, a group containing i and k others, b of them in A, adds a−db/k to the numerator. At k=d this is zero. Negatives of contributions are available by forcing all other groups of the same size in turn, since all such groups together add uniformly. A pair outside A with i contributes a. Exchanging a member with a nonmember in a set of k neighbours supplies d/k by subtraction for every k<d. Multiplying by L gives greatest common divisor gcd(aL,d), since the integers L/k have greatest common divisor one. Dividing by u gives all integers. A forced step with A alone afterwards leaves the row of i untouched and lets us test that sign on the next contact.

## Theorem 1. A fixed list of intervals

Prescribe a finite list c₁,…,cₖ in that order. Allow any finite ordinary block, including an empty one, before, between and after these gaps. The list may itself be empty. Compare all labelled pulses, beginning with the first contact after the given states. Write

```
C₀ = 1,  Cⱼ = c₁⋯cⱼ,
H = {z₀/C₀ + z₁/C₁ + … + zₖ/Cₖ  with every zⱼ an integer}.
```

The two fields agree on all such futures exactly when their present sets of sites with positive input agree and, for every i and A with corresponding contrasts x and y,

`x+t > 0   and   y+t > 0   have the same truth value for every t in H.`

**Proof.** While all earlier pulses agree, an ordinary change to this contrast is the same integer in both. Divide the current contrast by Cⱼ after j gaps. A further gap preserves that quotient at the new scale. An ordinary change contributes an integer divided by Cⱼ. Thus the two current contrasts divided by Cⱼ are x+t and y+t with common t in H. The first read was covered by the present positive sets. All later incoming masks agree by induction. Empty and full cues give ties in both.

Conversely, a difference in present positive sets appears on an immediate intermediate contact. Otherwise force the required integer contribution separately in each segment. At the end force A without i and then permit i alone to respond. The final inputs have the signs of x+t and y+t. This proves both directions. No simultaneous control of several rows is required.

For x<y one sign differs if there is a threshold in [x,y). Using the complementary cue too includes the other endpoint. Hence a difference somewhere for either cue is equivalent to H meeting [x,y]. This closed interval rule applies to **unequal** values and the pair of cues together. With one prescribed cue keep the original strict test.

## Theorem 2. Rational factors, repetition and choices

For rational Cⱼ let h be the least common multiple of the numerators of all Cⱼ after reduction. Then H consists of the multiples of 1/h. Indeed, the sum of the groups generated by 1 and by a reduced fraction q/p contains 1/p by the integer combination identity. Applying this to all reciprocals gives the result. The test for each oriented cue is just equality of the ceilings of hx and hy, with both complementary cues included in the collection.

* A gap p/q in lowest terms repeated k times gives h=pᵏ. **Any number of gaps of size 1/q adds no new separating power** to arbitrary ordinary contacts. Durations can still change pulses on a particular prescribed contact sequence.
* If p>1 and any finite number of repetitions is allowed, the attainable thresholds are dense. The same holds for a family of rational lists with unbounded h. If any cumulative factor is irrational, that single list already gives a dense group. Two of sufficiently many fractional parts of multiples of its reciprocal are as close as desired but distinct. Their difference, adjusted by an integer, gives an arbitrarily small positive member. Integer multiples of that member reach any open interval of greater length.
* In the dense case all unequal contrasts can be distinguished somewhere. Equality of the singleton contrasts forces the difference to be constant across each row off the diagonal. Symmetry then makes it one constant across the whole table. A uniform addition indeed has no effect on any input. This still requires checking the current positive sets.

A choice **between** lists gives the union of their threshold sets. Combining thresholds from mutually exclusive lists would allow contact histories outside the comparison. For example, 1/8 and 1/4 on 12 alone, after clearing, cannot be separated by a single 2/3 or by a single 3/4. Neither halves nor thirds enter [1/8,1/4]. The sum of the groups would wrongly include 1/6. Repetition would be another permission again.

## Why the order can matter

Take 1/5 and 2/5 on 12 alone. For the list 3/4 then 2/3, the cumulative factors are 1, 3/4 and 1/2, so h=3. For 2/3 then 3/4 they are 1, 2/3 and 1/2, so h=2. Only thirds enter the interval. [Three common contacts](../reports/gaps/three-contacts.md) suffice in the first case. No common ordinary blocks of any length suffice in the second.

Our [initial example](../agenda/gaps/intervals.md) uses another word. Force 13, clear, wait, force 12 twice, clear, wait again, force 13 and let 1 respond. At the final contact the differences 12 minus 13 are −1/15 and 1/30 with the first list and 1/10 and 1/5 with the second. Two extra 23s before the final 13 allow 3 to respond differently to 1 and change 23 in the first order. The shorter word was found later and separates pulses at 2.

## How long can exposure take?

At three sites start from 0 and 1/2ʳ on 12 after clearing. Zero itself is an accessible threshold. To obtain a long delay use instead two positive values strictly inside the first interval of all earlier grids. For example, for r≥1 choose 1/2ʳ⁺¹ and 1/2ʳ. With repeated 2/3 gaps, h=2ᵏ after k gaps. Neither endpoint nor any intermediate value is available at k<r. At r the upper endpoint is available. The opposite cue exposes the tie. This gives no fixed upper bound on the number of gaps needed. [Finite checks](../experiments/gaps/evidence/available.json) used r from one through eight.

## What this result does not decide

An observer seeing one pulse can be insensitive to other differences. A system producing a specific report about several pulses can discard information present in those pulses. For example, compare the answers at 1 to singleton 2 and singleton 3 in turn, keeping everybody else low and making no changes during that test. They differ exactly when 12 and 13 are unequal. Starting from 1/4 or 1/2 on 12 alone, with ordinary contacts and any number of 3/4 gaps, 12−13 cannot become zero. After k gaps multiply by 4ᵏ to get 3ᵏ times the original difference plus an integer. The report always gives the same answer although a single separating pulse is possible.

[One specified test and a freely positioned exercise](a-chosen-use-after-a-gap.md) distinguishes those questions. The examiner selects the contacts and the times. The field produces responses and changes, with no test for its own future distinguishability.
