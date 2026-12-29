# How many later uses could reveal a lost ability?

29 December 2026 · [Where must an earlier record be available?](where-a-reading-has-to-remain.md) · [Finite alternatives](what-the-new-input-can-change.md)

Suppose a replacement has yet to be proposed. Can we specify a short list of old abilities, such that any replacement preserving those can preserve **every** old ability? In one family, three distinct old records at a site can be tested with one later use. Four require two. The calculation concerns preservation of entire functions, not a count of observed trials.

Use the finite one-commitment setting of the main paper. The original modules, their records, the sites, new signals and physical rule F are given. Allow the **replacement** modules and their records to vary. Every site has one private signal for each distinct way its settings affect F and at least one signal beyond these. All signal combinations are admitted at every past.

A test consists of one family of old local tables and the entire function of pasts and signals it produces. The replacement passes if some family of its own legal tables can produce this same function. Different tests can use different families. For a known bad replacement one separating function is enough by definition. Here the tests must be fixed **before** seeing which replacement will be proposed.

## First a small example

A site has three different incoming signals, a, b and c, but just two settings. It can use both settings while separating the signals as follows.

| Record | First setting | Second setting |
| --- | --- | --- |
| 1 | a | b, c |
| 2 | b | a, c |
| 3 | c | a, b |

If we know which two signals have the same effect, we can distinguish all three records, even if we cannot say which setting was used. It matters that both settings can be made to have different effects somewhere. It also matters that the rest of the apparatus can be made to reveal such a difference. We must secure this for **all** the groups at once.

## The bound

For each old group M count three things.

* R(M) is the number of different earlier records it can have.
* Q(M) is the number of tuples of fresh signals at its sites, the product of their alphabet sizes.
* d(M) is the number of different rows of F, taking M's settings as rows and all remaining settings as columns.

Ignore groups with d(M) = 1 for this count. For the others let L(M) be the number of partitions of Q(M) distinct input tuples into exactly d(M) nonempty unlabelled classes. This is a Stirling number of the second kind. It is a finite combinatorial count. It is at least two, since each d(M) is at least two and Q(M) exceeds d(M). To see the latter, representatives of single-site rows suffice to obtain all group rows, and each site has its additional signal.

**Choose the smallest positive integer k with L(M)ᵏ ≥ R(M) for every active M. A fixed list of k tests suffices.** This is an upper bound for the given machine. If every active group has one site and a constant earlier record, every replacement can imitate its tables using that site's fresh input alone. In that case no test is needed, including when no group is active.

## How to choose the list

Choose a reference past shared by the whole system. For every active M, the [test detecting a split](where-a-reading-has-to-remain.md#if-a-group-is-split) assigns settings to every input tuple of M. With surplus signals treated as repetitions, its ordinary cases include all the representative settings. Thus it partitions the input tuples according to the d(M) rows they produce, with every row represented.

Assign to each old record of M a different sequence of k partitions from the L(M) possibilities, allowing repetitions in a sequence. There are enough by construction. Make the first partition for its reference record the one just described. Perform this separately for all old modules with the **same** reference past.

For test number t, each module uses the t-th partition belonging to its record. Assign its classes bijectively to the distinct physical rows of that module and use a setting from the assigned row. At the reference record for test one, use the split test's assignment itself. Two settings from the same row can be used interchangeably. Inactive modules can keep constant settings throughout.

### Why any split fails the first test

At the reference past the first test agrees in effect with the simultaneous split test. At the cut through the old group M, the two spare signals from the main proof require more rows than the new module N can give. The bound exceeded is d(N). For example, when the effect is both individual bits, d(M) for the whole pair is four. The three rows needed across a split exceed the new side's two. Therefore every active old module lies within a new module if the replacement passes.

### Why every old record must be distinguishable there

Now suppose the replacement passes all k tests. Fix a test, a past and a new module N. Look at the required effect as a function of all private signals, with signals of N down the side and all other signals across the top.

At this past **every active old group can realise every one of its physical rows** by some fresh input. It makes no difference that the signals putting it in a row can depend on the past. We ask for a property of the whole effect table. The signal combinations are independent and all are present in it.

Consequently the effect table has exactly d(N) different rows. Indeed, no active old group is now split. Inactive sites cannot influence F. To obtain the effects of any physical settings, choose signals independently for each active old group realizing the row of those settings. Substituting the settings within a row, group by group, preserves F. The choices for groups inside and outside N can be made independently, so the table exposes every distinction between N's rows as well as every relevant outside setting.

Any simulating table at N must therefore group its own signal inputs by **exactly** this partition into d(N) classes. It could make at most d(N) physical distinctions. Combining two classes would give too few. Splitting any class while retaining all the others would require more than d(N). This assertion concerns classes of settings with the same effects, allowing a different labelling of them.

If two pasts gave N the same earlier record, the replacement's local table would force the same partition in both. Suppose an active old module M inside N distinguished those pasts. At least one of the k tests uses different partitions for M. Take two M inputs grouped together on one past and separated on the other. On the second past choose signals for all the other active groups to expose this difference in M's physical rows. Keep the inside signals so chosen when comparing the two pasts.

On the second past the two inputs to N then give different effect rows. On the first past they give the same row, since only M's signals differ and its two settings have identical effects there. That contradicts the required fixed partition at N. Every active old record is thus recoverable where required. The [main result](where-a-reading-has-to-remain.md#the-condition) now gives preservation of all uses.

## When the bound is sharp

The first site selects one of d positions, d at least two, using q possible fresh signals with q greater than d. The second chooses a row of d bits, with at least 2ᵈ+1 possible fresh signals. The effect is the selected bit. The old modules are the separate sites. Only the first has a variable earlier record, taking R distinct values on R pasts.

Write L for the number of partitions of q inputs into exactly d nonempty classes. Consider **any** k proposed tests. At each past and in each test, the first site assigns its q signals to at most d settings. Refine that partition arbitrarily to exactly d classes, splitting classes when necessary. This is possible since q is greater than d.

If R exceeds Lᵏ, two pasts have identical sequences of the chosen refinements. Construct a replacement at the same sites. At the first, merge just those two records. Give the second the entire past. For each test, the first site can now transmit by its setting which class of the chosen refinement contains its input. This is well defined even for the merged pair. The second can supply a bit for every class, since it knows the past and its own signal. Within a class the old first setting was constant at that past. Thus every proposed test is passed.

But the first site has lost an earlier distinction, so the replacement has lost at least one old use by the main theorem. For R greater than one this proves that the bound for this family cannot be improved. For R = 1 there is no nontrivial preservation question here. With d = 2 and q = 3, L = 3. Three earlier records need one test, four through nine need two.

## What this count does and does not offer

In this problem a fixed family of functions can discriminate a loss without going through all possible old tables. Each function can still range over a very large set of inputs. A few successful runs do not establish its availability over that whole set. The investigator designed these checks using the old apparatus. No part is credited with constructing, choosing or understanding them. The result does not prescribe how many experiments a learner should perform.
