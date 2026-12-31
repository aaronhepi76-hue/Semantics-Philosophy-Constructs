# A direction relative to another step

31 December 2026 · A field with symmetric connections · [Earlier question](../agenda/movement-field/question.md) · [Checks and records](../experiments/movement-field/README.md)

## The difference to be explained

A response can depend on which picture comes first and still vary arbitrarily across the picture. A stronger demand is that one operation should distinguish the relation of two displacements **wherever** they occur. A separate issue is how to assign observations to enduring individuals. No assignment of an individual is inferred here.

Take an unoriented cycle of n≥5 visual positions. Four different places a,b,c,d light up one at a time. Require a,b to be adjacent and c,d to be adjacent. The investigator knows that these are two steps. Numbering the ring in either orientation, say that the steps agree if \(b-a=d-c\) modulo n. Simultaneously reversing the numbering preserves the answer. Reversing one step alone interchanges the two cases. A pair of positions changing from one illumination to another can meet this test without any physical object travelling between them.

A state consists of a set of active sites and a symmetric table Q of nonnegative strengths. A helper is another site whose place in the layout stays fixed under all rotations and reflections of the visual positions. At a contact, a site receiving high intensity fires, at low it stays quiet. With intermediate intensity it fires exactly if

\[
\sum_{j\in P,\ j\ne i}(\mu_i-Q_{ij})>0,
\qquad \mu_i=\frac{1}{D}\sum_{j\ne i}Q_{ij}.
\]

Here P is the preceding pulse set and D counts all other sites, including the helpers. If k≥2 sites now fire, all their mutual links increase by \(1/(k-1)\). Each such row gains one. Other links stay fixed. All calculations are simultaneous. [Original rule](what-one-site-can-reveal.md)

## A reflection and a continuation

In a rotation-invariant preparation the visual table depends only on displacement. Symmetry of Q makes the two opposite displacements have the same strength. A visual pulse set invariant under all rotations is empty or full, and all the links from one helper to the visual positions have a common strength. Reflection therefore preserves that preparation. The update commutes with relabelling. Reflect a single step and all its contacts, then continue symmetrically. Every fixed helper must give the same pulse in both histories. An examiner with labels on the inputs can have greater access.

Stop after the first step. Include all available past influences in the state. Two first steps of opposite direction **must** give different states whenever they admit a common second step. Otherwise the common continuation would have to give two different results starting from the same state. At n≥7 deleting the endpoints of two edges leaves at least three sites in at most two paths. One path still contains an edge. Thus every oppositely directed pair must be distinguished by the complete state at that time. The second step breaks a symmetry of the earlier comparison. Even if a fixed helper's first response could never give the sign, some difference must already be available.

The precise restriction is on the cut. It does not demand the same distinctions after both steps have been used.

### Minimum number of states as information

Suppose the state at this cut transforms with the input under rotations and reflections. Take the first step 0→1. Let r be the smallest positive rotation preserving its state, with r=n if only a full turn does. Then r divides n. A rotation-invariant state would also be reflection-invariant, contradicting the opposite pair 0→1 and 1→0 with common suffix 2→3. Thus r>1. If no reflection fixes the state the orbit has size 2r. If a reflection fixes it the size is r and the state identifies 0→1 with all first steps \(j\to j-1\) for one residue class of j modulo r.

For n≥7 no such class is possible. Write p for the smallest prime divisor of n. The minimum as an abstract encoding is **2p**, which is 2n at prime sizes and just four at every even size from eight onwards. To see that the bound can be met, mark every position congruent to a modulo p and mark the unordered edges from each of these sites in the first step's direction. The two kinds of marks together specify a sign relative to any numbering. Either collection alone occurs with both signs. These marks can be written abstractly as a pulse set and symmetric link entries. This argument grants an encoder and a reader. It does not make the field perform either operation.

At n=5, the only j for which 0→1 and \(j\to j-1\) have no common suffix are 3 and 4. At n=6 only 4 works. In either case a mixed orbit requires r=n. There is a matching construction using one position as a mark. Put it just beyond b in the direction from a to b. In the numbering a=0,b=1, the remaining sites 2 through n−1 have strictly increasing distance from site 2. At seven positions this fails. Both 0→1 and 4→3 mark 2, yet 5→6 requires different results. At five, the single mark gives the minimum of five states. At six, the even-site construction above uses four states, fewer than one movable mark would require.

[Independent checks of the cuts and markings](../experiments/movement-field/evidence/cut.json) include all offsets and all legal common suffixes through n=12. At no point is the number of possible states used as a goal for the field.

## What four accompanied flashes can convey

Consider a narrower experiment with no intermediate contacts before clearing after the fourth picture. Each lit position fires with a fixed group of helpers for its time. Each companion group writes its indicator divided by its size into that visual row. An empty group writes nothing. Helper-to-helper increments are independent of position. Hence the available distinction after clearing depends exactly on which nonempty group, if any, accompanied each place.

Every position must leave a mark. Compare 0134 with 2134, 1234 with 1034, 0123 with 0143, or 0134 with 0132. Each pair reverses the required result by changing just one position. Further, the two ends of each step need different companion groups, or reversing that step would preserve all the marks.

These requirements also suffice **as information**. The four marked places, with the adjacencies inherited from the ring, form a union of paths. Since n≥5, at least one site is absent. There is a unique matching into two edges. An endpoint of a path must use its only neighbour, after which the same argument applies to the remaining sites. If the two marked edges have different unordered pairs of companion types, each occupies a determined time slot and its roles determine its orientation. Thus all four positions can be recovered in order. With identical unordered pairs, either exchange the steps, or exchange them and reverse both. Both operations preserve agreement. There are exactly two legal films per record in this case.

Of the 52 equality patterns for the four helper groups including the empty group as a named possibility, 37 have an empty slot. The remaining 15 are the partitions of four places into nonempty types. Of these, 8 equate at least one step's ends. Of the 7 that work, 5 preserve the whole legal film. Up to renaming the other two are ABAB and ABBA. [Code and witnesses](../experiments/movement-field/evidence/cut.py)

So an experimenter can settle the comparison from just the marks. A claim that a receiver actually uses them requires a separate mechanism and intervention.

## One path, with temporal roles supplied

Begin with five helpers and the [listed static exposures](../agenda/movement-field/five.md). The exposures leave one extra unit of strength between visual non-neighbours. No direction is selected. H accompanies the outside positions in time a and d, B accompanies b and C accompanies c. These choices supply the roles. They allow an examiner to recover the full film even when the original pulses have been cleared.

Consider the ring as a graph for the proof. Exclude the two H positions. In coordinates a=0,b=1, the component containing b is 1,…,d−1. It includes c exactly on agreement. The field has no list of these edges. With H high, after a common HC launch a response starts at b. For a site distinct from the previous visual sender the drive is
\[
1/2+2(\Delta_i-w)/D-[\text{non-neighbour}]-h_i .
\]
Here \(D=n+4,\ w=(\lfloor D/2\rfloor-1)/(D-1)\), Δ is the gain in the row sum, h the gain on the H link. The previous sender is itself silent by its single remaining H contribution. Each visit adds one unit to h, so a fresh neighbour alone responds. The bound Δ≤2 follows inductively. The comparison still uses the links when the pulses have disappeared. A later B contact leaves c alone active if it was visited and no visual site active otherwise. A C response carries that result into the change on YL. The next use of L changes YH in the complementary case. [Drive calculations](../agenda/movement-field/five.md#use-and-use-again)

On 0134 and 0154 at n=8 the propagation is 1,2,3 in both. At the subsequent clear the only difference is the recipient of the C mark. Moving that one unit exchanges the two ordinary records. Missing the transmission from the never-lit 2 to 3 in the first film stops its effect. In the second film, keeping every initial mark but withholding H at 4 just when 3 could activate it releases the path through 4 to 5. Now 4 also responds at the later visual read. Alone it gives C a drive of 57/44, compared with 13/44 from 5 alone. Removing the earlier C mark at 5 on a copy before the later read silences 5, yet 4 suffices. [Interventions](../experiments/movement-field/evidence/interrupt.json) · [Substitutable transmissions](../experiments/movement-field/evidence/meeting.json)

At the end of propagation, B and C still identify b and c. The visual positions with one extra H unit form the arc from a through b up to and including d. If this is a proper arc, its endpoints identify {a,d}, hence the whole legal film by the matching argument. If it covers the ring, the barriers are adjacent. In this case c lies three places behind b in the orientation of the first step. The opposite orientation can give the same b and c only if n divides six, hence only at n=6. Here each orientation gives agreement. At n=6 the 72 distinct films produce 66 states after clearing the propagation. For 0145 and 2143 the tables converge at the third visit and the entire states at the fourth. No subsequent visual entry is altered by the ordinary read. [State counts](../experiments/movement-field/evidence/meeting.json)

The first construction need not use independent direction labels. The next construction discards which step came first.

## A common stimulation at every picture

Limit the film to four consecutive contacts. At each contact, force only the lit site, keep the other visual sites low, and give each helper its constant low or intermediate input. The table starts invariant under rotation with helpers fixed individually. No copy of the input goes elsewhere. With empty initial pulses, the first visual position fires alone and makes no table change. On the next picture the helpers each see the same strength from any possible earlier visual sender. Thus after picture two the entire state is independent of the first picture at fixed b. The pair 0134 and 2134 defeats any such unprimed device. No later calculation on those states can give the two required different answers.

One initial pulse suffices under these restrictions. Use the [eight-helper preparation](../agenda/movement-field/alternation.md). With B alone pulsing before the pictures, A fires with the first flash, then B with the next, A with the third and B with the fourth. Starting with A interchanges the assignments. Each preceding companion sees only the visual input on a link which has just increased. This lowers its drive by \(1-1/D\). Its actual drive is negative. The companion that rested sees both that position and the preceding companion. Its link to this new position has not yet changed. Both see the same external intermediate contact on each picture. This supplies an internal way of alternating, under a starting condition and a prepared arrangement. It need not originate in the film. The same two sites alternate through darkness with these helper contacts.

A change in drive need not be necessary for the observed silence. Freeze every strength at the prepared value during the four pictures while letting the pulses update. A's self drive after a lit contact would be \((2n-28)/(3D)\), B's \(-5/D\), with positive partner drives while alternating. Thus at n≤14 the same sequence still occurs. At n≥15 A repeats. At eight positions, on the second picture after a B start, the ordinary drive, its value with the new unit undone, and its value with the unit redirected to AC are −6/5, −4/15, −1/5. All three give silence. On the frozen control at every size even positions that are accompanied leave no mark. [Corrective comparison](../experiments/movement-field/evidence/without_writing.json)

The two companion types partition the four positions. Clearing after the film loses step order for good. For instance 0134 and 3401 leave exactly the same complete state. All continuations from there agree when subsequent contacts agree. Future contacts from a world that treats those two histories differently could still distinguish them.

### Why two waves require a further distinction

Exclude the two places with A marks. Begin from both B places at once. There are at most two open paths. With agreeing displacements the two starts are separated and each path contains one of the ends. With opposing displacements both ends are on one path. This leaves an unvisited region unless the starts are adjacent. In that exceptional case every permitted position is reached even on opposition. Swapping all starts and ends gives the same criterion.

The [field calculation](../agenda/movement-field/two-waves.md) supplies actual simultaneous propagation. Here \(D=n+7\). A response that was reached can never relay backwards under the chosen continuation, since its A and B links have together increased by at least 2/3. An A place remains silent even under the joint stimulation of both neighbours. A count of unvisited positions would leave the adjacent-start case unresolved. Give one common contact with the A and R sites, then a large group P including precisely the non-A visual positions. At the next intermediate contact an A position responds only if both its neighbours took part. Thus nonadjacency N has a separate contribution. A later contact uses the added strengths to expose the sites left unvisited, giving G.

After recording both responses and clearing, a single W pulse gives Y the drive
\[
(1+N+G)/D-1/(D-4)-G .
\]
It is positive precisely for N=1, G=0. The final YF increment carries the result in the actual field. The separate comparison in [the record](../experiments/movement-field/evidence/registration.json) distinguishes two kinds of contribution. The new YZ unit matters to the mean. Redirecting it to YC at the cleared cut leaves the entire final drive intact. The new YW unit matters both to the mean and to the particular incoming strength. Redirecting it to YC at N=G=1 changes the response. Simply withholding W instead would give no input and leave Y silent.

A registration can be indispensable where none of its inputs taken individually is indispensable. On agreement both A positions activate Y during registration of N. Removing either one delivery leaves the YZ increment, yet suppressing the receiving pulse itself removes the increment and reverses the last response.

### The fixed response and its changing row

On all legal films the initial phase can change without changing the last Y pulse or the extra unit on YF. It changes the labelled Y row in every case. The two A positions are exactly the two unstrengthened visual entries in that row, because Y participated in P. There are n adjacent A pairs, each permitting just one case for G. For any of the other \(n(n-3)/2\) pairs either both open paths have a seed or one contains both. Indeed one of the two paths must have at least two sites, so the latter arrangement is possible. This gives \(n(n-2)\) possible final Y rows for either cue and only two last pulse values.

For one fixed cue the n possible adjacent pairs have two step orders each and give N=G=0. Under a change of cue the two B places become the A places. When the original A pair was adjacent the new A pair is nonadjacent with G=1. Conversely there are 2n cases where the new pair is adjacent. Both changes preserve a quiet last pulse while changing the total. The other films preserve the total. The predicted count of changed row sums is therefore 4n at each size. [Complete state comparisons](../experiments/movement-field/evidence/drive_tests.json)

In the absence of any other access, two histories ending in precisely the same state cannot be told apart by any common continuation. A common response is a much weaker requirement. Two of these histories can leave the same pulse even when their row totals differ.

## Where continuous input changes the problem

The proof for four distinct positions does not grant a permanent alternating signal. To examine the signal alone, continue giving A and B intermediate intensity on each contact with either no lit site or one. Do not yet start the propagation. Until alternation first fails, let \(N_h\) count lit pictures that occurred with h and \(M_h(i)\) count how many of those were at i. Count the last lit picture as well when testing its effect on the next response.

After h and i fired together, the required conditions at h and at the resting helper g are
\[
L_h+N_h-DM_h(i)\le0,\qquad U_g+2N_g-DM_g(i)>0.
\]
Here \(L_A=(2n-28)/3,\ L_B=-5,\ U_A=(8n-28)/3,\ U_B=n-3\). These are the two actual drives multiplied by D. The previous helper sees only i. The other sees two pulses. A dark contact which maintained alternation has a single helper pulsing, so the next transition works without a link change. These facts prove the criterion by induction. Test every lit opportunity with a successor including the last picture before a run of darkness. Once a sign fails, the conditional record no longer licenses subsequent predictions. [Argument](../agenda/movement-field/stream.md) · [Boundary cases](../agenda/movement-field/transition.md)

Two kinds of earlier activity have opposite influences. A visit to i raises both a row total and one particular entry. A visit elsewhere raises just the row total in this comparison. At five places start with B. Repeat 01 seventeen or eighteen times. Show x, then 3. Drives on the last picture, times D, follow.

| Repetitions | x | A | B | Actual pulses at the helpers |
| ---: | ---: | ---: | ---: | --- |
| 17 | 1 | 0 | −168 | Neither |
| 17 | 2 | 0 | 36 | B |
| 18 | 1 | 1 | −178 | A |
| 18 | 2 | 1 | 38 | Both |

The effect of choosing x is already determined before the last picture. Replacing 3 by darkness preserves that helper response. After eighteen repetitions and x=1, A fires twice consecutively. Counting helper pulses alone would miss the change. These tests do not use adjacency. An arbitrary permutation of the visual labels preserves this behaviour. The subsequent propagation on the shorter films did require information about adjacency.

### The first lost response can occur many turns later

For a repeating film take a period that preserves which helper is due. Count \(a_h\) lit opportunities for h and \(b_h(i)\) among those at i per period. Test any prelude, the transition into a period, and the first period including its exit. Every repeat adds \(a_h-D b_h(i)\) to a self expression at a given lit phase and \(2a_g-D b_g(i)\) to the partner expression. All self changes must be nonpositive and all partner changes nonnegative. These conditions together with the initial tests are necessary and sufficient. If a slope points the wrong way, calculate the first crossing, accounting for which side permits equality, and take the earliest across the phases.

With 102 visual positions give 00 then 53 copies of the pair 21. Repeat this 108-picture sequence from the B cue. The B expression following the first 0 begins at 99. Every repetition changes it by \(2(54)-109=-1\). The first failed response is therefore picture \(99(108)+2=10{,}694\), provided no other response fails earlier. The [complete phase comparison](../experiments/movement-field/evidence/circuit.py) checks that proviso. At zero drive B stays quiet. Insert two dark opportunities at each period's end and the same equality first occurs at \(99(110)+2=10{,}892\). Use a 54th pair 21 instead and the change becomes +1. All other conditions are then sustainable indefinitely.

For a light travelling repeatedly by one step in the same direction, the exact sizes permitting indefinite alternation are even n from 6 to 98 and odd n from 11 to 23. On an even circuit each position always occurs with the same helper. On an odd circuit it changes helper every turn. The [extrema](../agenda/movement-field/stream-tests.md) and the [independent computations](../experiments/movement-field/evidence/circuit.json) distinguish these cases. The claim concerns a rhythm under exact, unbounded accumulation. It is neither an infinite replay nor a theory of continuous tracking.
