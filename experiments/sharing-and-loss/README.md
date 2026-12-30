# Can one use change while another continues?

[Question](../../agenda/coexisting-uses/questions.md) · [Proposed explanation](../../agenda/coexisting-uses/theory.md) · [Pretrial corrections](../../agenda/coexisting-uses/repairs.md) · [Earlier study](../representation/README.md)

From the repository root use Python 3.11 or newer. No additional packages or network connection are required for these comparisons.

```sh
python3 -ISB tools/replay.py sharing-and-loss
```

Each program can also be run separately, for example `python3 -ISB experiments/sharing-and-loss/evidence/loss.py`. It prints its results and checks assertions. Keep assertions enabled. The replay command checks against the saved output on a disposable copy.

## What was specified first?

The question at 208e568 was narrowed at d7ab679. The proposals at edcdbbc cover [two picture uses](../../agenda/coexisting-uses/pictures.md), [simultaneous activity](../../agenda/coexisting-uses/exercise.md), [the last available difference](../../agenda/coexisting-uses/loss.md) and [jointly attainable changes](../../agenda/coexisting-uses/joint.md). [Revisions and extra controls](../../agenda/coexisting-uses/repairs.md) at f7f28f7 preceded these trials. The original documents retain mistaken predictions.

[Field](evidence/field.py) and [examiner](evidence/bench.py) are unchanged copies of those in [the previous experiment](../representation/evidence/field.py). The main calculations share [ordinary contacts, controlled changes and repetition checks](evidence/study.py). The three separate reconstructions use their own representations of the field and their own arithmetic with fractions. They do not read the main results. All four implementations share the specification. Agreement cannot rule out a common mistake in it.

## Where to check

| Question | Procedure and saved record | Separate calculation |
| --- | --- | --- |
| Does the earlier distinction have to be destroyed? | [Five sites](evidence/loss.py) · [Results](evidence/loss.json) | [Reconstruction](evidence/loss_reference.py) · [Results](evidence/loss_reference.json) |
| Can two separately possible changes happen together? | [Four sites](evidence/joint.py) · [Results](evidence/joint.json) | [Reconstruction](evidence/joint_reference.py) · [Results](evidence/joint_reference.json) |
| When will a prescribed repeating activity fail? | [Three sites](evidence/cycles.py) · [Results](evidence/cycles.json) | [A further starting state](evidence/joint_reference.py) · [Results](evidence/joint_reference.json) |
| Which of two comparisons of pictures can change? | [Separated opportunities](evidence/pictures.py) · [Results](evidence/pictures.json) | [Reconstruction](evidence/visual_reference.py) · [Results](evidence/visual_reference.json) |
| Can all 27 comparisons come back after both uses have acted together? | [Exercise and recovery](evidence/exercise.py) · [Results](evidence/exercise.json) | [Reconstruction](evidence/visual_reference.py) · [Results](evidence/visual_reference.json) |

## How to read the records

* The names `123456789ohjl` identify distinct sites. A string such as `13` denotes the set containing 1 and 3, with no internal order. A dash denotes silence. A binary pattern such as 011 refers to three histories in the stated order. Drives are exact. A tie stays quiet.
* Ordinary changes occur through contacts. Editing a connection in one direction, intercepting a pulse after it has contributed to a joint change and blocking an increment are diagnostic interventions. They are absent from the ordinary rule. Later tests which could change the results run on copies unless the series expressly includes them.
* In the five-site record, `p0s4` identifies a history supplied to a field. Pairs of output bits refer in order to the transmission through site 1 and through site 4. The joint comparison gives three responses at 5 with both contributions present, then each singly blocked. The delayed opportunity still makes a 25 increment in both histories. The first trial incorrectly asserted no increment. The second trial corrected that assertion. Merger across the histories stands.
* The four-site counts enumerate multisets of up to six nonuniform forced groups. They exclude redundant orderings, silent frames, singletons and full sets. The precise counts for arrival at 4 after a forced 3 were observed in the separate calculation and then checked in the main one. They are specific to that continuation.
* A repetition record lists a frame number, site, first drive and change per block. Failure times use one-based repetitions and frames. A null result follows from the drift argument. The direct trials run for a finite number of blocks.
* In the separated picture exercise the starts are 12, 24 and 13. In the simultaneous exercise they are 12, 15 and 13. K is defined separately in each test. The immediate domain comprises all 27 two-dot pictures on two distinct columns of the visual grid. The out-of-domain check 1hjl was identified during reconstruction. The return of the original recipients after the general repair was left open before trial.

These records concern an exact field under controlled contacts. The GPU survey of evolving groups has different rules and contributes no observations to these tests.

## Does the use itself persist?

The [follow-up question](../../agenda/coexisting-uses/continuing-question.md) at de80be8 follows the actual first runs at 833ceb4. The [repetition predictions](../../agenda/coexisting-uses/continuing-proposal.md) at 3cf9586 and [further controls](../../agenda/coexisting-uses/continuing-controls.md) at 9cad24c precede the follow-up trials. The first independent check of the new 68 substitution found the recipient has a different input from j6. The corrected j7 proposal at efab3be follows that finding and precedes its test. Retain the failed prediction.

[Continuing use](evidence/continuing.py) · [Record](evidence/continuing.json) · [Separate calculation](evidence/continuing_reference.py) · [Record](evidence/continuing_reference.json)

Each row in the main recovery table names the count k of preceding plain exercises. K denotes a new K followed every time by R twice and G twice. 58 denotes H. Values give the number of completed blocks before the comparisons are checked again. Both means all 27 immediate comparisons and the present sender tests. Every stage also includes checks on separate copies taken between contacts. The separate calculation reuses the earlier direct visual reconstruction. It keys the profile checks by the starting picture and row at o. The main program checks additional rows on individual intermediate stages and keys them by the required two columns and row at o. Their totals of cached rows should not be equated.

## Protection under a whole class of intervening contacts

[Scope question](../../agenda/coexisting-uses/scope-question.md) at 903140f · [General proof](../../papers/protecting-one-use.md) and [proposed checks](../../agenda/coexisting-uses/scope-prediction.md) at 249e3b8 with pretrial clarifications at a0ebbed.

[Constructed separators](evidence/protection.py) · [Record](evidence/protection.json) · [Independent comparison of all answers on short lists](evidence/protection_reference.py) · [Record](evidence/protection_reference.json)

On three sites the main check builds a particular separating input for each of 78 pairs of ordinary classes on each specified test. The first run failed to find a nonconstant example of the transmission test within the 73 preparation histories. This is explained by the strict order needed among three connections. The extra witness 23,13,13 was already in the pretrial plan. Adding this witness to the nonconstancy check leaves the short-history census unchanged. The main construction reports the prefixes it chose. A one-conditional prefix being used does not mean a forced one was unavailable.

The separate check reads the sequence of test results for each short starting history on a growing common set of prefixes. It finds the longest required separation in this finite list, which need not equal the longest construction. Its change test compares the responses after singleton 2 and singleton 3. The main test comparing immediate response to a later response on 2 is different. The main program also checks the two-cue version following the separate calculation.

On four sites the main check constructs a witness for each differing coordinate in every pair. The separate check groups starting histories by their responses to common prefixes. It covers all 471,744 agreed comparisons through length two and checks every ordered prefix at length three. The checks on the thirteen-site field and on removing a single directed choice from three to seven sites belong to the main program. The general claims require the proofs.
