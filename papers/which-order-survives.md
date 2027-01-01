# Which order survives?

1 January 2027 · [Start with four rows](can-two-blanks-be-equal.md) · [Try the argument](../reports/ada-as-a-whole/Trace.html#starts) · [An earlier occasion](when-the-next-reading-settles-it.md)

Two values pass through the same operation twice. The first ends at 0. The second ends at 1.

With just two values available we can tell which was which at the start. With three we can no longer tell either starting value. **Even so, we can still exclude the possibility that they started at 1 and 0 in that order.** With four values even that exclusion goes away.

One reason for studying this example is that a list of possibilities for each reading can lose something important. Even adding “the readings must be different” need not restore what was lost.

## The problem

There are n distinct values, including 0 and 1, with n at least two. A single unknown function f takes a value to a value from this same set. It has no other input, state or source of variation. Use it k times, with k a positive integer. Call the result of those k applications g. We are given g(a) = 0 and g(b) = 1. Each proposed pair of starts may use a different candidate f, but one candidate must serve both paths throughout. There are no other requirements on f.

*Which ordered pairs (a,b) work?* The following four cases exhaust the possibilities.

### 1. Equal starts never work

The replies would still agree at every step.

### 2. The exchange (1,0)

Write k as a power of two times an odd number. Let L be twice that power of two, including L = 2 when k is odd. **The exchange works exactly when n is at least L.**

Begin at 0. After k steps we must be at 1. After k more we must be back at 0. From the first step we are therefore on a cycle. Its length d divides 2k but does not divide k. Such a divisor must contain the full power of two in 2k, so the smallest d is L. Conversely put 0 and 1 opposite each other on a cycle of length L. The k steps go halfway round an odd number of times. This exchanges them. Fix any unused values.

For k = 2 the smallest cycle is 0 → 2 → 1 → 3 → 0. For k = 3 a swap works. For k = 4 we need eight values.

### 3. One start is the other path's end

Take (1,x) or (x,0) where x is neither 0 nor 1. We need three distinct points x → t → z under g. For (1,x) these are x → 1 → 0. For (x,0) they are x → 0 → 1.

This works if and only if at least one of the following holds.

- Some integer d with 2 ≤ d < n does **not** divide k.
- n does **not** divide 2k.

For the first condition, make a cycle of d values with t and z separated by k forward steps. Keep x outside it. On the cycle find the point s that reaches t in k steps. Set f(x) = f(s). After one step the path from x follows the path from s, so g(x) = t and g(t) = z.

For the second, use a cycle of all n values. Put x, t and z at positions 0, k and 2k counted round it. The condition ensures the three positions are distinct.

Now suppose both conditions fail. If f uses a cycle of all n values, 2k steps return every value to its start. Otherwise every cycle has length less than n and divides k. Also k ≥ n − 1. By k steps every starting point has reached a cycle, since there are only n values to visit. Another k steps then leave that point unchanged. In the first case g(g(x)) = x, in the second g(g(x)) = g(x). Both forbid the three distinct points.

### 4. Every other unequal pair works

Fix 0 and 1. Send a to 0 and b to 1. In the remaining cases these instructions never conflict. Fix any unused values. One step suffices and further steps preserve the replies.

## The number of steps matters

| Values | Steps | Exchange | Three distinct points | Possible ordered starts |
| --- | --- | --- | --- | --- |
| 2 | 2 | No | No third value | 1 |
| 3 | 2 | No | Yes | 5 |
| 4 | 2 | Yes | Yes | 12 |
| 4 | 4 | No | Yes | 11 |
| 4 | 6 | Yes | No | 8 |
| 4 | 12 | No | No | 7 |

Six applications with four values are particularly revealing. A cycle of four allows the exchange. Every shorter cycle returns to its start in six steps, and a cycle of four returns in twelve. Consequently a path going from 2 to 1 and then from 1 to 0 in blocks of six steps cannot occur. Exchange and passage through three different values are independent restrictions.

**Change the grant.** Let the step number be available as an additional input. At the first step send a to 0 and b to 1. At every other step return the input unchanged. Every unequal pair now works. A device with changing internal state may also have more possibilities than our one-input rule. A record with repeating column headings does not establish that either exclusion holds of such a device.

## Counting the fillings

For two steps write the paths a → x → 0 and b → y → 1. We count assignments of the four blanks. A filling must have a ≠ b and x ≠ y. An overlap between the two sets {a,b} and {x,y} requires the two instructions for that input to agree.

| Number of shared values | Why | Number of fillings |
| --- | --- | --- |
| 0 | All four inputs are distinct. | n(n−1)(n−2)(n−3) |
| 1 | a=x forces x=0, a=y forces x=1, b=x forces y=0, b=y forces y=1. In each case two further distinct values must be chosen. | 4(n−1)(n−2) |
| 2 | On this pair f must be a permutation whose square has image {0,1}, so the pair is {0,1} and the order at the start is (0,1). | 2 |

Thus we have 2, 10 and 50 fillings for two, three and four values respectively. These counts do not measure the plausibility of any history.

For a fixed unequal (a,b), let [P] be 1 when P holds and 0 otherwise. The three counts in the same order are

- D = (n−2)(n−3).
- E = (n−2)([a=0]+[b=1]) + [0 outside {a,b}] + [1 outside {a,b}].
- F = 2[(a,b)=(0,1)].

For E, the same-side overlaps fix a=0 or b=1 and allow n−2 choices for the remaining intermediate. Each opposite-side overlap fixes that intermediate outside the starting pair. This explains the last two terms. For a complete function, each argument absent from the four rows has n possible replies. The number of functions is D n^(n−4) + E n^(n−3) + F n^(n−2), omitting empty classes. With four values and starts (2,3), four fillings give ten functions.

## What was checked

[The independent finite calculation](../tools/ada_trace/check_orders.js) lists all 873,611 functions for n from 2 to 7, follows each for 1 to 24 steps and compares their possible starts with the [construction](../tools/ada_trace/orders.js). The changed-step case is checked against the direct proof above. Together these give 6,672 pair checks. Every accepted pair includes two paths which can be followed step by step. For 36 small settings the ordinary worksheet also checks every filling. The proofs carry the claim beyond those ranges.

This is a statement about what the given relationships permit. In particular we supplied which reply continued which path, the range and the constancy of the rule. The calculation neither supplies an account of how a machine obtains those relationships nor establishes that it used the surviving restriction.
