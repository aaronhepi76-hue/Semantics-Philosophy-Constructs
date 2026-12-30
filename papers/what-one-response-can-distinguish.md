# Which distinctions of remaining uses can one response make?

30 December 2026 · [Four histories](../reports/reading-a-count/Four.html) · [Research account](../reports/reading-a-count/README.md) · [Prior questions and refutations](../agenda/reading-a-count/scope.md) · [Reproductions](../experiments/reading-a-count/README.md)

## Conditions

This applies to the [shared increases construction](what-the-recipients-retain.md). There are m≥2 recipients, a sender S and a further site C. Let d=m+1 be the number of neighbours at a site. Q is the symmetric table of strengths with zero diagonal and Tᵢ the sum of row i. On a contact the site i is high, intermediate or low. High forces a pulse and low forces silence. At intermediate intensity it fires exactly when the following signed numerator from the set F of its previously active neighbours is strictly positive.

`Nᵢ(F) = |F| Tᵢ − d sum_{j in F} Qᵢⱼ.`

This is d times the contrast called D in [the earlier definition](one-signal-two-uses.md). Some subsequent notes call the numerator itself D. The sign is the same, the magnitude differs. All sites update together. If g≥2 fire, each pair within that group gains 1/(g−1). Increasing all pairs by the same amount changes no N. Given identical previous pulses and a common increase on all pairs, an induction gives identical pulses for any common ordinary continuation.

Use the ordinary preparation and any positive number of complete cycles **up to the cut just before final restoration**. Receipts can be grouped and every cycle can contain any finite ordered list of opportunities. At each recipient the number of further successful opportunities possible without new receipts is rᵢ. We have

`zᵢ = Nᵢ({S}) + 1/m = rᵢ.`

Indeed, in the cycle a receipt adds one to that recipient's total without increasing its connection to S. A complete successful opportunity contributes m to its total and one to its connection to S. That lowers z by one. Failure adds neither. The prescribed preparation, equalising contacts and ordinary restoration give the stated offset at the cut. See the [cycle calculation](what-the-recipients-retain.md) and [actual contacts](../experiments/reading-a-count/evidence/schedule.py). During inserted contacts the zᵢ can be negative and need not count uses.

A finite word is a prescribed list of contacts after this cut. It cannot consult the history, branch on an outcome or introduce a new site. A rule of the counts must give its prescribed bit on **every** permitted history of those counts. A single response means one intermediate site at a fixed position. An outside reading can use any fixed function of the labelled pulse record during the word. The latter is the more generous condition. Preservation means agreement with no insertion on all ordinary future pulses after the usual forced restoration. Effects of changing an earlier history, elapsed physical time, another rule of increase or access to absolute strengths are separate matters.

## Theorem 1. A finite word has a uniform limit

For L≥1, through contact L any such rule even on the outside reading must factor through

`tᵢ = min(rᵢ,B),    B=m(L−1)+1.`

This direction does not require preservation. The same restriction holds on a restricted set of count vectors if every history realising each permitted vector is admitted.

**Proof.** If i fires with h>0 other sites, k of which are in F, the change in Nᵢ(F) is `|F|−dk/h`. Otherwise it is zero. Empty and full sets always tie. All other changes have absolute value at most m. The two special sets at each recipient are S alone and its complement among the neighbours. Their values are rᵢ−1/m and its negative. If two counts agree their values agree. If both counts are at least B their initial absolute values exceed m(L−1).

Other inputs can initially differ, possibly even across histories with equal counts. We need only construct **one pair of histories** on which all other proper nonempty inputs have common signs and magnitudes above m(L−1). Build the two count vectors by receipts without opportunities and pad to equal length by empty cycles. Further cycles with no net change of the counts will be used to arrange those other inputs.

Consider a common block of m² empty cycles and one cycle in which only A receives, with one opportunity used by A. Include the ordinary restoration for each cycle. Write `s=|F|−d[S in F]` and `a=|F|−d[A in F]`, where brackets mean 1 when true and 0 otherwise. At a recipient let j be the number of its other recipient neighbours in F and put `E=d([C in F]−j/(m−1))`. The changes are as follows.

| Row | One empty cycle | Whole block |
| --- | ---: | ---: |
| S | 0 | a |
| C | s | (m²+1)s + ma |
| A | E | (m²+2−m)E |
| Other recipient | E | (m²+1)E |

An empty cycle adds one to each pair involving S and m/(m−1) to each pair of recipients. A receipt with success adds one extra on AS and m on AC. These give the table. The C slope cannot vanish because `|s|≥1` and `|ma|≤m²`. With just m²−1 empty cycles C on A alone would have zero slope. The only proper nonempty zero slopes in the displayed block are precisely the two special sets at each recipient.

Repeat the same block sufficiently often on both sides, then end with a common empty cycle cut before restoration. This fixes the last pulses and all remaining nonzero slopes dominate the two finite starting tables and final adjustment. From that point every possible gain through L−1 contacts preserves those common signs. Any initially equal special inputs receive equal changes as long as pulses agree. Unequal special inputs have the same sign with enough margin. By induction all pulses agree through L. Uniformity on histories forces the prescribed bit to agree. This proves the restriction.

For L≥2 the last threshold is attained. Force SJ for L−1 contacts. Now give J an intermediate contact alone. It sees S and excludes its own pulse. It fires exactly for r_J≥B. Restoration of these fixed pair increases can come later. L here counts only up to the read.

At L=1 every uniform bit on the full product of count vectors is constant. Compare vectors differing only at i, and end the masking construction with a single receipt and success at a different recipient Z. The last pulses are S and Z. Only Z at the recipients sees S alone, and its count is equal. Every other recipient sees S and Z, a nonexceptional proper set. The other rows also have nonzero slopes. Therefore the first pulse set cannot be required to distinguish those counts. Change one coordinate at a time. This last argument requires that the intermediate count vectors be admitted.

**An exact boundary.** At m=2 the [record](../experiments/reading-a-count/evidence/ceiling.json) contains two 28-cycle histories with counts (3,3) and (3,4). Every two-contact word gives identical pulses on this pair. Force S,A,J together then S,J together then test J. At the third contact the inputs are 0 and 1. A limit on a fixed duration says nothing about permanent unavailability. More generally, unrestricted equality of two counts is impossible uniformly in any fixed duration. Compare (B,B) with (B,B+1).

## Theorem 2. Which functions can be supplied

With no bound on word length other than finiteness, each of the following classifications is exact. The positive constructions preserve all ordinary later uses.

1. A single intermediate response of J concerning its own count alone can supply precisely any binary function constant from some count onwards. On a given finite range every assignment is possible.
2. A labelled record interpreted from outside can supply precisely any binary function of a finite coordinatewise truncation of all the counts.
3. For a specified destination J whose own count has a supplied finite bound R, **one actual intermediate response of J** can supply precisely any function of r_J and finite truncations of all other counts. Their actual values and bounds on their original sizes are unnecessary.

Necessity follows from Theorem 1. Here is the construction behind sufficiency.

### One count

Write W for all neighbours of J except S. In the scalar operations z=N_J({S})+1/m stays integral. The two cues S and W give opposite signs and never tie. Forcing SJ subtracts m from z and forcing JC adds one. This permits any common integer translation. Following S by C high and J intermediate adds one on exactly the positive side. Following S by S high and J intermediate subtracts m on that side. Translating the threshold lets these act on any upper part of the ordered possible values.

One can expand a gap by adding units above it. To shrink a gap by one, add m−1 and then subtract m on the positive side. Each affected value remains positive until the last step. Arrange one gap of size one and all others of size m+1. Subtract m above the small gap. Just those two adjacent labels exchange order. This gives every finite permutation. Put requested zeros before ones and translate to the desired boundary. Following S by J alone at intermediate intensity supplies the bit. The isolated response changes no strength. Reorder the labels for any prescribed final integers f(z), translate and set the gaps, merging equal targets only once they no longer require distinct treatment.

The two gains require separate control. Given arbitrary integers e(z), the numbers of SJ and JC increases can be made

`H+e(z),    m(H+e(z))+f(z)−z`

for a common H. If the first procedure uses h(z) SJ gains, prefix it with identity operations contributing one SJ and m JC on a chosen portion of the labels. Above a threshold use m conditional additions and one conditional subtraction. Below or at it use W, performing the subtraction and then the additions on that side. The threshold translations give only fixed extra counts. For each adjacent gap adjust just the difference in e−h across that gap by adding units to one side. What remains is a constant. W occurs a fixed number of times. See the [derivation](../agenda/reading-a-count/levels.md) and [fixed plan generator](../experiments/reading-a-count/evidence/scalar.py).

Choose f(z)=z and e=0. If the rule is constant from R onwards let R represent the entire tail. Keep that representative last. Put ones on the lower side and use W if the tail bit is zero. With the tail bit one use the upper side and S. The representative is never exchanged with any other label. A larger count follows every branch taken by R and remains the same distance from it. Hence the whole tail receives the same answer and gains.

Whenever the multiplicity of every group of size at least two is fixed, force each such group of size g an additional g−2 times per occurrence. Each pair then has a fixed integer total increase. Supply two-site contacts to raise every pair to the largest total. The forced ordinary restart makes the later responses agree. This explains preservation for one count. Repeating preserved threshold readings with forced cues supplies the truncated vector to an outside reader. If one such part is followed by another before restart, its uniform increases do not affect any contrast and the next part begins with a fixed contact.


### Several counts at one site

For each i other than J set tᵢ=min(rᵢ,Lᵢ). Give the tᵢ successive place values wᵢ, starting at one and multiplying by Lᵢ+1. Then u=Σ wᵢtᵢ is unique to the truncated vector of the other recipients and lies in 0,…,M−1, with M the product of their range sizes. Use the finite scalar construction to change r_J to Mr_J. Its SJ increases have a common number and the variable part of its JC increases is (M−1)r_J. Each W at J shifts every other z by one. Correct each fixed shift by forced Si and iC without touching J.

At i take thresholds h=Lᵢ−1,…,0 in descending order. Translate by −h, give S then J high with i intermediate, wᵢ times, and translate back. Each positive response increases the pair iJ, raising both zᵢ and z_J by one. Descending order ensures that an initial count at or below h has not yet been changed by these tests. Hence z_J is Mr_J+u and zᵢ is rᵢ+wᵢtᵢ. Each history has made only its own increases. Now use the scalar procedure at J to supply the desired bit with no net change to its integer. Correct the known offsets elsewhere as before.

Map Mr_J+u to r_J+u with e=0. The variable JC increases cancel those of the expansion. To fix the iJ totals separately, take h from 0 to Lᵢ−1 in increasing order. On repetition k from 0 to wᵢ−1 use the complement at i to add iJ if its current integer is at most `h+wᵢh+k`. This includes exactly the original counts at most h. By induction these have received wᵢh+k increases in all, and the others are at least `h+1+wᵢ(h+1)`. Each two-site group iJ now has wᵢLᵢ occurrences. Other contributions from larger groups are fixed as well. Correct fixed offsets from each complementary cue before processing the next recipient. Complete the gains. The [full calculation](../agenda/reading-a-count/combine.md) includes an example where counting only two-site groups would miss half the increase on AJ.

The construction requires the stated destination bound. It gives no necessity claim for such a bound in the unrestricted multivariate case.

## A different requirement. One missed delivery changes a later pulse

Let r_J be unknown in 0,…,R. In the [earlier construction](preserving-a-later-use.md) at r_J=0 the intact answer is `[r_A=0]`. Withholding one actual A delivery at S at the relevant position gives its opposite even after the two copies have been forced to the same pulse set. The position can depend on the history. A fixed rule blocking all four marked positions has the same effect. The copies must both preserve all ordinary later uses after restart.

First expand r_J to 2mr_J. Correct the two relevant offsets at A on S and at S on A. Perform the opening and four parts of the earlier construction and subtract four at J as before. Let x=[r_A>0], u be the conditional SJ gains there and v the conditional JC gains. The integer at J is

`2mr_J + t,    t=mx+v−mu ∈ {1−m,0,1,m}.`

Intact, t=1−x. Under the effective actual omissions its sign relative to zero gives the opposite bit. The sets for distinct r_J are disjoint. Force a common silence and apply the scalar construction giving `[t>0]` at one J response, restoring the starting integer of that operation and correcting the fixed A offset. The designer needs only the bound to specify the word. An earlier actual response may still reveal and use r_J. At m=2,R=1 the expansion is three repeats of S followed by C high with J intermediate. J's first response already equals r_J and controls the first JC increase.

The remaining complementary AJ gains and one prescribed SJ yield `2mr_J+m(1−u)+v`. These labels again identify r_J,u,v. Use f=r_J and e=−u in the last scalar procedure. The variable SJ gains cancel, as do the JC gains, since the last term is `mH−m−v−(2m−1)r_J`. The other contributions all have fixed totals, so completion works on both copies. See [the five steps](../agenda/reading-a-count/unknown.md). The [large-margin obstruction](../agenda/reading-a-use/large-margins.md) rules out this uniform delayed effect on every unrestricted count vector in a fixed finite word once the pulse sets have met. A distinction maintained continuously by different pulses is outside that obstruction.

## What was actually used?

The [short case](../agenda/reading-a-count/one-each.md) uses no outside combination of responses. A gain on AJ can cause J to respond on the fourth contact. A different gain on SJ then changes which histories give a pulse at the seventh. The latter pulse is isolated and the following contact is forced. Inverting it changes no later state. The same labelled response can therefore be internally made and have no further role in that activity. All the words, the specified binary functions and the comparison of alternate copies belong to the investigator. The [reader](../reports/reading-a-count/Four.html) separates them from the pulses and gains of each field.
