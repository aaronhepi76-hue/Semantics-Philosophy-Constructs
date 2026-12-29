# What can the order of signals actually establish?

[Main answer](README.md) · [Original timing table](first-answer.md#can-a-relation-arise-without-counting-the-same-interval) · [Working manuscript](../../sources/README.md)

The letter example in *Computational Semantics*, Part XVI, derivation 16, lines 1927–1940, uses containment of two intervals to derive a strict inequality. It then uses assumptions about repeatability to apply a bound on another occasion. Here is an extension and a check on what can physically produce the proposed record.

## How the order could reach one recipient

Use two local mechanisms A and B. No shared counter is wired to them. There is only one active exchange. Each signal has the stipulated source. Positive travel times may vary from one journey to another. A’s ticks have equal lengths from zero through the fifth mark, including the wait for the last reply. B’s two ticks are equal to one another. Local receipt marks at A are exact in this construction.

1. A sends at its zero. Receipt starts B, which immediately sends a start reply. The reply reaches A at its tick one.
2. A sends a second pulse at its tick four. A contact at B records its arrival between B’s first and second ticks.
3. B finishes at its second tick. The end reply carries the contact’s state. It reaches A at its tick five.

The distinct paths, allocation to this exchange and the contact at B are design grants. This explains what could carry the order to A without handing A a list of the investigator’s times. If an unrelated pulse could set the contact, or B’s exact fractional arrival phase were available, the assumptions would change.

## The exact range

Use A ticks as units in the argument. Let D be B’s duration. B starts strictly between zero and one and finishes strictly between four and five. Consequently

    3 < D < 5.

Every duration in that open interval is possible if B’s tick length is unrestricted. Start B at (5 − D)/2 and finish it at (5 + D)/2. Its first tick ends at 2.5. Let A’s second pulse reach B halfway between four and B’s finish. Both replies have time to reach A at one and five. Each journey takes a positive time. B has the same local order throughout. There is no remaining measurement of those journeys in the specified record.

Allow B ticks of only one, two or three A units. The candidate durations are then two, four and six. **Only four fits.** A designer could supply an operation that registers equality with four A ticks on this record. The restriction on possible rates is essential to this inference. Admit a tick of one and three quarters as well and a duration of three and a half becomes possible with the same registrations.

An assumption about A matters too. Let only its fifth tick stretch from one unit to three. B can now start at 0.5, tick at 3.5, receive the second pulse at 4.125 and finish at 6.5. Replies can reach A at one and seven, still its first and fifth marks. B has lasted six units. The earlier bound used A’s uniform ticks through receipt of the last reply.

## Which delays may we hold fixed?

Call the first outward delay p, the second outward delay u and the return delays q and v in order. The record requires

    p + q = 1
    p + D + v = 5
    4 + u < p + D.

Subtracting the first equality from the second gives D = 4 + q − v.

* Equal return delays imply D = 4 even with no list of permitted clock rates. They preserve the spacing between B’s two emissions.
* Equal outward delays imply D > 4, since B has to receive the second pulse before it finishes. The restricted list has no such value below five. Under those assumptions the record is impossible.
* If both directions have fixed transit times throughout this exchange, the proposed record is likewise impossible. This would be a problem with the example, and could tell us nothing about whether the durations match.

Our original examples work because the second outward journey can be shorter. In the four-unit example, the first outward journey takes half a unit and the second an eighth. Both returns take half a unit. In the three-and-a-half-unit example, the first outward journey takes three quarters, the second an eighth, and the returns one quarter and three quarters. The recorded information is identical. These are possible schedules worked out by hand.

**Limit.** This compares overlapping activities. It does not give a comparison across later separate occasions without another condition on what persists between them. It also gives no evidence that Ada has inferred the permitted rates or the source of a pulse.
