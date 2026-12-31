# What can a spare message save a sense from having to distinguish?

31 December 2026 · [The six cases](one-more-group.md) · [The question as it developed](../agenda/what-would-break-trace.md) · [Checks](../reports/breaking-trace/replay.md)

Suppose an early message and a later sense both contribute to an activity. How many distinctions must each make?

I had been comparing arrangements at the beginning and at the end. Here they can agree on **every required answer**. Even the least number of messages at the end stays the same. It is during a change of arrangement that one part may have to supply a distinction the other cannot.

**With four messages available during the change, the late contact W needs just two distinguishable values. With only the original three messages, W needs five.** With a larger set of cases this difference can grow without a fixed limit. The account concerns one particular contact. Several other parts also grow in the larger constructions.

## 1. The cost of protection

Return to [the fourteen requirements](one-more-group.md). The reader has the message and can take one later reading. P tells the digit and R the letter. W receives an undisturbed value X which can be affected by a pulse. For each possibility in the table, the pulse can arrive or stay away.

| Early case | P | R | X before interference | Answer identifying the case |
| --- | --- | --- | --- | --- |
| A1 | 1 | A | 2 | a |
| A2 | 2 | A | 0 or 2 | b |
| B1 | 1 | B | 0 | c |
| B2 | 2 | B | 1 | d |
| C1 | 1 | C | 0 | e |
| C2 | 2 | C | 0 | f |

Let a second, unprotected branch operate whenever X is positive and the pulse stays away. This branch continues working under its own law throughout. Its output is unavailable to the reader. Add a second possible use of the early message. The reader may have to indicate whether that branch operated. Which use is required is settled **after** the message. For each use the reader may choose its own single field. Nobody asks it for both replies at once.

If W is forced to zero by the pulse, an ordinary positive reading of W tells us the branch operated. If W is protected from interference, it always gives X. Consider B2 alone.

| Pulse | Protected W | Did the other branch operate? |
| --- | ---: | --- |
| Absent | 1 | Yes |
| Present | 1 | No |

P, R and the early case also agree. No enlargement of the **earlier** message can rescue this use. It was already fixed before the pulse. The very thing that made the reading useful in the previous comparison has erased a difference needed by the second activity.

## 2. Could we give W a better way of responding?

Allow W to be any fixed function of X and pulse presence. The sensor has no access to the requested use or the identity of the case beyond those two inputs. The sender can change one assignment at a time. Prepare a reader for the destination before the move. It has to work on both sides. There is no message in flight, simultaneous replacement of both parts or other retained clue. The reader may change between services. It must handle either use throughout.

Start from three messages for the three letters. Finish with two messages, for instance one for A2 B1 C1 and one for A1 B2 C2. R works for identification at the end. P worked for it at the start.

### If there is a spare message

Let W have two values indicating whether X was positive with the pulse absent. This makes the second use possible in every group. One value cannot handle the two B2 histories. For the first use [the four-message route](one-more-group.md) uses P or R throughout. So two values are necessary and sufficient for W. The two-message destination is smallest. No single field identifies all six. Even a complete report of X and the pulse leaves B1 and C1 indistinguishable.

### If there is no spare

The first move has to put a third case alongside an old pair. P has only two values. R repeats the letter of the pair. Answering which case it was therefore requires W on that message.

W cannot distinguish cases that can present the same X, since the pulse can also agree. A1 and A2 can both present 2. C1 and C2 both present 0. Only B can take a third case. Its two cases already use 0 and 1. Only A1 can join them. The first move is forced.

In A1 B1 B2 the second use must also take W. Neither P nor R registers the pulse at B2. Look at the possible replies of these two uses.

| X | Pulse | Which case? | Did the branch operate? | A possible W |
| ---: | --- | --- | --- | ---: |
| 0 | Either | B1 | No | 0 |
| 1 | Absent | B2 | Yes | 1 |
| 1 | Present | B2 | No | 3 |
| 2 | Absent | A1 | Yes | 2 |
| 2 | Present | A1 | No | 4 |

All five pairs of answers are different. If W gave the same reading on two of these lines, one of the two readers would have to give opposite answers on identical inputs. **Five values must be available even though only one use will ever be made on that service.** No operation has to assemble the pair of answers. The pair is a way for us to prove the limit.

The last column attains the bound. W distinguishes the three cases in this temporary group and tells whether the other branch operated in any group. After moving B1 alongside A2, the letter again identifies the case in both changed groups. Finish by moving C1 and C2 as before. Ignore the extra distinctions once they are unnecessary. A single fixed five-valued W suffices. A device that can vary this reading between stages would still need all five possibilities at that first move if it also has to supply both uses under the same rule.

## 3. What did Trace do with the alternatives?

The two inputs to W allow six combinations. Group combinations together whenever they give the same reading. Renaming the readings has no effect. There are 203 such divisions, including the one that gives the same reading always. We supplied them all as literal questions to the unmodified program.

| Values of W actually used | Some case fails even alone | Start fails, another division works | Start works, three are already least | Need four to reach two | Three suffice to reach two |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 0 | 0 | 0 |
| 2 | 29 | 1 | 0 | 1 | 0 |
| 3 | 68 | 11 | 3 | 8 | 0 |
| 4 | 34 | 11 | 7 | 13 | 0 |
| 5 | 4 | 2 | 2 | 6 | 1 |
| 6 | 0 | 0 | 0 | 0 | 1 |

The second outcome means that at least one original group fails although a division serving the entire task exists. The three groups need not all fail individually. The last two columns require both the original arrangement and a move to a smallest two-message arrangement.

Only one division into five readings works without the spare. It merges just the two situations at X = 0. Four of the other five-valued rules fail even if we fully identify the early case. In particular, **having five possibilities and distinguishing the needed five things are different conditions**.

[An independent calculation](../reports/breaking-trace/checks/crosscheck.py) generated the divisions in a different order, identified conflicts directly between rows and followed assignments of cases to numbered messages. It agreed on all 203 outcomes. This checks the reported finite comparison. The proof explains why the first move is forced. Neither establishes that an Ada found a way through.

## 4. No fixed limit to this difference

For each k of at least two, start with three messages for A, B and C, each with k cases numbered 1 through k. Each case still needs a distinct identifying reply. The other use and the order of access are unchanged. Use the following laws.

- P gives the number from 1 through k.
- R gives the letter together with the number, except that it treats 1 and 2 alike within each letter. For k = 2 this is just the letter.
- For B numbered i, X is i − 1. For A1 it is k. For A2 it can be 0 or k. All other A and C cases have X = 0. The pulse can be present or absent in every case. W still has access only to X and the pulse.

Use the same exchange of A1 and B1 as before. Then send C1 to the message containing B1, and all remaining C cases to the message containing A1. Each end group now has one of the two cases numbered 1 and 2 from each original letter, and may contain higher numbered cases. R identifies every member. A single group still cannot work. P and R repeat answers, and X = 0 can come from both B1 and C1.

With a spare, put A1 there first, bring B1 to A and then put A1 with the remaining B cases. Throughout the change an original group or any part of it can use P. Each new group outside these original groups is part of one final group and can use R. W can be just the two-way report of the other branch. Two are necessary by B2 as before.

Without the spare the first move creates a group of k + 1. P has k values. R repeats the first two members of each intact original group. Only W could work. The original A group repeats X = k and the C group repeats 0. The B group uses every X from 0 through k − 1. Once again **only A1 into B** is possible.

There W must separate k + 1 values of X for identification. For each of the k positive values, it must also distinguish pulse presence for the second use. The zero case needs no split. This requires **2k + 1 values**. Report X together with pulse presence on positive X, and a single value on zero. That suffices before, during and after the change. Following the first move, B1 can go to A. The remaining moves are as in the spare route.

Only three late fields are offered in every member of the family. Their ranges, the number of cases and the reader rules can grow. This result concerns the range required of W under a particular restriction on messages and changes. It is no statement about physical cost, bits per second or an unlimited saving in total storage.

## 5. Which inference about Ada survives?

We can have an enduring activity whose start and end require only a two-way contact, while an intermediate organisation needs an arbitrarily finer distinction at that same contact. Measuring only what is used in the two settled arrangements could badly misdescribe what the change required.

There is a limit in the other direction too. An extra earlier message can keep A1 out of the awkward group while the other cases are reassigned. It can never tell us about a later independent pulse. The early message changes **which distinctions the late reading has to make together**.

An investigator who can see all the alternatives can describe this dependence. A recipient might carry it out without registering anything about the organisation it left behind, what went wrong or why the new organisation became possible. [How this bears on memory](../reports/breaking-trace/return.md)
