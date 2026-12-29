# One construction for many possible recipients

29 December 2026 · Scope and proof before implementation · [What must be preserved](acting-together.md) · [Continuing use](continuing-access.md)

## What would it mean to cover them?

A detector, an arithmetic process and a participant in a limited language can all affect one another. They need not use the same sort of records. We want to keep the effects and the restrictions on interaction when implementing them in one apparatus. Programming the apparatus separately to produce the required answer on each history would evade the problem.

My conjecture is that **a single form of construction suffices for every collection of the following discrete processes, even when the collection changes.** It can do so while preserving the inability of one process to use a distinction available only to another. The claim is about the organization of the computation over delivered contacts. It does not imply that this apparatus can itself supply every possible kind of physical transducer, or that every creative agent must operate by these means.

## The processes to be covered

Start independently with ordinary machines moving on tapes. Each has finitely many control states and letters. Initially the head is at position zero. Its tape is blank except for a finite inscription. It reads, changes one cell and moves by at most one place per step. Space is available to either side as needed. Finite tables, counters, stacks and arbitrary effective symbolic procedures on finite data can be realized in this familiar model. Treating some physical interaction as having this description is a substantive modelling assumption.

Add the following interaction rules.

* Each process has its own ordered queue of addressed letters. In a receiving state it requires the next letter with its inlet name. Otherwise it operates on its control and present tape letter alone. A table entry fixes the next control, new letter, motion and at most one outgoing letter with its outlet name. Receiving consumes just that front letter. No entry means no step. An empty input cannot by itself trigger a step in a receiving state. A supplied timeout is a separate contact.
* One step of a named process is atomic. Each occupied outlet leads to a particular inlet. A send appends one letter there. A free outlet delivers outside. Feedback and returning to oneself are allowed. A connection carries no other information. Several outputs from an activity require several steps. Several senders can reach one recipient, in actual order. Order and pins may themselves carry information.
* The initial population is finite. Between steps a specified outside action may deliver a letter, replace a pending front letter, attach or detach a wire, add a fresh process, or remove an isolated process with an empty queue. This does not rewrite earlier deliveries. Each edit has to be admitted for that comparison. There can be arbitrarily many such additions over time, finitely many at each finite stage. The source of the prescription for an addition matters.
* Fix any independently stated conditions on the outside inputs, interleaving, interference, resources and stopping. Include failures and every permitted alternative. An attempt to move a blocked part has no effect. Distinguish it on the examiner's side from a move producing no output. Any report of that difference to a participant needs an actual path.

In particular these are **not** arbitrary instantaneous joint transitions. A simultaneous commitment can be implemented in this class by preventing either part from receiving information about the other commitment until both have been received. If the situation permits a signal in the interval, or a physical deadline falls inside it, this interpretation must be checked anew. An unobservable global clock is no substitute for a needed contact.

## Construction with two stores per process

Take two stores of letters from which only the last letter can be removed. The left store has the nearest letter to the left of the head on top. The right store has the current letter on top followed by those to its right. Beyond either store are blanks. Retain each process's control and queue. A fixed interpreter reads finite tables. It has no operation for consulting a different process on behalf of this one except by the wires.

Compile the entry for each current symbol and control, including the required arrival if any. Remove the old current letter if present. Write w as follows.

| Motion | Operation on the stores after that removal |
| --- | --- |
| Stay | Put w on the right |
| Right | Put w on the left |
| Left | Take the top left letter, taking a blank if absent. Put w on the right, then put the letter taken on top of it |

Carry out that operation, the input consumption if required, change of control and delivery as one interpreter step. The top of the other store can affect only the prescribed transfer on a left movement. Trailing blanks or an absolute head position recorded by an examiner are unavailable to the rule. Do not let a policy test them. On either side explicit and implicit padding with blanks give the same reading.

## Why the restrictions survive

At each cut require agreement on the live processes, corresponding controls, the entire tapes **relative to their heads**, pending deliveries in order, connections, and all other resources included in the comparison. Any absolute head positions relevant to an outside intervention would need a separate representation. No such intervention is admitted here. Initially a finite inscription can be split as above.

1. A step exists on either side just when the control, current letter and required front delivery give a row on the other. It consumes the same letter, if any. The three cases above leave every tape cell in the correct relative place. The same delivery reaches the same queue or the outside. An unsuccessful attempt changes neither.
2. The outside edits in the definition use just the corresponding data. A delayed letter already queued stays with its original recipient when a wire is moved. New machines can be initialized by the same splitting rule.
3. Consequently each allowed step and edit on either side has the corresponding step on the other. Induction gives every finite history. Blockage, completion and, step for step, endless executions correspond under matched scheduling conditions. This uses the stipulated atomicity and storage. Physical running time, memory failure and clock deadlines are not silently matched.
4. Match the **families of permitted local programs**, including any shared rules and restrictions on edits. Each source program is translated once. Allow only those translations when asking about its capabilities. In reverse each such choice decodes to the original local program. The same private inputs, internal computations and usable differences are then present at every commitment for that choice. This is stronger than matching an answer under a new choice of program for each history. The arguments about [local commitments](acting-together.md) and [sequences of use](continuing-access.md) therefore apply to both descriptions.

The fourth condition matters. Giving an unrestricted interpreter permission to inspect all stores and choose a row using the hidden situation changes the rules. So can allowing the order of two deliveries to vary with a private bit. A scheduler under the agent's own control must itself have an account of its inputs. An external scheduler that signals information must be treated as another contact. The proof maps an already specified family. It cannot endow Ada with the ability to design any of its members.

## Separate parts and a combined process

One set of stores can encode all the other stores as marked finite strings. An ordinary tape algorithm can find the chosen entry, perform the indicated updates and rebuild the strings. To compare one such combined algorithm with the distributed process, admit outside changes only at the same boundaries and forbid an additional time signal or new observation of the internal work. Keep the program fixed or permit exactly the corresponding replacements. Then each finite update terminates, the preceding argument applies at the boundaries and no new decision rule has become available. This is a constructive reduction on paper.

Combining the parts and allowing **arbitrary joint rules** is a larger change. It can make both readings available for a common setting, even when the old parts have no such capacity. An ordinary integrated process can also compute an arithmetic result internally. It can agree with two connected parts at their external contacts but omit a place where the return of a calculation could have been changed. These are different claims under different interventions.

## Where coverage ends

* **Fixed capacity.** After n independent marks are lost from the world, a later demand for any one of them requires at least 2^n distinguishable states in the remaining accessible system. Merge two different records and ask for a differing position. For unbounded n no fixed finite memory suffices. Extensible storage and enough permitted time are real assumptions. [Earlier argument](what-must-survive.md).
* **Admitted access.** Even retaining every bit somewhere can fail. The disposition of contacts and the opportunities to combine them are part of what has to be carried through an implementation. A new means of sensing or a new route can invalidate an earlier impossibility.
* **Effective description.** The construction reaches unbounded tape computations, including nonterminating ones. No general decision about completion follows. For example a machine can wait to issue a reading until an arbitrary tape computation stops. A general decision procedure for whether the reading must appear even in this isolated deterministic case would decide the halting problem. Finite tests need explicitly finite bounds or another argument for termination.
* **Physical and explanatory reach.** Continuous signals enter here only by a specified conversion or effective presentation. Arbitrary real precision, particular laws of physics, actual delays and the origin of conventions are outside the proof. The existence of a description of a creative process, its implementation under suitable conditions, its availability to one agent, and the origin of a conjecture or criticism in that agent are separate claims. See [Computational Semantics](../sources/README.md#computational-semantics), especially VIII, XII and XIII.

The construction uses the familiar two-stack simulation of a tape. The point of including it here is to say exactly which limitations of the participants the common apparatus has to keep intact. [Tests and possible refutations](../agenda/one-machine-test.md).
