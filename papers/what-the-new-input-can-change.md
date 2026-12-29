# How much new input is needed to expose a loss?

29 December 2026 · [The replacement question](../agenda/before-an-unknown-use.md) · [General theorem and notation](where-a-reading-has-to-remain.md)

One site of a machine can take over a computation from another if the physical interaction between them does enough of the work. When is that possible? Here the rule F and finite signal sets are fixed. We ask for a guarantee across **all** preparations and ways of grouping these sites. We give an exact test which never needs more than two pasts. For many signal ranges one can decide by inspecting F alone.

Assume all sites can affect the result. At each site i keep one representative of each setting with a distinct effect somewhere when all other settings are held fixed. The set of representatives is Aᵢ, its size dᵢ. Replacing settings by representatives one site at a time preserves every possible effect. Let qᵢ be the number of new private signals, at least one. As before, all combinations of signals are admitted at each past. All local deterministic tables are available for comparison.

## Two small comparisons that decide the general guarantee

A **cut** separates some nonempty group N of sites from all the remaining sites. We allow the latter group to be empty in the record comparison. Consider the replacement which can act jointly within each side of the cut. Neither side learns the other's private signals. Write the table F with settings of N down the left and settings of the other side across the top.

1. **For a lost record at i in N.** Take two pasts, 0 and 1. The old sites are all separate. Only site i has the old bit. In the replacement only the side outside N has the bit. If that side is empty, nobody has it.
2. **For a split between i in N and j outside.** Take just one past. The old sites i and j can act together, all others separately. In the replacement the two sides of the cut act separately.

For each comparison ask if the replacement can reproduce **every** effect function of the original. It suffices to write the old effect table for each choice of old local functions. Index its rows by fresh signals to N, and its columns by all outside signals. For the record test put the tables for the two pasts side by side. If there are no outside sites, both columns correspond to the same single outside setting.

Such a table can be reproduced exactly when it can be obtained by selecting rows and columns from F, possibly with repetitions. The row selection depends only on the inputs on the left. The column selection can depend on the outside inputs, including the old bit when available. Conversely those selections prescribe the two modules' settings. This uses unrestricted local tables. It may require a large finite calculation.

**If the comparison succeeds, it is already a counterexample to the corresponding necessity.** One can remove a locally available bit, or split that pair of sites, without losing any of the available uses.

**If the proposed necessity ever fails, some such small comparison succeeds.** To see this, suppose a real replacement keeps all uses. Let N be the new group containing i. For a record loss pick two pasts merged at N but distinguished by the earlier module of i. In that earlier group let only i use the distinction, and all sites use only their own fresh signals. These are permitted restrictions of the old tables. Extend them arbitrarily and consistently to all other old records. Their effects must still be reproducible. The new N has one fixed record on both pasts, and a joint outside reader knowing the bit can imitate all the remaining replacement groups. That gives precisely the first comparison. For a split fix a single past and restrict the old joint behaviour to one crossing pair, with the remaining sites acting singly. Pooling the other new groups gives the second comparison.

Thus a general necessity across arbitrarily many possible pasts and records is equivalent to the failure of the indicated small comparisons for every relevant cut. To check a **given** recipient with additional restrictions, do not silently grant it the pooled outside reader. The finite [test of local actions](acting-together.md#any-number-of-processes-any-finite-act) remains available.

### A pooled comparison can give the wrong answer for a particular replacement

Take three binary settings i, j and k. The effect is j when i is low and k otherwise. Give i two possible fresh signals, j and k three each. Originally the three sites are separate and i has an earlier bit x. Move x to both j and k. If j and k can act together, they can provide any two-bit list. Leaving i to indicate its own fresh signal then suffices for every old effect, since the other two together know x and their own two signals.

Keep all three sites separate instead. Use two possible signals at j and k as ordinary bits. The old rule could let the fresh signal at j through if i's fresh signal equals x, and k's otherwise. Now fix i's signal. Its setting is the same in both pasts. On one of them the old rule requires the other site's private signal. Vary that signal alone. The selected site has no access to the difference, so the new effect cannot follow it. The positive pooled comparison answered whether **some** replacement could retain the ability. It did not give it to this replacement.

## When there are at least as many signals as effective settings

Suppose qᵢ ≥ dᵢ everywhere. We can use one ordinary signal for every setting. At site i imagine fixing *all other settings*. As the setting at i varies we get one column of effects. Write Cᵢ for the set of these columns, each a function on Aᵢ. Although there can be many other sites, this is just one finite list.

### An earlier distinction

There exists some way to lose an earlier distinction at the new group containing i without losing an old use **exactly when** both statements hold.

* qᵢ = dᵢ.
* For every column c in Cᵢ, the set Cᵢ already contains **every** column that can be written using only the effects occurring in c, in any order and with any repetitions.

For example, if a column is `low, high`, the columns `high, low`, `low, low` and `high, high` must also occur. This requirement is imposed for each individual column. It does not yet require mixing values found only in different columns.

**Why necessary?** Use the two-past comparison above. On the first past, copy every ordinary signal to its setting. If i has a spare, let it duplicate the signal for one setting. On the second past, at i change only that duplicate to give a different effect somewhere. This gives more different rows than N can give, exactly as in [the main proof](where-a-reading-has-to-remain.md#if-a-distinction-is-lost-even-though-the-group-is-kept-together).

Otherwise let the second past replace the ordinary setting at i by any function of that setting. The first past on ordinary inputs displays the entire physical table across the cut. The replacement's column functions restricted to the ordinary left inputs can number at most the number of distinct columns of the physical table. All those places are already taken by the first past. Hence every column required on the second past must be among the original ones.

Hold the other left settings fixed and look at i alone. The second past can produce any rearrangement or repetition of the values in a given column c, by choosing an appropriate original setting for each desired entry. Restricting a column of the physical table to those fixed left settings gives a member of Cᵢ. So Cᵢ must contain every stated column.

**Why sufficient?** Take N to consist just of i. Have it use its signal as the setting, under a fixed bijection. The joint outside part knows the bit and all other signals. It can reconstruct the settings that the other old sites would use. They determine a column c. Applying the old i table for that bit simply selects entries of c in a new order, allowing repetitions. By hypothesis some outside setting gives exactly this column. Let the outside part use it. This works for every old family of tables although the first site no longer has the bit.

### A former pair of sites

Now assume j has at least one spare signal. There exists some replacement splitting a former pair i,j with every old use still available **exactly when** the following hold.

* qᵢ = dᵢ.
* For each fixed setting w of all sites other than i,j, collect the effects possible by varying i and j together with w fixed. Cᵢ contains **every** column on Aᵢ using values from this collection.

To prove necessity apply the one-past comparison above. Ordinary signals again exhibit the whole table. With a spare at both i and j the two-spare argument already rules out splitting. Otherwise take the extra column afforded by the spare signal at j. The old joint pair can now select **both** its settings as arbitrary functions of the signal at i. Hold all other settings at w. Every requested effect in the stated collection can thus be produced at any specified row of i. As in the previous proof, no new column across the cut can occur. Restricting again to that one varying site gives the condition.

Conversely, isolate i and pool the outside. For any original use in the one-past comparison, the outside receives j's fresh signal and can determine the settings w of all the other singleton sites apart from i,j. As a function of the signal at i, the required effect is a column of the specified kind. The outside can set its sites, including j, to provide it. It need not keep w fixed in its simulation.

If both sites have only the ordinary number of signals, this proof by an extra column need not apply. The two small comparisons at the beginning still decide the matter.

### The two conditions differ

Take two settings at i and five at j. The five columns of the effect table are

| Setting at j | Setting 0 at i | Setting 1 at i |
| --- | ---: | ---: |
| A | 0 | 0 |
| B | 0 | 1 |
| C | 1 | 0 |
| D | 1 | 1 |
| E | 2 | 2 |

Give i two possible fresh signals and j six. Every column made from values of a **single** existing column is present. Moving an earlier bit from i to j can retain every use. But a module controlling both could require a column `0,2` on the spare signal at j while keeping the five ordinary columns. There is no sixth column. The pair cannot be split without a loss. The old bit and a fresh opportunity to act jointly are different provisions.

### A size check without inspecting all the columns

One nonconstant column has at least two effects. The first condition therefore requires at least 2 raised to dᵢ distinct columns when qᵢ = dᵢ. The physical rule must have room for at least that many different outside settings. The two-site selector in [the main paper](where-a-reading-has-to-remain.md#why-the-signals-matter) attains this bound exactly. This counts different settings of the physical arrangement. It says nothing about whether a particular mechanism has already made use of them.

## Limits

The small comparisons decide whether inclusion would force each local recovery or forbid a particular split **for every preparation** under the given signal sizes and rule. They do not tell us whether the replacement was made, which information was used in a run, whether the old signals remain accessible after a first act, or who could devise the later use. Correlated fresh inputs, limited settings or table families, feedback before commitment, and performance at real deadlines each change the problem.
