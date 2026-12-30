# Can the same offered contacts cease to conceal a signal?

Hand predictions · 30 December 2026 · [What must differ](separate.md) · [Earlier example](../../reports/coexisting-uses/five.md)

## A small but temporary case

Five sites U, V, A, B and R. Force pairs from a blank field, using low input elsewhere. Prepare each unordered pair the stated number of times, padding with all-low contacts to a common duration. Clear by one last all-low contact. Pair order does not matter after clearing. In the field n−1=4 and every intermediate response needs a strictly positive drive, the sum of mean strength minus individual strength for active neighbours.

| Pair | UV | UA | UB | UR | VA | VB | VR | AB | AR | BR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Count | 0 | 3(1−x) | 2 | 5 | 3 | 2(1−y) | 7 | 3 | 2 | 1 |

1. Give U and V high contacts. On separate copies of that boundary give only U, only V or neither.
2. Let U, A and B respond at intermediate intensity.
3. Let A, B and R respond at intermediate intensity. The use at R is its response here.

Use low everywhere else. Repeat exactly the same joint block. The high contacts depend on neither x nor y. On every copy the second and third contacts are identical. V being present can affect U **even when the y sender is quiet**. This possibility has been supplied in the design.

| x,y | Joint senders both times | First final pulses | First drive at R | Second drive | Second with U alone | Second with V alone |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 0,0 | U | none | −5/4 | −5/4 | 0 | −5/4 |
| 0,1 | UB | R | 3/2 | 3/2 | 0 | 3/2 |
| 1,0 | UA | AR | 1/2 | 0 | 1 | −1 |
| 1,1 | UAB | AR | 13/4 | 3 | 1 | 2 |

The mean at R starts at 15/4. A and R are active together at the last contact exactly when x=1. In both these histories they increase AR by one. At the next use R's mean increases by 1/4 and A's contribution changes from 7/4 to 1. In 10 the remaining U contribution is −1. The sum goes from 1/2 to zero. In 11 the transmission now needs the **current B**. Interrupt B after it has affected its neighbours. With A and U still present the drive on the first occasion is 1/2 and on the second it is zero. Without U in the sender frame the later 10 appears positive again. On the V-only probe in 11, R receives U and B.

Test intervening on the previous mechanism. Prevent only A's second pulse in the first block, or only the first response of R, or remove only the resulting AR increase with the pulses fixed. In each version the response in 10 should reappear. Restore AR alone to reinstate its suppression. Also try preserving the earlier AR increase while omitting only the earlier UA change in 10. R should still tie. Restore only A's earlier signed contribution in the sum at R, leaving U unchanged, as an arithmetic diagnostic.

On the **third** joint use in 10 the strength UV reaches 3 and U's mean reaches 3. U falls silent and the effect should disappear. More generally, this repeated block adds one to UV and at most 3/4 to U's mean. A transmission requiring U to respond to V cannot be protected indefinitely by this schedule. This is a possible instance of the earlier activity reducing its subsequent influence. It does not guarantee that the resulting use lasts.

## A candidate that can last

Instead make U and V groups of three cue sites each. Write them as 123 and 456. Besides these six, use A and a, B and b, C, R and D. All thirteen follow the same rule. Prepare the following integer pair strengths by ordinary forced contacts. Each row in the table should have total 48. Complete it by adding the required strength on its connection to D.

| Intermediate site | Total to U | Total to V |
| --- | ---: | ---: |
| A | 14−4x | 13 |
| a | 10+4x | 13 |
| B | 13 | 14−4y |
| b | 13 | 10+4y |
| C | 13 | 10 |

For each total s connect to the three sites in that group with strengths 4, 3, s−7 in order. Aa is 5, Bb is 4. Each of the four connections between Aa and Bb is 3. C has strengths 4, 2, 5, 2 to A, a, B and b respectively. The connections at R to 1, 4, A, a, B, b, C and D have strengths 3, 4, 1, 3, 0, 3, 4 and 19. The total at R is 37. Unspecified strengths are zero. Pad and clear as before.

1. Force both cue groups. On separate copies give just U, just V or neither.
2. Force 1 and 4 on **every** copy. Let A,a,B,b,C respond at intermediate.
3. Let A,B,R respond at intermediate. All unmentioned contacts low as usual.

A and a are paired alternatives supplied by the designer. B and b likewise. The two high cue representatives continue to be present when we make the comparison separate. The earlier variation is built into which role each site can play. No letter or description is presented to the field.

### Deductions to check

On a joint occasion exactly one A alternative, one B alternative and C should join 1 and 4. For any responding intermediate site, the mean for a three-site cue rises by 3/12, just the increase on the one member of that triple among the four coactive partners. Thus its cue drive is unchanged by this stage. One further AR increase shifts a three-site cue drive at A up by 1/4. That cannot change its sign here. Check the same cancellation on both cue groups together.

At the third contact A, when x=1, has just been active with four other sites. Their strengths to A initially sum to 15. Every joint second contact increases this sum by one, but the four copies of the mean in its drive by just 1/3. On joint repetition n starting at 1, if AR increases only at the end of the first block, then the drive is

`1 − 2n/3 + [n>1]/3.`

A responds on the first such repetition, ties on the second and stays quiet thereafter. When x=0 the drive at A is zero. B similarly gives −2n/3 while y=1 and zero otherwise. The resulting AR increase at the first response in both x=1 histories closes the induction.

| Twelve times the drive at R | 00 | 01 | 10 | 11 |
| --- | ---: | ---: | ---: | ---: |
| First joint | −19 | 17 | 5 | 41 |
| Every later joint | −19 | 17 | −2 | 34 |
| Later U alone | −9 | −9 | 6 | 6 |
| Later V alone | −20 | 16 | −16 | 20 |
| Neither, before or after | negative | negative | negative | negative |

The letter C entered the second pulse set in response to the V cue. Its negative contribution should be needed in the later 10. Intercept just C before reception. On 11 block only the current B pulse. R's first drive in twelfths should fall to 4 and its later one to −4. Check the counterpart too, adding B on 10. Try suppressing just the complementary pulses at reception, leaving their other effects intact. Undo the first AR write or stop A from responding on the final frame and check whether the old masking returns. Distinguish subsequent repetition from this initial check since the blocked operation might later take place. Recover the original effect by replacing just the former A contribution while holding the others fixed.

A contradiction in any one of these controls matters. In particular an equally good response on the 11 copy without the current B pulse would leave open a stored response to an earlier history. The claim of indefinite use concerns the joint history and separate uses available on copies. It makes no claim about arbitrary interleavings of separate and joint occasions. Test at least 20 complete joint blocks plus the sign argument for all later ones. Then check the first isolated occasion which can change what happens at the joint one. Its effect would restrict the interpretation.

## Added causal comparisons before trials

In the thirteen-site case intercept only A as it reaches R at the first read. Preserve what A and B see, including A's own opportunity to respond. In 11 R's drive in twelfths should drop from 41 to 16. The pulse and AR increase remain. In 10 the same interruption should take 5 to −20, preventing AR. If so, it is essential to say **where** the first A contribution was individually necessary. The four-history effect and the necessity of each earlier pulse in each history are different claims.

From 11 after one joint use give V alone for real. Expect A to respond to 14BC at the last step. The additional AR increase should disable the next U-only use, drive −1/4. From 10 after one joint use give U alone. The BR increase this permits should restore masking at the next joint use, with drive 3/12. Intervene on each change separately and compare the same uses on untouched copies. A surviving benefit under arbitrary switching would require another demonstration.
