# When is a comparison of proportions legitimate?

[Main answer](README.md) · [First answer](first-answer.md) · [What a reading settles](../semantics-audit.md#what-a-reading-settles)

## State the target before reasoning from counts

The toy construction supplies an external measure of elapsed time. A pure sequence of events without a measure has an order. Equal duration in external time is an extra claim. The targets need not start together. We can compare their lengths without identifying a sender or specifying a shared zero.

Assume positive tick lengths, positive whole counts, exactly registered target and reference endpoints and complete counts. Where a tick length is used, take it to be constant throughout the indicated measurement. In the examples the actual times are ours to describe. They do not enter the recipient except through the indicated contact effects.

Consider the **attainable** complete record for a recipient at the comparison. Include the state it starts with, what has survived and anything still able to influence it. If no permitted history produces the record, the assumptions and the record are inconsistent. No duration follows. If permitted histories give different answers, no deterministic operation with only that record can always give the right definite answer. If all agree, the relation is determined under those assumptions. For finitely many records a designer could supply a lookup. Showing that an actual operation formed and used a comparison would be a further task.

This applies the working [*Computational Semantics*](../../sources/README.md), Part VII, lines 743–759, and the [prior analysis of joint access](../whose-past/conditions.md). An actual recipient need never list possible histories.

## Which quantity matters?

Suppose the first target lasts m ticks of length a and the second lasts n ticks of length b. Their durations are equal exactly when b/a = m/n. Consider the two ratios **in the same permitted history**. Across all histories with this record, if they always agree the durations are equal. If they never agree the durations differ. If they agree in some histories and differ in others, the comparison is open.

When the record or the construction fixes the count ratio m/n, this reduces to a test on b/a.

* If only m/n remains, equality follows.
* If m/n is excluded, the durations must differ. Their order can still be undetermined.
* If both m/n and some other value remain, equality is undetermined.

This gives a necessary and sufficient condition for the record to settle equality. A particular reference is only one means of satisfying it. For example, a four-tick interval must be longer than a one-tick interval if the second tick can last at most twice the first. The exact conversion remains open. If both counts are equal and the second tick can last half or twice the first, inequality follows while the order remains open.

## What if only the proportion survives?

Both references last eight units. The first target and its reference could have left four and eight counts at one unit per tick. They could instead have left two and four counts at two units per tick. All that remains of the first episode is the fraction one half. In the second episode the counts are two and four at two units per tick.

In the first history the count ratio and tick ratio are both two. In the other both are one. Each target lasts four units in either history. Taking the count ratio from one history and the tick ratio from the other would invent a possibility the construction excludes. This is why two separate lists of possibilities need not say what their [joint occurrence](../whose-past/conditions.md) says.

## Why the product rule can fail

Let R and S be the reference counts for the two targets. A supplied comparison indicates a match when m × S = n × R. The product rule compares the two target-to-reference fractions. It needs no division.

Let C and D be the actual durations the reference contacts span. Let u be the length of a tick at the first target divided by its length at that target’s reference. Let v be the corresponding ratio for the second. Then

* First target duration = (m / R) × C × u.
* Second target duration = (n / S) × D × v.

The two fractions use the same unit of duration exactly when C × u = D × v. This equality suffices for every numerical comparison. When the fractions match, it is also necessary for that match to be correct. When the fractions differ, a particular mismatch may still be correct with unequal units. A correct individual response cannot certify the underlying relation.

One common reference event registered faithfully makes C = D. For later targets we still need the appropriate transfer across occasions. The lengths of the two ticks could both change by the same factor from reference to their **respective** targets. Then u = v. Changing both clocks together only during the second target instead preserves the simultaneous ratio and changes v alone. This is the qualification missing from the informal first answer.

A constant shift of the zero cancels between endpoints. A fixed delay on a route cancels if the start and stop signals travel with the same delay on that route. Different delays at the two ends change what was measured. With rounding, missed pulses, or a partial tick at a boundary, the exact formula needs to be replaced by a comparison of the permitted durations.

## A different failure with perfectly stable clocks

Suppose a common interval lasts six ticks on A and three on B. Let A ticks last one unit and B ticks two. The target counters stop at four and two ticks. Each uses one clock. The recipient gets the reference counts with their clock names, then the two target counts in order, with no indication of which clock drove which.

| Assignment of the same target counts | First duration | Second duration |
| --- | ---: | ---: |
| A then B | 4 | 4 |
| B then A | 8 | 2 |

Some way of connecting the right reference to the right target matters here. A physical connection could retain it without a name. A paired target and reference can move together to another channel without disturbing their fraction. Moving the target alone can defeat that use. If both assignments independently imply inequality, assignment is unnecessary for that one answer.

## What the record might omit

A waiting process can act as another clock. If it changes during the interval, a different arrival time could already make two ostensibly identical records different. A route label, an earlier stored count, a retrievable source, a start or end pulse, or the phase of an oscillator could also distinguish them. If such a difference is accessible, include it in the record and reconsider the histories.

Conversely, if all the accessible processes in an isolated episode can be stretched together, including all contacts, responses and internal waiting, the same local order and counts can survive the change. A cross-episode duration comparison can then change without any change in the record. This conditional argument does not presume that such a stretching is possible in every apparatus.
