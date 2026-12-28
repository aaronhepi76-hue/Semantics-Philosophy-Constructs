# A2, revision 1 — What the contact determines

This is a first-pass proof from the stated rules. It uses no empirical trials.

## Claim and assumptions

The alphabet is exactly the marks in a supplied nonempty complete prefix term $w$, of length $n$. Each mark has one fixed nonnegative arity and one fixed total Boolean operation of that arity. A contact $g$ gives the resulting bit on one whole term and one common default bit on every other nonempty word. The receiver may submit arbitrary nonempty words over the alphabet. Order, repetitions and word boundaries are available.

Write $d=g(ww)$ and call this default bit dark and the other bit bright. Let $E$ be the words returning bright and $P$ the marks occurring **anywhere** in words of $E$. For an arity vector $r$, put

    q_r(v) = sum over positions i of v of (r(v_i) − 1).

Let $F$ contain exactly the nonnegative integral vectors with $q_r(w)=-1$ and $q_r(p)\ge0$ on every proper prefix $p$ of $w$. These are the possible arities before considering the contact. One initially open place, changed by $r(a)-1$ on reading a mark $a$, proves both directions of this completeness test. In particular $q_r(ww)=-2$, so the default probe is sound. If $a$ occurs $c_a$ times then $r(a)\le\lfloor(n-1)/c_a\rfloor$. Thus $F$ is finite.

**Exact answer.** For true arities $r$, the arities of all systems with the same supplied word and the same full contact are precisely

    { s in F such that s(a) = r(a) for every a in P }.             (1)

Equivalently, intersect $F$ with just the linear equalities $q_s(u)=-1$ for all bright words $u$. Even prefix checks on those additional words are unnecessary for this characterization. The guarantee about $w$ and the common default are essential inputs to the stated test.

## Necessity, including a buried mark

Take any bright term $U$ and any one of its actual subterms $v$. Write $U=C[v]$, where the one-hole context $C$ consists of the unchanged left and right fragments. Write $q_s(C)$ for their combined weight. On valid term replacements the surrounding operations give a fixed map of one bit to one bit.

At least one of $C[U]$ and $C[C[U]]$ is bright. If the first is dark, $v$ must be dark because substituting the same bit would have preserved brightness. The first replacement then has the bit of $v$, so the second is bright. All replacements in this argument are complete terms.

For any $s$ obeying the bright-word equalities, the bright replacement has weight

    −1 = q_s(U) + j q_s(C) = −1 + j q_s(C),    j = 1 or 2.

Hence $q_s(C)=0$ and $q_s(v)=-1$. Apply this to a node $a$ and each of its $k$ true child terms. Subtracting child weights gives $s(a)-1=-1+k$. Thus every occurrence in every bright term forces its arity. The argument uses two values. With more values the second substitution need not restore the original value.

## Sufficiency and the failure of further distinctions

If $P$ is the whole alphabet, necessity has already left one vector. Otherwise $w$ contains a mark outside $P$, so $w$ is dark. No bright term can contain a dark subterm. Replacing such a subterm by $w$ would preserve the parent computation all the way to the root, giving a bright word containing the missing mark.

Consequently every mark of $P$ returns bright on an all-bright input, including the empty input for a leaf. By induction $E$ is exactly the complete terms made solely from $P$ with its fixed arities. This also covers $P=\varnothing$, when there are no bright terms. For any $s$ in (1) give each mark the operation that returns bright exactly when the mark belongs to $P$ and all its children are bright. Return $d$ otherwise, including on invalid words. This realizes the identical contact on **every** word and preserves completeness of $w$. This construction proves sufficiency against even adaptive, unbounded experiments.

For example, with $w=abx$, let $x$ be a bright leaf and let $a,b$ always return dark. Arity triples $(1,1,0)$ and $(2,0,0)$ give respectively $a(b(x))$ and $a(b,x)$. Only the one-letter word $x$ is bright in either. The interval $bx$ is a subterm in only the first parse. Conversely, with $w=axx$, the last mark $x$ must be a leaf and $a$ must be binary even with an everywhere-dark contact. Visibility is sufficient for an individual arity and is not necessary.

## Parts and a finite decision rule

A mark's arity is recoverable exactly if it is constant on (1). An interval of $w$ is certainly a subterm exactly if its total weight is −1 and all its own proper prefixes have nonnegative weight for every vector in (1). A position's endpoint, child list, or any other specified feature of the parse is recoverable exactly when all the resulting parses agree on it. Full parse recovery is equivalent to uniqueness of the vector because every mark occurs in $w$. These are finite tests once $P$ and its arities are known.

Here is one way to find them with a uniform bound. For $n=1$ the only mark is a leaf. For $n\ge2$ no act longer than $n^2$ is needed. A dark reply by itself never licenses calling a proposed word a term.

1. Obtain $d$ from $ww$ and read $g(w)$. If $w$ is bright, for a candidate interval $v$ of $w=C[v]$ test $C[w]$, then $C[C[w]]$ if needed. A bright result implies $q_r(v)=-1$ by the calculation above, even if the interval was a bad guess. Every true subterm passes. Hence the **first** passing endpoint at each start is its true endpoint. The longest probe is at most $3n-2$.
2. Suppose $w$ is dark. Test the individual marks. If no mark is bright, the final mark $L$ of $w$ is a known dark leaf. Test $aL^k$ for each mark $a$ and $1\le k\le n-1$. If all fail, all operations return dark on all-dark inputs, so $E$ is empty by induction. If one is bright, replacing one occurrence among its $k$ children by a hole gives a context $D$ with $D[L]$ bright. Go to step 4.
3. If a bright single mark $X$ exists, it is a leaf. For each $a$ and $0\le k\le n-1$ test $a t_1\cdots t_k$ with each $t_i$ independently $X$ or $w$. These are known complete terms representing the two bits. A bright result forces $r(a)=k$ by weight. If any bright result uses a copy of $w$, removing that child gives a context $D$ with $D[w]$ bright. Go to step 4. Otherwise no operation can return bright with a dark child. Then $P$ is precisely the marks with a bright $aX^k$, and their unique passing $k$'s give the required arities. The longest test here is at most $1+n(n-1)$.
4. The known context $D$ sends a dark term to bright and has weight zero. For each candidate interval $v$ of $w$, test $v$ and, if needed, $D[v]$. Every actual subterm passes and a pass forces weight −1. Again take the first passing endpoint. This recovers all arities, and $P$ is the whole alphabet because $D[w]$ is bright. Since $D$ omits one child of length $n$ in step 3, or one leaf in step 2, the probes here stay within the same quadratic bound.

In either endpoint search, one can work right to left. Maintain the ordered forest parsing the suffix to the right of the current mark. Try that mark followed by the first $k$ complete trees of the forest for $k=0,1,\ldots$, stopping at the first pass. The true child list is an initial segment of this forest. The tested weight is $r(a)-1-k$, so the pass occurs exactly at $k=r(a)$. Replace those trees by their parent. The total number of candidates in this parsing stage is $\sum_i (r(w_i)+1)=2n-1$, at most two contacts each. This linear count does not include the potentially exponential search in step 3.

In particular one may simply retain the vectors of $F$ satisfying the bright-word equalities from acts of length at most $n^2$ for $n\ge2$. In step 1 those equalities force all node and child weights. In steps 2–4 the known dark representative $w$ or $L$ has weight −1 for every vector in $F$, so the same equalities force $D$ to have weight zero and then force the passing intervals' weights. The direct probes in step 3 force their arities because $X$ is bright. Sufficiency above gives the reverse inclusion.

## Two limits on uniformly short or inexpensive experiments

Let $k\ge2$, $w=abx^{2k-2}$, $n=2k$, and $x$ a bright leaf. In one world $a,b$ have arities $k,k-1$ respectively, in the other these are swapped. Both make $w$ complete. The smaller operator always returns dark. The larger returns bright exactly on $k$ dark children. Every dark complete term has length at least $k$. Every bright word other than $x$ therefore has length at least $1+k^2$, attained by using $k$ copies of the smaller operator with leaf children. This witness contains every mark, so each world separately has uniquely determined arities. They agree on every shorter word. The quadratic order of the worst necessary maximum length is thus sharp.

For a separate cost bound, vary the larger operator to return bright on exactly one pattern $p$ of $k$ child bits, with at least one dark bit. There are $2^k-1$ such choices per arity order. Each admits a bright term containing every mark, using the smaller operator with leaf children for each dark bit. Follow replies bright only on $x$. In a fixed arity order, any submitted word distinguishing one of the patterns from these replies must parse as a term and contain a deepest bright nonleaf. At that node the pattern is exactly the positions of its children rooted at $x$, since all its nonleaf children are dark. Each occurrence of the larger operator can therefore account for at most one such candidate pattern as a deepest witness. A valid word of length $m$ contains at most $(m-1)/k$ larger operators, by summing arities. With fewer than $k(2^k-1)$ total submitted symbols there is still an unexcluded pattern in each arity order. This proves an exponential worst-case lower bound in **total submitted symbols**, even for certain recovery under a uniqueness promise. It does not by itself bound the number of unrestricted-length contacts exponentially.

## What this does and does not supply

The receiver uses the complete input guarantee, equality and order of marks, the two-value rule, a stable default, arbitrary copying and concatenation, and enough memory and control for finite searches and comparisons. Arity hypotheses, contexts, arithmetic, the test schedule and the first-passing rule are provided by this mathematical construction. No inference that a particular receiver formed or used them follows from identifiability alone. The strongest pitfall is to equate a successful context test with validity of an arbitrary inserted word. It certifies the weight. For example, let $a$ be binary and $x$ a leaf, with all terms bright. In $w=axaxx$, the interval $v=xax$ after the first mark is not a term, but for $C[\,]=a[\,]x$ both $C[v]$ and $C[w]$ are bright. The shorter first pass $x$ is the true subterm. The least endpoint or the known child forest turns the weight test into a boundary test here.

All checks above are derivations and hand examples. No implementation, empirical replay, or assertion about a particular receiver was attempted.
