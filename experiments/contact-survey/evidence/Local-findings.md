# Why all nineteen readings mattered

*Ada can need nineteen readings together even when every connection she uses relates at most two things. The number of readings that matter and the size of each connection are different questions.*

Four positions, P, Q, U and V, keep their values. Earlier sensors gave 0 at all four. Each control can hide its position. So a 1 requires the control to be on. A hidden value can also be 0. Five delayed readings now arrive. Each gives the value at one of two possible positions.

| Arrivals | What Ada receives |
|---|---|
| First and second | A 1 from P or U. Another 1 from P or V. |
| Third and fourth | A 1 from Q or U. Another 1 from Q or V. |
| Fifth | A 0 from U or V. |

The fifth reading forces at least one of U and V to be 0. If U is 0, the first and third readings make P and Q both 1. If V is 0, the second and fourth do the same. We can establish what happened at P and Q while leaving open which position supplied the zero.

A fifth position also registered 0. Could its value have been 1? Only if it was blocked. The device refuses that block exactly when the controls for P and Q are both on. The five readings force that very condition.

## Remove just one arrival

Remove the fifth. Give U and V value 1 and turn P and Q off. A block is possible. Remove only the first instead. Set U to 0 and V and Q to 1. P can be off. That allows a block too. Exchanging the names gives the other three cases.

> None of the five readings names its actual source. All five together rule out a final 1. Take any one away and a final 1 is possible again.

In a longer version we checked all 1,048,576 ways of keeping or suspending twenty arrivals. Only two lists ruled out 1. One kept all twenty. The other left out arrival 12 alone. Every list allowed 0.

_Panel 73 · Seed 2801 · 18 controls. Controls 7 and 16 form the forbidden pair, counting from zero. Before running the test we predicted that the nineteen would suffice and that each was essential within that set. We learned from the run that adding arrival 12 never changed this answer._

# How can a small operation do this?

*Keep what must follow if a particular position has one value. A connection can survive even after the value of the position itself no longer matters to the current calculation.*

Suppose we have two requirements. Either X is 1 or A is 1. Either A is 0 or B is 0. If X is 0 the first forces A to 1, so the second forces B to 0. We can carry forward the shorter statement “X is 1 or B is 0”.

To eliminate A, do this for every pair of requirements that call for opposite values of A. Keep all the results and all requirements that never mentioned A. If the remaining values satisfy those results, no two requirements still force opposite values on A. We can put A back consistently.

## Making the five readings into nineteen

Replace a reading of 1 from X or Y with three readings from new and old positions. The new positions A and B have their own controls.

| Reading | If X and Y are both 0 |
|---|---|
| A 1 from X or A | A must be 1. |
| A 0 from A or B | At least one of A and B must be 0. |
| A 1 from B or Y | B must be 1. |

These readings clash exactly when X and Y are both 0. If X is 1, set A to 0 and B to 1. If Y is 1, do the reverse. Dropping any one of the three leaves X and Y free. The new controls have no other restrictions within the nineteen. The number of requirements can still grow.

Each replacement adds two readings. Repeat seven times. Every one of the nineteen remains necessary. The same argument allows any number of replacements.

> This is where reasoning helps. We can state a consequence shared by a whole collection of possible histories. We need never write down each history to apply it.

The designer supplied the operations. The process formed particular restrictions from measured pairs and delayed readings. Its ability to revise an arrangement after a withdrawal still requires retaining the original inputs or being able to recover them.

_Method · Binary variable elimination. The argument concerns these two-position requirements. It does not cover arbitrary relations. The examiner ran many copies in parallel and also checked the complete possibilities independently._

# Why two failed attempts were not enough

*Three readings of 1 arrived. Each could have come from one of two saved positions. One position appears in every pair.*

| Arrival in the original list | Possible positions |
|---|---|
| 1 | 16 or 24 |
| 4 | 8 or 24 |
| 9 | 20 or 24 |

One way of meeting all three requirements is to hide ones at positions 16, 8 and 20. Another is to hide a single one at position 24. The same sample can supply all three readings.

On a fresh simulated copy we set the final value to 1 and requested a block. Seeing 1 meant refusal. The process tried each pair of controls. Every pair allowed a block on both devices. Only the second device refused when the three separate controls were on together.

## What the process proposed

Two copies used the same measured relations. They differed when a control could be set either way. One procedure favoured off and switched on just the three separate controls. The other favoured on and switched on all seven. Both included the forbidden three.

The examiner found this case after comparing proposed settings with the complete possibilities. We then replayed those two attempts and tried just the control for position 24. The device refused the first two and allowed the third.

> A failure can count against the particular way Ada tried to proceed. By itself it cannot eliminate every way of proceeding.

## Whose idea was the third attempt?

I selected the third setting after inspecting the candidate sources. The experiment shows exactly what the two supplied procedures missed. It leaves open how a thinker might come to try that common source. The automatic process had no instruction to explain the failure.

_Pilot panel 2 · Active mask 265 · Seven controls and ten arrivals. The three-reading example was selected in retrospect from a deliberately constructed family. To isolate a refusal we tried removing controls in turn and left each out if refusal continued. We supplied that procedure too. These diagnostic tests used reset copies._

# What a long run can add

*The useful cases are the ones in which the small account and the whole device come apart. Keep track of what changed, including cases where the final answer stayed the same.*

## What ran here

Every number below comes from the CPU. The 640 small panels used seven controls and ten arrivals. We examined 655,360 active lists and 3,276,800 individual withdrawals. Under the stated pair rule the small operation and the complete check always agreed about the possible values at the final position.

| After we added a concealed three-control restriction | Count |
|---|---|
| Lists where some settings were lost but 1 stayed possible | 385,337 |
| Lists where the last way of getting 1 disappeared | 18,221 |
| Lists where both distinct proposals would fail but a third way remained | 8,416 |
| Withdrawals exposing a difference from a consistent record | 4,895 |
| Withdrawals exposing a difference after a contradiction | 6,089 |

These rows overlap and count different things. The examiner calculated how the device would respond on every eligible list. With all ten arrivals, 243 panels allowed a new attempt. The supplied procedure tried the settings and isolated the hidden group on 138 of those panels.

## What the counts cannot tell us

Some families deliberately contain a failure. Among the 80 panels with no deliberate arrangement of readings to expose the hidden restriction, three did expose it. The 8,416 two-attempt cases came entirely from the other families. No frequency in nature follows.

The separate two-control check covered every subset of twenty different readings on each of two wirings. Eleven larger panels also agreed within the pair assumption. The long survey adds different connections, reports and withdrawals. A single disagreement under the stated rules is enough to stop it for inspection.

> I would read the first unexpected case before interpreting any total. What was supplied, what was actually used, and what did the examiner notice only afterwards?

_Local checks · The numerical route comparison was added after seeing that some settings could disappear without changing the possible end. Earlier plans and the later amendments are in the research package. The Colab GPU and its mounted storage still need to pass the device checks._

# Does Ada need a GPU for one list?

*In this example she can keep the connections that follow from the readings. We used a second procedure to see how much work this takes on a much longer list.*

Start with “a 1 from P or U”. It gives two connections. If P is 0, U must be 1. If U is 0, P must be 1. We can make similar connections for every requirement. Following them can bring us from one statement to another.

Imagine that assuming P is 0 forces P to be 1. That rules out 0. Suppose assuming P is 1 also forces P to be 0. Now neither value is possible. For the requirements used here, looking for that two-way clash is enough. When no such clash exists, the program also constructs a setting and checks it.

## What we actually checked

We extended the example on page 2 to 1,001 readings. All were necessary. The final value could be 0. It could not be 1. We removed each reading in turn, restoring it before removing the next. Every time, 1 became possible again.

| Work supplied or carried out | Amount |
|---|---|
| Two-control contacts before processing the list | 499,500 |
| Statements about possible values in one pass | 6,000 |
| Directed connections in the pass testing a final 1 | 6,004 |
| Separate withdrawals by the examiner | 1,001 |

Each shorter list omits at least one reading. A setting that works without that one also works without any further readings. We can draw the conclusion for all shorter lists without visiting each of them.

> A long list of necessary readings can have a short account. How do the connections in that account first become available to Ada?

The designer gave the procedure both the form of the rules and a way to test pairs. The specific refusals came from the device. How much of this prior access can we remove before the procedure ceases to work?

_Follow-up after the first results · Standard Python on a CPU. Each variable has two possible values, represented separately. The check uses strongly connected components of the implication graph. See checks/one_list.py for the construction. This argument assumes the supplied pair rule._

# Can a refusal change what Ada does next?

*On page 3 I chose position 24 after seeing the difficulty. Can a supplied procedure get there without being told which position to try next?*

We gave the procedure the readings and access to a fresh copy of the device. This time we omitted all the preliminary tests of pairs. We stipulated the first failed setting from the earlier case and supplied the following procedure.

## What happened on the new run

The device refused when the three controls for positions 16, 8 and 20 were on. The procedure turned off one control, repeated the attempt and restored it. It did this separately for each of the three. All three reduced settings worked.

That gave a restriction. Never put those three on together. It holds because we specified that turning on more controls can never cancel a refusal. The procedure kept the restriction. To respect it, at least one of the three had to be off. The procedure reconsidered the readings with that condition in force.

> A reading of 1 had to come from the shared position if its other possible source was exposed. The next setting switched on just the control for 24. It worked.

## A more general check

For a new list, begin with any compatible setting. On refusal, leave a control off if the refusal persists without it. Keep going until every remaining control is needed. Retain that group and form another setting. Every further refused proposal must expose a different group because the new attempt avoids each group already found.

Starting afresh for each list, the procedure and the complete check agreed on 655,360 lists on each of two versions of the apparatus. With a hidden triple, 213,595 lists produced a refused proposal. On 149,507 of those a later setting worked. On the other 64,088 no setting could give a final 1.

A pair could also cause a refusal. The procedure isolated the hidden triple on 43,799 lists. On 23,420 of those, a later proposal still worked.

_Separate CPU follow-up after page 3 was known. A reset copy, stable observations and the ability to try settings incompatible with the original readings are supplied. The implementation admits any number of pairs and at most one extra minimal triple. Earlier agreements cannot justify these assumptions._

# Did the retained connection matter?

*We arranged for two copies to give the same first answer. Then we changed just the connection each had retained.*

The readings require P, Q and R to be on. Device A refuses whenever P and Q are on together. Device B refuses whenever P and R are on together. Each device refuses the only setting compatible with all three readings. In each case the final value can only be 0.

The procedure tests each removal on a reset copy. A still refuses with R off. B still refuses with Q off. After the remaining tests, the first procedure retains the pair PQ. The second retains PR.

## Withdraw the requirement for R

We kept the two remaining readings fixed. We withheld the contact records. We recorded what each copy did before either could receive another reply.

| Which pair each copy retained | On device A | On device B |
|---|---|---|
| Original pairs | Rules out 1 | Proposes PQ |
| Pairs exchanged | Proposes PQ | Rules out 1 |
| Pairs restored | Rules out 1 | Proposes PQ |

With the original connections, B can turn R off and its proposal works. The exchange changes the very next step. On A the proposal would fail. On B the procedure rules out 1 without trying a setting that would work.

> The initial answer was the same on both devices. Exchanging the particular connections exchanged what happened next. Restoring them restored the earlier difference.

## Which role belongs where?

Sensing registered a value. A supplied observation procedure linked it to an attempt. The process retained a relation across attempts and used it after the withdrawal. Could that be a function of perception? The intervention tests the use of the relation. We have yet to settle what qualifies as perception.

_Proposed as a control before the follow-up. The examiner arranged the exchanges. No question, explanation or criticism of a conjecture was required of the process. If the procedure could test only settings compatible with the first three readings, it could never have told these devices apart at that point._

# Which tests can we leave out?

*Return to the 1,001 readings. We already know that the two controls P and Q must be on. In this experiment the procedure received no names for the forbidden pair.*

The first proposal happened to turn on all 1,000 controls. It failed. Try turning off the first half. If the device still refuses, leave those controls off. If it allows the block, some member of that half matters. Split the half and try its parts. Continue with both halves, always using the switches still on.

| How the procedure obtained the restriction | Contacts |
|---|---|
| Test every pair before considering the list | 499,500 |
| Try the setting, then remove controls one by one | 1,001 |
| Try the same setting, then remove groups | 21 |

These counts cover the full list. Testing every pair also tells us about pairs we may never need. The other procedures stop when they have enough for this use. A single contact can require resetting hundreds of switches. The examiner’s checks are separate.

## Why the position of the pair matters

A part we cannot discard must contain a member of the final pair. The first split gives two tests. At each of the next nine levels at most two parts need splitting, giving at most four tests per level. Including the first proposal, the limit is 1 + 2 + 9 × 4, or 39.

We checked all 499,500 locations of one forbidden pair, starting with every control on. The totals ranged from 21 to 39. Just 536 locations took 21. The maximum occurred in 238,144 cases.

## What defeats the argument?

Let R cancel the refusal caused by P and Q. A trial with just P and Q fails. The procedure keeps PQ and excludes a final 1. Turning on R as well works. That setting refutes the exclusion.

> Which contacts can Ada make, and which relations persist across them? We supplied both the access and the law governing refusal.

_The grouped procedure isolated a minimal group on 43,267 refusing starts across 2,407 small devices with two to five controls. It needed more tests than individual deletion on 28,392 starts and fewer on just one. A short account does not guarantee that obtaining it will be cheap._
