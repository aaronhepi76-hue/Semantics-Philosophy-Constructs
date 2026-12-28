INVESTIGATOR ONLY     ·     NO WORKER RESULTS IN THIS FOLDER

Every entry in possibilities.csv follows from the stipulated world.
There are no hidden answers for a learner and no model predictions.
No individual history was chosen as the truth of an ambiguous case.

A two-digit string is ordered first time, second time. For a lamp pair
1 means on. For a shutter pair 1 means open. For samples 1 means light.
The delayed pair is in contact order. A slash separates alternatives.
Read the file as text to keep leading zeros. "same" means that the left
contact reports the first time. "swapped" means it reports the second.

The first four records

1. Earlier light at the first time requires an open shutter then. Only
   the left contact indicated open. Thus the left reports the first
   time. In the new encounter it is again the left that indicates open.
   The first lamp state was off. The second is unresolved.

2. Earlier light at the first time now goes with only the right contact
   indicating open. The current deliveries are unchanged. The second
   lamp state was off. The first is unresolved.

3. The earlier pair of dark readings permits either correspondence.
   The new delayed pair still establishes one open path. Both samples
   were dark. At least one lamp state was off. Naming the particular
   time cannot be justified from these deliveries. Both off remains
   possible. “Exactly one off” would go too far.

4. As in line 1, the left reports the first time. Only the right now
   indicates open. The second lamp state was off. The first is unresolved.

Before the delayed pair, all four lamp histories are consistent with
two dark samples in all four cases. This makes a later first warrant
possible. It does not imply that the recipient first made a different
judgement and then corrected it.

The time control changes an assumption of the apparatus. If the late
pair reports only later conditions and the shutter can move freely,
two earlier dark readings are consistent with every earlier lamp pair.
No change in the visible entries need reveal the change of apparatus.

To reproduce the table from this folder with standard Python 3, run

    python3 -ISB enumerate_cases.py

The program checks the saved table and prints a confirmation. It
enumerates possibilities as an examiner. It never runs any Ada,
chooses a response or modifies the record. No network is involved.
