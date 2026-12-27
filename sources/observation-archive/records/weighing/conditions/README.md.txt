# What can we tell from a printed number?

Suppose a scale rounds to the nearest unit. On X Y X X Y its underlying readings are

    299.70   499.85   700.20   900.45   1100.60

They print as **300, 500, 700, 900, 1101**. Taken as exact, those numbers say Y is heavier under the six rules. In fact X is heavier. Start X at 299.70, add 200.25 each tick, and let Y read 0.10 less than X at the same time. No extra fault is needed.

## How far can we trust the comparison?

Keep the [six alternatives](../criticism/README.md), one at a time. Allow **every** reading, including the first three, to differ from the underlying value by at most e. Those first three still print as 300, 500, 700 on X Y X. We have two more ticks, one weighing on each.

Let b be the underlying Y response minus the X response at the same time, before any extra shift. **We can always tell which is heavier when |b| exceeds 10e.** We make no advance promise about b. The procedure may decline to answer but must never give a wrong order, even for arbitrarily small gaps. The bound concerns display units. It says nothing about how many grams are enough.

Weigh X. Call its departure from 900 r. Call the last reading's departure from 1100 s. The [interval test](../criticism/checks.md) chooses the same weighings. Here we use the two answers together in a different way.

| Fourth reading | Last weighing | When to answer | Use the sign of |
|---|---|---|---|
| `abs(r) ≤ 3e` | Y | `abs(s−r) > 4e` | s−r |
| `abs(r) > 3e` | X | `abs(3s−4r) > 8e` and `abs(r) > 4e` | −r |
| `abs(r) > 3e` | X | `abs(3s−4r) ≤ 8e` and `abs(r) > 10e` | r |

Positive means Y is heavier. Negative means X is heavier. Otherwise leave it open. This test assumes one of the six rules fits and does not check every possible contradiction.

## Why it works

Write T = s−r for a final Y and D = 3s−4r for a final X. Each entry has absolute value at most the indicated bound.

| Rule | Fourth X | Final Y | Final X |
|---|---|---|---|
| Odd | r+b within 4e | T−2b within 4e | s within 4e |
| Change | r−3b within 8e | T within 4e | D within 8e |
| Cold | r+b within 4e | T within 4e | s−2r within 4e and D+2b within 12e |
| Any pair | r within 3e | T−b within 3e | never chosen |

These follow by substitution. For example, if the errors added to the five readings are u, v, w, x, y, then under change D = u−4x+3y. Under cold D+2b = 2u−2v+w−4x+3y. Carrying the same errors through both subtractions gives a tighter bound than allowing each subtraction to go wrong independently.

* **Final Y.** The first three rules require |b| ≤ 7e. A larger gap must come from a pair. Above 10e the test answers. Whenever it answers, only odd or a pair can fit and both give the sign of T.
* **Final X.** No pair can fit. If |D| > 8e, only odd or cold can fit. If |D| ≤ 8e, odd requires |r| ≤ 5e and cold requires |r| ≤ 10e, using D = 3(s−2r)+2r. Thus both X verdicts are safe.
* **Will it answer?** With |b| > 10e, change gives |r| > 22e. Odd and cold give |r| > 6e. Odd then gives |D| > 8e from its bound on s. Cold gives |D| > 8e directly from its bound on D+2b.

## Why the strict inequality matters

Set e = 1. Write a for the starting X response, d for drift and c for the extra shift. The errors below are added in order. All three devices print **300, 500, 700, 910** on X Y X X.

| Rule | a | d | b | c | Errors | Last choice and reading |
|---|---:|---:|---:|---:|---|---|
| Change | 299 | 204 | +6 | −8 | +1 −1 +1 −1 +1 | X gives 1116, Y gives 1114 |
| Cold | 285 | 208 | −10 | 16 | −1 +1 −1 +1 −1 | X gives 1116 |
| Cold | 275 | 212 | −10 | 24 | +1 −1 +1 −1 +1 | Y gives 1114 |

Whichever last weighing we choose, a gap of −10 can be mistaken for +6. We have to leave that answer open. Starting with Y instead already fails with zero error and gaps of either sign as large as we please, as the [fixed pairs](../decision-check/README.md) show at 900. Scale deviations and errors by any positive rational e. If real meter parameters are allowed, the same construction works for every positive real e. The limit applies to arbitrary bounded errors. A known rounding rule or a prior guarantee excluding smaller gaps would be a different problem.

## Two other ways to change the test

* **Give us time.** Leave X on for one unpaid tick, then weigh Y and X. Those two fixed readings suffice under the exact six rules. Even with any number of idle ticks, one reading cannot suffice. At tick t ≥ 3 the departure under cold alone is (2−t+[Y])b. Under odd and cold together it is [Y]b. Here [Y] is one on Y and zero on X. One multiplier is nonpositive and the other nonnegative. A zero hides every order. Opposite signs let opposite orders agree.
* **Change the list of rivals.** The [table of departures](../decision-check/README.md) gives a short check on the 127 lists. With O for odd, C for change, W for cold, L for lag and joined letters for pairs, XX fails if and only if any pair is allowed or C and L are both allowed. XY fails exactly for C with W or L. YX fails for O, OC, or C with L. YY fails for W with O or OC. If YY fails, so does YX on the very same fourth Y of 900. Starting with X can handle both branches unless C and L are both allowed. These tests give exactly 11 lists where adapting saves a tick.

Run `python3 -ISB check.py` here. The program checks the coefficients of every error separately, exercises 39,366 noisy cases and checks the examples and all 127 lists. For the [simultaneous shifts](../criticism/checks.md) it gives an independent check for every four-tick extension. Each losing schedule has an explicit combination of shifts that changes the gap while keeping every reading on the straight line. Each winning schedule has weights that recover the gap. Every three-tick schedule is the beginning of at least one losing four-tick schedule.
