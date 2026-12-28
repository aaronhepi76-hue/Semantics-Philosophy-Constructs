# J2 r1 · What follows while the removable bit is unknown

## Scope and result

Assume a stable answer for every nonempty word on a and b. One unknown
bit e applies throughout. Any contiguous piece whose own answer is e can
be removed without affecting the reply if a nonempty remainder survives.
The initial record has ab=1 and ba=0. With both observations inverted,
exchange 0 and 1 on the two settled classes below.

There are exactly two possible answer functions. Count a as one step up
and b as one down. If a walk returns to zero without ever going below it,
the answer is the observed answer on ab. If it returns without ever going
above zero, the answer is the observed answer on ba. Every other walk
has the answer 1−e. A nonempty walk cannot satisfy both return conditions.

Thus *all* unsettled words have a common unknown bit. A nonempty family
of them, however large, admits precisely the two constant assignments.
One further reading anywhere in that family determines all answers.
No number of readings in the two settled classes can distinguish the
two laws. The result is about words over the stated alphabet. It neither
specifies other letters nor provides a reading for the empty word.

## Why the list is exhaustive

Call the two letters x and y in the order for which xy has answer e.
Then yx has the opposite answer. Remove pairs xy until none remain,
stopping at a final pair if the next removal would empty the word.
A last pair gives e. Otherwise what remains is a nonempty string r of y's
followed by x's, either group possibly empty. If r begins with y, put
yx before r. Removing the xy at the join restores r. If r ends with x,
put yx after r instead and remove the xy at that join. If r had answer e,
removing r instead would give yx, whose answer is opposite. This would
make the same word give both replies. Hence r gives 1−e.

Counting x as up and y as down, removing xy preserves the final height
and the minimum height, counting the starting point. A residue of i
copies of y followed by j copies of x has minimum −i and final height
j−i. Hence exactly the walks staying nonnegative and ending at zero
can disappear completely. Conversely, inserting such a walk in any
word preserves both its final height and its minimum. This proves the
required erasure law for each of the two proposed functions. They give
different replies on a. The counting argument belongs to the auditor.
The two study branches instead use deletion and attachment.

## Smallest test and limitation

Take a and b. Each by itself can return either bit. For one instrument
the possible paired replies are (0,0) and (1,1). Let the settings vary
independently and all four pairs arise. Cross them and only (0,1) and
(1,0) survive. Restoring the shared setting restores equality. The same
individual possibilities occur in all four tests. The equality result
uses their dependence. In this problem two open words never force
disagreement within one law. Crossing simulates two different settings.
The full square and the crossed pair are controls on the calculation,
outside the original one-law premise.

The first new forced answers occur at length four. For instance aabb=1
and bbaa=0. The old two-reading procedure leaves both open. Even abba,
with equal letter counts, stays open since its walk visits both sides.
An old blank can therefore mean an unavailable deduction or a genuinely
undetermined answer.

The investigator supplied the law, the pair of conditional channels,
how their results are joined and the request to compare two words. In
together.py the receiving calculation sets each allowed bit provisionally,
uses the record to form its removable and contrary pieces, forms the two
replies and compares the requested pair before the new readings on a.
The duplicate control repeats an already computed value, bits[0]. It
does not run a second independent derivation. The later continuations
are separate constructed cases checked by an outside balance rule.
The comparison has an observable effect at the equality outlet. This
record alone shows no subsequent action selected by that outlet. It
provides no evidence of the recipient discovering the erasure condition
or deciding to ask about equality.

## Link to the older contradiction

In 15-conflict.json the reply 0 on a^17 b^17 already contradicts ab=1,
ba=0 and the promise, even with a=0 withdrawn. The offending triple is
minimal. Each of these deletions even permits retaining a=0.

* Drop ab=1. Constant 0 works, with e=0.
* Drop ba=0. Give 0 exactly when the count of b is divisible by 17.
  Such pieces can disappear without changing divisibility, so e=0.
* Drop the long reply. Use ordinary nonnegative balanced walks with e=1.

These are external explanations of the recorded inconsistency.
The receiver in 15 was given all four replies for its conflict test.

## What ran

Run `python3 -ISB check_joint.py STUDY_ROOT`. The independent checker reads
all four 19 records and relevant 15 records, using a signed walk. See
checked.txt for the saved output, plan.txt for prior knowledge and
inputs.sha256 for input versions. No implementation modules are imported.

Each of four panels contains 2,051 reused words and five further words.
The summary 19-split counts only reused ones. Without inversion, 68 old
ones give 1, 64 give 0 and 1,919 remain open. Inverting the receipts
exchanges the first two counts. Two further words have settled answers,
one of each bit. The other three remain open. All 134 settled answers
survive either continuation. All 1,922 open answers follow the later bit
on a. Duplicating the first branch would set every open reply to 1.
The ten pairs in 19-joint give equality, unresolved, inequality and
restored equality under the four specified routes. None disproves the
two-law result. The all-length assertion rests on the proof above.
