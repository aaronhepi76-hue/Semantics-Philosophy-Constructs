# How the order in which the records arrive changes what must survive

31 December 2026 · [Open the archived comparison](../reports/ada-as-a-whole/Trace.html#ages) · [The question](../agenda/ada-as-a-whole/return-to-the-ages.md) · [Two successive messages](one-process-two-records.md)

Suppose we are looking back at something Ada did. We can recover the three relevant pieces of information, but they can no longer be consulted together. The order in which we get them makes a considerable difference.

**It can be necessary to have 37 different messages available at one point even though 11 would have sufficed if exactly the same facts had been available together a little earlier.**

## 1. Whose problem is this?

The [original procedure](../experiments/late-reading/evidence/two_openings.py) had retained a set of ages, S. A new register received two entries, E and then L. When a delayed reading arrived, their ages were e and l. Both counters stopped then. After a return pulse, the program retrieved the retained set for that duration. Both ages could be checked against it. The matches supplied references to prepare expressions.

The earlier investigator held those references fixed and changed each immediate value in turn, checking the restoration each time. Did the expression change? This gives us two recorded answers. They are about the effect of editing **an immediate entry**. The separate issue of which outside property released the delayed value has [a different answer in some cases](../reports/late-reading/README.md).

Here are three rows of the [original table](../experiments/late-reading/evidence/pairs/later.csv). Count the heading as line one.

| Line | Ages kept S | Age of E | Age of L | Did editing E matter? | Did editing L matter? |
| --- | --- | --- | --- | --- | --- |
| 20 | 4 | 4 | 3 | Yes | No |
| 25 | 4 | 7 | 6 | No | No |
| 27 | 4 | 5 | 3 | No | No |

Now give **another reader** access to e first. It must leave a message before S is supplied. A second process gets only that message and S and leaves a new message. The last reader gets only the second message, l and which of the two edit effects it should report. There is no access to line numbers or any other input. The same two message rules must serve either use. All rules are deterministic and can be designed with knowledge of the table. Count possible message values, including any other state that could distinguish the past at each handover.

In lines 20 and 25 the process seeing e could use the same first message for 4 and 7. The last reader will get a clue about which it was. The possible L ages for 4 are 1, 2 and 3. Those for 7 are 4, 5 and 6.

In lines 20 and 27 the first message must distinguish 4 and 5. The next input is the same, the last input is the same, and the required effect of editing E differs. There is no other way for the difference to reach the answer.

The order in this problem is the examiner's choice. Ada already had S in the earlier procedure. There is no claim that she deliberately arranged the order, tried to minimise memory or answered a question about her own activity.

## 2. What was counted?

The [earlier calculation](keeping-the-use.md#1-what-the-old-records-tell-us) recovered 23 retained sets and 15 possible age pairs from 5,832 lines. In this particular table every set occurs with every permitted pair. For each triple the two effects are exactly whether e and l belong to S. The reader independently extracts the effects from the original and altered expressions, derives the ages from the signal records, and then checks this description on the rows.

E has age 4 through 9. L has age 1 through 6. E is one, two or three ticks older than L. Every pair of those ages meeting these restrictions occurs. The possible sets S are the empty set, a singleton age from 2 through 8, or one of the fifteen pairs. The 345 distinct comparisons keep references to all the original lines.

Here is the result of changing **only the order in which the examiner may consult the three inputs**.

| First | Next | Last | Least first count with room afterwards | Least second count with full earlier information | Least second count with the smallest first record |
| --- | --- | --- | ---: | ---: | ---: |
| Age of E | S | Age of L | 3 | 11 | **37** |
| Age of L | S | Age of E | 3 | 11 | **37** |
| S | Age of E | Age of L | 23 | 11 | 11 |
| S | Age of L | Age of E | 23 | 11 | 11 |
| Age of E | Age of L | S | 3 | 15 | 15 |
| Age of L | Age of E | S | 3 | 15 | 15 |

The first two rows show the [failure of the two separate counts to go together](one-process-two-records.md). For either of these orders the exact alternatives are as follows.

| Possible first messages | Fewest second messages | Fixed binary places for the first message | Fixed binary places for the second |
| ---: | ---: | ---: | ---: |
| 3 | 37 | 2 | 6 |
| 4 | 22 | 2 | 5 |
| 5 | 16 | 3 | 4 |
| 6 or more | 11 | 3 for six | 4 |

If the first process has two binary places, three and four possible messages fit equally well. Using the fourth possibility can save a whole binary place later. If each handover can carry four binary places, five first messages and sixteen second ones suffice. Three places at each cannot work, since even a complete earlier record leaves eleven possibilities to convey.

## 3. Why 3, 11 and 37?

### Three different first messages

At any fixed L age, the possible E ages must get different first messages. Some available S distinguishes any two such ages. For distinct ages through 8 a singleton suffices. To distinguish age 9 from another age, use the singleton for the other age.

The overlapping triples of possible E ages at L ages 3, 4, 5 and 6 force the following division if only three first messages are available.

| First message | E age if L is in the first range | E age if L is in the second range | Domain of L |
| --- | --- | --- | --- |
| A | 4 for L from 1 to 3 | 7 for L from 4 to 6 | 1 through 6 |
| B | 5 for L from 2 to 4 | 8 for L from 5 to 6 | 2 through 6 |
| C | 6 for L from 3 to 5 | 9 for L equal to 6 | 3 through 6 |

For example 4, 5 and 6 must be different. Then 5, 6 and 7 must be different, forcing 7 to share with 4. Continue through 9. The first message together with L determines E. So there is always a solution if the second process is free to transmit this first message together with S.

### Eleven when e reaches the middle intact

Fix e equal to 7. L can be 4, 5 or 6. If 7 is absent from S, any subset of at most two of these three ages can be present. There are seven such subsets. If 7 is present, at most one of the three can also be present. There are four possibilities. All eleven occur. Different choices disagree about E or about L at some common possible L age. This forces eleven second messages.

For sufficiency, report whether e belongs to S. Also report which of the possible L ages belong to S. To name each such age use its remainder on division by three. No two ages in any one permitted range have the same remainder. The final reader uses its L age to find the right place. The limit of seven plus four applies everywhere.

### Thirty-seven when e was reduced to three alternatives

The second process sees a first message and S. For each such combination write the two required answers against each L age for which the combination can occur. A dash means the L age is impossible. For instance, with A and S equal to {4}, editing E matters at L ages 1 through 3 and ceases to matter at 4 through 6. Editing L matters only at 4.

Compare the lists **only where both are defined**. Disagreement there requires a different message. Identical lists or a shorter list that is simply a restriction of a longer one can share.

| First message | Different lists within that message | Already covered by longer lists | Additional messages needed |
| --- | ---: | ---: | ---: |
| A | 19 | 0 | 19 |
| B | 17 | 5 | 12 |
| C | 12 | 6 | 6 |

The number in the last column adds to **37**. The argument is exact because the three domains are nested. Once a shorter list fails to match any earlier list on its domain, it disagrees with **each** of them at a common L age. No later extension of an earlier message can remove that disagreement. The shorter lists which agree with a longer one can use its message. The last section derives the count a second way.

A simple way to check the first row is to ask which memberships A can expose. They are exactly the ages 1 through 7. The projections of S on these ages comprise the empty set, the six singletons 2 through 7 and the twelve pairs ending at 4, 5, 6 or 7. For the other two rows take the memberships on ages 2 through 6 and 8, or 3 through 6 and 9 respectively. Reading the E answer at each possible L age is essential when checking whether a list is already covered.

In B the five lists that can share with A have no E effect. The subsets of possible L ages with an L effect are ∅, {2}, {3}, {6}, {3,6}. In C the six lists already covered also have no E effect. Their L subsets are ∅, {3}, {4}, {5}, {3,4}, {3,5}.

## 4. The cases in between

Two E ages can share a first message exactly when their possible L ages are disjoint. When they overlap, the singleton argument defeats sharing. When disjoint, the final L reading can resolve the ambiguity if the second message can transmit the first group together with S. Consequently shared pairs have ages differing by at least three. No three can be put together. All first divisions can now be listed.

In the table, “47” means ages 4 and 7 share one first message. Omitted ages have their own messages. Each row gives the **exact** second count for that particular division.

| First count | Pairs put together | Second count |
| --- | --- | ---: |
| 3 | 47, 58, 69 | 37 |
| 4 | 48, 59 | **22** |
| 4 | 49, 58 | 23 |
| 4 | 48, 69 | 25 |
| 4 | 47, 69 | 27 |
| 4 | 58, 69 | 28 |
| 4 | 47, 59 | 29 |
| 4 | 47, 58 | 34 |
| 5 | 49 | **16** |
| 5 | 69 | 18 |
| 5 | 59 | 19 |
| 5 | 48 | 22 |
| 5 | 58 | 23 |
| 5 | 47 | 25 |
| 6 | None | 11 |

The [reader](../reports/ada-as-a-whole/Trace.html#ages) exposes the two parts of the proof. For each first division, take the lists of required answers as in section 3. The [generator](../tools/ada_trace/age_proof.py) supplies a list of messages that can cover all these requirements and a list of that many situations which must receive different messages. The [independent check](../tools/ada_trace/age-check.js) needs no search for the smallest code.

1. Enumerate every division of the six ages, up to the names of messages. For each pair of ages in a common group, look for conflicting recorded results at equal S and equal L. Of the 203 divisions, 15 survive. Check that each is covered exactly once.
2. For each situation consisting of a first message and S, find a proposed second message giving the required answers at **all** possible L ages for that situation. Assign the first such message. Check the assignment against every original row. Thus the second process can send its message before L is known to it.
3. For each pair in the supplied list of situations requiring different messages, find a common L age at which the required answers differ. Check that the list has as many members as there are messages in step 2.

These two bounds meet in all fifteen cases. Step 3 would not always be sufficient in other problems. A family can require more messages than any collection of mutually disagreeing pairs would establish. In that case this particular certificate would fail and a further argument would be needed. In the present comparison the reader checks 4,429 conflicting pairs and 87,480 line assignments across the fifteen divisions. These are repeated checks on **one** set of 5,832 rows.

A first calculation reached 22 in the 48, 59 case. During the build a change in the order of tied choices yielded 23. It was a perfectly serviceable answer to “can we do it with 23?” There was no correspondingly large set of forced disagreements. Trying to extend the smaller incompatible set into a working rule gave 22. The failure of a search for a lower bound alone would have proved nothing about the existence of a smaller construction.

## 5. The other orders

If S comes first, every two distinct sets can be separated by some common permitted pair of ages. One of the two edits will expose the difference. So all 23 sets must remain distinguishable. Sending the whole set also lets the second process implement the eleven-message rule.

If S comes last, every two distinct pairs of ages can be distinguished by some retained set. Thus fifteen second messages are necessary. Given the three first messages A, B, C and the other age, the middle process can identify the age pair and send it. The final reader checks the appropriate age against S.

Finally, exchange E and L and replace each recorded age by ten minus that age. The 23 sets and the permitted pairs go into themselves under this operation with the roles exchanged. Each pair of required answers is reversed. The reader verifies the reflected comparison on the distinct rows and checks the staged procedures in all six orders. We need no symmetry of the number of archived repetitions of each row.

## 6. Does the effect depend on these particular ages?

Consider a mathematical extension of the table. Allow L ages \(1,\ldots,n\), E ages \(k+1,\ldots,n+k\), and a separation of \(1,\ldots,k\) with \(k\ge3,\ n\ge2k\). Allow all these pairs. Take S to be the intersection of any two admitted pairs regarded as sets, repetition permitted. Let every such S occur with every age pair. Require the two membership answers as alternatives on every row.

These sets are the empty set, all singletons from 2 through \(n+k-1\), and every admitted pair. Repeating a pair keeps both ages. The extremes appear in only one pair each. Every intermediate age belongs to at least two pairs and can be retained on its own. Two disjoint pairs exist.

**With the E age fully available at the middle step**, the second count is

\[
                     2+2k+\binom{k}{2}.
\]

Use the eleven-message argument with remainders modulo \(k\). At \(e=2k+1\), the possible L ages are \(k+1,\ldots,2k\). With E absent any zero, one or two of these can be present. With E present any zero or one of them can be present. These possibilities give both the lower bound and the construction. The count is independent of \(n\).

**With just the smallest first transmission**, exactly \(k\) first messages are needed. Sliding windows of \(k\) possible E ages force the residue classes modulo \(k\), since each successive full window drops one age and adds one age that must inherit its label. The second count is

\[
                  3nk+n-3k^2+2k-2.
\]

The arithmetic follows below. First consider what the growth means. For a fixed separation limit, the smallest first count stays fixed and the smallest second count on its own stays fixed. Insisting on the smallest first count nevertheless makes the second count grow without bound.

### Why the second counts grow

Index the classes by \(i=1,\ldots,k\), with first possible E age \(k+i\). The last ages for that class are exactly \(i,\ldots,n\). The E answer on this domain can change only at \(k+i,2k+i,\ldots\). Two different classes have different possible places of change. On any shared domain both still encounter all their possible E ages. Even the first range extends through \(k\).

If two lists from different classes agree on their common domain, their E answers must therefore both be constant. They cannot both be yes. Each class has at least two E ages. To cover them all S would have to consist of exactly the two ages of that class. The first of these ages, \(k+i\), occurs in the common L domain and distinguishes the two sets. Consequently **any list with even one E yes is exclusive to its own class**.

Within a class the answer list records just the projection of S onto that class's possible E and L ages. Count distinct projections giving at least one E yes across all classes.

* There are \(n-1\) singleton projections, one per E age except the greatest. The greatest occurs only with L age \(n\), visible in its class.
* Every admitted pair has one occurrence in the class of its upper age. Its lower age is always visible there. The number of such pairs is \(kn-k(k-1)/2\).
* A pair can occur again in the class of its lower age if both ages are in \(k+1,\ldots,n\) and their difference is less than \(k\). If the upper age is above \(n\), only its own class can see it. A difference of \(k\) puts the ages in the same class. These additional occurrences number \(\sum_{d=1}^{k-1}(n-k-d)\).

For the lists giving **E always no**, let T be the L ages at which the L answer is yes. The possibilities are the empty set, singletons 2 through \(n\), and all the \(k(n-k)\) admitted pairs within 1 through \(n\) except \(\{1,k+1\}\). Age 1 can be seen only by class 1, in which its compulsory partner would give an E yes. Every other listed T is attainable. Take S equal to T. Use a class with index no greater than the smallest member of T and with no E age in T. For a smallest member 2 at most one of classes 1 and 2 is ruled out. For a smallest member at least 3 at most two of the first three are ruled out.

One message per T suffices. To see that they are all needed, choose the earliest eligible class for each T, including class 1 for the empty set. If distinct choices with indices \(i<j\) agree on the shorter domain \(j,\ldots,n\), the later T is a subset of the earlier one. Class \(i\) was therefore eligible for the later T already. This contradicts the choice of \(j\). Distinct T's chosen in the same class disagree directly. This adds \(n+k(n-k)-1\) messages. Adding the four counts gives the formula. For \(n=6,k=3\) the summands are 5, 15, 3 and 14. Their sum is 37.

### Can we put a fixed bound on both records by avoiding the two extremes?

No. In fact if \(m\) first messages and \(b\) second messages suffice, then

\[
                                 mb\ge n.
\]

Some first message covers at least \(\lceil n/m\rceil\) E ages. Their L domains have to be disjoint. For each of those E ages other than the greatest possible age \(n+k\), take its singleton for S. Also include the empty set. Within the chosen first message these situations all require different second messages. Give an L age possible with one of those singletons' E ages. It singles out the same E age for all these situations. The E effect distinguishes that singleton from every other choice. This gives at least \(\lceil n/m\rceil\) second messages, including the case where the exceptional greatest age occurs in the group.

For fixed \(k\) the product bound has the right order of growth. Here is a construction. For \(k\le m\le n\), split the consecutive E ages into \(\lfloor m/k\rfloor\) intervals as evenly as possible, of length at most \(r=\lceil n/\lfloor m/k\rfloor\rceil\). Send the interval and the remainder of e modulo \(k\). These together take at most \(m\) values.

The second process knows the interval. Discard members of S outside that interval and the \(k\) positions immediately below it. Every possible E and L age for this message lies in the retained window of at most \(r+k\) consecutive integers. Keep the remainder of e modulo \(k\), together with the following description of what remains of S.

* The empty set has one label.
* A singleton can be named by its remainder modulo \(r+k\).
* A pair can be named by the remainder of the smaller age modulo \(r+k\) and the positive gap of at most \(k\).

The last reader can recover e as the unique integer among \(l+1,\ldots,l+k\) having the reported remainder modulo \(k\). It can check both memberships by remainders modulo \(r+k\). There can be no collision among the possible ages inside the single window used by the second process. The final reader need not know which window that was.

Thus \(k[1+(k+1)(r+k)]\) second messages suffice. For a fixed \(k\) this is at most a constant times \(n/m\). Taking \(m\) of order \(\sqrt{n}\) makes both message counts of order \(\sqrt{n}\) for large \(n\). The product bound proves that no smaller order can bound both.

This last claim counts **distinct states**. For fixed-width binary records it amounts to a largest width of half the logarithm of \(n\) to base two, up to a bounded number of bits for fixed \(k\). It assumes direct access to each input when it arrives and counts neither the encoding of an input itself nor the work done inside a step.

## 7. What could this explain about a reasoning machine?

The minimum at any one place can be misleading even when it was derived correctly. It may depend on another place having preserved a great many possibilities, or on another place being able to receive information in an order the proposed mechanism does not permit. This extends the earlier [argument about which record survives](what-must-survive.md#2-what-does-it-cost-to-forget).

There is also a positive possibility. A process can retain a distinction briefly, make a different act possible elsewhere, and then lose the distinction without harming the act. Requiring every earlier detail to remain independently recoverable can be excessive. On the other hand, if the later activity becomes an inquiry into how that act was produced, the information needed can change again.

The example concerns a reconstruction of the consequences of two specified edits. The edits, their meaning and the possible questions were supplied by an investigator. The historical mechanism supplied the expressions and their differences. A procedure for reading the consequences still leaves us to explain how any machine comes to treat one of its own earlier operations as a problem worth investigating.
