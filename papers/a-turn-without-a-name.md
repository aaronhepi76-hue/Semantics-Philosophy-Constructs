# Two ways of retaining a joint possibility

31 December 2026 · [Plain account](../reports/relative-turn/README.md) · [Classifying the signals](one-direction-bit.md) · [Operations and records](../experiments/directions/README.md)

## Exactly one

We receive a finite connected graph of unit axial contacts on a plane square grid. Time roles alternate. A movement uses every site once and at least one movement exists. The same mark has been applied to two different contacts. The required effect is a retained common condition, true precisely when some movement uses **exactly one** of those contacts. After this calculation a new pulse is admitted or withheld. Its local passage can depend only on that condition.

There are at most K sites per time. Keep the original contacts for communication throughout, including those removed as movement possibilities. Use a shared schedule and the [earlier rule](one-number.md) to identify all individually possible steps. Among those a step is compulsory exactly when its earlier end has only one such step. If there is another, some movement uses that other step. Call individually possible steps which are not compulsory variable. No universal motion law or mark detector is inferred here.

One fact will be useful twice. Put a small positive weight on every possible step by averaging all complete movements. The incident sum at a site is one. One may perturb these weights alternately up and down by a sufficiently small rational amount round any simple cycle of possible steps, keeping all weights nonnegative and all incident sums one. Every such rational assignment is a mixture of complete movements. Indeed clear the denominators, making equally many copies of steps at every site. Any set of earlier sites has at least as many neighbours as sites by counting the copies. Hall's theorem gives a complete pairing. Remove one copy of it and repeat. The graph of possible steps and this reasoning are separate from the local procedure about to be described.

## First operation, using only turns at meetings

Give a consistent choice of which side of an arriving contact is left. Allow a separate state to travel along each directed contact. No compass direction, coordinate, site number or signal for return to a starting point is supplied.

Consider one connected component of possible steps by itself. A compulsory step is an isolated pair. Every other component has no cut vertex, that is, no site whose removal disconnects it. Suppose removing p left two or more parts. A movement pairs p to just one of these parts. That part has odd size and all others have even size. The sizes are fixed. Only one part can ever supply the partner for p. This would make the contacts from p to the other parts impossible. Every step being considered is possible, a contradiction.

Consequently every face in a nontrivial component is bounded by a simple cycle, including the outside face. To see why, a repeated passage of the same face at a vertex would let us join its two different sectors by an arc in the face. Close the arc through the vertex. The resulting simple closed curve separates incident edges on its two sides. They could not remain connected after deleting that vertex. A bridge is also impossible in these components, since they have no leaves or cut vertices. Components within holes are treated separately.

Orient a tour around a face. For each contact take its signed value, +1 for travelling earlier to later, −1 for travelling the other way, zero off the tour. An impossible contact also has value zero.

**The mixed condition holds exactly when a face gives the marks different values or one mark is compulsory and the other impossible.**

If a face gives unequal values, perturb the positive assignment along its tour. The difference between the two marked weights changes. For at least one assignment the weights differ. Its decomposition must include a movement treating the marks differently.

Conversely take two movements and keep just the steps on which they differ. These form disjoint alternating cycles. On each one the difference of the two movements equals the signed tour, in one of its orientations. It is the sum of the similarly oriented face tours inside that cycle in its component, since the interior steps cancel. If the marks have equal values on every face, their difference of use never changes from movement to movement. A constant nonzero difference requires one compulsory mark and one impossible one, and these statuses suffice.

On films allowing both marks together and both absent, this simplifies further. There must be a face with **just one** mark for mixed use. Otherwise the two marks would belong to the same pair of faces. Agreement of signs gives a constant difference. Opposite signs on one give opposite signs on the other too, so their **sum** would be constant, contradicting both and neither. A face with one mark is already sufficient.

### Distinguishing one circuit from two

For each variable mark start a signal in both directions. At every meeting exclude immediate reversal. Among the surviving steps turn left if possible, otherwise continue straight if possible, otherwise turn right. This is a permutation on the directed contacts of the nontrivial components. At a meeting each incoming ray is paired with the next ray in cyclic order. The resulting trips are precisely the face tours. Two signals never occupy the same directed contact at the same time.

Retain the starting time role. Add +1 at a left turn, zero on continuing and −1 at a right turn, retaining only the remainder modulo eight. Start at zero. At the first subsequent entry into a marked contact record whether the departure role on that contact differs from the starting role. At the second subsequent entry stop. In both instances include the turn **into** the marked contact.

* If the face contains only the launch mark, this takes two circuits. Each simple plane circuit turns by four quarter turns in one direction overall, by the sum of its interior angles. Two circuits give remainder zero.
* If it contains both marks, this takes one circuit, giving remainder four. The first subsequent departure role differs exactly when the two marked traversal signs differ.

Raise a signal if the remainder is zero or the role differed. No test for which particular mark was encountered is used. Retain any raised signal. The tour length is at most 2K, so 4K transitions suffice. Spread the presence of a raised signal and the two fixed statuses over the original network for 2K rounds. At every point retain the disjunction of the face condition and the compulsory-impossible condition. After individual permissions, a fixed number of temporary bits per directed contact suffices apart from timing. A uniform reversal of left and right exchanges the tours and signs but preserves the test. Independent reversals at different meetings need not.

The number of transitions alone does not do this work. In the [68-site example](../agenda/relative-turn/fixed.md) the four signals finish at 32 in both films. In A each covers a 16-cycle twice. In B each covers a 32-cycle once. [Interventions on the stored remainders](../experiments/directions/evidence/exchange.json) distinguish dependence on that state from a calculation based on duration.

## Second operation, using a height change

Now allow only identical broadcasts from a site. Supply the sign of the change of \(x+y\) on every step, in earlier-to-later order. Alternatively give the three possible changes in y. The same proof works with the other groupings which allow these changes to be derived. No directed turn operation or face signal is required.

The fixed cases are immediate from individual permissions. With two fixed marks, require one compulsory and one impossible. With one variable mark and one fixed mark there is always mixed use. Two variable marks sharing an end can never occur together and either can occur. This leaves two disjoint variable marks.

Temporarily delete **both** marks from the graph of possible steps for the comparison. Initially classify each site by time role, whether it is a marked endpoint and, if so, the height change on the marked step. Use the [counted refinement](one-direction-bit.md#first-find-which-sites-still-look-alike) on the remaining steps for 2K rounds. The original connected network is used to number records uniformly and to deliver the comparison. Only the indicated steps contribute to each new record.

**If the two marked sources still have equal records, mixed use is possible.** Suppose instead that it is impossible. The marks are variable, so some movement uses both and another uses neither. Write the marks as \(u_1v_1\) and \(u_2v_2\), earlier endpoint first.

No path after deletion can join the ends of the same mark. Otherwise a simple such path and that mark form a cycle with exactly one mark. The positive assignment can be varied round the cycle, producing mixed use by the earlier decomposition. The movements using both and neither differ on alternating cycles. Both marks lie on the same such cycle since flipping just one of two cycles would give mixed use. They have the same alternating parity. Thus the remaining steps include a path from \(u_1\) to \(v_2\) and another from \(u_2\) to \(v_1\). These lie in separate components or the ends of a single mark would also be joined.

Take a simple path from \(u_1\) to \(v_2\). Since the records at the sources agree to sufficient depth, a walk starting at \(u_2\) can match the sequence of signed changes, ending at a marked destination. It must reach \(v_1\), the only one in its component. Hence for the chosen height h the equalities from the marked steps and the walks are
\[
 h(v_1)-h(u_1)=h(v_2)-h(u_2),\qquad
 h(v_2)-h(u_1)=h(v_1)-h(u_2).
\]

The sources therefore have equal height. At every stage of the two walks, the current sites have equal height and the same time role. They are in different components so they never meet. By the [unit-step order constraint](one-direction-bit.md#the-bit-gives-a-change-without-giving-a-position) the walks must keep their left-to-right order. The two marked steps must likewise preserve this order. But the walks reach each other's marked destinations. This is impossible.

**Different reports do not themselves give the answer.** They allow the two marks to serve different functions. A minimum and maximum broadcast from the two marked sources make the comparison common. If the ranks differ, omit the mark with the lower rank and apply the individual calculation afresh to the original graph without that step. Omission leaves a legal film since the omitted mark is variable. Read whether the other step can occur. Repeat with their roles exchanged. Spread the disjunction of these effects over the original network and retain it for the later read.

No graph table is required. In a grid the degree is at most four, so a site can retain its rank, a bounded number of neighbouring ranks and kinds, and the current minimum, with each rank using at most a logarithmic number of bits in K. The same storage can be reused between rounds. The long schedule and the local individual calculation are part of the design. The survey's fast ranking by the examiner is a separate operation from the literal executions. [Trials, shortcuts and interventions](../experiments/directions/README.md#the-actual-comparisons)

## The boundary of these claims

The first procedure uses the order of contacts relative to an arrival and consistent signs of turns. The second uses a common grouping of absolute directions. The proof supplies no conversion of either sense into the other. The target is a joint **possibility**. Even its conjunction with the possibility of both and the possibility of neither cannot tell which named mark could be used alone. In a filled two-by-three rectangle with the left and centre vertical steps marked, the three movements use neither, the left alone, or both. The centre alone is impossible. And even a complete account of all possible movements would leave open which physical event occurred.
