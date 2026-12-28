# D1 revision 1 — More than two faithful values

Scope and predictions are in before.txt under plan 07. The supplement in before-reverse.txt records why literal name reversal was added after the fresh-name control. No earlier program was imported. The two failures from B2 were known in advance. The counts below came from the new calculation.

## Replay

Run from this directory, with Python 3.11 or later and its standard library. The recorded interpreter was 3.12.14.

    python3 -ISB check_many.py
    python3 -ISB check_many.py --reverse

The respective stdout logs are run.txt and reverse.txt. Assertions must be enabled. The script writes no files. The additional mode runs only the five controls with literal reversal of the mark names instead of fresh names. The default mode's complete output was reproduced byte for byte with cmp. The hashes in the logs cover Python representations of the ordered contact histories and records. They check reproducibility, without establishing an independent time of acquisition.

## What was granted and what was formed

A whole nonempty prefix term $w$ arrives with all marks in it. Repetitions have the same arity and total operation. The order of children matters. Any nonempty word in these marks may be sent. Invalid words return a fixed value $d$. The complete value of any valid term is returned faithfully and is exactly what enters its parent. The number of possible values is finite. Only their equality is needed.

The designer gives the receiver these constraints and the procedure for copying, placing a word into a gap, counting, enumerating ordered tuples, testing intervals, retaining representatives and applying the prefix conditions. The function receive takes only the opening and a callable for further contacts. It is not given any table, arity, valid representative of known value, number of values, or list of candidate organisations. The separately supplied evaluation function uses a right-to-left value stack and the actual tables.

After each case, a Record and an ordered tuple of all attempted words and replies exist before the analytic audit begins. The receiver's known field contains the arities established by the probes. In the closure branch, roots is the snapshot before the surrounding use, representatives stores each value's first complete witness, and sweep_ends records the number of representatives after each sweep. The context field holds the two fragments around an omitted argument. Each options item pairs a joint arity vector in first-occurrence order with the list of exclusive subtree ends in zero-based coordinates. An invisible mark can have a forced arity from the opening. No independent choices of marginal ranges are made.

A later analyst checks exposure, exact possible vectors and endpoints against the source. The census retains one digest covering all the individual records and their histories. Full receiver records for the selected controls and the complete wrapped-failure contact are printed. Replaying reconstructs the remaining histories. This establishes the dependencies in this new procedure only. There was no intervention on any historical receiver.

## Why the procedure works

Write $q(v)$ for the sum of arity minus one over the marks of $v$. A complete term has weight $-1$ and every proper prefix has nonnegative weight, by tracking places yet to fill. The converse follows by attaching each mark to the next available place. The last mark $z$ of the opening is a leaf, so $zz$ supplies the default. All arities are bounded by $K=|w|-1$ because each mark occurs in the whole.

When $w$ gives a nondefault value, write $w=C[v]$ at each interval. Test $v$, $C[w]$ and $C[C[w]]$. Every success forces $q(v)=-1$. For a wrapped success, $-1=q(w)+j q(C)$ for $j=1$ or $2$, so $q(C)=0$. Here the weight of the surrounding fragments is additive even if the guessed interval is wrong. For a true part, either $v$ itself works or it has value $d$. In the latter case the surrounding operation sends $d$ to the value of $w$. If $C[w]$ gives $d$, the second wrapping succeeds. Thus the earliest passing end is the true end. Later passes need not be true parts. Reading successive child endpoints recovers every arity. Length is at most $\max(2,3|w|-2)$.

If $w$ gives $d$, retain $w$ for that value. At each sweep try every mark with zero through $K$ blocks and every ordered tuple of the representatives known at the start of the sweep. A nondefault output proves the guessed arity by weight. Keep its whole word for any new value. A sweep with no new value establishes closure under all actual operations, hence all reachable values by induction. All marks able to give a nondefault result at their own root have now been found.

If a successful tuple used $d$, removing one such argument leaves a surrounding expression $D$ of weight zero that maps $d$ to a nondefault value. For each remaining mark $t$, test $t z^j$ and $D[t z^j]$. At the true arity one succeeds, and at any other arity both have the wrong weight. This is an actual later use of earlier observations. In the logged ghx case, the closure stage retains only the root h, records representatives ghx, hghx, hhghx and the context consisting of h before a gap. This allows the procedure to establish g and x afterward.

If no successful tuple took a default argument, no nondefault term can contain a default subtree. Otherwise some parent on the path upward is a counterexample. Thus the exposed marks are precisely the roots found. Keep all nonnegative integral vectors agreeing with these arities and making $w$ complete. Each works forever. Keep the old visible operations and set the missing heads to constant $d$ at their new arities. A new term containing missing marks has the same value as an old one formed by replacing each maximal missing-root subtree by $w$. That old term contains a missing mark and so must default. Words using only the exposed marks are unchanged. This argument does not require that all terms over exposed marks be nondefault.

If $M$ values are reachable, there are at most $M$ sweeps including the last. With $R_0=|w|$ and $R_{i+1}=1+K R_i$, acts in sweep $i$ are at most $R_i$ long. For $K\ge1$ a later substitution uses at most $1+(K-1)R_{i-1}+|w|\le R_i$ marks. For $K=0$ there is just the singleton and the separate calibration. No fixed $M$ enters the receiver.

## Independent truth check

The analyst computes true exposure by a separate grammar calculation with the actual arities and tables. At each value keep the union of marks occurring in any term giving that value. For each true operation on reachable inputs, add its root and the input unions to the output union until no set grows. A witness for any one child can be combined with arbitrary witnesses at the other positions. This proves soundness of the unions. Induction on term height proves completeness. The endpoints for each independently admitted shape are computed by recursive descent.

A separate small-case proof gives the admissible alternatives without using the preceding receiver argument. Up to a renaming, the complete openings of lengths one to three are a, ab, aab, abb and abc. Only abc can have two shapes. In one, a and b are unary and c is a leaf. In the other, a is binary and b and c are leaves.

Suppose the two contacts agree on every word. In the binary shape, b must give $d$ since it is invalid alone in the unary shape. If any nondefault binary term larger than c exists, take a shortest one. Its left child must be default. Otherwise it is c by minimality, which ends a unary parse too early. Its right child must be nondefault, since otherwise replacing both children by b would give a nondefault abb ending in b, impossible in the unary shape. Thus c is nondefault and abc is nondefault. Also abb defaults. In the binary interpretation every $a^j b^j c$ for $j\ge1$ now has the same nondefault result as abc. Its left child is an all-b tree returning $d$.

In the unary interpretation, among $b^j c$ for $j=1,2,3,4$ two have the same value. If their counts are $i\ne j$, applying $i$ copies of a makes $a^i b^j c$ nondefault, but this word has the wrong number of leaves for the binary shape. Contradiction. Conversely, if only c can be nondefault, either shape realizes the contact by making a and b constant $d$ and keeping c. This independent proof tests the exact alternatives in every census case.

There is also an independent count. In the unary shape with c default both unary operations must fix $d$, giving $3^4=81$ assignments. If c is nondefault each operation sends both c's value and $d$ to $d$, giving $2\cdot3^2=18$ more. In the binary shape b must be default. For c default only one table cell is constrained, giving $3^8=6561$ assignments. For c nondefault four cells are fixed, giving $2\cdot3^5=486$ more. Together these give $99+7047=7146$ genuine two-shape cases.

## Results and attempted refutations

All 238,548 canonical three-value systems were checked with the default called zero, including every unreachable table cell. Value and alphabet renaming transport the result. The census used 6,673,023 acts including repeated acts. The largest word had length 31, and the largest number of acts per case was 83. There were 159,032 interval cases, 16,404 closure cases without a surrounding use, and 63,112 with such a context. In 24,420 the context was used to establish additional heads. The resulting records admitted one shape in 231,402 cases and two in 7,146. No missing or false exposure, incorrect endpoint, incorrect alternative or exceeded length bound was found.

Removing the direct interval test missed 11,768 true parts in 11,436 systems. In hx with $x=1$, $d=0$ and $h(0),h(1),h(2)=(0,2,0)$, both hhx and hhhx default while x itself returns one. In a different hx control the second wrapping is necessary. Across the census 35,276 true parts required the second wrapping when the direct and first wrapped tests failed.

Outside the census, take fghx with $x=1$, $h=(0,2,2)$ unary, $g=(0,0,1)$ unary and $f$ unary constant zero. In the second world make g a zero leaf and f binary constant zero. The discarded binary shortcut of 02 gave identical histories of 70 acts in these two worlds. The new procedure submitted ghx and obtained one and zero, respectively. In both worlds x and hx force x a leaf and h unary. In the first, ghx additionally forces g unary, so f is unary by the opening. In the second, the two possibilities for f and g are $(1,1)$ and $(2,0)$. Either pair of constant-zero operations gives identical contact on every word. This checks the four-mark alternatives independently. Five controls under all six permutations of the values passed with fresh names, and again with literal reversal of the original mark names.

The exhaustive scope stops at three marks. The four-mark cases are controls. The general claim about faithful finite values follows from the proof above. A contact merging different internal values or varying its malformed reply would remove assumptions used here.
