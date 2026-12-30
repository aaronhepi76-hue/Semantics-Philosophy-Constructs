# How many readings can first make a difference?

30 December 2026 · Computational Semantics and Fable Inquiry · [Illustration](../reports/camera-edges/Six-squares.html) · [Report](../reports/camera-edges/README.md) · [Experiments](../experiments/camera-edges/README.md)

**Abstract.** A finite camera receives arbitrary partial samples of one subsequent picture. A fixed mark can be delivered along any compatible path through an earlier light. In one permitted case of k velocities, any loss of a destination has a witness of at most k contacts. Upon combining outputs of several cases, the corresponding bound is the sum over the relevant cases. We prove sharpness as an information requirement on a table of final answers, even if the next readings are guaranteed possible. In a family with c relevant cases of size k, exactly 1+(2ᵐ−1)ᶜ different complete responses agree on all tests involving fewer than ck dark contacts. In an ordinary six-site camera, a two-velocity law admits two different first images whose destinations differ first at four dark contacts. We also give the conditions under which an omitted part of a scene can affect an interior division.

## 1. A path may go unobserved

Positions are integer points. For an old light at x at time t and an allowed velocity v, the candidate contribution is the ray through (t,x) moving by v per exposure. Each movie is a finite set of rays. A sampled light means at least one contribution. A sampled zero excludes every contribution passing through that place at that time. Multiple contributions may coincide and all are compatible within any one permitted velocity set H. The family of permitted H is supplied. An element of H need not occur. The law may include extra **individual** path conditions such as staying inside a rectangle. The argument would need revision if paths could exclude one another.

An unobserved place is unconstrained. In particular the positions outside the camera have not been measured as dark. For any finite comparison it suffices to retain rays touching an old light, the marked contacts, or some possible new sample. There are finitely many when the velocity set, measurements and field are finite. Remove any ray meeting none of these. The observations and requested positive contributions are unchanged. Include rays entering just in time for a new sample.

Fix a case H and delete paths crossing earlier zeros. For each earlier light e keep the remaining suppliers B(e). Discard H if any B(e) is empty. A nonempty list at every earlier light suffices for viability, since we can take the union of witnesses. Let f send each surviving path to its position at the single next exposure. Let F be the field **in this section only**. Set

* T equal to all possible locations f(path) in F.
* For every e compute D(e)={f(path) for path in B(e)}. If D(e) contains a position outside F, discard the entire requirement for this exposure. Otherwise keep D(e).
* Among those kept, retain only distinct inclusion-minimal sets. Keep the possible paths through any fixed earlier mark and their positions at the exposure and output times.

A requirement containing an outside position is immune to every in-field dark report in this exposure. Clipping first and minimising second could replace it by a spurious singleton which also removes a genuine pair. Permitting an outside landing for the new picture does not imply that the same requirement can be forgotten for an arbitrary later movie.

Given disjoint samples P bright and Z dark in this exposure, a case survives exactly when P is contained in T and no retained D(e) is contained in Z. The necessity follows by looking at each contact. For sufficiency, select one surviving witness for every old and new light. A sample reporting presence has one position. A witness for it cannot visit a different dark position in that same exposure. Take the union, adding any requested available positive paths missing Z. This restates the [supplier argument](what-must-travel-with-a-moving-light.md) for an open camera. No selection by a reasoning agent is implied.

For one new dark measurement only the singleton requirements matter. For simultaneous dark measurements the retained sets are exactly the inclusion-minimal sets which can destroy the case. No observation implies a change merely through the absence of a report.

## 2. Recording the final answers alone

A target u is any one possible location at a **fixed** output time of a contribution from one fixed marked old light. The mark itself is a fresh independent payload. It supplies no information about the movie. Count a route if there exists a history allowing the mark to reach u. Different destinations may have different witnesses. Require the receiver to report the union over all cases and to signal conflict if there is no history.

**Proposition 1.** Consider all earlier viable cases initially allowing u. Suppose each permits k(H)≥1 velocities. If u is excluded by a new input, then a subset of that input with at most

`B(u) = sum of k(H) over those cases`

already excludes u. For loss of viability use all earlier viable cases.

*Proof.* A case may lose the contribution because a new light lacks a supplier. One contact suffices. Or one earlier light may be left without a supplier. At most k(H) dark samples suffice, since there is at most one candidate per velocity through this light. Finally, even in a surviving case, every path from the marked point to u may be blocked. There are at most k(H) such paths, each blocked by a dark reading. Section 1 excludes any other mode of failure. Unite a witness from each initially relevant case. The same argument without the last failure mode gives the conflict bound. If the set of cases is empty, no contact is needed. □

For any permitted input, an exact table of merged answers on every subset up to that bound therefore suffices. Discard u if any such subset discards it. This follows from the proposition and monotonicity under adding measurements. Use a common known bound when comparing tables across preparations. A smaller field also bounds how many sites can be sampled. The table could be very large. No assertion is made about time, physical memory arrangement, how the table was produced or its desirability. A receiver keeping the cases apart can work with the smaller requirements of section 1.

A distinction about the claim of sharpness matters. A single recording with an inclusion-minimal destructive set of B contacts would leave open a decoder that combines smaller answers and infers the answer on that set. To defeat **every** such decoder we need identical smaller answers on two different recordings under the same laws, and a difference at B.

## 3. Four dark readings on six sites

Use an ordinary open field ab / cd / ef, with b the upper right source. In A the earlier lights are a,b,d,f. In B add e. Use S stationary, R right, J down-right, K down-left. Take the four permitted cases SR, SJ, KR, KJ. Only the first two permit rest. In each, the whole field is available for new lights. In the latter two every previous contribution can exit and every site can have an entrant. Nonstationary destinations from b remain possible unless directly observed dark. Requiring a mark to stay at b only makes sense if b is not dark now.

In SR every earlier right light can leave. The old light a can stay or go to b. In B the extra light e can stay or go to f. In SJ the earlier right lights and e can all leave, while a can stay or go to d. Thus rest in A is possible whenever b is available. Under the same condition, B excludes it exactly when all of a,d,e,f are dark. Both films can continue, and K can still carry the mark to c when c is not dark. This gives the maximum B(b)=4. Of 729 ternary sample patterns, 2×3=6 actually distinguish. Only the allowed readings at b and c remain free.

The same six differences survive all pairs among S,R,J,K and even all 36 pairs of the nine nearest-neighbour velocities including S. For the full set the general bound for rest is 16 before using the field size. Four still suffice here, so that larger bound is not sharp for this instance. To verify exclusion at a,d,e,f dark, pair rest in B with each of the following alternatives.

| Partner | Up-left | Up | Up-right | Left | Right | Down-left | Down | Down-right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Earlier light with both landings dark | d | f | e | f | e | d | d | a |

A nonvertical motion is protected by pairing it with a step of opposite horizontal sign. Either edge then has both departure and entry. Up paired with J can take all earlier lights out, using up for a. Down paired with J can supply the mark's proposed destination d when available. The earlier light at a can take J there too. The older right lights can leave via J, e can leave via J and every new right light has a vertical supplier. Thus no other destination differs, including an individually named outside one. The [enumeration](../experiments/camera-edges/evidence/six_reference.json) and [receiver](../experiments/camera-edges/evidence/six.json) agree throughout.

The distinction relies on the motion grant. Horizontal steps left and right can supply all entries and departures in a two-column camera. With a third permitted velocity one can add any path through the earlier marked light whose destination is not measured dark. For a pair of exposures under these grants the two endpoints suffice for that one route. It does not follow that any combination of such routes is possible.

## 4. The bound can be attained for arbitrarily many cases

**Proposition 2.** For c≥1, k≥2 and m≥1 there is an open finite camera with c cases of k velocities allowing rest at a fixed mark, plus supplemental cases excluding rest. The final answers for the mark, including each outside destination separately, and viability agree on every pattern with fewer than ck dark measurements for a family of 2^(cm) earlier pictures. At ck there are exactly

`1 + (2^m − 1)^c`

distinct response functions over the whole family. All next patterns are possible. This construction allows larger integer velocities and a larger field as the parameters increase.

*Construction.* Let i run from 0 through c−1 and a from 0 through m−1. Put L=m+c(k−1)+2 and N=4(c+1)L. Use [0,N]² on the integer lattice. At time −1 light the whole corner C=[N/2,N]², including the marked q=(N,N). At each i select any subset Wᵢ of the m indices a. Light p(i,a) for just those a. All remaining earlier sites in the field are dark. Set

`p(i,a) = ((i+1)L, (c−i)L−a)`

`b(i,r,a) = (N−i(k−1)−r, N−1−a)   for r=1,…,k−1.`

The displacement v(i,r)=b(i,r,a)−p(i,a) is independent of a. Case i permits rest and those k−1 moving velocities. Every component of each moving velocity exceeds N/2. All moving paths from C can therefore leave. From p(j,a) with j>i a step v(i,r) goes beyond N in the first coordinate by at least L−c(k−1). For j<i it goes beyond N in the second by at least L−m. Thus only an earlier light in the matching group i can require one of several in-field destinations.

For these lights the possible landings are D(i,a) consisting of p(i,a) and its k−1 sites b(i,r,a). These sets are disjoint over all i,a. The p sites are distinct and outside C. The first b coordinate encodes i,r and the second encodes a. All b lie in C and avoid both q and q+(−1,0). For a fresh positive in C take a stationary path. Outside C some coordinate is below N/2 so a moving path can enter. The only way to lose case i is therefore to darken a whole D(i,a) with a in Wᵢ.

Take w=(−1,0), u=(N+1,0). For each distinct moving v(i,r) and also w add a case pairing that velocity with u. The jump u permits any earlier light to leave and any new light to enter. All such cases survive every sample pattern and allow every one of their marked routes unless directly blocked. They exclude rest. This is an important part of the construction. Removing just one such case can expose a difference at a named outside destination [below the bound](../experiments/camera-edges/evidence/product.json).

*Separation.* The only remaining possible difference in answers is at q itself. Darkening q forbids rest in all recordings. Otherwise losing rest requires at least one whole selected D from each i. These disjoint sets require ck dark sites. To test membership of a tuple (a₀,…,a_{c−1}), darken just the union of the corresponding D(i,aᵢ). Both q and q+w are available. The mark loses q exactly on membership in the Cartesian product of the Wᵢ. The mark always retains q+w in this test.

An empty product here means the set of tuples is empty because some Wᵢ is empty. All such selections have the same responses, since then rest is never lost except by direct blockage. Every nonempty product determines all its factors by projection. Hence the number of distinct complete functions is 1+(2^m−1)^c, already distinguished by tests of size ck. This proves sharpness of the sum bound for these final answers. □

*Different output.* Remove the supplemental cases and request **only** viability. Then the very same product test gives conflict exactly on membership. No smaller pattern can cause conflict. Adding the visible marked destination preserves the same distinction, since in these cases only rest can keep the mark in view. This variant loses the promise of always legal input. With the supplemental cases present the film was never in conflict.

For m=1 there are just two distinguishable full functions even as ck becomes arbitrarily large. This is one bit under the specified use. It separates the size of a decisive input from the number of different preparations required. The [complete small comparisons](../experiments/camera-edges/evidence/product_reference.json) also illustrate choices with c,k fixed and the number of distinguishable functions growing with m.

## 5. Time and storage in a narrower example

The [earlier cyclic camera](what-must-travel-with-a-moving-light.md) can recover the missing two-site requirements in a velocity pair from the possible and forced sites after enough complete earlier views. It is the coverage of all relative shifts that matters. Here are two failures on ordinary fields.

**An open strip.** Use width two, m variable rows from 0 to m−1 and rows m,m+1. Take any fixed positive number of exposures, all lit except the m independent bits in the last left column. Permit SR or SJ. A preceding light more than one exposure ago has a moving path landing outside. If its last in-frame position has column 1 it is lit. A last right light can leave. A last left light can stay or move. Thus both cases always allow all upcoming sites and force none. The paths from the fixed last left site in row m are identical across all recordings.

Darken both columns in row i<m. The SR case fails exactly when the earlier left site there was lit. SJ survives since the light could move to the next row. Other old left lights can stay. Thus a mark can reach the right site in row m exactly when that earlier bit was absent. The other two mark routes remain open. Keeping only every isolated response, even separately for SR and SJ, discards these m bits. Every deterministic exact receiver with no later access to the recording needs at least 2^m distinct preparations in the whole apparatus. Storing the m bits also suffices on this family because every other aspect of the recording is fixed. [Extension to k velocities and a test of k contacts](../agenda/camera-edges/how-many.md)

**Even in a contained scene.** Use d≥1 complete pictures on a line, at lags k=1,…,d before the new picture. In one movie the lit sites at lag k are [1−d−k,d]. In the second remove site 0 only at lag 1. Allow stationary and rightward rays in the same case. The finite region [−2d,d+2] contains all relevant paths. Everything in the region outside the stated lit sets is dark. Require the paths to remain inside.

Index rays by their position in the new picture. Intersecting the old images gives the available stationary landings [−d,d]. Intersecting them after shifts k gives moving landings [1−d,1+d]. In the second movie omit 0 from the former set, 1 from the latter. The unions of their backward positions give the required earlier images in each case. Every site in [−d,1+d] remains possible. A stationary landing x lacks a moving alternative for the earlier position x at some lag when x+k exceeds 1+d. This gives [2,d]. A moving landing y lacks a stationary alternative where y−k falls below −d. This gives [1−d,−1]. Removing the two rays can add only missing alternatives at 1−k or k for k≥2, already forced. Empty intervals contribute nothing. Marking 1 at lag 1 permits staying or moving right in both.

Yet making 0 and 1 dark together destroys the first record only. These are precisely the alternatives for site 0 at lag 1. No other earlier site has only those landings, and neither is forced singly. This separation uses conflict. The width here grows with d. [Complete finite histories](../experiments/camera-edges/evidence/line_reference.json)

In each result, the proof concerns the information in a stated preparation under a stated interface. The actual interventions on a receiver and the distinction between a division and its effects are described in the [companion report](../reports/camera-edges/README.md).
