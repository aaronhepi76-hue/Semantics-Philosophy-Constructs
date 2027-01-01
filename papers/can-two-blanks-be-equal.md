# What can we know about two missing readings?

1 January 2027 · [The investigation](../reports/trace-revised/README.md) · [Try the rows](../reports/ada-as-a-whole/Trace.html#blanks)

Suppose we have lost all four readings a, b, x and y. We still have a record of how they were used. Each row says that one unchanged rule took the input on the left and gave the reply on the right. If a name recurs, it stands for one and the same value.

| Row | Input | Reply |
| --- | --- | --- |
| A | a | x |
| B | b | y |
| C | x | 0 |
| D | y | 1 |

If a were equal to b, then x would equal y. Then 0 would equal 1. Consequently **no working assignment can give a and b the same value**.

There is a further question. Does any assignment work? Yes, if 0 and 1 are both permitted for every blank. Take a and x equal to 0, b and y equal to 1. The rule returns its input.

**Correction to the first draft.** I thought that reversing the rule would also let me reverse a and b. The same rule is used twice. Exchanging 0 and 1 twice leaves each where it started. With only two available values a constant rule cannot give two different final replies. That leaves just these two possibilities.

| Rule | a | b | x | y |
| --- | --- | --- | --- | --- |
| Return the input | 0 | 1 | 0 | 1 |
| Exchange 0 and 1 | 0 | 1 | 1 | 0 |

So we know both starting values even though we do not know either intermediate value. The hidden intermediate pair must still differ. Knowing the first and last values does not tell us which operation was used.

Add a third value, 2. Now take a equal to 1 and b equal to 2. The rule 0 → 1 → 2 → 0 gives 1 → 2 → 0 and 2 → 0 → 1. Each of a and b can now be any one of the three values. The possible ordered pairs are (0,1), (0,2), (1,2), (2,0) and (2,1). They omit (1,0). The two lists and the requirement that the values differ would wrongly admit it. [Why a fourth value changes this](which-order-survives.md)

If we have lost the ranges as well, the contradiction under equality still follows. The two examples depend on permission to use those values. If all blanks must be 0, even the original four rows fail. A contradiction in the original task cannot by itself identify a distinction the recipient had to make.

## What did we have to give the argument?

One rule for the whole table suffices. More than we need is supplied here. A and B need only use the same rule as each other. C and D can share a second rule. We can give the calculation a stage as an extra field. If instead the last two rows can use different rules from each other, let all the blanks equal 0. The last two rules can each give their specified constant. The conclusion about a and b disappears.

Equally important is the link between A's reply and C's input. Keep a single rule everywhere. Remove that one link by giving C a new input z. Give a, b, x and y the value 1, and z the value 0. Return the input. Now a and b agree even with only two values.

So when we wrote x twice, we already supplied something substantial. We have derived a necessary distinction **given the correspondence**. We have yet to explain how an observer would come by that correspondence.

## A test for any finite table of this kind

Allow any fixed number of input fields and one reply per row. The first column of labels is always outside the rule. Literals are known values. Every other entry names a blank. Different names permit equality. The same name requires equality. A named blank may have a specified nonempty finite range. An omitted range means we do not know what values are available.

1. Give each blank a class. Repeated appearances of a name start in the same class. Keep each literal at its given value. A class with just one allowed value has that value for comparisons.
2. Look for two rows whose inputs have to agree in every position. In any successful filling their replies must agree. Join the classes of those replies. Keep only the values their restrictions allow in common. With one range unknown, retain what the other restricts. With both unknown, keep the new class without a specified range.
3. If there is no value in common, the rows cannot be served by a single rule. Otherwise repeat. A reply can itself occur as a later input, so a new agreement can force a further agreement.
4. Stop when no further join is possible. To ask whether two blanks could agree, begin a second time with those two names joined. Keep their original restrictions. If the ranges already have no value in common, they exclude equality before we use the rule.

**Why a rejection holds.** At the start the equalities are supplied. At any subsequent step, if all equalities so far hold in every successful filling, two input tuples identified by them must always receive equal replies. Joining their replies therefore removes no successful filling. This proves each step by induction. Each effective join reduces the number of separate classes, so the process terminates.

**When this also decides existence.** Suppose every blank is expressly permitted to use any of the literals or as many new labels as needed. After the procedure stops, give each class that has no fixed value its own fresh label. Distinct unfixed classes get distinct labels and none collide with a literal. Two inputs now agree only if each position was already forced to agree. Their replies agree by the stopping condition. Assign each encountered input its stated reply. This is a working rule. Thus under this extra permission the test decides existence exactly, without listing tables of possible values. It also decides whether an identified pair of names can agree. The procedure is a special case of the established method of congruence closure for equality.

It does not follow that we need that many different labels. They were used to show existence. No minimum is being claimed.

## Why checking each pair once will miss things

| Input | Reply |
| --- | --- |
| 0 | x |
| 0 | 0 |
| x | 1 |

Any two rows can be served by some rule if x can be 0 or 1. The first two need x equal to 0. For the remaining two choices of a pair, x equal to 1 works. All three together fail. The first two force the last input to be 0, at which point a reply of 1 is impossible. Three rows are the smallest example in which every pair can work separately and the whole table fails.

## Why a range can still matter

| Input | Reply |
| --- | --- |
| 0 | 0 |
| 1 | 0 |
| x | 1 |

Here no further equality is forced by the procedure. If x can be only 0 or 1, the table is impossible. If 2 is admitted it works. If we know nothing about the range we should report this uncertainty. The examiner's supply of new labels in the proof above was an additional premise.

Add a fourth row, y gives 0. Let x be limited to 0 and 1 and leave y unspecified. There are still only two cases we need to refute. Both fail before y matters. More generally, try every joint choice of the finite ranges, leaving the other blanks free. Rejection in every branch is decisive. A surviving branch is decisive for existence only if its required values are admitted. The reader deliberately bounds the number of branches it will inspect.

**Why the range is still needed after a merger.** Let a and b each give 0. Only a has a stated range, containing just 0. If they agree, their common value must be 0. It does not follow that b can take 0. Giving b the range {0} allows equality. Giving b the range {1} excludes it. The original rows work under both completions. The earlier version of the worksheet gave a false positive by forgetting which of the two ranges was still missing. The revised comparison keeps the original restriction as a bound on candidates and withholds a witness until all required permissions are present.

## What an earlier part must preserve

Write the required reply as a rule of what survives from the earlier activity and what is newly available. Suppose two earlier histories permit the same later input, with different required replies. Then every exact deterministic replacement must preserve some difference between those histories through to that use. That includes information retained outside the part we happen to be looking at if it can still reach the use.

The converse for one pair is useful. Suppose a working assignment of distinct messages is possible, messages are unrestricted, and each history with a given later input has a consistent required reply. If the two histories never disagree on any later input available after both, give them one shared message and give every other history its own. For the shared message, combine the two lists of required replies. The agreement condition makes that combination well defined. This construction may need extra messages. It permits a new rule. It says nothing about retaining a fixed earlier arrangement.

This is the same distinction used by [the earlier message calculations](one-process-two-records.md). The new worksheet lets us inspect particular unknown entries and additional constraints on them. A finite range, a requirement to use the same rule for several steps, or a further obligation of the same message can change the answer. Two successful mergers considered separately need not work together.

What if we obtain a second copy of an input value by doing the calculation again? The argument above survives. An assertion that the original result travelled to the later site may fail. [The two routes](which-result-reached-the-site.md) give precisely this limitation.
