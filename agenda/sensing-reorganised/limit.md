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

## After review, still before the checks in this note

The first return in four sites needs a correction of attribution. **Firing counts and joint participation are different.** A singleton adds nothing. In the return in six sites each of the three fires eleven times before the first returns. They add 10, 11 and 11 units respectively. Under the matched pairing comparison, each member of the group adds one.

Equal amounts in two intact histories cannot by themselves show that the second increment matters. Remove only the increment made by the autonomously firing second pair, leaving its pulses in place. Compare restoration and an ordinary path where low contacts prevent the second response. Compare the entire states after clearing. Try every later singleton.

* At four sites after 123 then 14, cuing 4 should still give 23 **even without** the second increment. The two drives fall from 2/3 to 1/3. Cuing 1 should give 23 only with the increment. Without it their drives are \(1/3-1/2\) instead of \(2/3-1/2\). The difference comes through the change to the mean in each receiving row.
* At eight sites after 12 produces 34, cuing 1 should give 34 with or without the second increment. But cuing 3 should give 12 with the increment and 124 without it. Test every within-group pair, every singleton in that group and the 35 prepared partitions. This is a second comparison. Withdrawing a load changes individual totals. It does not isolate pair specificity on its own.
* For the altered eight-site histories, also probe with 27 strong. At site 1 the drive should change from 1/10 to zero after just two changes of four frames each. The lower bound of 28 concerns singletons alone.

## A failed extrapolation retained

The first deletion check at c753afc failed. I had put an extra prediction in the checker. I expected the four-site case to behave like the eight-site case when cuing a member of the second pair. After 123 then 14, I expected a cue at 2 to yield 14 intact and 134 after removing the 23 increment. It gives **14 in both**. The original triple had already added 1/2 to the 23 connection. At site 3 with the increment removed its input is \(1/3-1/2=-1/6\). Including the increment makes it \(-5/6\). Both are below threshold. In eight sites the analogous input changes sign. The original tests with cues 4 and 1 in four sites remain. The next saved version uses this post-result correction for the extra cases. The original failed line is preserved in this note as the prediction that every member except the cue would have responded after deletion.
