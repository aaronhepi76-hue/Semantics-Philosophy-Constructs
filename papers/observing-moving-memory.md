# Observing a memory while its parts move

1 January 2027 · [Question before the deduction](../agenda/moving-memory.md) · [What is being remembered?](remembering-a-mistake.md)

Suppose a part of Ada can find out how an earlier comparison went by touching three paths. One open path means Same. Two open paths mean Different. Let the paths exchange places between contacts.

Here is the difficulty. The part finds an opening at A. It then finds an opening at B. Were there two openings? The one at A could have moved to B. **All the information about the earlier act can still be present at every instant and yet be inaccessible to this part.**

There is a case in which temporarily suppressing a response to a place after touching it makes an exact difference. On three sites with at most one relocation of the exceptional path, a fixed order requires seven contacts in the worst case. A part that lets each reply affect where it can go next needs five. Both inspect the same property at the same sites.

These are deductions. No trial of an Ada was made.

## 1. What is held fixed

The earlier operation entered one of two settings. It could have been wrong about its own inputs. There are q ≥ 3 **fixed sites** to touch. The paths occupying them may change places.

- After Same, exactly one path is open. After Different, exactly one is closed. Call the lone opening or closure the exception. This one setting continues to have its effect throughout the inspection.
- Between contacts the paths may be rearranged. Count a change whenever the exceptional position differs from the one at the preceding contact. Unseen excursions back to the same site are immaterial. For the bounded problem allow **any** succession with at most m such changes, for a given nonnegative integer m. This is an allowance in each possible history separately.
- The later part can touch a single chosen site at a time. It receives just open or closed. It can retain past replies and the sites it touched. It gets no signal about movement, no identity for a travelling path and no other access to the past. Contact itself leaves the paths intact. There is no simultaneous view.
- The part must eventually route a service pulse according to the **actual earlier setting**. There is no way to try one route and learn from the result before committing. We count contacts to an always correct decision for a deterministic procedure. A fixed order may still use the replies to stop early or set the route. Only its order of inspection is fixed in advance.

If the earlier paths still receive returning values for the original clash test, those connections must travel with their paths. Otherwise moving the path for 0 from A to B while a 0 still enters at A can already break that test. The inspector cannot observe the travelling connections. Alternatively inspect after the original use has finished.

Which act prepared this entire arrangement is granted. We have supplied the sites and their continuing identity, a distinction between successive contacts, a law of rearrangement and a reason to service one of two routes. These results do not explain how a machine first acquires any of them.

## 2. How a reply can govern the next contact

Use only three fixed sites even if there are more. Keep a temporary inhibition at the last site that gave open, and another at the last site that gave closed. Initially there is neither.

1. Let a pulse reach the first available site in a fixed order. The two inhibited sites, if present, are unavailable.
2. On receiving open, release the previous inhibition for open and place it at the site just used. Leave the one for closed as it was. On receiving closed, do the converse.

At least one site is always available. No look ahead at any path is needed. The inhibitions belong to **sites**. Let them move with the paths and the device would have a different means of access.

Consider Same. Every time an opening is encountered after the first, it must be somewhere other than the last place an opening was encountered. So the opening has moved at least once between those two sightings. The intervals between successive sightings use disjoint gaps between contacts.

With at most m changes, open can therefore occur at most m + 1 times after Same. By the same argument closed can occur at most m + 1 times after Different.

**As soon as one reply has occurred m + 2 times, it tells us the ordinary condition.** Enough openings mean Different. Enough closures mean Same. By **2m + 3 contacts** one reply must have reached that count. Two counters that stop at the threshold suffice. The device never counts moves.

For m = 1, consider the following passage. A single opening moves from A to B straight after the first contact. The priority order is A, B, C.

| Contact | Site | Reply | Sites temporarily unavailable afterwards |
| --- | --- | --- | --- |
| 1 | A | Open | A |
| 2 | B | Open | B |
| 3 | A | Closed | B and A |
| 4 | C | Closed | B and C |
| 5 | A | Closed | B and A |

The first two sightings are of the same opening. The third closure is when this counter gives Same. A more attentive use of the site order could already settle **this** example after contact four. A single closure would have had to move from A to C between contacts three and four. That leaves it at A from the outset, incompatible with the first opening.

Here is a passage where all five are really needed with this choice of sites. The sites A B C A give open, closed, open, closed. The single opening could have occupied A A C C. Or the single closure could have occupied B B B A. Each has already moved once. The next site B gives closed in the first history and open in the second.

A rule that merely avoids the last site could keep visiting A, B, A on a steady arrangement with its opening at A. It would see two openings in three contacts. The distinction between the two kinds of inhibition matters to this construction. We have no proof that these particular inhibitions are necessary.

## 3. No procedure with these senses can guarantee fewer contacts

Construct two complete histories that give the same replies. In the first use a marker for the sole opening after Same. In the second use a marker for the sole closure after Different. Keep the markers at distinct sites.

A contact at the first marker gives open in both histories. One at the second gives closed in both. Anywhere else the replies disagree. Thus keeping every requested site under one of the two markers is exactly what is needed for the histories to agree. Each marker has m moves of its own.

For any proposed procedure, put the first marker at its first requested site. The reply is open. Now the second site is determined. Put the second marker there from the outset if it is distinct, otherwise choose any other site. The first two replies agree with no moves. If the procedure ends earlier, it already fails in one of the two cases.

At each further contact that would miss both markers, move a marker with an unused move to that site. This costs at most one move per additional contact. Up to a total of **2m + 2** contacts, the combined allowance suffices. The two histories may use different rearrangements. For a fixed deterministic procedure the entire pair can be written down before any contact occurs. Neither world needs access to a future choice.

The histories require opposite service routes. Together with section 2 this proves the exact worst case for every q ≥ 3. The result assumes that both histories are allowed. A common known motion or a further observation of that motion changes the problem.

## 4. Is it just the number of contacts?

At three sites and m = 1 a simple fixed order that works is **A B C A B C A**. Take the majority within contacts 1–3, 3–5 and 5–7. A wrong majority requires a move inside its triple. They share endpoints but have no gaps in common. At least two triples must have the correct majority.

There is a subtlety in arguing that six contacts could fail. Try A B C A B A. One might put the markers initially on A and B, then find it impossible to finish. But start them on A and C instead. Move the one on A to B immediately after contact one. Move the one on C to A immediately after contact three. The two histories now agree through all six contacts. Anticipating the order matters.

In general, for **exactly three sites** a fixed order needs **4m + 3** contacts in the worst case. Repeat A B C, taking the first 4m + 3 contacts. The 2m + 1 triples beginning at odd positions have disjoint gaps. At most m of their majorities can be wrong. This proves sufficiency. Section 7 proves necessity for every fixed order.

| Allowed moves | Order may depend on replies | Fixed order on three sites |
| --- | --- | --- |
| 0 | 3 | 3 |
| 1 | 5 | 7 |
| 2 | 7 | 11 |
| m | 2m + 3 | 4m + 3 |

### How many sites remove the advantage of feedback?

A fixed order can match **2m + 3** contacts exactly when there are at least **m + 3 sites**. For example, one allowed move and four sites suffice with A B C D A. This uses a repeated site.

For sufficiency, cycle through m + 3 sites. If the two histories agree, every request must be covered by one of the markers of section 3. Each has at most m + 1 stretches on which it stays put. No such stretch can cover two requests. Between two visits to its site there are at least m + 2 distinct other sites to cover. The other marker can occupy at most m + 1 sites throughout the history. Hence the markers can cover at most 2m + 2 contacts. After the prescribed 2m + 3 contacts only one setting can fit. A deterministic recipient can map the finite reply lists to their unique settings. This is a sufficiency proof. It gives no small bound on the memory needed for that mapping.

For necessity let q ≤ m + 2. Take any fixed list of 2m + 3 contacts. Among the first m + 3 requests there is a repeated site. Take a closest such pair, d steps apart. If adjacent, remove one and apply section 3, inserting the omitted contact with both markers still. Otherwise, hold one marker at that site across the interval. The d − 1 interior sites are distinct from it. The other marker can cover them using d − 2 moves, at most m. Hold this other marker still at the two ends of the interval relative to its nearest interior position.

Extend that pair of histories outwards, to the left and to the right. Whenever a request is uncovered, move a marker with a spare move onto it. There are 2m + 2 − d requests left and exactly that many combined moves left. The construction can be read in ordinary time order after it is complete. Opposite settings can therefore still agree on the entire list.

The advantage is relative to a fixed allowance of contacts. We have shown one way that a change in which sites can be contacted compensates for fewer sites. We have not counted the cost of implementing either controller.

## 5. What if Ada has no bound on the changes?

If **every finite sequence of exceptional positions can occur and then hold still**, no deterministic procedure can guarantee a final correct commitment in finite time. Take any finite sequence of replies on which it would commit. At every contact we can put the single opening under the chosen site when the reply is open and elsewhere when it is closed. Or put the single closure there when the reply is closed and elsewhere when it is open. In both histories stop all movement immediately afterwards. Even a promise that motion **eventually stops** leaves both histories possible at the moment of commitment.

There is still a useful difference between making a final commitment and keeping a provisional route in use.

For the next two claims contacts continue. A provisional route is required after every contact. The route produces no feedback about whether it was right and does not alter the allowable motion.

**A revisable route.** Keep the two inhibitions. After each contact prepare Different on open and Same on closed. If there were m moves in the whole history, at most m + 1 contacts ever prepare the wrong route. This follows directly from counting exceptional sightings. The mechanism does not need the number m. For instance with one move allowed and priority A, B, C, leave the only opening at C while the contacts alternate A and B. Move it to the next requested site on the last contact of an arbitrarily long finite record. The provisional route will be wrong there.

**This limit is exact for a route required after every contact.** Consider m + 1 pairs of successive contacts. Within each pair give open first. If the part goes back to that site, give open again. If it goes to another site, give closed. Both settings can give those replies with the exception held still during the pair. The first of the two markers can occupy the first site. The second can occupy the other requested site, or any other site on a revisit. Only the m gaps between pairs require any changes. The procedure makes the same sequence of provisional routings in both histories. At each contact one history makes that routing wrong. At least one history has m + 1 or more wrong routings. This argument allows any deterministic order, including dependence on earlier replies.

**Settling after the last move.** With continued contacts, the majority of the most recent three replies under the two inhibitions is correct as soon as all three occur in the final steady period. Two exceptional sightings in those three would require another change. This is a separate rule. It gives no signal that the final period has begun.

An irrevocable act cannot rely on the promise that a provisional setting will eventually be right. This distinction concerns the kind of use for the result. None of the counts is a learning objective.

### Movement with a regularity

If exactly the same unknown permutation is applied between **every** pair of contacts, its repeated application returns all paths to their original sites after q factorial steps. Each cycle length is at most q and divides that number. Inspect three different sites that far apart, ignoring intervening contacts. The three answers now refer to the same layout. At three sites, contacts 1, 7 and 13 suffice. This uses the supplied regularity and the ability to count intervening steps. Arbitrarily many moves need not defeat observation.

Even with eventual rest, the *number* of possible moves alone is insufficient to tell the cases apart. Suppose a fixed unknown permutation repeats for any finite number of steps and then stops. At three sites use three disjoint blocks of thirteen contacts. In each block inspect A, B, C at positions 1, 7 and 13 within that block. At most one block mixes the two regimes. Take the majority of the three block majorities. The result is exact. A cycle through three sites before stopping allows every finite move count. It excludes many sequences of positions.

## 6. Which conclusion survives?

A response to the total number of open paths at once would settle the setting immediately. The lower bounds concern a part with sequential access only. There is no contradiction between a memory containing the answer continuously and an inspector never being able to settle it.

| What can happen with three paths? | Can this part always recover the earlier setting? |
| --- | --- |
| Zero or one unknown stable reversal of a path | No. Two opposite earlier settings can leave the very same present pattern. |
| One unknown relocation of the exception is allowed | Yes. Five contacts with feedback suffice and are necessary. |
| Any finite sequence of positions, then rest | No guaranteed final decision. A revisable route can settle. |
| One fixed permutation applied on every step | Yes, given the step count. |

The [stable damage argument](remembering-a-mistake.md#stable-damage) makes the first case precise. If **exactly** one path is known to have reversed, there is a different result for three sites. Same leaves zero or two openings. Different leaves one or three. A relocation preserves how many paths are open. A reversal can destroy that distinction. Treating them as the same amount of disturbance would obscure the difference.

The earlier setting, the rule for service, and the ability to address stable sites are supplied. In the proposed mechanism it is the **particular dispositions to omit sites** that are formed in response to contacts. They alter which contact can occur next. Only the later pattern of replies sets the final service route. The markers in the impossibility proof belong entirely to our argument.

What has been observed? A fixed device that reacts to the changing pattern and routes service by that rule still fits. We have supplied that the pattern continues to be an effect of one earlier act. Neither this proof nor a successful service would show that Ada identifies the act as her own, that she judges its correctness, or that she could distinguish it from another act with the same consequences.

## 7. Why a shorter fixed order cannot suffice on three sites

This proof can be skipped on a first reading. It covers every fixed word of 4m + 2 site requests. Shorter words can be extended arbitrarily. Even an early commitment on a common prefix would fail for one of the two histories.

We need the two markers of section 3 to cover the entire word, keeping their sites distinct and moving each at most m times. We can plan the movements knowing the word. Collapse consecutive repeats for the construction and restore them with still markers afterwards. A word using only one or two sites is immediate.

### Cover the word first

Place markers on the first two sites. Whenever a request is uncovered, move a marker onto it. Choose the marker so that the next request, if any, is already covered after the move. This is possible on three sites because after collapsing repeats that next site differs from the current one.

Each miss occurs at the end of a triple of different sites. The preceding two requests were covered without a move between them, and the new request is outside their pair. Misses are at least two steps apart. The triples can share endpoints but cannot share gaps. Hence the number k of moves is at most 2m.

### If a move is left over

The k moves may be unevenly distributed between the two markers. If the difference is at most one, we are finished. Otherwise name the more frequently moved marker first. Let D ≥ 2 be the final difference between its move count and the other's. The running difference changes by one at each move.

Find the first step that reaches half of D rounded up. Write d for the difference just before that move. Then d + 1 is the difference just after it. Instead of moving the first marker from A to an empty C while the second remains at B, move the first from A to B and the second from B to C in the same gap. Thereafter exchange their roles. The covered sites at all contacts are unchanged. This is allowed because the two moves take place in **different possible histories**.

The new final difference is d − (D − (d + 1)), which has magnitude at most one. The total is k + 1. If k < 2m each marker now moves at most m times.

### If all 2m moves seemed necessary

Use the triples identified above, setting aside the earlier choices of markers. Those triples occupy 4m gaps. The word has at most 4m + 1 gaps. There can be at most one spare gap. With no spare gap there is a single run of 2m consecutive triples sharing endpoints. Otherwise split at the spare gap and work outwards from it on both sides. One side may have no triple. Put the two markers on the two sites adjacent to the gap and hold them there across the gap. Those sites differ in the collapsed word.

Here are two facts for a run taken in its direction of construction.

- **Two consecutive triples can always be covered using one move of each marker.** Write the first triple as A B C. The five sites are A B C A B or A B C B A. If the initial sites are A and C, move A's marker to B at contact two and C's marker to A at contact four. If the initial sites are A and B, at contact three move the marker of the fifth requested site to C. Keep the fourth site covered. At contact five move the other marker to that fifth site. Both constructions end covering the last request.
- **One triple can always be covered by moving just the marker at its starting site.** If the other marker is at B, move the starting marker from A to C at the third request. If it is at C, move the starting marker from A to B at the second request.

With one run, start with any pair covering its first site and apply the first fact to successive pairs of triples. With two runs, their lengths in triples sum to 2m. If even, pair them within each run. If odd, first cover one triple on each side using the second fact. Those starting sites belong to **opposite** markers. The remaining triples pair as before. Reverse the construction of the left run to read it in the original order. Each marker has used at most m moves.

Thus the two opposite settings can agree on every reply to any fixed order of length 4m + 2. The upper bound of section 4 is sharp.
