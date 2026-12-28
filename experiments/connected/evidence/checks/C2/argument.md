# C2 r1 · What can pass from one use of a piece to another

This is a hand derivation from the two devices in C3 r1, under the contacts of plan 00 with the parent interface changed. No experiment ran. The test of use below is a proposal.

## What reaches the contact

The alphabet is `p,q,a`. A trial is any nonempty string. Its reply is 1 for a complete term yielding R and 0 otherwise. Unlisted tuples yield X. In both devices the atom `a` yields R.

* With unary `p,q`, only `q` applied to R produces Q, and only `p` applied to Q can produce a further R.
* With binary `p` and atomic `q`, Q is produced only by `q`. A further R requires `p` applied to Q and R.

In either device the R words are exactly `a` and `pq` followed by an R word. Induction on length gives the same language `(pq)*a`. Both can supply the same promised whole `pqa`. Even a choice of the next trial dependent on the preceding replies preserves equal histories, fixing any choices external to those replies. No such history can distinguish the arities. In particular the child of the first `p` can be `qa` or the two children can be `q` and `a`.

## Seven effects

For nonempty u and v, equate them when the replies on xuy and xvy agree for every pair of strings x,y, allowing either or both to be empty. This concerns the effect of replacing a contiguous stretch, without any assumption that it is a term. It is a congruence since extra strings can be absorbed into the surroundings. Any compositional summary from which all whole replies can be read must distinguish every pair separated by some surroundings. This is the coarsest congruence preserving those replies. Its quotient is called the syntactic semigroup of the language. It need not be the device's own organisation.

For a proof, follow the accepted strings from a start S, with only these steps allowed.

    S --p--> T       T --q--> S       S --a--> F

Only F accepts. These are the examiner's positions in a string, independent of the hidden values R,Q,X. Each nonempty word determines at most one path since its first letter fixes its source and each next step is forced. Its effect is an ordered pair of endpoints, or zero if no path exists.

| Effect | All words, in regular expression notation | One example | Surroundings giving 1 |
| --- | --- | --- | --- |
| SS | `(pq)+` | `pq` | `[_]a` |
| ST | `(pq)*p` | `p` | `[_]qa` |
| SF | `(pq)*a` | `a` | `[_]` |
| TS | `(qp)*q` | `q` | `p[_]a` |
| TT | `(qp)+` | `qp` | `p[_]qa` |
| TF | `(qp)*qa` | `qa` | `p[_]` |
| zero | All remaining nonempty words | `aa` | None |

Two paths with the same endpoints admit exactly the same surroundings. Each of the six displayed surroundings accepts exactly its own row. Its left string reaches the indicated source and its right string leads only from the indicated end to F. Thus these probes separate every distinct pair of effects. A fixed separating set of individual surroundings must have at least six members. Any left string fixes at most one source, and any right string traced backwards from F fixes at most one end. Hence any surrounding can accept at most one nonzero effect and each must be separated from zero. The empty string would add an identity if admitted as a piece.

For concatenation, multiply effects from left to right. A pair ij followed by kl gives il if j=k and zero otherwise. Zero absorbs on either side. Only SF gives 1 alone. For example `q` and `qp` both give 0 alone and even with *any* left string alone or *any* right string alone. Yet `p[_]a` gives 1 and 0 respectively, and `p[_]qa` gives 0 and 1. Conversely `q` and `qpq` can replace one another everywhere. In the binary device `q` is complete but `qpq` has extra material. Even within one device a single effect need not settle completeness.

## Proposed test of actual use

The six chosen probes already embody an examiner's knowledge. A less selective design supplies comparison, concatenation, storage, enumeration and a bound of two. For each nonempty word of length at most two, record the vector of replies across *all* pairs of surrounding strings of length at most two each, including empty ones. Group by equality of recorded vectors. Record the vectors also for every concatenation of two such words. Use the input groups to index the resulting output group. Retain a missing group as unresolved and differing outputs for the same input groups as a conflict. No tree, hidden value, seven labels or product law is supplied. The proof above predicts seven observed groups and a consistent table since the probes include the six separators and the words include all representatives. This prediction is the investigator's.

Obtain the same short-surrounding vectors for a left string `pqpqp`, two possible right strings `pqpqa` and `qpqpqa`, and pieces `qpq` and `qpqp`. Give a selector access to the stored groups and table only. It composes left, piece and each right group, then chooses the right string for which the resulting group's bare reply is 1 if unique. Keep the copy of the piece for dispatch outside the selector. Record the selection before the corresponding reply. The designer supplies this use of a unique difference and these examples. All earlier contacts have length at most ten, all final strings at least thirteen.

The left effect is ST. The pieces give TS and TT. The right effects are SF and TF in that order. Hence the first piece selects the first right string and the second piece the second. For a causal check, replay from the same internal record with the same raw piece and bare bit 0, changing just its group reference to the other piece's group. The selected right string should switch before any new contact. Substituting the group obtained from `q` for that of `qpq` should preserve the selection. An unchanged choice on the unequal swap would defeat this proposed demonstration. Exclude access to spelling, length, trial number or an earlier answer to the final trial when auditing the selector. A change under this control rules out dependence on the old bare reply alone. It does not by itself establish use of every distinction, explain the origin of the supplied rule or show discovery of a parse.

## What a grant could change

Finite agreement by itself does not establish universal interchangeability. With arbitrarily many hidden values allowed, a unary rival can count complete `pq` pairs from the right up to a cutoff, remember overflow and reject just one previously untried `(pq)^m a` beyond a finite record. It then separates `q` from `qpq` by left `p` and right `(pq)^{m-1}a`. This objection concerns extending the proof beyond the fixed pair.

For the pair itself, a single additional indication of completeness on `q` separates them. It is incomplete in the unary device and complete with value Q in the binary one. A distinct visible reply for Q with malformed words still returning 0 would also suffice. The additional distinction comes from the changed contact. No amount of rearranging the original trials supplies it.
