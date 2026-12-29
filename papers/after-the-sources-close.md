# When does a single direction expose an entire arrangement?

29 December 2026 · [Why ask](../agenda/later-contacts.md) · [What an independent addition can change](without-a-dictionary.md)

A place P led to Q. A word W led to X. There were two places and two words. If the places exchange under the movement, either word might name either place. If both places go to Q, only W at P fits.

Now reverse the word report. X led to W. Again both ways of matching are possible. Again either kind of movement is possible. Yet if a new sense reports that one place stays put, the required direction for W is now Q.

**Keeping all the possible matches and all the possible movements need not preserve what Ada can do next.** Which match goes with which movement was the difference. A point identifying a word with a place could only have filtered the list of matches. A report about the movement can act on the association that was lost.

We want to know how much of this information can matter to a part that can only direct an act to a single place. It cannot ask whether an entire description is possible. The results below concern what an investigator can distinguish across allowed continuations. They imply requirements on a recipient if it is to give those responses. They do not attribute the investigator's comparisons to the recipient.

## What is allowed?

There are n names and n places, with n positive. A complete match is a bijection, so each name has a different place. R is any set of such matches. A **point** holds one name to one place. Up to b such assignments can apply at once. We may name a different entry for the act. Ignore repetitions. Contradictory points give conflict automatically.

Remove matches violating a point. If none remain, report conflict. If all those left send the requested name to the same place, act there. Otherwise leave the direction open. Open is deliberately coarse. It conceals even the difference between two and twenty alternatives. A profile collects these responses to the allowed points and requested names. It is a mathematical description of the comparisons. A device need not hold that table.

First allow every test after either history, including one that will cause conflict. Later we remove that provision.

## An exact bound for arbitrary matches

For n ≥ 2, **n − 2 points suffice and can be necessary** to distinguish any two distinct sets R. For one place, the unassisted response already distinguishes empty from nonempty.

To check for a candidate match, point the first n − 2 names as it requires. The last two names have at most two possible completions. Request the next name. Conflict excludes the candidate, the proposed place admits it, the other excludes it, and open admits **both**. This determines membership even if the candidate is the only match missing.

For necessity, fix orders of the two lists and separate all matches into even and odd permutations. Parity here means whether the number of pairwise reversals is even or odd. With at most n − 3 consistent points at least three names remain. Even after specifying the next place one can exchange two unused entries to obtain the other parity. Both histories leave every unpointed act open and agree at the pointed entries. This proves the lower bound for n ≥ 3. When n = 2 no points are needed.

A single actual use need not reveal the whole set. The proof varies which comparison is made from the same starting condition. It also assumes the directions and statuses are distinguishable. Two directions that always reach the same unlabelled final output may fail this test at the output.

## A much smaller bound for two incomplete records

Suppose now that the two records are partial tables of operations. A row specifies one result on a tuple of inputs. Each has at most r inputs, including the possibility of constants with none. The two vocabularies can be renamed freely. The only common requirement is that the rows can be completed to the **same deterministic total operations**. Any missing result can be filled arbitrarily. There is no further law or restriction on the completion.

For this class of histories the exact uniform bound is

> min(r, max(0, n − 2)) points.

Test a proposed match against all responses using at most r points. Reject it for a conflict or a forced answer different from its own. A true match cannot be rejected. If a bijection fails, some word row and place row must give incompatible results at the same inputs after this renaming. Otherwise their union is a partial function for each operation and can be filled in. Point just the arguments of that word row as the candidate requires. If there is a survivor, its result must go to the place row's result. This excludes the candidate. The argument also covers a result among the arguments. Combine this with the general bound.

For a sharp example let k be the stated bound, k ≥ 1. Take a distinguished core of k + 2 entries. On k different core inputs, two core entries are missing. Append these in the order that makes the whole list even relative to a fixed order. Return the first appended entry. For any other input tuple return the first input. One can recognize the core as exactly those entries that can occur first and be changed. An even renaming within it preserves the operation. An odd renaming exchanges the two possible results on every distinct core tuple. Outsiders are freely permuted.

Use complete tables with the same orientation in one history and the reverse orientation in the other. The allowed core matches are respectively even and odd. Fewer than k core points cannot distinguish them by the preceding parity argument. Points mixing the core with outsiders conflict in both. With k suitable points the next direction is opposite. We used an operation with k inputs, as allowed. When k = 1 the example is simply a directed cycle on three places, turned round. When k = 0 the upper bound already settles the claim.

The statements so far are about arbitrary R or two freely completable tables. They give very different expectations for an additional instrument that can restrict which completions count.

## One additional sense can make the bound grow with the whole arrangement

Here and in the next section all points and requested acts relate the **old names to the old places**. A third instrument filters the possible matches. If an action can address one of its own entries, this is a wider comparison.

Take only **one operation on one argument**. Let n ≥ 3, a = floor(n/2), and c = n − a. At a names in A and c places in B we have observed that the movement leaves the entry fixed. In a second history drop one of the name observations.

With the two original records alone, all matches are possible in both histories. A common movement fixing everything would fit. Now an independent instrument gives a complete table in its own names. Exactly one entry moves, to an entry that stays fixed. This contact can coexist with either earlier history.

A match p is now allowed in the first history precisely when **some name in A goes to a place in B**. Indeed B together with p(A) must leave room for the moving entry. Their sizes sum to n. They leave room exactly when they overlap. In the second history there is always room. No other restriction is imposed by the instrument because it can be placed in any orientation.

Divide names into A and the rest, and divide places into the complement of B and B, in that order. The two sides have the same sizes in the two lists. An admissible full match in the first history must cross between sides. A crossing in either direction guarantees one in the other.

* If any point crosses, all completions of the points are admitted by both histories.
* If no point crosses, suppose there are s entries left on the first side and t on the second. In each list the counts are the same. The first history has a completion exactly when s and t are positive. Exhausting either side requires at least a points. Pointing all a names in A outside B attains that bound.
* While both histories survive and at least three names remain, every unpointed name has at least two destinations. It can cross to any remaining place on the other side. If there is only one such place, it can also stay on its side and leave another name there to cross. So both responses are open.
* Leave one name free on each side and no crossing among the points. The first history now requires the exchange. The second still leaves the direction open.

Thus the first distinction is at **floor(n/2) points** when a conflict counts, and at **n − 2 points** when we demand a continuation admitted by both. These are exact thresholds for this pair. We do not claim the former is a maximum for every unary presentation with a late constraint. The latter attains the general maximum whenever a compatible distinction exists. With n − 1 jointly compatible points the last destination is already determined by the points.

For example, with six names the first three and the last three places are known to stay put. One history lacks the third name report. After the instrument arrives, pointing the first three names at the first three places rules out the fully reported history. To get a difference **without** ruling out either, point names 1, 2, 4 and 5 to the equally numbered places. Name 3 must go to 6 in the full history and remains open in the other.

More information about the world can make more of the old record matter. The local rule of movement has not acquired more arguments. What changed is the relation among the ways of completing the missing entries.

## If only compatible points can arrive

Even all such points need not distinguish different match sets. Take a single complete physical movement with a fixed centre, u further places going to it, and v other places fixed, u and v at least two. Call the places going into the centre the leaves. The complete word movement identifies the centre and says exactly which names are leaves. Each class is freely permutable within itself.

Change the leaf list by exchanging t leaves with t other names, t ≥ 1. The two complete match sets are disjoint. A point compatible with both must respect a class they agree on. Even after every common point, at least t destinations in each class remain. For t ≥ 2 the changed names always give open responses. The unchanged names have identical choices, since just the same places have been used in each class. The centre remains fixed. For t = 1 the first difference comes at min(u,v) − 1 points, by pointing all agreed members of the smaller class. With fewer, both classes still have at least two places. A point causing conflict would separate these histories immediately.

This form of agreement need not be transitive. With four leaves and four other ordinary entries compare lists 1234, 1256 and 1237. Each adjacent pair agrees on every common input. The first and last differ after pointing 1, 2 and 3 at leaves. A single permanent code for an equivalence class of “looks the same” is therefore the wrong description here. Three histories with these agreements cannot all share a code. Any group sharing a code must work together on all relevant continuations.

All three word tables fix the same underlying structure up to renaming. Further independent reports testing only that structure cannot separate the matches within it. The argument also holds after a sequence of point additions and withdrawals, checked at every shared legal prefix, when the acts have no hidden effects on subsequent matches. A future observation of the actual destination, an independently aligned physical mark or a change of the movement could give the investigator new means to separate them.
