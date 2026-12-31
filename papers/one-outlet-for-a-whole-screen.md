# How much of a screen's past could reach one fixed site?

31 December 2026 · A deduction about the [existing field](where-the-picture-can-matter.md) · [Original question](../agenda/one-output/question.md) · [One and many](../agenda/ada-as-a-whole/scope.md)

**One site can sometimes distinguish as many different pasts as the whole population.** That conclusion needs a particular meaning of “can”. We give the examiner control of the later light, one independently chosen brightness category at each pixel. We never give that control to Ada. We look at just the pulse or silence of one preassigned site over time.

For a fixed finite screen there is an exact answer. We can also distinguish **every distinguishable member of a known finite family by one film fixed before seeing which member is present**, continuing with the same copy. This is stronger than designing a different film for each pair. It says nothing about the convenience, length or natural occurrence of that film.

The argument uses the published rule and elementary geometry. There are no new trials.

## I. Conditions

Keep a finite rectangular screen, an integer optical spacing `s ≥ 1`, no wrapping and any fixed subset of the directed one-step facing wires. The same pixel feeds all sites that sample it. At centre `p` site `i` faces a cardinal unit direction that we also write as `i`. It samples `p+s i`. Off-screen means low. A present wire delivers the preceding pulse of site `−i` at `p+i`. A wire carries no older memory.

Low forces silence and high forces firing. At intermediate light a delivered pulse suffices. Otherwise site `i` fires just when

    m Rᵢ − 3 Bᵢ > 0.

Here `Rᵢ` is the sum of its three strengths, `m` counts its other sites that last fired and `Bᵢ` sums the strengths to those sites. All sites operate together. If `b ≥ 2` sites fire in one centre, each pair among them gains `1/(b−1)`. Start blank. Use exact unbounded strengths and only reachable states. The fixed-width implementation used for bounded films is not an unbounded computer.

Before the comparison give a common dark frame. This clears the pulses and pending deliveries without changing strengths. From here we allow **any** common sequence of pictures. No editing wires, injecting signals or restoring states. A further dark frame is allowed. Only the **future** record of the specified site counts.

## II. Find the relevant centres

A site is available if its pixel exists. For this proof call a centre with at least three available sites **active**, irrespective of whether any of them is currently firing.

1. Keep only active centres. Draw the arrow `q → p` when the actual facing wire runs that way and both its sending and receiving sites are available.
2. If the watched site is unavailable, set `A` empty and stop. The answer is constant silence.
3. If its centre is active, start there. If its centre has at most two available sites, start instead at the neighbour that can send to this particular site, provided the wire is present, its sending site is available and that neighbour is active. Otherwise there is no starting centre.
4. Starting there, follow arrows backwards, including the start. Call the resulting set `A`. With no start this set is empty.

For each centre in `A` keep just the following description.

| Available | Description after darkness | Number of independently variable differences |
| --- | --- | ---: |
| Three | Its three strengths between available sites | 3 |
| Four | Subtract the smallest of the six from every one of them | 5 |

**Claim 1.** Two histories give identical future pulses at the watched site under every permitted common future film exactly when these descriptions agree everywhere in `A`.

**Claim 2.** Given any finite list of possible cleared histories, one fixed finite film separates at the watched site every pair on the list whose descriptions in `A` differ. No information from the run is needed to choose its later frames.

**Claim 3.** Let `T` bound the length of the past before the clearing frame, and keep the apparatus fixed. For this count the past is also unrestricted. At every earlier step allow each pixel independently any one of the three categories. Count different future behaviours at this site over all such pasts. If `a₃` and `a₄` count members of `A` with three and four available sites, this count grows as

    Θ((T+1)ᴰ),    D = 3 a₃ + 5 a₄.

This states matching upper and lower powers with constants depending on the apparatus. It does not count simultaneously lit sites or say that the site itself stores D numbers.

## III. Why the excluded centres cannot add a distinction

With at most two available sites a single other firing yields at most `w−3w ≤ 0`. An unavailable site never fires or acquires strength. Thus at a centre with at most two available sites each available site responds only to its own light and its particular facing wire. The two sites cannot pass a difference between them. A response may go back the way it came.

Consider all the sites in `A`. Include the facing ends at any neighbouring centres of this simpler kind needed to compute their deliveries. Each such end depends only on light and the facing end we already included. Absent or unavailable senders contribute zero. Upstream active neighbours on usable incoming wires are already in `A`. The watched end at a simple centre, if needed, has this same one-wire dependence. If neither facing end is active the two have no variable memory after the dark frame.

Inside `A` equal descriptions give the same local comparisons whenever previous pulses agree. An equal addition to all six strengths adds `3 m c` to both sides of the comparison. The same firings add the same amounts. By induction the entire relevant record agrees. This proves the sufficiency direction even with feedback.

A site that has an incoming wire is not automatically a relay into all the other wires at its centre. Counting geometrical connections alone would give the wrong answer.

## IV. Four operations obtainable with pictures alone

All four operations below concern a specified centre. The rest of the screen receives those same pixels. We have to account for the effect elsewhere.

### 1. Move a comparison to zero

For available distinct sites write

    D(i,j) = Rᵢ − 3 wᵢⱼ.

This is the internal comparison at `i` just after `j` alone. Say two rows agree for the comparison if all these numbers in the row agree. At three available sites this forces equality of the two available strengths in that row. Indeed their changes would each have to equal one third of their sum. At four it forces a constant difference across the row. By symmetry of strengths the constants must agree from row to row. Thus the collection of rows expresses exactly the description in II.

Every attainable D is a multiple of one half. A joint firing containing `i` raises its row total by one and the tested link by zero, one, a half or a third. Force `i,k` for a third available site `k` to increase D by one. Force `i,j,k` to decrease D by one half. Any signed multiple of one half can be added using those two actions. In particular bring the smaller of two unequal D values to zero and leave the greater positive.

Use high and low pixels only. These frames may change many other strengths. **Every such change is identical across copies, even if their tables differed before.** All pairwise table differences everywhere survive. The chosen row values are computed from the current candidate histories, including the effects of all earlier operations.

### 2. Expose a difference without making a joint write

Force just the pixel for `j` at `p` high, all others dark. Then give intermediate light to the single pixel for `i` at `p`, with all others dark. No centre can see a single pixel through two sites. Neither frame produces any joint write anywhere. The incoming signal at `i` cannot mask the test. Its sender would have needed light on the preceding frame at `p+(1−s)i`, which is closer than `s` to `p`. The only bright pixel was `s` away. The two responses at `i` therefore differ after the preceding adjustment.

### 3. Make an internal difference accessible at a chosen outgoing site

Suppose that the rows at an intended outlet `o` agree for comparison but some other row differs. There is an unequal `D(i,j)` with **both indices different from o**.

To see this, subtract a common difference from the difference table in the four-site case so that all entries incident to `o` have zero difference. This does not affect D. In the three-site case these entries already agree. If all the remaining D values agreed, each remaining entry in any row would equal one third of the difference of its row sum. There are at most two such entries and the rest have zero difference. Their sum must therefore be zero, a contradiction.

Do operations 1 and 2 on that pair, with one change. On the last frame give `o` high simultaneously with `i` intermediate. Write the link `io` in exactly one of the two copies. Hence the formerly agreeing outlet rows now disagree for comparison. For **any** pair whose outlet rows agreed, this last operation either leaves its difference table unchanged or creates such a disagreement.

Why is the last write confined to the intended centre? If the pixels are opposite there is only one centre viewing both. If perpendicular, the only other candidate is `p′ = p+s(i+o)`. The preceding isolated high at `p+s j` is not any of its optical pixels, because `j` is different from `i` and `o`. The site at `p′` facing the intermediate pixel points in direction `−o`. Its sender's preceding optical pixel would be `p+s i+(2s−1)o`. That was dark too. There is no internal or incoming cause for this second site's firing. Thus no other centre makes a joint write on that frame.

### 4. Send an exposed difference across a wire

Let `q=p+i` send into `p` at site `i`. Apply operations 1 and 2 to the outgoing row at `q`. Its final picture has just one intermediate pixel at `q−s i = p+(1−s)i`. Centre `p` sees no light on that frame because all its pixels are at distance `s`. Its previous pulses are therefore all zero when the signal arrives.

Now give `i` at `p` intermediate and one other available site `k` high. Leave the rest dark. At `p` the mark `ik` is added exactly when the outgoing site at `q` fired. If two descriptions here previously agreed, different transmitted bits make them disagree. If the descriptions here had differed already, an extra write might erase their difference. The order of construction below deals with this danger.

As before, the only possible unintended joint write for a perpendicular pair is at `p′ = p+s(i+k)`. The previous single pixel `p+(1−s)i` differs from `p′` by nonzero amounts on both axes. It cannot have activated any site there. Nor is it the previous optical pixel `p+s i+(2s−1)k` of the sender to its intermediate site. Thus even an installed extra wire cannot cause that other write. For opposite sites there is no second candidate.

If this is the final transmission into a watched site at a simple centre, use the intermediate pixel alone. The arriving bit then gives the watched pulse directly. No write is needed.

These arguments also cover a missing second centre or sender. They use the particular placement of the pixels and facing wires, not just the existence of a path.

## V. One film for a finite family

Give each active centre in `A` its distance in arrows to the starting centre, along a shortest usable directed path. For each centre at positive distance choose one outgoing wire from it that reduces its distance by one. When A is empty there are no pairs to separate. The empty film suffices. The starting centre uses the actual observed site as its outlet, or its last wire into a watched site at a simple centre.

We construct the film on paper, keeping the predicted **entire watched pulse sequence so far** for every candidate. Call a pair unresolved when these sequences still agree. Once separated, a pair stays separated in this record even if later activity erases all its differences. This record belongs to the examiner. We can insert darkness between completed operations.

We establish the following statement by induction on distance `h`.

> With operations at distances at most h, separate every pair differing there at entry. For pairs still unresolved the differences at greater distances are preserved. At completion the still unresolved pairs agree in description throughout distances up to h.

Here operations mean the targeted comparisons and transfers. Common forced writes may occur anywhere. They never alter any difference table. The geometric checks in IV exclude unintended **different** writes.

At distance zero, first take any unresolved pair whose outlet rows disagree. Expose it by operations 1 and 2. Read that pulse at the watched site, with the extra direct transmission if necessary. This step changes no table differences. Repeat for any remaining such pair. There are only finitely many. The remaining unresolved pairs agree in outlet row.

If some of those still disagree locally, take one and apply operation 3. Among the unresolved pairs any changed table difference now gives an outlet-row disagreement. Every other difference stays as it was. Exhaust the outlet-row disagreements again. This separates at least the selected pair. Repeat until the remaining unresolved pairs agree locally. No unresolved local discrepancy could disappear in this procedure.

For distance `h>0` first complete the procedure for distances below `h`. Now work through the centres at `h` in any fixed order. Use the same two phases as at zero, with one change to reading a difference in the outgoing row.

* Send it to the chosen centre one step closer, by operation 4. All unresolved pairs agreed there before this send. The chosen pair now differs there unless already separated in the record.
* Invoke the procedure for distances below `h` again. Every pair newly different there becomes separated. This procedure leaves all differences at distance `h` and beyond unchanged. The still unresolved pairs agree again at all smaller distances.

During the internal transfer phase wait until **all** unresolved pairs agree in this centre's outgoing row. Operation 3 then cannot merge a remaining local discrepancy. No different write reaches another centre at this distance. Once a centre at this distance is finished it therefore stays finished. Each pass choosing a discrepant pair eliminates at least that pair after the shorter procedures finish. This proves termination and the induction statement.

All choices can be calculated from the finite family before presenting anything. There is no branch on the unknown member's actual response. At maximum distance the construction proves Claim 2. Applying it to two histories and using III proves Claim 1.

## VI. Counting what could get through

Write `D = 3a₃+5a₄`. At three available sites each strength is between zero and T in sixths. At four, choose one of six positions to be the minimum. Each of the other five differences is again between zero and T in sixths. Hence at most `6^a₄ (6T+1)^D` different records of possible future behaviour occur. An upper bound alone leaves a problem. Can any independent variation actually be put into these tables with the same screen feeding many places?

Choose all three available edges at each three-site centre and five edges at each four-site centre. At the latter omit one fixed edge as a reference. Process these D edges in a fixed order. For each, select any integer from zero to K. We will add precisely that many **variable** units to this edge, in addition to common writes that do not depend on the selections.

For edge `ik` at centre `p` choose a third available `j`. If the number of elapsed frames is `L`, then `D(i,j) ≥ −2L` because a single frame can reduce it by at most two. Force the pair `ik` exactly `2L+1` times. These writes are common throughout the family. The comparison `D(i,j)` is now strictly positive for every candidate.

Give K two-frame opportunities. Each starts with the single bright pixel `j`. For the selected number of opportunities follow with `i` intermediate and `k` high. The positive comparison makes them both fire. Every such write increases the comparison by one. For the rest use only `k` high on the second frame. The argument in IV.3 excludes any joint write elsewhere during these opportunities. All frames not explicitly lit are dark at every other pixel. This is construction of pasts, so the selected histories may have different pictures.

The length changes from `L` to `3L+1+2K` independently of the selection. Starting at zero the final length is `(2K+1)(3ᴰ−1)/2`. For fixed D this is at most a constant times `K+1`. Pad with darkness as needed. First choose K proportional to T for sufficiently large T when D is positive. All the common additions agree across these histories. Subtraction of the unused reference edge at a four-site centre therefore leaves every chosen variation distinct. No subtraction is required at three sites. By Claim 1 these `(K+1)^D` possibilities are distinguishable at the **same watched site**. For D zero there is just one behaviour. This proves Claim 3.

This count concerns pasts of bounded length. No fixed-length binary output record separates the unbounded family when D is positive. Already `M` distinguishable possibilities require at least `ceil(log₂ M)` output instants to identify all of them on one preset test. The construction gives existence, not a practically short procedure.

## VII. What changes with the wiring?

At spacing one on a fully wired rectangle at least three by three, all noncorner centres form one connected set of active centres. Each available corner site faces one of them. Consequently any available watched site has the same D as the full field. For width W and height H this is

    5(W−2)(H−2) + 3[2(W−2)+2(H−2)].

Remove all wires. One interior site has D of five, an available noncorner edge site three and an available corner site zero. Every site is still running the same internal rule. **Connection has changed how the number of distinguishable classes grows as the allowed past gets longer.** We have not increased the number of possible light inputs. Without a bound on past length both collections of classes are countably infinite whenever D is positive.

Even a fully wired physical rectangle can fall apart for this purpose. At spacing two on a five by five screen the active centres form the central row and column. The active centre (2,0) cannot send down through the facing pair. Its would-be receiver at (2,1) has no available North. Its horizontal neighbours are simple. A changed strength at (2,0) can be invisible to the middle. Counting the wires would miss the restriction imposed by light.

A single bit of output at each instant does not imply a one-bit history. The record can be long, and the work to produce it can be distributed. Nor do the claims imply that any one Ada identifies the earlier history, notices the usable routes, or finds a film that exposes them. Supply a restricted movie family, round or saturate the strengths, retain pulses at the starting boundary, or allow missing inputs to fire, and the proof has to be reconsidered.
