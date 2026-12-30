# Can the common contact comparison respect every original receipt?

30 December 2026 · Follow-on problem from [the comparison](control-limits.md) at 900f3ae.

Two proposed constructions can keep all four totals and the exact first B input at the next round, when B originally received. The comparison also needs the histories in which B missed the original delivery. Otherwise what appeared to be a preserved capacity could require a special choice of the case against which to compare it.

Keep the field and initial receipt of [the same-sender construction](same-cue.md). May one finite common sequence of high, low and intermediate contacts, with no intervention on the subsequent pulses or connections, do the following in place of round one?

* On each of the four receipt subsets, match the ordinary final row totals and B's first signed input x at entry to round two. Use the same unchanged repeated block from round two onward, which begins with a forced C.
* Preserve A's response at step 4 from round two onward exactly according to whether A initially received, independently of B. Keep both B conditional responses absent from round two onward when B missed.
* With B reached and A also reached, keep B silent at 2 and 8 from round two onward. With B reached and A missed, retain the ordinary alternation at B2 and the continuing response at B8. This would expose the original joint allocation while keeping the separate dependence at A. Identify precisely which opportunities changed in the transition.

The equal totals apply separately to each history relative to its own ordinary table. They need not agree between different receipt subsets. Distinguish matching conditional activity and matching every signed value. A single common additive table change cannot do the above. A common sequence of contacts might. Review this question and attempt hand constructions or an obstruction before proposing a machine search. An impossibility due only to an assumed constant change, or a construction that relies on choosing contacts after seeing the receipt, would miss the point.
