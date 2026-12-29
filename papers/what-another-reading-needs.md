# What would one more reading need from the past?

29 December 2026 · [The question and two settled cases](../agenda/the-source-continues.md) · [The original switch law](which-switch-could-have-moved.md) · [What if the source closes?](before-the-next-movement.md)

Suppose two histories leave exactly the same possible sources for every reading. Take those sources **together**. Even the possible joint assignments are identical. In each assignment exactly one unreported reversal is needed, in both histories. They have the same last readings, and the same counts of readings, changes and operations.

A further reversal at P, then one reading at X, can force X to be P in one history and leave it open in the other. We will work out how that can happen. We will also identify exactly what can be forgotten in this class of constructions.

## An example with a shared allowance of one

Write X0 for receipt of a low report on line X, and P for a completed reversal of control P. The allowance for unreported reversals is shared across the lines. Compare the two sequences.

```text
A   X0 Y0   X1 P Q   Y1 P Q Y0 X0
B   X0 Y0   P Q X1   Y1 Y0 P Q X0
```

Each control has been reversed twice. X and Y have each changed twice. No other control can account for two changes with just one unreported reversal. The lines have different sources. So the only assignments are X at P with Y at Q, and X at Q with Y at P.

In A the first X change arrived before either known operation. The hidden reversal is needed at X. In B the second Y change arrived when P and Q had each been operated only once. The hidden reversal is needed at Y.

| What can still account for another change? | A | B |
| --- | --- | --- |
| At X | One reversal still available | None |
| At Y | None | One reversal still available |

Now append P and X1. In A a third X change could still come from either P or Q. In B only P has room for it. Both resulting records can occur on X at P and Y at Q. The complete hidden events need not be the same. This is a comparison of what each **visible** record permits.

The distinction about X is more specific than “the one exception was spent here”. The earlier change and the later change can draw on different parts of the same past. A report visible only now may have been sampled long ago.

## Exact question

Keep the [earlier assumptions](which-switch-could-have-moved.md#the-exact-assumptions), including a common known nonnegative integer bound d on hidden reversals. Stable distinct control sites, stable distinct reading lines with unknown sources, a reset without old samples, arbitrary first settings, no drift apart from recorded and hidden reversals. A sample can wait an arbitrarily long time. On a line the order of its samples is preserved. New lines and new control names are allowed without fixed limit. Work at boundaries between completed input events, and allow every finite further record under this law. The visible order between contacts matters. An observer is not entitled to read out the actual concealed samples.

Take any two nonconflicting pasts with the same registered lines. No other equality of counters, bits or inventories is required. A response on any line is a direction to its control when all surviving assignments agree, and open otherwise. Compare two tasks.

* **Truthful records only.** Require correct directions after every further record consistent with the given past. There is no obligation on impossible records.
* **With conflict.** Also require an explicit conflict response on a record with no consistent account. This includes the possibility of an alarm when a control law has failed. An alarm does not identify which assumption failed.

A distinction is necessary if a common permitted continuation requires different responses. A common truthful continuation can have different hidden causes in the two histories. It does not have to be producible at will by Ada from a particular hidden physical state. The first task is about a guarantee across lawful records. The second includes trials of inconsistent records. Neither task gives the recipient a question to investigate.

The sender is gone. Count every retained effect available to the recipient, including indirect routes. In particular, an outside replay of the two streams is excluded.

## The exact distinctions

For line i let rᵢ count changes between successive delivered bits. For control p let cₚ count completed visible reversals. A proposed connection e = (i,p) has a shortage aₑ. Take the largest value so far of rᵢ − cₚ, including zero at reset. A control not yet encountered has cₚ = 0 and aₑ = rᵢ. Even unencountered controls are possible sites. Treat them as distinct, with as many available as needed.

The [earlier argument](which-switch-could-have-moved.md#one-unreported-cause) shows that a joint assignment μ is possible exactly if it gives the lines distinct sites and the sum of its shortages is at most d. In one direction the observed changes require those reversals by their arrival. In the other, insert the shortages as early hidden reversals at the distinct sites, sample the successive runs of equal bits in order and delay their deliveries as necessary.

For a possible assignment write D(μ) for d minus that sum. For a connection occurring in at least one such assignment put

> sₑ = cₚ + aₑ − rᵢ.

This nonnegative **reserve** tells how many more changes could arrive on that line without requiring a further visible operation there or an increase in its shortage. It refers to what a record permits. It does not count physical samples inside a queue. The same reserve can arise under different actual sampling histories.

### The theorem

For service with conflict keep the following information, up to any encoding that preserves the stated distinctions.

1. Which joint assignments are possible, and D(μ) for each.
2. For every control that is unused in **some** possible assignment, its count cₚ. This includes the common value zero for unencountered controls.
3. For each connection occurring in a possible assignment, its reserve sₑ and the last bit of its line.

For service restricted to truthful records, make **one omission**. If D is zero in every assignment, drop item 3 on a connection common to every assignment. Keep the connection itself. At d = 0 this permits immediately forgetting the last reading and reserve at a line whose source has become settled.

Two pasts require distinct continuing states **if and only if** these descriptions differ for the specified service. Equal descriptions permit one update procedure, indefinitely. The claim concerns equivalence of states, not a lower bound of one physical register per entry. There can be considerable redundancy. In particular the possible assignments and all their remaining allowances need never be listed in memory.

### Why this much suffices

A new operation of p adds one to the reserves at p and to its count where retained. It cannot undo an earlier shortage. An unchanged reading does nothing. A changed reading at i uses one unit of reserve on each proposed connection of i where available. On a connection with no reserve it raises the shortage by one. Accordingly each assignment using this connection loses one unit of D. Discard any whose D has become negative.

These rules follow by taking the new maximum in the definition of aₑ. When sₑ = 0 an additional change makes rᵢ − cₚ one larger than its preceding maximum. Otherwise it does not. A new line receiving its first bit extends each assignment to each site unused in it, with zero initial shortage and reserve cₚ. Old samples might have been waiting since reset. The count of earlier operations of that site therefore matters even to the first use of the new line.

An eliminated assignment never returns. A new control name may reveal one of the previously unnamed sites. This is an extension of what was represented all along. A site occupied in every assignment will remain occupied. Its count for a first reading on an additional line will never be needed.

With truthful service, in the exceptional case every surviving assignment has already used up d and contains the fixed link. Any further charge there would defeat every assignment. On any permitted future the omitted information can therefore be ignored. All the surviving assignments continue to use that link and have no further allowance. Treat incoming changes there as immaterial to the directions. This is a single update rule even for two histories where some record is legal for only one of them. It deliberately lacks a general alarm.

The update uses only the described information and the next input. In particular a future with no requirement in one history cannot force a bad update for the other. This deals with an issue that [agreement on common futures alone](before-the-next-movement.md#if-a-movement-can-branch-or-fail) does not resolve in general.

## Why less can fail

We need continuations that actually use the ordinary operation and reading alphabet. A test that handed the receiver the identity of a source or the number of concealed events would defeat the purpose.

### 1. Different assignments

Take an assignment μ possible on the first side and impossible on the second. Choose an assignment ν possible on the second side that differs from μ on as few lines as possible. The minimum exists because the number of old lines is finite. Pick distinct actual names for any unnamed sites occurring in these two witnesses. Controls are drawn from the same open set of names in both histories. A previously unused name has count zero.

We can restrict each old line i to the two positions μ(i) and ν(i), possibly just one, without increasing the shortages of those options. If M bounds the prior control counts on both sides, deliver M+d+2 alternating samples after M+d+3 new operations of each selected control. There are at least M+d+1 changes even if the first sample repeats the old bit. Thus every outsider fails. The selected controls could handle the changes without further hidden cost. Take a fresh larger bound at each line.

On the second side only ν can remain. Any other assignment within the restricted pairs would agree with μ on an additional line, contradicting the choice of ν. The first side still allows μ. On a differing line the second forces ν's position. The first either forces something else or leaves it open. Both records are possible throughout. This proves that **even a requirement for only one direction at a time can expose the loss of a joint distinction**.

In what follows it consequently suffices to make the assignment sets differ while both histories stay possible.

### 2. Different remaining allowances

Suppose the same μ has more left on the first side. Add a new line with two fresh controls to choose from. Charge the first option exactly D₁(μ) and the other zero. To do this, let the line receive its initial bit, operate the two unused controls H − D₁(μ) and H times respectively, then deliver H alternating changes. Take H greater than d. The first extension of μ is possible on the first side alone. The second extension keeps both sides possible. Other options present no difficulty by step 1.

### 3. A movement count at a site sometimes free

If cₚ is larger on the first side, choose μ leaving p unused. Assume the previous two items agree. On a new line take an initial bit and then cₚ on the second side plus D(μ) plus one changes. Before those changes operate a fresh alternative control that many times, leaving p untouched. Extending μ by p now works on the first side alone. In both histories the fresh alternative works. The possibility of earlier sampled bits waiting to arrive matters here.

### 4. Different reserves or last bits

On a possible link e from i to p, write t(b) for its reserve less one if the next bit b differs from the last bit, and the unaltered reserve otherwise. The two values t(0), t(1) determine both the reserve and last bit. Take a b at which they differ, and arrange the histories so t₁(b) > t₂(b).

Choose μ containing e. Take an integer k large enough for the operation counts below to be positive. Operate p exactly k − t₂(b) − 1 times. At i deliver b followed by k changes. This demands **one** extra unit at e on the second side and none on the first. Indeed the extra amount is the excess, if positive, of k over the number of new operations plus t(b).

When possible choose a second-side assignment ν that avoids e, or that has at least one unit left. Before the deliveries give the different site ν(i), if applicable, k + 1 new operations. That keeps ν possible. If ν uses e it can pay for the one extra unit. As in step 2, add a new line with two options costing D(μ) and zero. The expensive extension of μ now works only on the first side. The other option preserves ν on the second. If D(μ) was already zero, the two new options may both be free and the new line is unnecessary.

The only case where no such ν exists is universal exhaustion of the allowance and a link present in every assignment. This is exactly the omission in truthful service. For service with an alarm, the same extra unit defeats **every** assignment on the second side while μ remains possible on the first. The new line is unnecessary here too.

Together the four cases provide distinguishing continuations for every unequal description. All use finite sequences. Their construction is an examiner's proof of existence. The recipient never receives a list of alternative worlds from an examiner.

## Can it be built?

Yes under this law. [The table and the bound](a-table-instead-of-the-list.md) show how a single shared number and entries for individual links encode all the assignments and their remaining allowances. An update need never list every possible combination. This also makes precise why the receiver may need a growing number of distinctions even though its present directions have not changed.
