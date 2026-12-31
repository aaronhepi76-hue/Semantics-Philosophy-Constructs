# Could the same visual sites send and receive?

31 December 2026 · Another construction to challenge. Three lights on n≥7, with the [same movement law](scope.md), fixed contacts apart from the pictures and a possible single later pulse. The picture checks are available. No trials of the following proposal yet.

The proposed [prepared routes](pass.md) use extra sites for every position and gap. We could get the same last response for three lights by a quite different route. Give the picture sites themselves the later contact. Use only twelve further sites regardless of ring size. Do any changing connections directly between the original places then matter?

## A different sufficient rule

Let A,B be the two triples. Let C and D say that A and B respectively are consecutive. Let O mean that the overlap is at least two places. For each pair of lit neighbours in B use the following rule.

* Unless D and O both hold, pass just when one of the two places was lit in A.
* If D and O hold, pass on both gaps if C holds. Pass on neither if C fails.

If the third place is separate, neither of the two endpoints can have sent it there. Exactly one old endpoint is needed for a single crossing. When the three final places are consecutive, rotate to 012. Their possible starts exhaust the following table. Each has two candidate predecessors. The two outside destinations cannot both use 1.

| Earlier | Passing gaps |
| --- | --- |
| {−1,0,1} or {1,2,3} | both |
| {−1,1,2} or {0,1,3} | neither |
| {−1,0,3} | 01 only |
| {−1,2,3} | 12 only |

All three Boolean conditions refer to the whole film. The choice of just one passing gap in the last two rows needs the local information as well. No time-specific record of an individual displacement figures in this argument.

## Exact proposed preparation

Use visual sites V and additional sites a,b,g,h,c,p,q,M,N,R,U,L. L stays quiet during operation. Put \(d=n+11\), \(t=1/d\), \(w=1/(n-3)\). Write \(W_{ij}=K-Q_{ij}\) for offsets on distinct sites. The mean of each row is K, except for h at K+2 and the unspecified row at L. Set the links to L to realise these means. Choose K large enough for every strength to be positive. All offsets are symmetric. Unlisted ones are zero.

* Between visual places set 4 for neighbours and −16 otherwise.
* From each V to a,b,g,h,p,q,M,N,R,U use respectively
\[
t,\quad t,\quad -t,\quad -2t,\quad 1,\quad 1,\quad
2/3+w-4-8t,\quad -5-8t,\quad -11t/2,\quad -7t .
\]
* Use \(W_{pc}=W_{qc}=1/2,\ W_{ac}=1/2-2t,\ W_{ah}=1-2t-3(n-3)t,\ W_{hR}=-4-t\).
* From M to p,q,a use 0,1,1. From N to p,q,a use 1,−1,−1. From each of M and N to each of U and h use \(-t/2\).

These are rational entries. To begin with treat the table as a grant. We must either construct a reachable replacement or leave that qualification explicit.

High contacts are bare letters, intermediate contacts in parentheses. All others stay low. A,B force those visual locations. A later single high contact s, if present, is at a visual site.

```text
 1 A a      2 B b      3 a        4 (V) g
 5 b        6 (V) h    7 g        8 (V) a
 9 (V)     10 (p) c   11 a       12 (V) g
13 h       14 (V) b   15 (V)     16 (q) c
17 b       18 (V) h   19 (a) c   20 c
21 (p q a) 22 (M N) c
23 s R     24 (h) U   25 (V M N) 26 (V) c
27 R h U   28 (V)
```

## Deductions for a check

At visits 4 and 6 each site receives a drive of at least t before the cost of having joined the earlier a or b pulse. That cost is 1/3 when present and defeats a baseline of at most 5t. Thus the complementary sets fire, writing g and h marks of size w. At 8 and 14 a drive of t less the corresponding mark recalls A and B. At 12 and 18 the repeated marks with a and b again select the complements. At this point each visual row has gained exactly four units, one from each picture together with its complement, twice.

At visits 9 and 15, the recalled triple and its companion act on the visual sites. A site seeing even one distant member receives an offset of −16 there, which the other inputs cannot overcome. Two near members in a consecutive triple excite its centre. A solitary pulse writes nothing. At 10 and 16, p and q therefore fire with c just for C and D respectively. At 19 the drive at a is \(1-2|A\setminus B|/3\), so it fires with c just for O. When c alone has fired at 20, the three responses at 21 indicate the complements of C,D,O. Consequently at 22 M fires for the exclusive-or comparison, N when no transmission is wanted, and neither when both gaps should pass. A coactive c ensures each such response gives its row one extra unit.

At 24 h has drive \(-2+t\) without a sender, t if the sender was in B, and \(t-2w\) otherwise. At 25 a valid sender receives \(-9t+2(4+1)t=t\), since it alone gained a fresh unit with R. No other visual site can fire. U and possibly h activate just the extra row previously increased at M or N, if there is one.

At 26 a lit neighbour i of a valid sender s in the M case has drive
\[
w-\tfrac23 [i,s\in A]-2w[i,s\notin A].
\]
These costs are on the actual connection joining the two visual places. They came from two coactivations of A or two of its complement. Neighbours in B have already paid 2/3 for that other picture in reaching the displayed value. N suppresses them all. Without M or N each lit neighbour can pulse. Dark places may also pulse at this intermediate visit. A response with c at 26 adds one more unit to the corresponding row. At 28 a nonsender's drive is
\[
-5t/2 + 3t[\text{pulsed at visit 26}]-2w[i\notin B].
\]
The source has a penalty of one on its link to R, larger than the effect of its additional row gains. Empty input or a sender outside B gives no final response.

The designer supplies the distinctions in contacts, geometry and timing, including the opportunities for complements to form. The only assertion here concerns their automatic use under those grants. An alternative field that does not use a direct visual link may be indistinguishable in its last responses.
