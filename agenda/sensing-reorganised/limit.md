# Does the field require an actual group?

30 December 2026 · Follow-up to the completed [first checks](../../experiments/sensing-reorganised/evidence/run.json) at 400e277. The following counterexamples were worked out after those checks, before testing the changes. They address limits on a reading of the results. They do not change any original test.

## An alternative to always forming a partition

A positive preparation makes each site responsive to its own group. But the field might merely maintain separate pair sensitivities that happened to agree on those exposures. Can we break agreement while preserving every single and pair count? If the resulting immediate effects no longer fit a partition, it would be a mistake to ascribe a requirement to make one.

Start in the positive eight-site **history** for 1234/5678. Change its multiset before exposure. Keep 840 steps, only five or six strong at each step, every site strong 560 times, every pair strong together 350 times. This preserves all four entries in every pair's frequency table and forces the two totals' frequencies. It also forces the number of times each individual is strong at each total. Indeed, across all pairs involving that individual the joint count is four times its count at five plus five times its count at six.

For distinct \(i,j\), let \(C_5\) count their joints at total five. Then \(q_{ij}=350/5+C_5/20\) and the row mean is 80. A fresh singleton at \(j\) makes the intermediate contact at \(i\) effective just when \(C_5<200\). The starting counts are 192 within, 206 across. Gaining a new across response requires a change of at least 7. Losing a within response requires a change of at least 8.

Count replacements by the number of occurrences changed after allowing arbitrary reordering. Within each total, the four categories 00, 01, 10 and 11 for the chosen pair have fixed margins. Changing 11 by \(t\) changes 00 by \(t\) and both other categories by \(-t\). This requires at least \(2|t|\) replacements among patterns of that total. The other total needs the opposite change, requiring another \(2|t|\). Thus no permitted change of fewer than **28** occurrences can alter a singleton response anywhere.

A proposed sharp example changes four occurrences at a time. In the table the common strong sites are added to each of the two specified pairs. All others are low.

| Total strong | Common | Remove once each | Add once each |
| ---: | --- | --- | --- |
| 5 | 347 | 15 and 26 | 12 and 56 |
| 6 | 3478 | 12 and 56 | 15 and 26 |

This preserves the total counts of every pair. Removing and adding compensating occurrences at the two totals leaves individual counts unchanged within each. Pairs among the four varying sites are changed in opposite directions between the two totals. A pair involving any common site is unchanged within its total. The removed five-site rows have 11 copies each and the six-site rows have 18.

Apply zero through eight such changes, always starting with a blank field. Check every single and pair count, support and all immediate singleton responses. Predict no change through six, then 1 brings in 5 **as well as** 2, 3, 4 at seven. Yet 2 will still have no effect on 5. At eight, 2 drops out of the response to 1. The table preserves full support over both totals. It deliberately changes the complete prescribed frequencies. This could disprove a general partition claim. It would leave the full-history calculation intact.

## How much organisation was really required?

A further limit on the interpretation is available by hand. For a fresh first pair in eight sites, the later use of the two pairs needed much less than a general representation of individuals. Test also the following extreme simplification, a direct consequence of the same formula.

Begin with four blank sites. Force strong 123 then 14, then make all intermediate. Predict 23. Exchange 14 for 24 and predict 13. In both cases clear by one all-low contact, then give site 4 alone and all intermediate. Expect the same respective answers with row totals 2, 2, 2, 1 in both histories. At the first uniform step the two returning sites each get \(2/3-1/2>0\). The recently active member from 123 gets \(2/3-1<0\) and site 4 gets \(1/3-1<0\). At the second use, row 4 has recently loaded just the one connection, and the crossing connections into 4 from the other two positions have zero load. Verify each choice of omitted site and its partner. Check a single strong subset from blank followed by all intermediate. It must always go quiet, since previously silent rows have no loads and the newly loaded rows receive from every site with which they just fired.

This deliberately **supplies** the first pair through coincidence. It can demonstrate the difference between forming the second pair in the field and supplying both, without showing how a group arises under matched histories. Distinguish a short example showing the mechanism from a stronger control on what the apparatus was told.
