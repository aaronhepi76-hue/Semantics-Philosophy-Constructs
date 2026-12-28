# B2, revision 1 — Review of the two rounds and of A1

I read plans 00–03 and A1's note and check.py. The checks below are deductions from those inputs. I did not run a program, read the historical records, or inspect the new receiver. The old totals were known before this review.

## 1. What 02 actually forces

The supplier promises a whole ordered prefix term $w$ containing every mark. Write $n=|w|$, $K=n-1$ or a separately guaranteed bound, $z$ for the final mark and $d$ for the fixed malformed reply. All positive and zero arities are fixed per mark. Valid arguments deliver exactly the values used by the parent. A nondefault reply certifies a term. A default reply does not certify invalidity. Let $q(v)$ be the sum of arity minus one over the marks of $v$. Complete terms have weight $-1$. Completeness additionally requires nonnegative weight on every proper prefix.

The calibration is sound. The last mark is a leaf and $zz$ is invalid. In fact any doubled single mark is invalid by parity of its weight. If $z$ gives $d$, a shortest nondefault term has only default children, if any. Replacing them all by $z$ makes the first search exhaustive. With no success the nondefault language is empty.

Write $B$ for the nondefault term found. The following calculations check arity forcing even for a proposed division into blocks that might be wrong.

* If $z$ gives $d$, each block in round one is complete. The weight of a query at $g$ with $k$ blocks is $-1+r(g)-k$.
* Otherwise $B=z$. If $m$ of the $k$ blocks are $g B^k$ and the rest are $B$, total weight is $-1+(m+1)(r(g)-k)$. A nondefault reply forces $r(g)=k$. At the true arity either the all-$B$ word already succeeds, or that same word supplies a valid representative of $d$. Every possible nondefault root is found. This last step uses two values.
* Round two uses the already fixed $g$ at its true arity. Substituting $m>0$ copies of $t z^j$ for as many $B$ blocks gives weight $-1+m(r(t)-j)$. Thus a success fixes $r(t)=j$. If a nondefault term contains any default subterm, somewhere on that path a parent returns nondefault with at least one default child. Its head was found in round one. Every unfixed head gives $d$ on every reachable input. At each default child position use the same whole $t z^{r(t)}$, leaving $B$ at all remaining positions. This finds every unfixed mark. If there is no such parent, all marks inside nondefault terms already occurred as nondefault roots.

The genuine bound per act is $\max(2,1+K(K+1))$. In the first branch $|B|\le K+1$. In the second branch $|B|=1$ and $|g B^k|\le K+1$. Every block in round two is also at most $K+1$. For $K=0$ the stated exception for calibration is needed. This bounds length, with potentially exponentially many choices of blocks. A smaller cap is a further grant unless deduced. Failures at an unjustifiably small cap cannot certify absence.

The literal family in 01 has context length at most $1+(K-1)(K+1)=K^2$ excluding its hole, so the separate $2K^2+1$ bound holds for $K\ge1$. The finite rank warning is real. With one dark atom $z$, unary negation $a$, $w=az$ and $K=1$, the only nondefault word in that family is $az$. Its one count equation does not fix both arities over the reals. The leaf fact fixes the missing degree of freedom. Longer words such as $aaaz$ supply it as well.

Without a promised whole but with known alphabet and bound, each possible atom may be tried in the initial search. No terms at all is possible if there are no leaves. Calibration needs only a doubled mark. In the suggested extension using $B$ throughout, $B$ can be long in either branch. The straightforward upper bound becomes $\max(2,1+K(1+K(K+1)))$. The quadratic estimate from 02 does not follow for that literal extension. With neither opening nor bound, any mark absent from all nondefault replies so far can be assigned any arity exceeding the longest act so far. Every tried word containing it then fails. The other replies are unchanged. No such arity is fixed at that finite stage.

## 2. Which alternatives survive forever

Let $P$ be the marks anywhere in any nondefault word. Round one's roots together with round two give precisely $P$. All arity vectors compatible with the entire contact are exactly the nonnegative integral vectors agreeing on $P$ and keeping $w$ whole, subject to any genuine separate cap. The whole requires total weight $-1$ and all the proper-prefix inequalities. A feature is recoverable precisely if constant over this joint set. Taking independent per-mark ranges can introduce spurious combinations.

To see sufficiency, when $P$ omits a mark, $w$ defaults. A default subtree inside a nondefault term could be replaced by $w$, contradicting omission. Thus in the Boolean case every visible head gives nondefault on its all-nondefault tuple, and no head can give nondefault on a reachable tuple containing $d$. The nondefault language is exactly the complete terms over $P$. Give all missing heads constant $d$ and make each visible head return nondefault exactly on the all-nondefault tuple. This realizes every allowed arity vector, including the case $P$ is empty. When all marks are exposed the vector is already fixed.

Distinguish arity from table recovery. If both bits occur on terms, every tuple is reachable and the full contact fixes each table at a fixed arity. In the omitted-mark case with some nondefault term, both bits occur and the construction above is forced. If only one value is reachable, table cells off its constant tuple are unconstrained. The finite rounds themselves need not recover all operations even when the full contact would. For example take $w=hgx$, with $x=1$, $d=0$, unary negation $h$, and unary $g$ either identity or constant one. All three arities are found in round one. The rounds agree in both worlds because the true unary tests for $g$ use only $x$ or $gx$, both giving one. The opening agrees too. The untried $ghx$ separates the tables.

## 3. More than two values, one faithful contact

The exact arity characterization above survives arbitrary finite value sets. In fact the unlimited argument needs no size bound. A candidate $s$ satisfying the count equality $q_s(U)=-1$ for every nondefault word $U$ has the correct arity on $P$. If $U=C[v]$ and $v$ is a true subtree, first use $v$ itself if nondefault. Otherwise the context on valid inputs sends $d$ to a nondefault value. Either $C[U]$ is nondefault or it has value $d$ and $C[C[U]]$ is nondefault. Their weights give $j q_s(C)=0$ for $j=1$ or $2$, and hence $q_s(v)=-1$. Subtracting child weights gives the arity of each head inside $U$.

Two qualifications matter.

* Omitting the test on $v$ itself is no longer sound. Take $d=0$, $x=1$ and unary $h$ sending $1$ to $2$ and both other inputs to $0$. In $U=hx$ the true $x$ fails both wrapped tests. Testing $v$ as well restores the earliest-passing endpoint rule. A pass only forces weight $-1$.
* If $P$ omits a mark, not every complete term over $P$ need return nondefault. Preserve the original visible operations and assign each omitted head constant $d$ at its new arity. A new term with omitted marks has the value of an old term obtained by replacing each maximal omitted-root subtree by $w$. That old term contains an omitted mark and therefore defaults. A word with only visible marks parses and evaluates as before. This proves sufficiency for all words. More precisely, all reachable values have common representatives across possible worlds, namely nondefault words and, in the omission case, $w$. Visible tables are fixed on these reachable tuples. Missing heads must return $d$ there. Values on other tuples may be arbitrary.

A three-value failure of 02 itself uses $w=fghx$, $d=0$, $x=1$, unary $f$ always zero, unary $h$ sending $1,2$ to $2$ and $0$ to $0$, and unary $g$ sending $2$ to $1$ and other inputs to $0$. The actual $ghx$ returns one. Yet $gx$ and $ggx$ default, and round two cannot reveal $g$ through $h$ because $h(0)=0$. The same opening and all those probes also fit binary constant-zero $f$ and leaf $g=0$. They disagree on $ghx$. Here $gx$ is a default term over visible marks alone. These are failures of the particular procedure and the Boolean language description, while the characterization by $P$ remains exact.

A finite replacement procedure works even if the finite number $M$ of values is unknown. For nondefault $w$ use the three interval probes above on $w$, of length at most $3n-2$. Otherwise begin with the guaranteed valid representative $w$ of $d$. In sweeps, try each head with each number of arguments up to $K$, using all ordered tuples of the representatives known at the start of that sweep. Keep one whole witness for each new nondefault value. Stop after a sweep finding no new value. By structural induction the retained values are then all reachable, and all nondefault roots have been found at their true arity. If a successful tuple included $d$, remove one such argument to obtain a context $D$ that takes $d$ to a nondefault value. Test each $t z^j$ alone and in $D$. The true arity passes and no other can. Without such a context the roots already give $P$.

For $K\ge1$ let $R_0=n$ and $R_{i+1}=1+K R_i$. At most $M$ sweeps including the final unchanged one suffice, with word lengths at most $R_M$. Replacing one argument of a successful final tuple by $t z^j$ stays within this bound since $j+1\le n$ when using the opening's cap. Use the smaller of any given cap and $n-1$. Calibration is separate. For $K=0$ the opening is a singleton. No equality of underlying values may be concealed by a coarser report in this argument.

## 4. A1 checked by a hand count

Normalize the actual default to zero by renaming the two values throughout every table, reversing input as well as output labels when necessary. Write $x$ for the actual one atom and $y$ for the actual zero atom. Thus each normalized case represents one case per default. Actual $q,r$ are binary. The opening is $qrABz$ where $A,B,z$ are atoms and both atoms occur. These are facts used by the investigator to count the old cases.

### The first 91 changes

In A1's probes the final mark varies freely. A change occurs exactly when some completion returns one, since completing with a true nonleaf always gives zero. The test applied to a rival merely requires **some** completion to parse. It does not require the rival's chosen completion to be the actual successful one. Reading the three prefix lists in check.py, the only prefixes capable of change are

* empty,
* $h a$ for either head $h$ and either atom $a$,
* $qrab$ where $ab$ is $AB$ or differs in one position,
* $hhAB$ for either head.

Indeed all complete actual terms have odd length. The length-three probes include both argument rows for both heads. For $q$ replace positions two through four, and for $r$ use the substring beginning at $r$, the replacement of positions one through three, and the repeated final atom. Length-five probes can change only with two initial heads and three atoms. Replacing one mark of the opening gives the last two displayed families. The other length-five prefixes have at most one true head.

Let $t$ be the atom different from the last $z$, let $m$ count $t$ in $AB$, and write $a,b,c$ for the rival arities of $q,r,t$. The last mark is a leaf. Whole-word counting gives $a+b+mc=4$, with $a\ge1$ and $a+b\ge2$, and the usual positive open places on proper prefixes. If $c=0$, a single nonzero head forces that head binary and hence both. For a rival with $c>0$ the following rules suffice to reproduce the count.

1. Each nonzero head has just one active row $\rho_h$ (a first argument for which some output is one). An active $z$ row requires head arity two. An active $t$ row requires $c=1$ and head arity one, since the head must have a child. Both rows cannot work together.
2. When $q$ is nonzero, both neighbours of $AB$ obtained by changing one position must give $r$-output different from $\rho_q$. Otherwise a changed $qrab$ prefix would alter the number of $t$'s, making completion impossible. The unchanged $AB$ already has its promised completion.
3. If $a\ne b$, each nonzero $h$ must have $h(A,B)\ne\rho_h$. Otherwise a changed $hhAB$ would require $2r_s(h)+mc=4$, contradicting $a+b+mc=4$. When $a=b$, the duplicated-head prefix can be completed just like the opening.

Here is the number of normalized cases admitting a rival, counting each table pair only once.

| Actual nonzero heads | 001 | 010 | 011 | 100 | 101 | 110 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Neither | 1 | 1 | 1 | 1 | 1 | 1 | 6 |
| $q$ alone | 3 | 3 | 3 | 1 | 1 | 3 | 14 |
| $r$ alone | 3 | 5 | 5 | 1 | 1 | 3 | 18 |
| Both | 0 | 3 | 3 | 0 | 0 | 3 | 9 |

The column labels give $ABz$ in normalized bits. To check the entries, a nonzero row has three possible two-bit settings. For $q$ alone rule 2 requires row one. All three settings work except at $AB=10$, where rule 3 leaves only one. At $AB=11$ equal unary arities allow all three. For $r$ alone and $A=B$, only the $t$ row works and both heads can be unary. For unequal $A,B$ either row is possible but rule 3 applies. At $01$ row zero needs a one at that cell (two settings), and row one admits all three. At $10$ row zero is impossible and row one has one setting. With both heads nonzero the two neighbours force $\rho_q=1$ because one neighbour is in the inactive row of $r$. At $A=B$ both heads must be unary, forcing $A=B=1$ and $r$ equal to AND. At unequal $A,B$ the heads have opposite active rows. Rule 3 then forces $AB=01$ and $r$ true only at $01$. In both surviving configurations $q$ has three choices. The arities described satisfy the opening's prefix conditions.

Thus $2(6+14+18+9)=94$ cases retain a rival and $3072-94=2978$ do not.

### Exact use of the old replies

The singleton $x$ fixes it as a leaf. If $y$ remains a leaf, a nonzero head is forced binary by a successful observed pair of atoms, and the other head follows. With both heads zero, every tail permits a different split of four child places between the heads. Only $x$ returns one. This gives twelve permanent ties.

If $y$ has children then $z=x$. Every observed head applied to a pair ending in $y$ must default. A one on $xx$ requires a binary head. A one on $yx$ requires a unary head and unary $y$. These cannot hold together. A unary $q$ with success on $yx$ is impossible because $yx$ and $qx$ give zero, so $qyx=1$ would force $qqx=1$, contrary to the old zero. Hence $q$ is zero or AND. The possibilities for $r$ are zero, AND, or the function true only on $yx$.

With one AND and one zero head, counting permits all three tails ending in $x$ when $q$ is AND and only the two tails with one $y$ when $r$ is AND. In each take $y$ unary, leave the AND head binary, and give the remaining head all places left over. Make the remaining head and $y$ constant zero. The only nondefault terms are formed from $x$ and the AND head. This gives ten more permanent ties. Two AND heads leave no place for positive $y$.

For the last possibility, $r$ is true exactly on $yx$ and must be unary in the rival. Since $rx=0$ and $ryx=1$, it exchanges the bits. The old $rrABx$ excludes both $xyx$ and $yyx$. In each case it actually returns one. For $xyx$ the rival finishes after $rrx$ and leaves extra marks. For $yyx$ the rival parses the whole unary chain, but $rryyx$ has the value of $yyx$ by two negations, and the observed $yyx$ is zero. For $yxx$, $ryx$ and the untried $rrx$ must agree in the rival. If $q$ is AND, $qryxx$ and $qrrxx$ must then agree in the rival, contrary to their old replies. These are 244 and 1507. For zero $q$ there is no such contradiction.

In the remaining two cases $q,r,y,x$ have rival arities $(2,1,1,0)$. The old replies fix unary $r$ to negation, $y(1)=0$, and $q(0,1)=q(1,1)=0$. Exactly three binary choices remain, $y(0)$ and the two cells of $q$ ending in zero. This can be checked directly in the prefix lists with tail $yxx$. The only complete non-$q$ words there in the rival are $x,yx,rx,ryx$. A complete $q$ word must have final child $x$. At length four its prefix is $qcx$ or $qrc$, and at length five it is $qcyx,qrcx,qryc$ or $qxxx$, with $c$ one mark. Checking the required number of leaves gives exactly that restriction on the second child. The true binary source gives zero on every $q$ word. Hence all eight assignments fit. The word $rrx$ distinguishes every one of them, and all words of length one and two have already been delivered. These are 52 and 3043.

This gives $12+10+2=24$ old ambiguities, leaving $94-24=70$ that the old records can already resolve after the first filter. The 22 permanent ties have explicit alternatives on all future words. The two remaining cases need a new contact under the stated old supply.

## 5. Code and attribution limits

A1's ordered-tree decomposition, stack parse and fit masks are consistent with the hand derivation. The first singleton fixes the malformed bit because the head of a length-five whole cannot be a leaf. The alternating columns represent all assignments to distinct positive-arity table cells, including unreachable cells. Intersecting the columns for every old reply is a joint test. This matters because local equality checks alone do not always suffice. The old positive filter is a necessary condition for a fit, so restricting the exact check to survivors loses none.

The saved-event checks in A1 test earlier references and recomposition, then compare offered substitutions with fits. Their evidential scope is conditional on the recorded event order, the supplied branch and a shared law. The numerical IDs of events, route totals and actual chronology were not independently replayed here. A held or altered contact cannot be treated as another free observation under the same source. With the shared law in case 52 the binary form would return zero on malformed $rrv$, so a free one would exclude it. Retaining both under the changed source demonstrates the narrower update rule.

The proposed receiver is supplied with enumeration of lengths and arrangements, block copying, comparisons, memory, and the use of arithmetic conditions after the two rounds. Its data-dependent witnesses, assigned arities and joint residual alternatives can be formed by that procedure. A proof of identifiability or my later reconstruction does not show that the earlier receiver formed those items or used them before an outcome. Establishing that stronger claim needs a saved dependency and an intervention on the retained item while the other grants are held fixed. No such empirical check was run for this review.
