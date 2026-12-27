# What the fourth reading does

Start with two unchanging portions. At successive ticks from zero the display
shows **300, 500, 700** for **X, Y, X**. Suppose we have two ticks left.
On each we can weigh X or Y. We want the heavier portion, allowing a tie.

Weigh **X** next. Whatever comes up, **either portion could still be heavier**.
Yet there is exactly one choice of last weighing guaranteed to settle the
question. At 900 choose **Y**. At every other value choose **X**.

Does that mean we can keep just the instruction for what to do next?

| Fourth, X | Fifth, X | Heavier | Difference in base display units |
|---:|---:|:---:|---:|
| 1020 | 1260 | Y | 40 |
| 980 | 1260 | X | 80 |

Both fourth readings exceed 900 and both call for X. Even the last reading
is identical. We need more of the fourth reading to interpret the result
than we need to pick the test.

## Precisely what is allowed

Write the exact reading at tick t as

    a + d t + b [load is Y] + c [rule fires].

Brackets are 1 for true and 0 for false. A shared strictly increasing response
to mass makes b positive when Y is heavier, negative when X is heavier and
zero at a tie. Its magnitude is in response units. The calibration and
linear drift are unknown. The coefficients are unrestricted rationals. One
fixed rule may act with either sign, and c = 0 includes a fault-free meter.

* O fires at odd ticks.
* C fires when the load changes from the previous tick. It is off at tick 0.
* W fires during warm-up, ticks 0 and 1.
* OC, OW and CW each require both named conditions at once.

No waiting, resets, other loads or independent changes of contact position
are available. The model is a conjecture for an invented example. The
choice of rules was informed by looking for an example where adaptation
helps. The proof below concerns these rules and makes no claim about how
often real balances behave this way.

## All the possibilities

Let f₀, f₁, f₂ be a rule's first three firing indicators. Fitting the first
three readings forces

    a = 300 − c f₀
    d = 200 + c (f₀ − f₂)/2
    b = c (f₀ + f₂ − 2f₁)/2.

The multiplier of c in the last line is nonzero for every rule here.
Consequently every rational b occurs for each rule and determines the
remaining numbers. This also covers b = 0 without dividing by b.

Subtract the continuation 900, 1100, 1300, … at successive ticks. An entry
in the table times b gives the deviation at the **last** tick of the indicated
extension. For example, XY means weigh X, then Y, and use the second result.
The last row is a later challenge to the original six.

| Rule | a − 300 | d − 200 | c | X | XX | XY | Y | YX | YY | YYX |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| O | 0 | 0 | −b | −1 | 0 | 1 | 0 | 0 | 1 | −1 |
| C | 0 | b | −2b | 3 | 4 | 3 | 2 | 2 | 5 | 3 |
| W | 2b | −b | −2b | −1 | −2 | −1 | 0 | −2 | −1 | −3 |
| OC | 0 | 0 | −b | 0 | 0 | 1 | 0 | 0 | 1 | −1 |
| OW, CW | 0 | 0 | −b | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| L | 0 | −b | 2b | −3 | −4 | −3 | −2 | −2 | −1 | −3 |

Call the two deviations r and s. For the six original rules, after X the
following cases exhaust every possible transcript.

* If r = 0, O, C and W require b = 0. The conjunctions allow any b. A final
  Y gives b = s in all cases, including s = 0.
* If r ≠ 0, the possibilities are O or W with b = −r, or C with b = r/3.
  Equality is already excluded. A final X gives s = 0 or 2r for O or W,
  and s = 4r/3 for C. Any other value conflicts with the six rules.

At r = 0 a final X cannot expose b under OC. For **every** nonzero r a final
Y gives s = r under both C and W with opposite orders. Hence the last choice
is forced at each admissible reading. A first Y cannot guarantee success
either. Both Y-first failures below share the same fourth reading, 900.

| Fixed extension | Rule and b if Y heavier | Rule and b if X heavier | Two identical extra readings |
|:--|:--|:--|:--|
| XX | OC, +1 | OC, −1 | 900, 1100 |
| XY | C, +1 | W, −3 | 903, 1103 |
| YX | OC, +1 | OC, −1 | 900, 1100 |
| YY | OC, +1 | W, −1 | 900, 1101 |

These pairs use only three of the rules. They rule out every fixed choice
of two more weighings and every procedure guaranteed to finish in one.
All the calculations work for real coefficients as well if the readings
and comparisons are exact.

Deciding the order can leave the fault undetermined. After XYXXY with
nonzero b, a sixth weighing of X gives deviation −b for OC and 0 for OW
and CW. The latter two both fired only at tick 1 and can never be separated
by extending this history. At zero strength the rules all agree forever.

## A rival that survives the successful test

L adds a fixed amount to the **current** reading whenever the previous load
was Y. It is off initially. This is an additive aftereffect. The balance
continues to respond to the current portion.

Compare C with b = p and L with b = −p. Substitution gives a difference
of 4p whenever two successive loads are Y and zero everywhere else.
With p = 1 the old procedure gets **300, 500, 700, 903, 1104** in both
cases and declares Y heavier. It is wrong under L.

After XYXXX, neither choice at the next tick separates these rivals. Two
more Ys give **1304, 1507** under C and **1304, 1503** under L. They also
resolve every instance of this ambiguity with p ≠ 0.

Allow L from the start. X first can no longer work in two extra ticks
because the C and L rivals cannot see a repeated Y. Y first still fails
on the two Y-first rows above. **Three** extra ticks suffice even with
the fixed schedule **YYX**. If r ≠ 0, s/r is 5/2, 1 or 1/2 for C, OW or CW,
and L respectively, fixing b. If r = s = 0 all cases have b = 0.
When r = 0 and s ≠ 0 the last deviation is −s under O or OC with b = s,
or 3s under W with b = −s.

Other omissions can survive indefinitely. For example, a bias whenever
Y is on the pan can cancel its base difference on every reading. Without
some way to vary that bias independently the two contributions cannot
be distinguished.

## Changes that remove the advantage

* **A free tick.** Leave X in place at tick 3 without paying for a reading.
  Weigh Y at 4 and X at 5. Under O, C, W, OC, OW and CW respectively, the
  two deviations equal b times (1,−1), (3,3), (−1,−3), (1,−1), (1,0), (1,0).
  These pairs recover b by their direction and size. This takes one more
  tick than the adaptive test.
* **A fresh start.** If we may replace the original XYX, fixed **XYYXX**
  works in five ticks even with L. Subtract the straight line joining the
  first and last displays. Call the three interior remainders x, y, z.
  The table below follows by substituting each firing pattern. The four
  conditions overlap only when x = y and z = 0, when the answers agree.
* **A known sign.** If c is known to be nonnegative under the six rules,
  the first three readings already imply b ≤ 0. A fixed XY then distinguishes
  a tie from X heavier. Allowing either sign matters.

| Rule on XYYXX | Condition | b |
|:--|:--|:--|
| O, C, OC | x − y = z | y |
| W | x − y = −3z | y − 2z |
| OW, CW | z = 0 | y |
| L | x − y = −z | x |

## Reproduce the checks

Run `python3 -ISB check.py` here with the sibling `criticism/criticize.py`.
The independent meter receives only the requested load and returns one
exact reading. The planner receives no hidden parameters. The script checks
the losing pairs, all fixed extensions up to length three and 1,911 simulated
comparisons, including other prefixes, ties and tiny rational differences.
It also checks the predicted errors with missing rules. The derivation above
covers the full families. No finite sample tests the physical assumptions,
or justifies exact comparisons on rounded or noisy readings.
