# When do separate lists suffice?

[Main report](README.md) · [Programme](programme.md) · [Source guide](sources.md)

## A question about records already in hand

Take the original [six-place study](../../experiments/what-changed/README.md), with places 0 to 5 in a circle. A display is one occasion. Each occupied place contributes to two sets of adjacent sums. With just two lights, some adjacent pair is empty. Its zero sum fixes both places. Successive sums then fix all the other strengths. Thus an examiner can use occupied positions in the argument even though the receiver gets only totals.

The lights move at most one step in either direction or stay. No shared place on a display. Neighbours may exchange between displays. Both continue. At the opening the lower numbered place has strength 1 and the other 3. All later occupied places have strength 2. A new 2 is above the earlier mean of the light that started at 1 and below that of the light that started at 3. A return means this particular light previously occupied this place.

For each recorded last report, preserve place, previous count, direction of change and return status together. At each of the two places make a **set** of the entries occurring there. Drop their correspondence across places. Would two such lists ever be identical between rows whose full sets of paired reports differ?

This was asked after seeing earlier work, including the first line. It concerns the saved field named `observations`, not the earlier local variant named `local`. The [lookup note](lookup.txt) gives the exact question and reading procedure. No paths or new responses were generated.

**Result of reading the file.** No such disagreement in 6,441 saved lines. This establishes a finite lookup under those conditions. It does not establish that the receiver uses it, or that independent processes could have obtained the two lists in the first place.

## Why four displays can hide the loss

On line 1 both lights stay within the same pair of occupied places, 4 and 5, throughout. The three reported possibilities, in place order, are

| Place 4 | Place 5 |
| --- | --- |
| Above, return | Below, return |
| Below, return | Above, return |
| Below, first visit | Above, first visit |

Even a rule requiring opposite directions could combine *below, return* with *above, first visit*. It would invent a pair. Whenever one of these two lights occupied the other's place, the other was at its place too. This accounts for the restriction in this example. Can we recover all such restrictions here?

**Proof for the four-display family.** Fix a proposed direction at each final place. They must be opposite. With these strengths this fixes the opening place of each arrival. If each direction is listed at its place, that assignment occurs in at least one common history, since either direction fixes the other.

Between successive displays there is one allowed matching or there are two. Two require each old place to be within one step of both new places. On this circle the closed one-step neighbourhoods of distinct places share two places only for neighbours, and those are the neighbours themselves. Thus two matchings require the same adjacent pair twice.

Cut at the transitions allowing both matchings. Within each piece the two tracks are fixed. At each cut either track may lead to either subsequent track, with the companion taking the other. Fixing the opening and closing assignments fixes the first and last pieces. Only the middle two displays can belong to freely orientable pieces. This uses the [earlier argument about cuts](../../experiments/second-use/evidence/What-must-stay-together.txt), here applied to two different arrivals.

- If either visit status is fixed for these directions, it pairs with every listed status of the other. That follows directly from how the lists were extracted.
- If both vary, neither can have a guaranteed return on a fixed piece. With one freely orientable display, it must contain both final places for both returns to vary. In one orientation both have visited and in the other neither has.
- If the two middle displays form one free piece, the last of them repeats the final pair at the cut. One orientation gives two returns. With only one other orientation and both statuses variable, the other must give two first visits.
- If each middle display is a free piece, all three cuts allow exchanges. Every display contains the same two places. At each earlier display the eventual arrivals either both occupy their own final places or both occupy the opposite ones. Their return statuses therefore agree.

With no free piece both are fixed. These cases exhaust the possibilities. Whenever both statuses can vary for fixed directions, keep the two equal pairs only. This gives a reconstruction rule for the intended four-display reports. It also explains why finding a false pair by free combination is insufficient to establish loss of information.

## A stronger challenge on the same circle

The rest is a deduction about longer histories under the same rule. It is **not a recorded run**. We will even give the recipient all the separate lists *before* the last display, including all visited places. Keep the number of joint records as well.

Write 23 for occupied places 2 and 3. The examiner calls the light that started at 2 the dim starter and the light that started at 3 the bright starter. These names are absent from the readings. Start both journeys with the same 17 displays.

```text
23 13 03 35 34 35 03 13 23 24 25 02 12 02 25 24 23
```

First one travels from 2 through 1, 0, 5 to 4 and back while the other stays at 3. Then the other goes from 3 through 4, 5, 0 to 1 and back while the first stays at 2. No consecutive occupied pairs are identical. Every continuation is forced. Each light has therefore visited every place except its companion's opening place.

The last 23 above is also column 0 below. Count it once. Only column 6 differs. The last contact is column 11.

```text
Column      0  1  2  3  4  5  6  7  8  9 10 11
Journey L  23 23 14 05 05 14 24 14 05 05 14 23
Journey R  23 23 14 05 05 14 13 14 05 05 14 23
```

**What can change?** At column 1 they may exchange or stay. An exchange fills in both missing visits. If they stay, neither missing visit has been made. At 05 in columns 3 and 4 they can exchange again, since 0 and 5 are neighbours. Either starter can therefore be on either side at column 5.

In L, only place 2 of the two opening places appears at column 6. The bright starter can fill in its missing visit on its own. In R only place 3 appears. The dim starter can fill in its missing visit on its own. No other display through column 10 after column 1 can add either missing visit. The second exchange opportunity at 05, columns 8 and 9, leaves either starter able to reach either side at column 10 for every allowed pair of visit records.

| Just after column 10 | L | R |
| --- | --- | --- |
| Neither has filled in the missing visit | Possible | Possible |
| Both have | Possible | Possible |
| Bright starter alone has | Possible | Excluded |
| Dim starter alone has | Excluded | Possible |

For a direct check, let them stay at column 1, exchange at 4 and stay at 9. At column 5 the bright starter is at 1 and the dim starter at 4. In L the bright starter visits 2 at column 6. In R the dim starter visits 3 instead. They are back at 1 and 4 respectively just before the last contact.

**What has survived separately?** At each of places 1 and 4 in either journey there are four possible earlier records. The dim starter has count 27, total 53 and has visited either all six places or all but 3. The bright starter has count 27, total 55 and has visited either all six or all but 2. The counts include the opening and 26 later twos. There are three visit patterns times two placements, hence six joint records in either journey. The relation between the entries differs.

**What can the next contact reveal?** The move from 14 to 23 forces 1 to 2 and 4 to 3. If the starters return to their opening places, both are returns. If they end at one another's opening places, the following pairs are possible. The comparison precedes adding this visit.

| At 2, below | At 3, above | L | R |
| --- | --- | --- | --- |
| First visit | First visit | Yes | Yes |
| Return | Return | Yes | Yes |
| Return | First visit | Yes | No |
| First visit | Return | No | Yes |

The separate last reports also agree as sets, and the number of full reports is four in each. Only L allows a sole return at 2. Only R allows a sole return at 3. Asking merely whether *some* sole return is possible would miss the difference.

## Exactly what fails

A deterministic reader given just the two separate records as sets, their positions, the number of joint records and the same last input must give the same result in both cases. It cannot give both exact joint reports. The same argument applies to a reader given just the two final lists and the report count. An independent random choice cannot guarantee both correct results either.

This excludes a whole class of proposals even if their final rule is arbitrarily clever. It excludes no procedure retaining a further distinguishing fact. For these two histories alone one bit would do. A record of column 6, a pair of prepared answers or a larger memory can evade the argument. Their availability and actual use have to be investigated independently.

The example gives no shortest length. It does establish that the four-display reconstruction cannot be promoted to a general law. The [earlier two-visit example](../../experiments/second-use/README.md) concerned two occasions of one continuing light. Here two lights report together, with the complete individual histories of visited places, counts and totals still available as alternatives immediately before the report.
