# What did the early pulse change?

30 December 2026 · [Try the comparison](Waits.html) · [Plain text](Waits.txt) · [Proof](../../papers/where-the-waits-fall.md) · [Reproduce](../../experiments/wait-placement/README.md)

Suppose S sends a signal to A and B. Later, B responds. Would B have responded if that signal had never reached it?

**Two machines can have exactly the same history of pulses, reach exactly the same present state, and give different answers to that question when we go back and repeat the histories without the delivery.**

What can be learnt from this depends on who has access to which history.

## What changed

We returned to the four sites S, A, B and C. Each can pulse or stay quiet. Each has a connection to each of the other three. Every time two or more sites pulse together, the connections between them grow stronger.

The sites receive three kinds of contact. A high contact makes a site pulse and a low one keeps it quiet. At an intermediate contact the site responds when its connections to the neighbours that just pulsed are weaker on average than its connections in general. This gives joint activity a way to suppress a later response.

We added a rule from the earlier work on time. We compare pulses at corresponding contacts. A separate clock would reveal the difference in timing. During a wait, every connection loses the same proportion of its strength. The sites do nothing else during the wait. We allowed different lengths of wait. Neither machine receives the length as a reading.

Each round has ten contacts. B has an early opportunity to respond to C, and a later one to respond to A. The activity is the same in both machines. For the first comparison even the waits are the same. Only their order changes.

```text
                     After round 1       2       3       4
Order 1 retains               1/5     3/10     1/2   10/21
Order 2 retains              3/10      1/5   10/21     1/2
```

The fractions are what remains, so 1/5 represents a longer wait than 3/10 under our rule. The waits have all been applied by the beginning of round five.

## The comparison at round five

Both machines received the original signal. Make one more copy of each from the beginning. In each copy, block that early delivery just at B. Leave delivery to A intact. Change nothing else in the contacts or waits.

```text
                             B early in round five
                         Intact             Copy
First order              Pulse              Pulse
Second order             Pulse              Quiet
```

This continues to matter in the repeated activity. From round three onwards, in the first order blocking the signal makes no difference to B's early response. In the second order blocking it reverses every one of those responses. This continues for as long as the activity is repeated, even if we now apply further waits alike.

At the later B response the difference in dependence is over by round three. At A the response to C continues to depend on whether A itself received the original signal. Blocking delivery to B has no effect there. In the other direction, blocking delivery to A can change what happens at B.

**Has the first copy lost the effect of the signal entirely?** We tried a different use of the very same connections. Just before round five, make B and C pulse together, then A and B together. Now let B respond to A.

```text
                         Intact             Copy
First order              Pulse              Quiet
Second order             Pulse              Pulse
```

The order in which blocking matters has reversed. No more waiting was needed. An account saying simply that one machine kept the effect and the other lost it cannot explain both uses.

## Why the order matters

When B pulses with C, their connection grows. That can prevent C from eliciting a pulse from B next time. When B pulses with S later in a round, their connection grows instead. That changes the average against which B responds to C.

The first of the later pulses starts a regular alternation in the early response. In both intact machines it comes in round two. On the copies the threshold is different. The first wait in order 1 lets the later pulse through in round two. In order 2 it takes both waits. This starts the alternation a round later. No site needs to count rounds.

There is a way to see the whole result in a single calculation. Multiply the fractions retained so far. With the delivery present, the later pulse starts in the round after the product first drops below one third. With the delivery missing, it has to drop below one quarter. Both opening fractions are below one third. Only the first order begins below one quarter.

What took work was arranging for all six intact connections to agree as well. If that requirement is dropped there are much shorter examples. With it, the [proof](../../papers/where-the-waits-fall.md) gives four boundaries between rounds as the minimum in this construction. At least three of them must involve an actual reduction when we rearrange the same waits.

## What the intact machine knows

There is no remaining difference between the two intact machines at the beginning of round five. They will respond alike to any common future we can give them. We can distinguish how they got there because we know where to change the past on two separate copies.

The historical dependence of a response on a particular delivery is therefore **something we can establish without its being a fact the present machine can recover about itself**. If a higher process ever needs to use that particular distinction, we must say how it can reach the process. An account of the actual present response alone does not supply the missing history.

## When a difference can be recovered

Change one of the waits very slightly in both orders. Now the intact connections differ. For a whole range of changes, no sequence of further contacts with no more waiting can ever reveal the difference in the pulses.

With one further wait the situation changes. Make B and C pulse together. Wait until 420/719 of every strength remains. Make S, A and B pulse together. Give B an intermediate contact. Its response now differs between the two orders. This same sequence works for every permitted value of the varied fraction except the exact point where the states agree. A small error in the extra wait leaves a range it can no longer separate.

Thus the distinction can be absent from the intact machine, present but unusable by a given set of activities, or usable when one further operation is allowed. These are different claims even in a machine with only four sites.

## Limits and the return to movement

The researcher supplied the field, the contacts, the waits, the isolated interruption, the comparison and the extra test. The field changed its own connections by the supplied rule and used them during subsequent activity. We found the mathematical relationship. No question about the cause of a response occurred inside the field. The fractions and all tests are exact. Indefinite alternation need not survive finite precision.

These are the four sites in the [returning response](../returning-use/README.md). The connected groups running on a graphics processor and the [camera receiver](../visible-catalogues/README.md) have different rules. In particular the camera was given ordered pictures. [The next issue](../../agenda/movement-field/scope.md) is whether the actual changing field can retain and use a difference between the two orders of the same pictures, and what supplies the spatial reference by which either order could mean a direction.
