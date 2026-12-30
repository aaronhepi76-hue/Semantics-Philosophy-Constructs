# Five helpers and an undirected ring

30 December 2026 · Proposed construction. [Why try this?](around.md) · [Possible defeats](refute.md) · [Ordinary rule](../../papers/what-one-site-can-reveal.md)

## Supplies

There are n≥5 places on a ring and five further sites H, B, C, L, Y. Each row has D=n+4 other sites. Each site uses its old links and the previous pulses. At intermediate intensity it pulses just when the sum over the other previous pulses of its own row mean minus the corresponding link is strictly positive. Ties are quiet. High always fires and low never fires. A new pulse set of size k≥2 adds 1/(k−1) to each of its internal links. A singleton adds nothing. An empty contact clears the pulses without touching the links. All sites have this one rule.

Put m=⌊D/2⌋−1 and w=m/(D−1). Force the following static groups from blank, high at the named sites and low elsewhere. No intermediate is used here. Within each row of the list take all examples. The order has no effect once the pulses clear.

* Every unordered nonadjacent visual pair once.
* For every visual i, the triples iHC and iBL once each, the pairs iH and iB once each, and iL three times.
* HC another D times and YH once.
* All sites except B together m times. Clear.

Every visual then has row sum D+m. Its links to H,C,B,L,Y are respectively \(3/2+w,1/2+w,3/2,7/2+w,w\). Its link to a neighbour is w, to any other visual site \(1+w\). The preparation supplies the **absence of the extra unit** between neighbours. It does not show how contact with neighbouring lights would produce it. The whole table respects every rotation and reflection with all helpers fixed individually.

## Write the film

Give four successive forced pairs aH, bB, cC, dH. Clear. Only the visual positions vary. The same H signal accompanies the two outer pictures. B accompanies the second and C the third. The spatial ring and this timing are supplied. There is no array of helpers with a copy for each place.

## Launch and continue

Force HC. Then for exactly n−1 contacts give H high, all visual sites intermediate and everyone else low. Call a visual site's increase in row sum since preparation Δ and its increase on its H link h. Before the first response Δ=1 on the four flashed sites and zero elsewhere. With HC pulsing the drive at i is

\[
 2(\Delta_i-w)/D - [i\in\{a,c,d\}].
\]

Only b responds. It shares a new unit with H. The drive with H and a visual j pulsing at the preceding step, for any other visual i, is

\[
 1/2+2(\Delta_i-w)/D-[i\text{ is not adjacent to }j]-h_i .
\]

For j itself, or for everyone when only H was pulsing, it is \(-1/2+(\Delta_i-w)/D-h_i\). Initially \(0<w<1/2\) and a or d has h=1. Each position can be reached at most once. Indeed, assuming the increments so far are at most two, any blocked, visited or nonadjacent candidate with i different from j has drive at most \(-1/2+4/D<0\). The previous position itself also has negative drive. A fresh unblocked neighbour has drive at least \(1/2-2w/D>0\). At launch one way out of b is blocked by a and thereafter the way back is blocked by the preceding visit. Thus exactly one fresh neighbour continues the sequence until there is none. Each new visit adds just one unit to that row and its H link, preserving the induction bound. H then continues alone.

In the numbering a=0,b=1 the visual sequence is 1 through d−1 and then silence. It reaches c precisely in the case given by the [geometric argument](around.md).

## Use and use again

1. Clear. Force B alone. Give the visuals intermediate, all others low. Drive is \((\Delta_i-(D/2-m))/D-[i=b]\). The threshold in the numerator is 1 or 3/2. Only a visited c can respond. A single increment at threshold 1 is insufficient. No visual has to be addressed.
2. Give C alone intermediate. The drive with c pulsing is \((n+2-D/2-w)/D>0\). It includes both the extra HC launch and the cC exposure. Without a pulse the drive is zero.
3. Give L high and Y intermediate. If C was pulsing, Y has drive \((1-w)/D\), from one YH and m group exposures. Otherwise its drive is zero. The YL link gains one only if c was reached.
4. Clear. Force L alone. Give H high and Y intermediate. Before this last response Y has drive \((1-w)/D\) if YL did not gain a unit. If it did, add \(1/D-1\), making the drive negative. Hence the contact strengthens **YH only on opposition**.

Only the indicated sites have high or intermediate contacts. The same schedule is used for all films of a given size. The number of subsequent steps depends on the size. All helper pulses before the response at C are prescribed. It would be circular to claim that the five helper roles arose through watching the pictures.
