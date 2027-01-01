# When identifying the first leaves the whole order available

1 January 2027 · [Plain account](../reports/which-completion/README.md) · [Question and scope](../agenda/which-completion.md) · [A restricted sense](another-contact-with-the-same-place.md)

## 1. Where the order can enter

One place completes n comparisons, n ≥ 2. Each compares the same readings and gives Same. There are n ongoing activities. Each actually takes one result. The activities have independent identities and remain separately in operation. Which branch is first available for an update can vary. All n! assignments in order are possible.

**We supply a common influence from each completion.** Each activity has a local part with m possible states, the same choices at every site. At each completion the part at the accepting activity undergoes V. Every other one undergoes U. Thus the same two rules apply throughout. The order of acceptance is the order of the completions. There is one settled step per completion, no delay across steps, no copies and no omissions. Each site receives V once and U exactly n − 1 times.

This need not be a sequence of readings of a clock. There is a supplied common sequence of changes, with a boundary on each passage. A waiting interval with no completion does nothing. The changes at the other sites are a real resource. For instance a common mechanical stroke could change all the positions, with an extra movement on the branch where a result is taken.

At the beginning every local part is in **the same unknown state x**. Every such state is possible for every order. In particular the designer cannot select one privileged start for a given assignment. This equality might come from a common preparation. Its origin is left open.

The later part comes into contact after all the updates. It can read the final local states at the distinct activities. It has no intervening record, phase, clock, memory of x or other source. It must send a single service instruction to the activity that actually took the first comparison. There is one fixed outlet per activity. No local condition at those outlets can interpret a common instruction differently. Their only job is to obey. There is no further feedback. This is the narrow demand used in the proof.

A claim about what the **joint state allows** will mean an exact function of this full array exists. A claim about the **operation used** would need information about the later contacts, prepared distinctions and subsequent effects. Those questions diverge in [the next paper](another-contact-with-the-same-place.md).

## 2. Why the demand about just one turn can force the others

Number turns from 0 through n − 1 so that turn i has i earlier completions. Write powers for repeated applications, and read a product of operations from right to left. The state at the site accepting on turn i from common start x is

**Fᵢ(x) = Uⁿ⁻¹⁻ⁱ V Uⁱ(x).**

Thus this site has i ordinary changes, one acceptance, then n − 1 − i ordinary changes. The list in order of turns is a tool of our analysis. The recipient sees the **positions of the activities**, with no turn numbers.

### Lemma. All n states occurring together must differ

First, for each possible x, F₀(x) must differ from all the other entries. If it agreed with another, exchanging those two assignments would leave the complete final array at the fixed activities unchanged while changing the required instruction.

Now suppose two later entries coincide, Fᵢ(x) = Fⱼ(x) with i < j. Apply U another i times to both sides of that equality. On the left we get F₀(Uⁱ(x)). On the right we get the entry for turn j − i with start Uⁱ(x). This is the forbidden collision with the first turn. The new start is permitted. The extra applications are a step in the proof. The mechanism has only run the stated n steps in each possible history.

This argument needs neither reversibility nor a sensor of all the states. It shows that m ≥ n. If the first task works even with less access, the full states still have to differ.

### Theorem. Suppose U and V are reversible

Reversible here means that different local states always go to different states under the same operation. With finitely many states each operation permutes the available states.

For a given common start x, call the unordered collection of its n different final states T(x). Suppose two different starts give the same collection. We can place the states identically at the activities by choosing the order separately in each history. But F₀ is a composition of reversible operations. The first state for one start differs from the first state for the other. Thus the first recipient would differ in the two identical arrays. That is impossible.

Hence **the unordered collection determines the common start**. With the start fixed and all entries distinct, the position of each state tells us the corresponding turn. The whole order is available. In the other direction these two conditions suffice for exact service. The recipient could use the collection to find the required first state and open only the outlet at which it occurs.

Now stand at a single fixed site, without the others. For any specified turn, Fᵢ is a permutation of the m states. Every one of those states could have resulted from **every** turn. No reading of that site alone, even its entire state, excludes a single position in the order. An initial correlation can make the information available jointly while no member individually rules out any turn.

This is not a general claim about the minimum information a person needs to know who came first. It follows from reusing the same operations in the same way on every possible common start.

## 3. The smallest reversible arrangement

If m = n, every T(x) contains every state. It cannot identify the start. Thus **m ≥ n + 1**.

At equality each collection omits exactly one state. Every turn, across all m starts, gives each state once. Each state therefore occurs in n different collections, counting starts, provided the entries within each collection are distinct. It is missing at exactly one start. Hence at this size distinct entries alone suffice. The missing state identifies the start. In fact **every array of n distinct states at the named activities is attainable**, with just one common start and order.

We give constructions for every n. Write U as a permutation and let acceptance consist of an extra operation W followed by the ordinary operation U, so V = U W. For ease of calculation, rename all final states by undoing n ordinary changes. This is the same renaming at every site. The list becomes

**aᵢ(x) = U⁻ⁱ W Uⁱ(x).**

No act must reverse its own history to use these names. A fixed table can implement the naming.

**Even n.** Arrange n + 1 positions in a circle, numbered 0 to n. U advances by one and W doubles the position number modulo n + 1. Doubling is reversible because the length is odd. Then aᵢ(x) = 2x + i around the circle. The n entries are consecutive and distinct. The position just following the missing one identifies the first.

**Odd n.** Put 0 through n − 1 on a circle and add one further position called star. U advances on the circle and fixes star. W exchanges 0 and star, and sends each other t to −t around the circle. For a finite start x the entries would run through −x − 2i around the circle, except that at i = −x the value x is replaced by star. Since n is odd they are all distinct and x is missing. From star the entries are −i and star is missing. In both cases Uⁿ is the identity. The first state is W applied to the missing one. At n = 3 the two exchanges by W are 0 with star and 1 with 2.

These constructions use the common start and the common stroke. Independent arbitrary starts defeat **every** reversible construction of this form. Choose any desired final array and order. At each site pick the inverse image of its desired final state under the turn assigned to it. The identical final array is now possible under every other order too.

### Why a later part may need to contact all n sites

Take m = n + 1. Let P send the missing state to the first state. Both are permutations of the common start. Hence P is a permutation with no fixed point. Leave two state names a,b out of the first n − 1 contacts with distinct sites. The last site might have a or b. In one case the required first state is P(b), in the other P(a). They differ.

The same physical site can be first in both cases only if it is that last site, with P interchanging a and b. Since m ≥ 3, choose two names P does not interchange. Return the other n − 1 names in order as a proposed procedure addresses distinct sites, consistently on repeats. Every partial set of replies is feasible. Both completions work even if the procedure chooses its addresses using earlier replies. Thus it can require all n contacts to settle the first, counting one site per contact and allowing no disturbance. The complete collection suffices.

With more local storage, n − 1 can suffice for n ≥ 3. Let all sites begin with the same arbitrary row of n digits, each digit 0, 1 or 2. U rotates the row by one. At the receiving site perform U and advance the digit now at position 0 by one modulo three. After n turns every site has the original row with a different single position advanced. The position identifies its turn given the start. Compare any two sites by subtraction modulo three. The digit giving 1 is the advance of the first site in the subtraction. The digit giving 2 is the other site's advance. All other differences are zero. Thus any n − 1 sites, including at least two, determine the remaining site's turn by exclusion. Inspecting fewer always leaves two uninspected places in which we can arrange the first and another turn and exchange them. The last lower bound is for arbitrary order and individual site contacts. A simultaneous sense of all sites is a different resource.

## 4. Removing reversibility

The lemma still forces n different states to be present. This time n states suffice. Let acceptance reset to zero and let U advance until it reaches n − 1 and stay there. Each final value now counts the ordinary changes since acceptance. The first is the unique n − 1.

In fact with exactly n states, even irreversible U and V must leave the full order available whenever the first is always identifiable. Every row then contains all n states, so F₀ must be constant across starts. For any i > 0,

**U Fᵢ(x) = Fᵢ₋₁(Ux).**

For fixed x, the n − 1 states on the left before U are all the states except that fixed first one. Their images are all distinct by the lemma at Ux. Hence U is injective on this entire set. If the previous turn always gives one fixed state, its successor in the list must also be fixed, by that injectivity. This applies successively to all turns.

### A larger arrangement can leave the first and lose the rest

Here is a three-activity example. It uses two four-place cycles and five further states named 1 to 5. The ordinary operation U rotates each four-place cycle one step and fixes the five numbered states. Write the cycles as a,b,c,d and p,q,r,s. Let V act as follows.

| Earlier state | a | b | c | d | p | q | r | s | Any numbered state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| After V | 1 | 2 | 3 | 4 | 1 | 3 | 2 | 5 | a |

From a starting point on either cycle the three states in turn order are three consecutive entries of its four-number row, read cyclically. Once a site accepts, ordinary changes leave the number fixed. Three successive entries from one cycle omit a different number for each start. Collections from different cycles differ, except for {1,2,3}. In that common case the orders are 1,2,3 and 1,3,2 and the first is always 1. A numbered start gives c,b,a in turn order, also unambiguous about first. Every common start is covered.

Hence a device can select the first under every start and assignment. Yet giving activities A,B,C the roles in that order from start a, or giving activities A,C,B the roles in that order from start p, leaves **the identical array** A = 1, B = 2, C = 3. The last two recipients have exchanged places. This is ambiguity in the full local states, before the later contact loses anything.

## 5. Two limits on what has been established

First, exact selection need not use an independent remnant of the first transfer. If the part already identifies all other recipients the last one by exclusion is enough. The [question review](../agenda/which-completion.md) gives the two-site case. To locate an actual use, identify and alter a particular surviving connection after the transfers with the rest held fixed. Even a rule which matches the required service throughout the assigned family may only react to current conditions.

Second, **the order of the operations on the parts** has been tied by construction to **the order in which the activities took the results**. If selection triggers V while a crossed route actually delivers the result elsewhere, service can follow the selected branch perfectly and be wrong about the user of the result. An intervention after selection, before uptake, that crosses only the first two deliveries while retaining the order of acceptance opportunities would separate the two specified accounts. Observing an equal value again, or varying an upstream value that can affect the route, need not do so. See [which result arrived](which-result-reached-the-site.md) and the [shared supply](after-shared-use.md). No intervention was run.
