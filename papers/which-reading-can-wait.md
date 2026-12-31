# What has to survive before the value exists?

31 December 2026 · [The prior question](../agenda/ada-as-a-whole/earlier-warning.md) · [The rail that suggested it](../reports/ada-as-a-whole/Trace.html#access) · [What is an Ada?](../reports/ada-as-a-whole/README.md)

## A small case

Three senses will report a common value. One of the three is free to report anything. An earlier process knows which one is free. The value itself has yet to arrive.

If the recipient can take just **one** later reading, must the earlier process tell it which sense to distrust?

There are three possible identities. Only **two possible messages** are necessary.

* If the first sense is free, send a signal that directs the recipient to the second.
* Otherwise direct it to the first.

The recipient need never distinguish whether the second or third is exempt when it reads the first. A message with just one possible value would fail. Whichever sense was always consulted could be the exempt one. This same example works with a thousand senses and just one exception.

There is another surprise. Given **any two** possible identities of the exception, one can name a sense that is dependable in either case. A rule devised separately for each pair would suggest that no earlier message is needed. One rule covering every case needs a distinction which no particular pair demands by itself.

If three later readings are allowed, read three distinct senses and use the value that occurs at least twice. No earlier message needs to vary. Allow just **two** later readings, and even a reader that decides where to look next from what it just saw can still need the earlier bit.

These conclusions concern a supplied reporting arrangement. No account of how the earlier process came to know of an exception has been given.

## The claim for any finite number of sites

Let \(n\ge1\) be the number of labelled sites. A set \(F\) of exactly \(t\) sites, \(0\le t<n\), is exempt. All such sets are allowed. Outside \(F\), every site reports the same value \(v\). Each site in \(F\) may independently report any value, including \(v\). The alphabet has at least two values. The full vector is fixed for the duration of inspection.

The earlier process knows \(F\) and nothing about \(v\). It sends one message depending only on \(F\). The recipient knows the design, gets that message, and may inspect at most \(b\) single-site readings, one at a time. The choice may depend on the message and all preceding replies. There is no other route for information about \(F\) or \(v\). Nothing about elapsed time, availability or refusals reveals a hidden label. The recipient must give \(v\) for **every** permitted case. The laws are deterministic. No assumption of statistical independence or likelihood is needed.

We may take \(1\le b\le n\) since the readings do not change. With zero inspections there is no solution, since the early message is independent of which value will have to be given, in the sense that every value is possible for every set \(F\).

Let \(r=\lceil b/2\rceil\), rounding upwards. The exact smallest number of possible earlier messages is

\[
\boxed{m=\max\!\left\{\left\lceil\frac{t+1}{r}\right\rceil,\;2(t+1)-n\right\}.}
\]

One possible message means that nothing needs to vary. For a fixed-width binary channel use \(\lceil\log_2 m\rceil\) bits. The formula concerns the range of a record before the value arrives. It gives no lower bound on the size of the whole machine.

| Sites | Exempt | Later readings allowed | Earlier messages required | One sufficient arrangement |
| ---: | ---: | ---: | ---: | --- |
| 3 | 1 | 1 or 2 | 2 | Direct to a dependable one of two sites |
| 3 | 1 | 3 | 1 | Read all three |
| 7 | 3 | 3 or 4 | 2 | Choose between two disjoint triples |
| 5 | 3 | 5 | 3 | Choose between one triple and two single sites |
| 10 | 9 | 10 | 10 | Identify the only dependable site |

**The construction needs no change of plan after an answer.** For this particular family, even allowing all such changes cannot reduce the required message range. The [limited rail example and its counterexample](../reports/ada-as-a-whole/building-the-tool.md) have a different set of alternatives and behaves differently.

## How to do it

Choose \(m\) as above. It is between 1 and \(t+1\). Divide the number \(t+1\) into \(m\) positive integers \(r_1,\ldots,r_m\), each at most \(r\). This is possible since \(m\le t+1\le mr\). Start each at one, then distribute the remaining units without exceeding the bound.

Give message \(j\) a block of \(2r_j-1\) distinct sites. Use disjoint blocks. Each fits the reading allowance. There are enough sites because the total is

\[
\sum_j(2r_j-1)=2(t+1)-m\le n .
\]

At least one block contains fewer than \(r_j\) exceptions. Otherwise there would be at least \(t+1\) exceptions. The earlier process can report the first such block. A strict majority of its readings must equal \(v\). This proves sufficiency for any alphabet of possible values.

At five sites with three exceptions a block of three may have no dependable majority, but then at least one of the two spare single sites is dependable. The earlier process can select it. The two dependable sites can be anywhere. The arrangement need not report both their addresses.

## Why the reader's freedom cannot do better

### First limit. How many later readings can the recipient make?

Consider **any** working code, with \(M\) messages in use. Fix one message. Even if the reader chooses what to consult from the answers, it has one definite path when given the alternating replies \(0,1,0,1,\ldots\). Here 0 and 1 stand for any two distinct possible values. Ignore repeat requests by supplying their remembered answers. Extend an early stop with unused inspections and complete the prescription arbitrarily on impossible branches. We may thus consider \(b\) distinct sites along this path.

Let \(Z\) be the sites answered 0 and \(O\) those answered 1. Each set has size at most \(r\).

* If some exempt set assigned this message contains \(O\), the transcript is possible with common value 0.
* If some exempt set assigned the same message contains \(Z\), the transcript is possible with common value 1.

The two exempt sets need not be the same. The recipient followed the same decisions and cannot give two answers. Consequently, **at least one** of \(O,Z\) is contained in no exempt set assigned to this message. Select such a set for each message. An empty set could never be selected, since each message under consideration is used.

The union of the selected sets has size at most \(Mr\). If that number were at most \(t\), some possible exempt set could contain the union. Whatever message was sent for it, it would contain the very set that cannot be contained under that message. Hence \(Mr\ge t+1\).

This argument rules out all strategies allowed above. One reader's failure on a particular pair of sequences would not have done so.

### Second limit. Can even the full set of replies settle the question?

Write \(k=n-t\) for the number of guaranteed sites. Two disjoint guaranteed sets must have different messages. Give every site of the first set 0 and every site of the second 1. Fill the remainder identically in both cases. It is the same complete vector. Either set could be the guaranteed one, and the required answers differ.

Thus the message labels have to colour the \(k\)-element subsets of an \(n\)-element set, giving different colours to disjoint subsets. When \(n\ge 2k\), the Kneser–Lovász theorem requires at least \(n-2k+2\) colours. This equals \(2(t+1)-n\). When \(n<2k\), that number is at most one and the first limit suffices. This proves necessity.

The two limits and the construction prove the formula. The result here is the combination of a bound for restricted reading with that established colouring theorem and the matching construction. No claim is made about priority in the wider literature.

### Why this particular topological theorem applies

This section gives the colouring argument, taking just the standard Borsuk–Ulam theorem as known. It is optional for following the construction. It also specifies exactly where topology enters.

Suppose \(n\ge 2k\), \(k\ge1\), and a colouring uses \(M\) colours numbered from 1 through \(M\). Consider nonempty signed subsets of the \(n\) positions. A signed subset is a pair of disjoint sets \(P,N\), at least one nonempty. Its negative swaps the two. Order these pairs by inclusion of both parts. Give each a signed integer label.

1. If both sizes are below \(k\), use magnitude \(|P|+|N|\) and the sign of the smallest occupied position.
2. Otherwise, amongst all \(k\)-sets contained in either part, let \(c\) be the smallest colour. Give magnitude \(2k-2+c\), with the sign of the part containing a set of this colour. The sign is unambiguous because disjoint sets cannot have the same colour.

Negation reverses the label. Comparable signed subsets cannot have opposite labels of the same magnitude. In the small case equality of sizes in total would force the same pair. In the other case such opposition would put two disjoint \(k\)-sets of the same colour into the larger pair. The two magnitude ranges do not overlap.

Here is why these conditions require at least \(n\) magnitudes. The nonempty signed subsets are the faces of the boundary of the solid \(\sum |x_i|\le1\) in \(n\) dimensions, with vertices the positive and negative unit coordinate vectors. Mark the centre of each face and subdivide the boundary by joining centres along chains of nested faces. This is the barycentric subdivision. If there are \(d\) magnitudes, send each marked centre labelled \(\pm j\) to \(\pm e_j\) in \(d\) dimensions. Interpolate linearly over each small simplex. The resulting continuous map sends opposite points to negatives. It never reaches zero, since the labels in one chain never contain opposite vectors.

By radial rescaling this is an odd continuous map from the ordinary sphere of dimension \(n-1\) into \(\mathbb R^d\) avoiding zero. If \(d<n\), pad the output with zero coordinates to dimension \(n-1\). Borsuk–Ulam says some opposite points have equal images. Oddness makes that common image zero. This is impossible. Thus \(n\le d\le 2k-2+M\), the lower bound used above.

The colouring result is due to László Lovász, “Kneser's conjecture, chromatic number, and homotopy”, *Journal of Combinatorial Theory, Series A* 25 (1978), 319–324. The signed-subset proof is the standard route through the octahedral form of Tucker's lemma. See also Jiří Matoušek, “A combinatorial proof of Kneser's conjecture”, *Combinatorica* 24 (2004), 163–170.

## What this contributes to the theory of sensing

A past report can be useful solely by **restricting which later contacts a subsequent operation will take**. At the time of the report there need be no value yet to represent. The minimal early message may settle neither that value nor the full list of exceptions. It can instead determine which further activity will settle what matters.

A pairwise test can be too weak about one common procedure and too demanding about identity. Even a correct deduction about the full late record can be irrelevant if the recipient can inspect only one place. Both the location of the later readings and the operations by which they enter the activity are part of the information problem.

The designer supplies the sites, the guarantee, the early exception information, the division into blocks, the timing, the access and the rule for reading. No Ada has been credited with discovering the dependable sites or devising a majority procedure. Correlated limitations on the permitted exceptions, repeated noisy measurements, an additional clock signal carrying information, or dependence of the exception report on the later value would change the problem. The proof contains no new experiment.
