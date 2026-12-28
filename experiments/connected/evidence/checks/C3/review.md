# C3 r1 · Independent adverse review

Static inspection and hand derivations only. No new run. References are to the supplied revision of *What can reveal a part*.

## What survives

Under plans 00–02, each complete child gives its parent exactly the observed bit. Rules are fixed, total and ordered. Only complete terms can differ from the fixed malformed reply. The alphabet is covered and the arity cap is valid. Under these grants the two rounds recover precisely the arities of marks occurring in any non-default term.

- `receiver.py:60–106,137–148` takes the stream and its end, options and ordinary replies. The caller owns the device. The generator gets no parse or rejection flag. Twice the same mark cannot be complete since twice an integer arity cannot equal one. In catalogue mode the last mark need not be a leaf. Searching every repeated base includes a leaf if any term exists. A shortest non-default term is a leaf or has only default-valued children, replaceable by one such leaf. The first successful word becomes B. The seed loop finishes even after finding B.
- At lines 114–129 assign each occurrence weight arity minus one. Every whole weighs −1. A head attempt with m substituted blocks of type g followed by k copies of B has excess over −1 equal to (m+1)(arity(g)−k). With two known whole block types it is simply arity(g)−k. In the second round it is m(arity(t)−j), with m positive. Thus a hit forces the indicated count even if divisions were guessed. At the true k either the all-B attempt succeeds or it supplies the missing bit. For any exposed non-root mark, follow a default child to the first non-default parent. Every remaining mark can fill all default positions there. This proves coverage.
- A hand check of feedback uses opening `pqa`, default 0, a=1, p constantly 1 and q constantly 0. Compare unary p and q with binary p and leaf q. Both use B=a. Head replies bind p at 1 or 2. The first within act is respectively `pq` or `pqa`, before its answer. The designer supplies this choice rule. Final forms arise only after contact. In `records/01-earlier.jsonl.gz` case 0, `first.v=95` is the first binding, although `records/01-readings.jsonl.gz` already shows v giving 1 at index 1.
- When any mark stays hidden, no default child occurs in a non-default term. Keep exposed arities, make each exposed operation succeed exactly on all-non-default inputs, and make hidden operations constant default. Induction preserves the entire successful language for every residual arrangement compatible with the grants. The opening's proper prefixes and final count in lines 9–24 therefore matter. Catalogue mode returns no forms. The 22 unresolved openings in `records/01-counts.json` concern the whole mode only.

## A cap omitted in one combination

For promised `pqa`, cap 1, unary p and q constantly 0, a=1, default 0, only a is exposed. Lines 129–134 also return (p,q,a)=(2,0,0), impossible under that cap. `outside.py:71–88` checks the actual device against the cap but compares forms to unfiltered openings. Filter both sides if supporting smaller supplied caps with a whole. The calls in `cases.py:42–94` use the natural whole cap or catalogue mode, so this objection does not affect those totals. Is a smaller bound intended as a known restriction on rival arrangements or only on acts?

## Why the child-bit grant matters

Allow internal states R,Q,X. Only R reads 1, malformed reads 0, a gives R. Unlisted tuples give X.

1. Unary q(R)=Q and unary p(Q)=R.
2. Leaf q gives Q and binary p(Q,R)=R.

Both give 1 exactly on `(pq)^m a` for every m ≥ 0, by induction. Even the promised positive `pqa` exposes all letters while leaving two arities unresolved forever. With B=a no head act mixes p and q, and the sole bound root a has no slot. Even seed discovery can fail separately. Let a give X and unary g cycle X→Q→R→X. The promised `gga` gives 1 while every seed gives 0. These examples change the parent interface and leave the stated binary theorem intact.

## Hand check of 22

Write U for the default leaf, V for the opposite one. Only four pairs of tables per default can hide marks. Each table succeeds just at VV or nowhere. If both succeed at VV, q=r=2 forces U's arity to zero. If neither succeeds, all six openings also fit (q,r,U)=(4,0,0). If only q succeeds, r's arity plus the count of U times U's arity equals 2. U may have positive arity exactly on endings UUV, UVV and VUV. If only r succeeds, the same equation holds for q in place of r, with q positive. This leaves UVV and VUV. Thus the number unresolved is 2(6+3+2)=22.
