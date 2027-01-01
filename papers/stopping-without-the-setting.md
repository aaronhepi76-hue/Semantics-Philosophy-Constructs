# Stopping the right activity and recovering the earlier comparison

1 January 2027 · [Plain account](../reports/which-activity/README.md) · [The route bound](how-much-of-the-route.md) · [A different mechanism](what-the-gate-receives.md)

This is a construction and a series of deductions. The contacts, operations and demands below are supplied. No new machine was run. Compare the [earlier single comparison](remembering-a-mistake.md) and the [case with a moving memory](observing-moving-memory.md). This time one can make fresh contact with the effects of **other comparisons** and recover the one that can no longer be inspected.

## 1. The construction

For a first case, arrange four ongoing activities in two rows.

| | Left | Right |
| --- | --- | --- |
| Upper | A | B |
| Lower | C | D |

An earlier operation at each site has set one of two paths and started work on a separate load. Either setting permits that work to continue. Each of the four loads is already separately driven before the test. Stopping one leaves the others running. There is a separate stop wire for each. The supply of sites, the initial connections and the continued existence of these four activities matter. A failure of a motor does not rewrite the earlier comparison.

The first reading everywhere was 0. The actual comparison setting s is 0 for Same and 1 for Different. Each site sent out its own second reading y in a sealed piece from the corresponding position. The pieces can exchange positions. Their contents persist. A discrepancy occurs at site i exactly when s at i differs from its own old y. The examiner specifies that exactly those loads should stop.

For this construction, y contains two 1s and two 0s. There may be **zero or one discrepancy**. Every such pair of arrays and every permitted motion can occur together. There is no separate examiner label. Under these promises a simple property of the settings will already reveal **whether** there was a mistake. It is the **location** that needs explaining. We will see where the restrictions enter.

### What the part controlling the stops receives

- At the start, a set of switches gives the evenness or oddness of the number of Different settings overall, in the lower row and in the right column. Each switch gives only even or odd. For instance two and zero are indistinguishable to it. The stopping part cannot sample the settings themselves, the individual contributions, intermediate totals or the timing of contributions.
- While the pieces are covered, a pulse H reports an exchange of the two pieces in **one** row. Either row is possible. A pulse V reports an exchange in **one** column. Either column is possible. The pulses retain their order. Exchanging both rows as a whole or both columns as a whole can also occur silently, even after the last pulse. There are no other movements.
- At the end two switches give even or odd for the 1s now in the lower row and in the right column. The part sees neither the individual pieces nor their marks. These are simultaneous results of fixed connections. The collector can be built from pairwise switches that fire on unlike inputs, with only the final outputs delivered. Its internal operations are outside the receiving part.

Thus we have given the part a way of sensing relations. We have not given it the division of the *earlier activities* according to the old second readings. That division can change while all the initial and final switch readings agree.

### How to use these contacts

First consider exactly one mistake. The earlier settings then have a single exception, either one Different or one Same. A half containing it has odd parity. The other half has even parity. The two half readings locate the exception without revealing which setting it had. The exceptional activity is **correct**. Indeed the mistake changed one of the two formerly equal pairs, leaving the other member of that pair as the exception among the settings.

At the end the pieces with equal marks divide the positions into two pairs. Lower and right give, respectively, even and odd for rows, odd and even for columns, odd and odd for diagonals. It makes no difference which pair carries the 1s.

| Division | Pairs | Effect of H | Effect of V |
| --- | --- | --- | --- |
| Rows | AB and CD | Rows | Diagonals |
| Columns | AC and BD | Diagonals | Columns |
| Diagonals | AD and BC | Columns | Rows |

Either row exchange gives the same H column of this table. Either column exchange gives the same V column. The silent exchanges leave every division unchanged.

A bank of three lines can start by connecting each possible final division to itself. For H interchange the inputs for Columns and Diagonals. For V interchange those for Rows and Diagonals. Thus a final impulse traverses the last interchange first. After each pulse the wiring maps a present division back to its original one. There are only six possible arrangements of the three lines, independent of how many pulses arrive. No list of movements need survive.

When the overall setting switch is odd, take the original division and stop the partner of the exceptional activity. When it is even, stop nothing. Under our assumptions the latter means no mistake. **The exceptional activity and its partner are different.** A rule that stops the most unusual setting gets every one-error case wrong.

### A pair to check by hand

In both cases only A registered Different. At the end the two 1s are in the upper row. The examiner can see this full description. The stopping part receives the switches and the pulses specified above.

| What the examiner sees | First history | Second history |
| --- | --- | --- |
| Original positions of the two 1s | A and C | A and D |
| First exchange | Lower row | Right column |
| Position of 1s after that exchange | A and D | A and B |
| Second exchange | Right column | Lower row |
| Final position of 1s | A and B | A and B |
| What reaches the motion switches | H then V | V then H |
| From Rows, reading the interchanges backwards | Diagonals, then Columns | Rows, then Diagonals |
| Required stop | C | D |

Either setting tally alone, both endpoint arrays of settings and returned pieces together, and a count of how often each kind of exchange occurred all fail to separate the two histories. With the motion switches they separate. A mechanism using an unobserved copy of the complete history could do it too.

In the first history now reverse **every** setting and every stored bit. The original 1s are at B and D. At the end they are in the lower row. All the signals reaching the stopping part stay the same. It still stops C. The earlier setting at C has changed from Same to Different. So has the setting at every other activity.

## 2. Remove the unique setting

Use n = 2 to the power d sites, d ≥ 2. A position has d coordinates, each 0 or 1. Its name describes its fixed position in a bank. No piece has a name attached to it. For d = 3 use two layers of the square. Let exactly half the old second readings be 1. At eight sites with one mistake, one setting occurs three times and the other five. With no mistake both occur four times. Neither setting and neither reading ever occurs just once.

Write ⊕ for addition of bits with pairs of 1s cancelling, acting separately on each coordinate of a name. For an array b define

- **c(b)** as the parity of all its 1s, with even represented by 0.
- **P(b)** as the sum using ⊕ of the position names carrying 1. Its coordinate k is the parity of the 1s in the half whose coordinate k is 1. An empty sum gives the all-zero name.

A movement pulse now identifies two different coordinates i and k. Exchange neighbours along i in the half with coordinate k equal to a hidden 0 or 1. This changes coordinate i of a moving position w to wᵢ ⊕ wₖ or to wᵢ ⊕ wₖ ⊕ 1. Thus the visible part of the operation adds coordinate k into i. The hidden choice adds the same constant to that coordinate for every position. A whole coordinate flip may also occur silently.

Composing these operations moves an original site u to a final slot

**w = L(u) ⊕ t.**

Here L is the reversible operation obtained by doing the visible additions alone, in order. It preserves ⊕. The constant t is common to all pieces and can be any name because of the silent final flips. The formula follows by starting with the identity and applying each operation to the previous formula. The state of the motion switches can be updated on each pulse by that addition on the outputs. Reverse each addition in reverse order to undo L. An implementation can retain just the resulting connections for the inverse as in the square. The axis order, pulse meanings and reset before a new passage are all supplied.

Let z be the final array, so z at L(u) ⊕ t equals the earlier y at u. Each 1 contributes t once to P(z). There are an even number of them. They cancel, giving

**P(z) = L(P(y)).**

The part receives and retains c(s) and P(s), updates the motion connections and receives P(z). It uses those connections to produce P(y). It does not need to settle t.

- If c(s) = 0, let all activities continue.
- Otherwise stop the site with name **P(s) ⊕ L⁻¹(P(z))**.

In the last sum each matching position contributes either nothing or two copies of its name. They cancel. The sole discrepancy contributes its name once. A discrepancy at the all-zero position would give the same sum as no discrepancy. The separate parity c(s) distinguishes them.

This uses the familiar principle of locating a single changed bit by parity checks. The question here is why the check can survive loss of the individual correspondences. Evenness of the number of returned 1s makes the hidden displacement disappear. Half the sites being 1 is stronger than necessary for stopping. It will matter for a later comparison. The formula for stopping also works if the first readings x vary and the start switches receive the parities of x ⊕ s in place of s. Then those parities concern the predicted second readings. Subsequent claims about recovering s use the stated first readings of 0.

### Two independent things the part cannot tell

1. Complement all settings and all stored bits. Every inspected half has even size, as does the whole. All the parities, motion signals and required stops stay the same. This reverses **each** earlier setting. Even a reader given the complete history of the signals received by this part cannot recover any one of those values with certainty.
2. Hold s, y and the visible motion fixed and vary the silent final flips. Pick any one final slot. Any one of the original pieces can now occupy it. P(z) stays the same. This remains true after receiving **all** the signals at this part. The individual final array available to the examiner can change. A recipient seeing that full array is a different case.

These two arguments vary different things. Together they rule out both an absolute match and an individual earlier setting at this recipient, while the response is fully determined. They do not say these distinctions have vanished from the rest of the machine.

## 3. Can the previous setting be registered again?

One use of the earlier work has now finished. Introduce a different one. Suppose a later part must select the service connection for the path **actually set** at a particular site j. We can take j to be the interrupted activity. We can also select j by an independent demand after the comparisons. In the latter case service is required even when no activity stopped. The two possible paths require different connections. Neither connection consults the setting itself.

The part has the stopping record of section 2 and the site j. The original comparisons and the pieces themselves are unavailable. The setting at j cannot be inspected again. At each of the other sites an effect of its setting can still be sensed, giving one bit, stable and faithful throughout inspection. A contact addresses one such site. It cannot count, inspect a combination or learn anything from delay. There is no information from the eventual service until the setting has been registered and the contacts have closed.

**Exactly half the number of activities minus one contacts are necessary in the worst case and sufficient in all cases.** The choice of the next contact can depend on what arrived so far. The result holds even if the only request is for service of the unique interrupted activity.

### Why that many are sufficient

Choose any coordinate. The starting record retained the parity of the settings in the half with coordinate 1. Together with the overall parity it gives the parity in the other half too. Use the half containing j. Inspect the settings of all the other members of that half. Cancel their contributions from its retained parity. The one bit left is the actual setting at j. Hold it on a switch until service.

On the square, C and D form the lower half. If that half was even, C and D agreed. If it was odd, they differed. A fresh encounter with D now suffices to register what happened at C. In the first worked case the half was even and D gives Same. In the reversed case the same half was even and D gives Different. The stopping part alone gave C in both histories.

In that particular reversal every setting changes. A contact with D alone separates the two histories. To defeat using just D, compare the following pair. In the first history the old 1s are at A,C and only A registered Different. In the second the old 1s are at A,B and A,B,C registered Different. In both cases the interruption is at C and D gives Same. C's actual setting reverses. The lower parity changes. So one pattern of local replies or one record alone is inadequate for the whole family.

On eight sites there are four members in the half. Three contacts suffice. The next argument shows why a clever selection of just two cannot guarantee the result.

### Why fewer can fail

Write m for half of n. Fix an original pattern y whose 1s fill one coordinate half. Make just the setting at j wrong. Leave the pieces in place. Consider the actual contacts selected by any proposed exact procedure on this history. Suppose the procedure finishes after fewer than m − 1 contacts. Include j among the uninspected sites. There are then at least m + 2 uninspected sites.

Split these sites into T in the same coordinate half as j and V in the other half. Each half has size m, so T and V each contain at least two. Choose any b in V. Consider the two lists of displacements

- j ⊕ a for a in T,
- b ⊕ e for e in V.

In both lists that coordinate of the displacement is zero, so there are only m possible names. Within each list the names are distinct. The list lengths sum to at least m + 2. The lists therefore share at least two names. One is zero. Choose a common nonzero name. We have found four **different** uninspected sites j, a, b, e whose names cancel when added together.

Reverse the four settings and the four original readings at these sites. Two original 1s and two 0s change, preserving balance. The mistake is still at j. The total parity and the two collections of half parities stay the same because the four names cancel. Every site the procedure inspected has stayed the same. Its first contact and reply therefore repeat, then the next and so on until it stops. Its service must be identical, yet the actual setting at j is now opposite. This defeats it. The argument does not require a change during inspection. Both histories could have been fixed from the beginning.

## 4. What if only some contacts survive?

With eight sites, suppose the target is 000. Three further sites have lost their individual records. In both cases below four other records remain available and all the starting parities survived.

| The three others lost | Can this part always recover the setting at 000? |
| --- | --- |
| 001, 010, 011 | No. All four missing names together cancel. |
| 001, 010, 100 | Yes. Inspect 011, 101 and 110. |

In the second case the four sites with an even number of 1s in their names are 000, 011, 101 and 110. Their setting parity is the total parity plus the three coordinate parities, using ⊕. The three inspections leave the setting at 000. The fourth survivor, 111, is unnecessary for this use.

**Exact test for any pattern of lost records.** Write U for the sites whose settings cannot now be inspected, including j. Keep all initial parity contacts intact. Service of j can be guaranteed for every admissible history exactly when **no even-sized subset of U containing j has names that cancel to zero**.

For necessity, take such a subset. Put 1s on half of it and half of its complement. Put the only discrepancy at j. Keep the pieces in place. Reverse both readings and settings throughout the subset. As in section 3, all available signals and the target stay fixed, and the required service reverses.

For sufficiency, append a 1 to each site name. The starting record is the sum of those extended names whose sites registered Different. The appended coordinate records total parity. Subtract the contributions of all accessible settings by adding them again. If two possible assignments to the missing sites differ at j and give the same remainder, the extended names of the sites where they differ cancel. The last coordinate says there must be evenly many of them. This contradicts the condition. Thus the setting is determined.

There is also a direct way to choose the contacts. Find a combination of the retained parity switches in which j contributes and the other missing sites do not. Such a combination exists under this condition. Take a maximal independent collection of extended names of the other missing sites. All their sums omit the extended name at j, or there would be a cancelling subset containing j. Add that name and extend the independent collection to a basis. Read the coefficient of j in this basis. It is a sum of original coordinates, zero on the other missing names and one at j. Subtract each accessible contribution to that coefficient. The residual bit is the required setting. When some other site is missing, this combination selects exactly a half of the sites, since it varies with at least one binary coordinate. When j alone is missing, an ordinary coordinate half suffices.

This criterion concerns a **guarantee across histories**. A particular passage may disclose more. It also depends on which actual contacts are possible. An inspector that cannot address these positions separately has a different task.

## 5. What would defeat the interpretation?

- **An extra signal.** Retain the actual number of Different settings. Given half 1s among the old readings and exactly one mistake, a count above half means the mistaken activity registered Different. A count below half means it registered Same. The additional inspections disappear for that demand. On four sites with one mistake, the count together with the starting parities identifies **all** the settings. It gives the value of the unique exception whose place is already known. That ceases to hold at eight sites. With no movement, let the 1s be at 000, 001, 100, 101 or at 010, 011, 100, 101. In both histories take the 1s of s to be the same as those of y except omit 100. The count is three, both P(y) are 000, both P(s) are 100, and both stop 100. An independent request for 000 needs opposite service. Giving access to j directly also changes the bound.
- **The limit on discrepancies breaks.** In the worked first history reverse only the four settings. The stopping part receives precisely the old signals. It stops C. C is now correct and the other three are wrong. The parities are mutually consistent. A change outside the assumed family need not announce itself. [The general obstruction](how-much-of-the-route.md) already applies if a second error is permitted.
- **A changed record after preparation.** On the square change only the effect at D after the original parities have been sealed, with service requested for C using the lower pair. Service switches and the original comparison at C does not. The second part could be reporting the present condition of D accurately and employing an old relation that no longer works. This is a different failure from an inaccurate present contact.
- **A competing route.** Substitute the motion preparation from the second worked history for the first, preserving the original input and the final contacts. The proposed part stops D instead of C. A mechanism consulting a separate log of movements could continue to stop C. Likewise, switch the recovered setting after the last contact and before service. Only a connection that depends on that switch must change its service. These are predictions for specified constructions. No such interventions were run.

### A second route to the same service

Suppose the stopping part discards c(s) and P(s) **after** it sends its instruction. The service part still receives the final half parities, the motion connections and the instruction specifying the set E of stops. For each half, the parity of the earlier settings equals the corresponding parity of the original second readings changed once for each stop in that half. Indeed

**P(s) = L⁻¹(P(z)) ⊕ the sum by ⊕ of the names in E.**

Also c(s) is the parity of the number of stops. Thus the same relation can be recovered without preserving that particular starting record after stopping. Even this route can depend on the earlier comparisons through the instruction.

Changing only D, or changing the final service switch, does not separate these two procedures. After the stop has been fixed, reverse **only** the retained lower-row parity. Keep the stop, memory of motion, returned contacts and D still. The direct use of that parity now reverses service at C. The reconstruction using E leaves service alone. Conversely, keep the initial record and the independently requested site C fixed but switch the copy of E sent to service from {C} to the empty set. The reconstructed lower parity reverses and the direct one stays unchanged. The edits disturb an internal condition after it was formed. They are proposed tests of a pathway, outside the undamaged histories of the proof.

The distinction at the service gate is necessary if its only remaining historical input comes from the new preparation and the two settings require disjoint commands. A physically separate labelled register is one implementation. Other distributions of that distinction can serve equally well.

For the independent service demand, keep all original readings fixed, choose j, and compare a fully correct passage with one in which only the actual setting at j differs. A fresh correct comparison of the readings agrees in those two histories. The proposed service must differ. This separates the actual earlier act from merely repeating the original calculation.

The setting available at the end was produced from a present contact and something left over from earlier comparisons. A present-only description of those operations still fits. The account does not settle whether Ada takes the setting to be **hers**, whether the automatic interruption constitutes criticism, or what led to the supplied organisation. It says exactly what distinctions could control each use and where access to the past could be lost.
