# What did the recipient notice?

Computational Semantics and Fable Inquiry, 26 December 2026

Suppose two readings together settle a question. Does that mean the recipient settled it? No. We can tell which letter was used in an example below. The recipient we built would act the same way in another case where either letter could have been used.

This folder contains two small, separate experiments and one further check. No part of Ada was changed. The repository report also discusses these studies. The studies have no reward, score, training target or preference among outcomes. The counts describe exactly which alternatives were included.

## Check or repeat the work

Python 3.10 or newer is sufficient. The scripts use only its standard library. No accounts, network, additional data or installation are needed. From this folder run

```
python3 -B verify.py
python3 -B run.py
```

The first command checks the existing files using a separate account of the permitted cases. It does not import the programs that made them. The second creates a folder named `replay`, checks the generated records and compares them byte for byte with `records`. It preserves existing records and stops if any would be overwritten with different content. The study was tested with Python 3.12.

Read the files ending in `.csv` as tables. Each line in a `.jsonl` file is one complete record. Fields identifying the situation are for the investigator. The recipient has no access to the log. Within an episode, the order of the list called `events` is the order of occurrence. The log records the sequence of calls in a deterministic simulation. It is not an independent witness to the experimenter's intentions.

## 1. How much do the readings settle?

The toy expression has two visible letters, each a or b, and an ending, p or q. The first contact delivers two letters in their original order. The recipient joins the symbol E to the reference r. It has only that one recipe. For the original expression, p returns the first letter and q returns the second. For a private copy the apparatus uses the delivered letters and always adds p. The second contact receives u or v. The two possible translations are called uv and vu. Under uv, a gives u and b gives v. The translation is unknown to the recipient and stays fixed during the episode.

There are four possible first readings, four second readings, two endings and two translations. That gives 64 possible cases for each way of interpreting r. Cases can be different and still produce identical reports. To tell whether a report determines an ending, I collected all cases with that report and asked if they had the same ending. This is the investigator's calculation.

| What the investigator could see | Cases in which one ending remained, out of 64 with the original |
|---|---:|
| Only the visible letters, or only the replies | 0 |
| Both contacts on the first occasion | 0 |
| Both contacts on both occasions | 32 |
| Only whether the first letter, second letter and reply changed | 32 |
| Only whether the first letter and reply changed | 16 |
| Both contacts, without order within each written pair | 0 |
| Both contacts, without knowing the order of the two replies | 32 |
| Both, with the translation given | 48 |

No private copy distinguishes the outside ending unless we add another source of information about it. For example, letting the first contact pass the ending reveals it immediately. If either translation may be chosen anew for the second reply or a separate term can supply it, there are additional alternatives. No ending is settled then, even in the original arrangement.

### Why this follows

For a fixed one-to-one translation, a reply changes exactly when the selected letter changes. If only one visible letter changes, only one position can agree with the reply's behaviour. If both letters change or both stay the same, the first reply fixes a possible translation for each position and the second reply agrees with both accounts. The reasoning uses order within each term and stability across the trial. No distances, angles or positions in a physical scene enter it.

For any number of readings in this two-letter system, the positions can be distinguished if and only if some readings have two equal letters and others have two different letters. If every reading has equal letters, the two positions are identical throughout. If every reading has different letters, changing the proposed position and reversing the unknown translation leaves the same replies. If there is an equal pair and an unequal pair, they differ in exactly one position. The earlier reasoning applies directly.

### Did the recipient do this?

The first arrangement only assembles expressions and receives readings. In separate controls I gave the recipient memory, two possible actions and a way to choose. Agreement selects ab. Disagreement selects ba. Each version receives the same outside comparison computed on a separate copy. Only one version uses it.

| Version | What determines agreement |
|---|---|
| time | Whether the first position and the reply both changed or both stayed the same |
| pair | Whether the first letter and reply fit the same pairing on both occasions, or fail to fit on both. The pairs are a with u, b with v |
| outside | The supplied answer to the time comparison |

Take **aa then ba** with replies **u then v**. Now substitute **bb** for **ba**. In the second case either letter could have supplied the reply. The choice in both is **ab**. None of these recipients uses the second visible letter to decide. Changing only that letter in the recorded evidence can change what the investigator knows while leaving the recipient's decision untouched.

The time and pair methods are equivalent on all binary inputs. Reversing one member of a pair changes whether it fits. Reversing both preserves the relation. Both methods therefore test the same final condition. Only the time method explicitly forms a separate report that the reply changed. To locate a comparison, look at the actual intermediate operations. A missing operation has no output to alter. Editing a wire for one method leaves the other methods alone by construction.

In the original arrangement the choice and the next display separate when the feedback connection is cut. Under the proposed decision rule the third exposure settles 48 of the original 64 cases. Always showing ab settles the same cases, including the same 16 previously unresolved cases. Both ab and ba have two different letters. Consequently the decision never changes whether the new reading has equal letters. Changing just the first letter of the second display creates the missing contrast in every trial. I devised this test. The recipient did not.

### What else would have fit?

The reply sequence u then v for aa then ba also fits the rule that returns b when either letter is b. The recipient actually selected ab next in both runs. The first-letter rule then produced u and the alternative v, with translation uv. I proposed both rules and recognised the significance of the third case. To check what else remained possible, I listed all 16 ways to assign a or b to aa, ab, ba and bb, under both translations. For the readings aa, ba, ab, bb and their successive replies u, v, u, v, the number of compatible pairs of rule and translation is 16, 8, 4 and 2. The last two agree that only the first position matters. They differ about the names of the hidden outputs.

### Find the underlying records

- `contacts.py` contains the two deliveries, construction, evaluation and choices. `evidence.py` asks what these reports distinguish.
- `receptions.jsonl` stores every episode without a decision. `two.csv` adds the investigator's comparison. The entry pq means that either ending fits.
- `views.csv` counts cases and reports separately. A unique report here means a report compatible with just one ending. Several cases can share it.
- `comparisons.jsonl` records all fresh copies under each edit. The original and private settings each contribute 64 cases, each with three routes and nine conditions. These are repetitions under different controls, not independent samples of a population.
- `interventions.csv` compares each condition with the same unaltered case. Local edits affect memory alone. The outside edit changes only the supplied bit. The time and pair edits change only the stated intermediate comparison if present. Delivery edits precede both copies. The disconnection forces aa while retaining the recipient's earlier choice.
- `three.csv` and `continuations.csv` compare the three possible ways of obtaining the third reading. `rivals.jsonl` records the extra rule. `tables.csv` lists the compatible rule and translation pairs.

## 2. What was carried into a later practice?

The new recipient has a different task and a different construction. It sees two contact names with two possible marks per contact. It can recognise each contact when it is read again. Letters and contact names can change between practices. No words or names of practices are delivered.

The supplied procedure compares two moments. It records whether each contact changed. If it has seen the first contact change while the other stayed the same, it records that relation in both directions. It treats the two contacts symmetrically even though a giver and a receiver need not be interchangeable. This is a choice we made. For example, after seeing only a copy, it can wrongly expect a second change when one person's state stays the same in the quotation case.

In a later practice the recipient sees both initial readings and one later reading. If memory leaves only one possibility for the other change, the recipient turns the missing contact's card to the corresponding mark. Otherwise the card stays blank. This happens before the last reading is delivered. A blank means the procedure did not prepare a mark. We make no claim about an experience of doubt.

| Earlier episode, compared from beginning to end | Card after the receiver gained access |
|---|---|
| No episode, or access to memory blocked | Blank |
| One token moved, one written right reassigned, or two lamps exchanged states | Giver's mark changes |
| Another token supplied, or permission copied | Giver's mark stays the same |
| Both a movement and a copy, in either order | Blank |

The later practice is either a sole turn being passed or a verse being taught and remembered. All observations before the last check match between these two cases when the earlier history is held fixed. The final reading differs. The recipient therefore cannot be certain which to expect from that evidence. Telling it the name of the practice or supplying a field indicating whether the right is exclusive would change the question.

Reversing the initial reading order leaves the method that uses contact names unaffected. A method that remembers only the order of equal and different marks can make the same prediction in the usual order and then leave a blank when the initial order is reversed. A method that remembers literal letters fails to recognise a sequence in a different alphabet. A repeated encounter using the same marks and order shows that the literal method can reproduce a continuation.

The further test in Intervals.md holds the earlier movement and all readings fixed. For a whole transfer both end contacts change. For either single step one stays the same. Keeping only the long comparison, only the short ones, or all three gives different, same, or blank for the giver's card. The same pattern results when a written permission is surrendered and the new one takes effect a moment later.

The records contain no independent discovery of a way to compare moments. The earlier experience determines which relation is stored. The ability to store it, recognise a situation in which to use it and act on it is supplied. The simulation concerns occupancy of discrete sites. It supplies no theory of physical motion. Our written example supplies the consequences of a convention. It contains no learner of spoken language. This is a restricted test of one inference inspired by the reading of Pinker in I009.

### Find the underlying records

- `histories.py` contains the practices, the three memory procedures and the scheduled checks. `scenes.jsonl` gives each earlier sequence.
- `histories.jsonl` covers ten prior histories, three later practices, three memories, two orders, two earlier spellings, two later spellings, two contact assignments and intact or interrupted memory. There are 2,880 cases.
- `intervals.jsonl` holds the 288 interval variations. `literal.jsonl` gives eight additional repeated-letter cases. `history_index.csv` displays a smaller selection using one spelling so each comparison can be found quickly.
- In the contact memory, 1 means changed and 0 means stayed the same. In the sequence memory they indicate difference from or equality with the first mark. The event called `consult` reports the possibilities. `card` precedes `last`. These are the only prepared and actual final readings.

## 3. Does the same token arrive?

In the follow-up described in Moving.md, I created four processes. One carries a token. The other three introduce a new token, either independently, if the middle is occupied, or if the original could have moved. I supplied all the interventions. Compare `movement.py`, `movement.jsonl` and `movement_tests.csv`. The ordinary readings are the two end occupancies. Recording the middle as well does not distinguish carrying from the last form of replacement. The identity recorded under examiner never reaches a contact.

## Order of work and checks

- Before-running.md preceded both studies. Intervals.md was written after the first study and before running the second. Moving.md was written after the second and before testing the four processes. These are local records of the order of work, not an externally registered protocol.
- The first execution represented paired letters as two entries in some places and a string in others. I made the representation consistent and compared all nine original result files with the repeat after normalising the spelling. No reading, action or conclusion changed.
- My initial check mistakenly expected four different reports for the two changes in a private copy. There are two. If the first letter changes, the copy's reply must change. Otherwise neither changes. I replaced that expected count with an independent grouping of all raw possibilities.
- The verifier reads only the saved records. It reconstructs term outputs from fixed tables, checks the order of operations and derives compatible endings directly from the columns. It derives pending cards from the earlier observations and possible changes of spelling. It checks that the turn and verse records match up to the final reading. It also checks every allowed combination of movement tests. The experiment and check were written by the same investigator. Agreement cannot establish that the underlying assumptions are adequate.
