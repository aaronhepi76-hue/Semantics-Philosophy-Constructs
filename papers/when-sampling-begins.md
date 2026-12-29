# When did the new sense begin sensing?

29 December 2026 · [Shared causes](when-two-senses-share-a-cause.md) · [Continuing after the record ends](what-another-reading-needs.md)

Imagine that an additional sense sends its first report now. Could it have sampled the switch when it was first set? Or did its ability to sample begin only now?

The difference changes what the **earlier** sense needs to have retained.

## An example

One part has lines X and Y. Another has Z. All see the same reversals. One additional unreported reversal is allowed over the whole history. The first part receives one of these records. P and Q each denote one reversal.

```text
A    X0 Y1 X1 Y1 P Q
B    X1 Y0 X1 Y1 P Q
```

The line that changed before either operation needs the unreported reversal. Thus A needs it at X's source and B at Y's. At transfer, both lines end high. Each possible connection has exactly as many visible reversals in reserve as its site has received. Every distinct assignment is possible, with zero allowance left. The local tables are identical. Each line has also reported before every site's first visible movement in both records.

Suppose the rest of the record is

```text
Z0 Z1 Z0 P X0 X1 Q Y0 Y1
```

X must use P. It needs two more changes before Q's second turn. Then Y must use Q. Which site can give Z its two changes before the **next** operation? Only the one with both a hidden and a visible reversal. It is P in A and Q in B. Both are possible, even with common polarity. Let Z have sampled the settings since reset on the same switch as the first line that changed.

Now physically install Z at transfer. The proposed continuation is impossible on both records. Its first three readings require two changes after installation. Neither record allows even one hidden reversal then. More strongly, **no sequence of ordinary contacts with any number of newly installed parts can distinguish A from B**, even if conflicts count. This needs an argument covering *other* sequences.

## What can be passed on?

Use [the same law](when-two-senses-share-a-cause.md#what-is-held-fixed). One part has a past. Its lines have distinct sources. At a designated cut we install any finite number of additional parts, each with an empty sampling history. All additional parts begin at this cut. Within each part, sources are distinct. Different parts may use a common source. A new line first delivering in the **original** part retains access to samples since reset. We leave the sites open to further registration.

Give the recipient the earlier part's exact alarm table and the common counts. With independent unknown inversions **this suffices**. With common polarity keep one further yes or no on each possible link from old line i to site p.

> At any delivery on i, starting with its first, did the number of changes reported on i reach or exceed the number of visible reversals of p so far?

Write T = 1 for yes. Unencountered sites always have T = 1. The earlier equality bit on links without a shortage and this flag agree there. A positive shortage always gives T = 1. No separate count of how many changes each old line made is needed.

## What can the switch be doing at the cut?

Fix an old possible assignment μ. It has known remaining allowance D, though the table need not specify which line spent the rest. On a selected link let c be its old visible count, a its minimum hidden requirement, r the old line's changes, l its last bit and s = c + a − r its retained reserve.

For common polarity take the following possibilities for the site's setting v at transfer and how many more changes S the old line can still deliver without further reversals.

* Always admit S = s and v equal to l reversed s times.
* If T = 0 also admit S = s − 1 and v equal to l reversed s − 1 times.

These possibilities suffice when we allow the remaining D reversals after the cut. This is a description of what can still happen. The recipient need never assert which state the switch was actually in.

To prove it, let b be 1 if the initial setting differed from the first bit on that line and 0 otherwise. At each old delivery the required number of reversals up to that point is at least the number of reported changes then, plus b. This lower bound can be met by sampling the earliest matching runs and keeping those samples until needed. The least hidden count is a + bT. In particular T = 0 implies a = 0 and s ≥ 1.

Suppose an actual past used a + δ hidden reversals at the site. In the earliest sampling reconstruction the unused reversals at transfer number s + δ − b and the setting is l reversed that many times.

* For T = 1 we have δ ≥ b. Start matched and spend a before transfer. Move δ − b hidden reversals to just after transfer, before new samples. The setting and unused reversals now agree with the reconstruction and the cost has not increased.
* For T = 0 keep b and shift δ reversals to just after transfer. This gives the second option if b = 1.

Any old samples waiting for later delivery can be reconstructed from the unused runs. Missing some intervening reversals never requires more than one available change for the next different bit. Repeat deliveries can use repeated samples. The replacement preserves the full set of delivered observations required in the continuation. It can change the unobserved past. It works because no new part had sampled it.

With independent inversions each line can be arranged to start matched. Use S = s. A site unused by the original assignment can be given either cut setting. Put any old hidden reversals there after the cut. No old delivery constrained their position on this site. Even a line in the original part first delivering after the cut can sample all these runs in their new order, since the setting always alternates.

## A continuing recipient

For any candidate extension of μ take a choice at each used site. Let C be the visible count there **after** transfer so far. At every delivery retain the largest requirement yet at that site, starting at zero. The brackets below mean 1 if their contents are true and 0 otherwise. Under independent inversions drop every bracketed term.

| Line | Requirement tested on delivery |
| --- | --- |
| Original line already delivering at the cut, x further changes | x − S − C |
| First accessible at the cut, first bit f and r′ changes since | r′ + [f differs from v] − C |
| Original part, first delivery after the cut, first bit f and r′ changes since | r′ + [f differs from v reversed c times] − c − C |

The third line of the table applies only at a site unused by μ because of distinctness within the original part. With no hidden reversals before the cut at that site, v reversed c times gives its initial setting.

Add the nonnegative maxima across sites. The proposed assignment is possible exactly when some allowed choices keep that sum at most D. The bound is necessary by the reconstruction just given. For sufficiency take those maxima as additional hidden reversals immediately after the cut. Before inserting them let the new lines sample the cut setting if needed. On each line sample each successive required bit at its earliest possible run. The inequalities at deliveries are exactly the deadlines this construction must meet. All lines can use the same reversals independently. Shared visible movements are preserved. Arbitrarily many lines may receive the same setting without using it up.

These tests only need counts, first and last bits of new lines, and accumulated maxima for each line and candidate site and setting. New control names inherit the earlier unencountered case. One can test all distinct assignments within each part, using enough anonymous sites for the finite set of lines, then take the directions common to all feasible alternatives or signal conflict. No old delivery list is required. The argument also covers an empty original assignment.

## Can any of the flags be omitted?

When comparing histories with the same alarm table, control counts and registered lines, different T values on even one possible link always have a separating continuation with a common lawful record. This statement is conditional on the other fields. A flag that already follows from them needs no separate storage.

Take an old assignment μ using a disputed link to p. Its remaining D, the last bit and the reserve agree. Write v for the always permitted setting there. Give a fresh control Q outside μ exactly D visible operations. Deliver to a newly installed part a first bit on Y opposite v, followed by D changes before any further operation at p.

* At p this costs D when T = 0, using the second setting. At T = 1 it costs at least D + 1 in the representation just proved.
* At Q it fits at zero hidden cost, using the appropriate cut setting. This works also for D = 0. In that case Q can be named by a later operation.

Force the original assignment as follows. For each old line in turn, operate its selected site N times then deliver N changes starting from its previous last bit. Each time choose N greater than every preceding total visible count plus d. An outsider cannot have enough reversals. At the selected site the new movements cover all new changes even with the smaller reserve. Finally operate p and Q each a fresh such N times and deliver N changes on Y. This excludes all outsiders on Y and preserves both intended alternatives when previously possible. The same continuation leaves Y open in one case and fixes it to Q in the other.

A small case with no hidden reversal is

```text
A    X0 P
B    P X0
then, after installation in both cases
     Y0 P X1 Q Y1
```

X must use P on both sides. In A the switch was high at installation and Y is fixed to Q. In B the first low could have been sampled after P reversed and Y stays open.

The [construction with one round per pair](when-two-senses-share-a-cause.md#attaining-both-bounds-without-varying-the-movements) with U = 0 realises all 2^(mp) flag patterns together at the same table for m ≥ 1 lines and p ≥ m controls. It works for any fixed d with M chosen as there. Thus mp additional bits really can be required with common polarity. With independent inversions even these flags have no consequence for this service.

There are two distinct ways in which time enters this result. The unobserved order of arrivals relative to visible operations can leave a distinction of lasting use. The earliest setting to which a *different* sense had access can change which of those distinctions survives every later test. Neither claim says that a late act of reasoning can restore a lost history on its own.
