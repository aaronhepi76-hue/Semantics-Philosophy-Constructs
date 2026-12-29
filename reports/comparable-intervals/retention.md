# What can be lost before the unit is known?

[Main answer](README.md) · Further deduction · No new experiment

If the unit can change **within** a group of three, forming the common numbers first can already destroy the needed distinction. This is the empty-report case in the first answer. Here I hold the unit constant throughout each group. I change only what may occur **between** two groups.

## The question and the grants

Use the [same fifteen local pairs](../../experiments/shared-example/README.md) as before. Each of two nonoverlapping groups consists of three examples. Every combination of the examples is allowed, and every listed pair can occur at each permitted tick length. Each group reports the local ages common to all its examples. An age is a whole number of local ticks. The reader must indicate whether the reports share a **duration**, even if their numbers differ.

Each tick throughout the first group lasts two units of the investigator’s time. The first sender commits to one message based on its own report alone. It has no indication of which second report or clock will follow. The recipient gets that first message, the entire second report and the exact conversion between tick lengths. No earlier records, other signals or timing clues can contribute. We grant that conversion to isolate what it could still recover. No origin for the conversion is explained here.

## Why the answer changes one distinction at a time

There are 23 possible first reports. They are empty, seven single ages from two through eight, and the fifteen possible pairs. One always comes with four. Nine always comes with six. Each middle age can occur alone because it can have two different companions. Repeat one of those two examples to fill three places.

| Possible duration of a later tick | First messages required | Which older counts can still be omitted? |
| --- | ---: | --- |
| Two units only | 21 | Both one and nine |
| One or two units | 22 | Nine alone |
| One, two or three units | 23 | Neither |

The counts give distinct possible values of the first message. They do not count clocks, bits or sensors.

**First take equal units.** If one could contribute a match, four also matches. The same applies to nine and six. Omitting one and nine merges the pair one and four with four alone, and the pair six and nine with six alone. The 21 remaining sets are pairwise distinguishable. Given any two, pick a middle age that belongs to just one. A later report of that age alone at the same rate requires opposite answers. This is the earlier result for independent triples.

**Now allow a later tick lasting one unit.** A first report containing one and four has durations two and eight. A first report containing four alone has duration eight. Give both the later report two alone. It lasts two units. Only the first comparison should register a match. The old message merging them would be identical. The pair six and nine can still be combined with six alone. Nine first ticks last eighteen units. At one unit per tick even the largest later age is only nine. At equal rates the old argument still applies. Dropping nine therefore suffices. The earlier 21 distinctions plus this new separation require 22.

**Finally allow a later tick lasting three units.** Give a later six alone, lasting eighteen units. It distinguishes the earlier pair six and nine from six alone. The earlier separations still apply. No two of the 23 first reports can now share a message. Passing the whole first set suffices.

In each lower bound the later report and the conversion are identical in the two histories requiring different answers. Only what the first message kept can separate them. An activity could instead retain the first report elsewhere or learn the future rate earlier. That is a different access condition.

The original 21 remains correct under its original conditions. A new ability to compare different units can make an earlier loss consequential. Even perfect information about the units, arriving at the end, cannot distinguish two records that were made identical earlier.
