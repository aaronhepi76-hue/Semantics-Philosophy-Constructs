# Hard to Vary upgrade notes

**Never record a subagent trace.** No transcripts, raw replies, prompts, identities, reasoning steps, tool histories or copies of them elsewhere. No explanations of why anything was caught or missed.

After each audit, add only verified differences on the same material. **Caught** means only the side using Hard to Vary reported the finding. **Missed** means only the unaided side reported it. Omit shared, uncertain and duplicate findings. Keep later revisions separate. Keep this file out of reviewer materials.

Study names refer to folders under `reports/`. The source for the 1.1a entries below is the collection at `79d5721`. The first two tables compare one assisted reading with two unaided readings.

## 1.1a · First readings

| Study | Result | Case and checked finding |
| --- | --- | --- |
| `after-use` | Caught | Change the shared timer from 5 to 6 with only 6 admitted. The suspended pairing resumes. Separate fields leave it silent. |
| `after-use` | Missed | Update a different group. Runs of two and three examples containing 5 remain distinguishable in the original group. |
| `passage` | Missed | Two ages per example, window of three. Reports `{7}, empty, {4}` fix the newest pair in the first window at `{7,4}` even with later inputs hidden. |
| `passage` | Missed | Reports `empty, empty, {2}`. Two known additions of `{5,2}` force the earlier pair `{4,2}`. Hidden additions also allow `{5,2}`. |
| `shared-example` | Caught | After expiry, 10 joint message pairs in the first construction and 12 in the second permit opposite answers. Before expiry both counts are zero. |
| `shared-example` | Missed | All four admissible groupings of single ages with six messages merge 3 and 7. The unchanged receiver falsely matches them after expiry. |
| `about-an-opening` | Caught | With durations `6,4,4`, exchanging outputs can give `L,E,L`. No single duration rule can give that sequence on those inputs. |
| `about-an-opening` | Missed | Swap addresses in rows 2 and 4 to preserve Y pairings, or 3 and 4 to preserve X pairings. Row 4 fails in both cases. |
| `a-missing-occasion` | Caught | One blank address, one B loss, values 0, 2, 3. Successful calls preserve both lists through length three. At four, B = 230 with A = 2300 or 3200 gives identical ending states and joint reports but opposite settled answers. |
| `a-missing-occasion` | Missed | At empty address 2, each incoming 2 inherits two contributions totalling 5. Both first local readings fall below 2.5. |
| `a-missing-occasion` | Missed | Series 28, common switch. All four hidden pairs survive the first 00. The second 00 excludes 11. |
| `a-missing-occasion` | Missed | Series 28. Late reconstruction reproduces the answer despite earlier filtering. The exclusive use of a later route remains unestablished. |

## 1.1a · Later readings of revised material

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `one-selection` · 2 | Missed | Display nine updates the history before forming the joint visit mark. Display ten pairs marks before merging histories. |
| `one-selection` · 2 | Missed | Matching replies by position still requires keeping every prediction at each position. One expression can carry several predictions. |
| `a-missing-occasion` · 2 | Caught | Pair 3 with B = 3232. A = 33222 reaches the previous B sign. A = 23322 ends the test on A alone. |
| `a-missing-occasion` · 2 | Missed | A = 33222, B = 3232 or 2332. Only the first forms a temporary joint fall. The full states already agree on return from pair 3. |
| `a-missing-occasion` · 3 | Missed | X and Y, cases 1 and 2. Recovery changes whether earlier rows 2, 3, 6 and 7 contribute to the forecast for Z. The grouping is supplied. |

## 1.1a · Separate comparisons with two assisted readings and one unaided

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `comparable-intervals` · 1 | Caught | Double both tick lengths only during the second target. The simultaneous ratio and counts stay fixed. Durations change from (4, 4) to (4, 8). |
| `comparable-intervals` · 1 | Caught | Swap the clock assignments of unlabelled counts (4, 2) at fixed rates. Durations change from (4, 4) to (8, 2). |
| `comparable-intervals` · 1 | Caught | Variable positive delays allow any duration strictly between 3 and 5. Among 2, 4 and 6, equal return delays force 4 and equal outward delays permit none. |
| `comparable-intervals` · 1 | Caught | Every local report gives 4. Identical disclosed rates still permit final duration reports (4, 4) or (6, 4) and opposite lamp responses. |
| `comparable-intervals` · 1 | Missed | Fixed target counts 4 and 2. Independent reference counts 2k and j, with k and j from 1 to N, require N earlier states. |
| `comparable-intervals` · 1 | Missed | With all positive rational conversion pairs available late, 3,375 triples require exactly 3,366 summaries. |
| `comparable-intervals` · 2 | Caught | Stretch only the fifth tick from one unit to three. The same received marks permit a duration of six. |
| `comparable-intervals` · 2 | Missed | Integer tick lengths from 1 through 81 already force the 3,366 bound. |
| `perception-agenda` · 1 | Caught | Changing available strengths after preparation while holding the prepared answer fixed separates fresh calculation from exclusive reuse. |
| `perception-agenda` · 1 | Missed | With movement eligibility fixed by positions and one earlier tuple per local update, identical local lists stay identical on common continuations. Joint reports can differ. |
| `perception-agenda` · 2 | Caught | Series 28, case 8. The no-sample and sampled expressions belong to separate calls. The first never feeds the second. |
| `perception-agenda` · 3 | Caught | For 0030, 2230 and 0032, agreement on common feasible continuations is nontransitive. Input 00320 separates the outer two. |
| `perception-agenda` · 4 | Caught | Second stream finishes first, one loss and one permitted disagreement. Even a guaranteed feasible final comparison needs at least n−2 messages for n ≥ 4. |
| `perception-agenda` · 4 | Caught | With no high reading, an empty list can mean either no applicable comparison or no compatible history. |
| `perception-agenda` · 4 | Caught | One waiting reading. Immediate answers, feasible final answers and final conflict detection each require two messages. |
| `perception-agenda` · 4 | Missed | Before the first stream starts, immediate answers or final conflict detection already require at least 2^(n−3) messages with one permitted disagreement. |
| `perception-agenda` · 5 | Caught | In 0378 and 0697, reversed calibration selects the first opening and unrestricted calibration selects both. Literal duration equality fails across preparations. |
| `perception-agenda` · 6 | Caught | Fixed received history and calibration, hidden properties free. Selected openings exhaust possible sources under the measured relation. The actual source can still be excluded. |
| `perception-agenda` · 7 | Caught | Coverage of the actual duration pair keeps the true reference eligible while allowing both references to survive. |
| `perception-agenda` · 7 | Missed | Case 0589. All nine pairs give two copies of the same expression. Equal calibration gives one. Keeping only distinct expressions loses this difference. |

## 1.1a · Further ordinary comparisons

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `count-together` · 16a5a96 | Missed | A switch on the middle position passes the original contrast. Keep 034 then 025. Changing the finish from 014 to 013 forces 5 in place of 0 while both sums covering 0 stay fixed. |
| `count-together` · 16a5a96 | Missed | 12 to 12. Either site permits either sign. Taking separate lists together adds two impossible joint answers. |
| `count-together` · 16a5a96 | Missed | 014 to 014. One possible predecessor at 4, two actual comparisons at 4, one distinct answer there. |
| `count-together` · 16a5a96 | Missed | Return–Exchange–Exchange and three Exchanges with uniform 2. Identical complete states before the final 25. Lowering just opening 2 changes the input at final 2 in only the first history. |
| `count-together` · results 3badefa | Missed | At place 4 just before the equal states, Return–Exchange–Exchange reports new and three Exchanges report again. A recipient keeping that report can still distinguish them. |
| `before-a-row` · 957637f | Missed | The four rows admit a shortcut using AB and DC only. Change BR to RB in the upper row. Actual wait, shortcut above. |
| `before-a-row` · 957637f | Missed | Fixed end wires require four distinct internal neighbours for opposite forced orders. Six switches suffice. |
| `before-a-row` · e7b535e | Caught | All four direction pairs fit the line in either receipt order. With LA BR RD CL, AB and DC each fit separately but close a cycle together. |
| `before-a-row` · e7b535e | Caught | Interchange the emissions of L1 and R3 in the ordinary case. Both schedules pass with the same rises and receipts. |
| `before-a-row` · e7b535e | Missed | Edit source[0] from 1 to 3 before the first hop. Carry still sends 1. Edit the live emitting cell instead and it sends 3. |
| `one-or-two` · question db46af8 | Missed | With LM, MR and RL the settled relay inhibits both amounts. Removing the assumed junction leaves RL independently usable. |
| `one-or-two` · 16e2f70 | Missed | Succession with X₂ → L. Applications [1,1] and [1,2] fail while R need not precede L. Checking only the outer ends misses [1,2]. |
| `one-or-two` · 16e2f70 | Missed | Nine cumulative tests of one permission that can only switch off give at most ten patterns. The 512 use nine alternative continuations. |
| `one-or-two` · results 13747cb | Caught | Hold only copy 3. The joint read is empty. Doubling the first input still gives above. |
| `one-or-two` · results 13747cb | Caught | Access edits in checked.py stored origins. Rereading the actual operands under each edit reproduces the numerical table. |
| `one-or-two` · results 13747cb | Missed | With Y₂ → X₁ fixed, only Y₁ → X₃ gives 8 strict orders, only Y₃ → X₁ gives 17. Text had them exchanged. |
| `one-or-two` · results 13747cb | Missed | Ordinary marks and two singles match all 128 joint outcomes. Holding N → X₁ only in the extra monitor separates the two. |
| `one-or-two` · results 13747cb | Missed | Retain the A → B mark, remove its gate before the later pair. The block fails to form. |
| `one-or-two` · retention 45e004d | Missed | Four connections, R → L and X₃ → Y₃. Succession of {1,2,4} fails while every pair works. |
| `one-or-two` · 2962875 follow-up | Caught | D A B C and B C D A fit the same reports. Which condition holds in one order differs from which uses the reports still allow. |
| `one-or-two` · 2962875 follow-up | Missed | Y → A₂ → B₃ → X blocks closing. Succession can survive without R reaching L. |
| `one-or-two` · 2962875 follow-up | Missed | One fixed later pair misses the other eight locations. For any two distinct earlier sets some pair separates them. |
| `one-or-two` · 2962875 follow-up | Missed | The shortcut omitted X → Y between distinct pairs too. Keeping X → Y catches X₁ → Y₃ and X₃ → Y₁. |

## 1.1a · Review of the proposed comparison

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `audit-potential` · c0aa537 follow-up | Caught | The later card is attested for slips alone. Attributing both registers to it in both the old unaided and new assisted readings gives opposite vetoes against the old trio and old assisted reading. |

## 1.1a · Four paired exercises

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| Ties · 6a1daf2 | Missed | 4,4,12 and 4,5,11. Same total and dots. Even following the prescribed cutting order, two packets versus one. |
| Poems · 6a1daf2 | Caught | Bishop alone allows BG after replacing A. The six March younger classes together force DG. |
| Poems · 6a1daf2 | Missed | Relax uniformity for March older alone. Reuse CH at Alder and BF elsewhere. Three distinct plates suffice. |
| Tiles · 6a1daf2 | Missed | Of 65 totals triples, 52 fix both registers, 6 vary only the slip, 1 only equality and 6 both. |
| Boat · 6a1daf2 | Missed | Without clearing a selection, two morning choices could persist into the repeat with an early handover. |

## 1.1b-test · Four paired exercises

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| Ties · 6a1daf2 | Caught | 1,8,12 versus 2,7,12. Even total, dots and longest agree. Maxima two and one. Taking six from eight first rules out two. |
| Ties · 6a1daf2 | Missed | 7,7,8. Total 22 and dots 2,2,2 force two. Prescribed order gives one. |
| Ties · 6a1daf2 | Missed | With marks 4,6,8,10,12 dropping 8 merges 6,6,8 with 6,7,7. Dropping 12 merges 4,4,12 with 4,5,11. |
| Poems · 6a1daf2 | Missed | Allow separate March older sheets. CH at Alder and BF elsewhere reuse the existing three plates. |
| Tiles · 6a1daf2 | Missed | Of 65 totals triples, 52 fix both registers, 6 vary only the slip, 1 only equality and 6 both. |
| Boat · 6a1daf2 | Missed | Without clearing a selection, two morning choices could persist into the repeat with an early handover. |

## 1.1a · Reviewing a comparison of workflows

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `workflow-review` · cf0d6fa | Missed | Two adequate and one deficient commitment in each period. Pairing like outcomes gives three ties. Swapping two matches produces a gain and a reversal. |
| `workflow-review` · 53678e8 | Missed | The study sheet could be completed without testing a shortcut on identical available information. |
| `workflow-review` · 53678e8 | Caught | Sending STUDY.md alone still linked directly to EXAMPLE.md with the worked answer. |

## 1.1a · When one individual returns

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `enduring` · b0c4412 | Caught | One permission per later contact plus reconstruction gives both reversals and selective omission without a saved source endpoint. |
| `enduring` · b0c4412 | Caught | Four successive A to B departures require four starters. No allocation through K = 3 measures that number. |
| `enduring` · 53ed344 | Missed | 5 4 3 7 6 8 releases three comparisons with K = 3 and none with the preceding K = 4. |
| `enduring` · 53ed344 | Missed | A→B, B→B, B→A, A→B. The 246 count includes (1,3) and (3,4). Visit 1 cannot be the compulsory direct predecessor of 3. |

## 1.1a · A later module

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `many-senses` · 82c68a1 | Missed | B gives Dax → right. Suspending both Left 1 receipts after routing separates refresh from a stale route. |
| `many-senses` · e45030b follow-up | Caught | A unit step in the sign of the reply change matches the specified substitutions. On 1 + 1 reported as 3 it gives 2. |
| `many-senses` · e45030b follow-up | Missed | With *here* always at middle a fixed index passes. Point right and restore Middle 2. Bim is now at 2. |
| `many-senses` · e45030b follow-up | Missed | A displayed term bypassed by calculation from the original words still allows downstream reply alterations. |
| `many-senses` · 98d3b44 | Missed | One site. A valid empty assignment and no assignments both give the empty union. Only the former permits the contact. |
| `many-senses` · 45c73fb | Caught | Two empty route tables. The directive can still report unknown or conflict using name membership and row existence. |
| `many-senses` · 45c73fb | Missed | Suspend B’s last receipt. Totals three and four both mark all places. Restore it and the fresh sites are right and middle. |

## 1.1a · Continuing access

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `one-machine` · 35df207 | Caught | Two switches with parity xy. Any three of the four input pairs admit local rules. All four do not. |
| `one-machine` · 35df207 | Missed | Replace xy by x XOR y. Both switches can operate without communication. |
| `one-machine` · 552d1d7 | Missed | A fixed different, different, both sequence survives scripted words. At x = t = 1 the third *different* selects 0, *both* 1. |
| `one-machine` · 552d1d7 | Missed | A preparation can complete successfully on one branch and loop on another. Checking only completed ends admits it. |
| `one-machine` · cb6b8d2 follow-up | Caught | At y = 0, (0, 01) and (1, 10) both return 0. An orientation pin independent of x still gives B the missing bit. |
| `one-machine` · cb6b8d2 follow-up | Missed | At x = t = 1 changing the word changes only A. At x = 0, t = 1 only B changes. |
| `one-machine` · cb6b8d2 follow-up | Missed | With y = 0 and initial 00 then 01, the second *different* gives B the value of x. |
| `one-machine` · 0d82a58 | Missed | The middle 00 leaves both last addresses 0. The actual terms are 1&0 and 0&0. |
| `one-machine` · 0d82a58 | Missed | Early directive 0, erase 1. Independent next access permits reading 0 without a return of x. |

## 1.1a · A distinction as a further operand

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `a-result-of-its-own` · 0162b56 | Caught | First pair lost before a fresh pair. Fix the latter at 00. With just two surviving states the first mismatch is determined up to renaming. |
| `a-result-of-its-own` · 0162b56 | Missed | Two returns 00 at an unknown common orientation permit both agreements or both mismatches. A known equal reference can separate them. |
| `unlabelled` · a363fd8 | Caught | Three kinds. Word 110001, same six lines. The square takes 0001 or 1101. Both closing pairs still open before the final 1, opposite conventions afterwards. |
| `unlabelled` · a363fd8 | Missed | An old reader storing both operands can postpone calculation until selected. Check its entire local state for 00 against 11. |
| `unlabelled` · a363fd8 | Missed | A new final endpoint with the old mark still gives 000. |
| `unlabelled` · ee7706d | Caught | Withdraw CA from AB BC CA BD DA. At three kinds 01111 and 01100 have equal summaries, then give 0 versus open. Two kinds and known remaining diagram suffice for recomputing the convention from its old value. |
| `unlabelled` · ee7706d | Missed | The forwarded bit was already in the next inbox when restored. Only one part consumed it changed. |
| `unlabelled` · ee7706d | Missed | An AB BC prefix in a triangle computes ?0 but prepares no AC reader there. Ending after BC does. |
| `unlabelled` · ee7706d | Missed | Preserve all different at three kinds on 001. Summary 10 becomes 1? and only the AC use opens. |

## 1.1a · What a restricted set of parts can carry

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `act-on-the-result` · abd5b23 | Missed | Separately reverse the second bit and its stored inverse. The active address determines which change can matter. |
| `operand` · 62f861c | Missed | Even an inessential input can be a mandatory copy. Only noncopy columns admit a common constant filling. |

## 1.1a · Connections across vocabularies

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `without-a-dictionary` · 0dff26e | Caught | Identity and exchange allow all matches. A future truthful full copy reveals the type. Necessity used a common test including conflict. |
| `without-a-dictionary` · 0dff26e | Missed | Omit 4 from 5,6,6. Both W locations survive arbitrary completion. Knowing the two arithmetic functions would select Q. |
| `without-a-dictionary` · 9405865 | Missed | A count of fixed entries suffices on 556 and 566. On 666 or 546 it gives QRP where the full rule gives conflict. |
| `later-contacts` · d412f0e | Caught | Point W at P on three places. Conflict, open, or the direction for X identifies the surviving subset of the last two bijections. |
| `later-contacts` · d09310a | Missed | With centre 5, leaves 12 or 34, point word 1 and place 1 to distinct blank entries. Place 2 versus open on a common test. |
| `another-place` · 1b20fb0 | Caught | W low, W high, first P, W low. One hidden reversal forces the later control P. |
| `another-place` · 09b58d9 | Caught | One hidden reversal. X0 Y0 P Q Y1 X1 versus X0 Y0 P Y1 Q X1. Same individual lists, six versus five joint placements. |
| `another-place` · 09b58d9 | Missed | Before W high, R alone is familiar in the first history. In the open case W low instead keeps the same familiar lists and removes the visit to D. |
| `another-place` · 09b58d9 | Missed | The sole new name also selects the latest address. Two names written before selection separate the readings. |
| `next-operations` · 0c6264a | Missed | One total movement. First common time and place, or no such time, determine all later directions. |
| `next-operations` · b17cab8 | Missed | Three starts and extra q. The digit pair reaches ten classes. All subsets would give eleven. |
| `next-operations` · b17cab8 | Missed | 0→0, 1→q, q→0, 2→2. Three-start classes are unchanged through one step, then split. |
| `next-operations` · b17cab8 | Missed | Choose the row before transfer on three lines. Four messages suffice instead of 64. |
| `the-source-continues` · 85c8d03 | Caught | W0 P W1 then Q Q R or Q R R. New X0 X1 X0 forces Q versus R at zero allowance. |
| `the-source-continues` · 85c8d03 | Missed | W0 or W1, P and d+1 alternating samples beginning high. P forced only after W0. |
| `next-operations` · 131b65e | Missed | 0→∅, 1→0, 2→1. Six messages exceed five for one total map. |
| `next-operations` · 131b65e | Missed | Eight starts under turn and step left. Four moves give 19 classes, thirteen give 255. |
| `next-operations` · 131b65e | Missed | Split the copies to {3} and {1,3}. True on the second alone leaves open now and 3 on the next a. |
| `next-operations` · 3cf73f2 follow-up | Missed | (0,E,1,E) and (0,0,1,1) on 0,1,2,E. Third image 1 is ordinary. {1,E} adds the ninth class. |
| `next-operations` · 3cf73f2 follow-up | Missed | Opposite rotations, three starts and binary target report. Seven classes in one step without merging sites. |
| `the-source-continues` · 7150abf | Missed | d=1. X0 Y0 P Q X1 Y1 P Q X0 Y0 vs X0 Y1 X1 P Q X0 Y0. Only K differs. Z0 R Z1 gives open vs R. |
| `the-source-continues` · 7150abf | Missed | d=0. W0 P W1 P X0 vs W0 P W1 X1. W0 exposes a conflict. Q X1 gives a truthful distinction. |
| `the-source-continues` · 7150abf | Caught | d=1. W0 W1 P vs W0 P W1 changes only the reserve at optional P. |
| `continuing-source` · cb4eeb5 | Missed | d=1. W0 P P W1 W0 vs W1 P P W0 W1. W1 Z0 R Z1 gives Z at R vs open with W fixed at P throughout. |
| `shared-reversals` · 0501353 | Missed | At d=0 delaying both Z reports until after all eight movements leaves 768 old links. Bracketing the first movement leaves 720. |
| `shared-reversals` · 0501353 | Missed | Common polarity at d=0. X0 Z0 and X0 Z1 have identical link lists. Appending P X1 Z0 gives possible vs conflict. |
| `shared-reversals` · 6bfacaf | Missed | P0 Z0 Z1 before the rest also leaves 720 links. Only the samples must bracket P0. |
| `shared-reversals` · 6bfacaf | Caught | Decoding a case with merged names succeeds. The original-word check in extended() rejects that change. |

## 1.1a · Incomplete inlets

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `no-shared-sequence` · 3e5c1a5 | Missed | n=8 and q=1 gives 16+16+9+8=49 against 50. At 66 an extra a fits. |
| `no-shared-sequence` · 3e5c1a5 | Caught | aba / abc / bcc vs bcb. Same first link. Sums 7 and 8 give 17 vs 18. |
| `no-shared-sequence` · 3e5c1a5 | Missed | At fixed second reference change 20 to 19 between movements. Expect 27 then 19. Reusing the old value gives 27 then 20. |
| `incomplete-inlets` · 2c81bbe | Caught | aba / caca / ccb. Original a still 1. Latest a 2. Grammar no longer ready. |
| `incomplete-inlets` · 2c81bbe | Caught | aba / abc / bcc forces 1 in abacc, abcac and abcca. |
| `incomplete-inlets` · 2c81bbe | Missed | Three registered terms give 6 + count(b). No extra information about the sum. |
| `incomplete-inlets` · 2c81bbe | Missed | Flip one binary letter. Duplicate record admits the omitted witness. All m × 2^m binary input marks matter to serial reading. |
| `incomplete-inlets` follow-up · 81ab850 | Caught | Rewriting only on equality passes the edits while replacing the ordinary result on delivery nine. |
| `incomplete-inlets` follow-up · 81ab850 | Missed | A constant 2 on early determination fits both main order sweeps. aba / ab / bcc requires 1 before the last word. Vary the incoming reference. |

## 1.1a · Private names for kinds

| Study and revision | Result | Case and checked finding |
| --- | --- | --- |
| `private-kinds` · 854b5b5 | Caught | B can copy A's xyx placement in every admitted source. No independent C can force the middle of B onto either outer A. |
| `private-kinds` · 854b5b5 | Missed | xyxx and xxyx suffice under the five-event cap. Split the middle to leave B without any A partner. |
| `private-kinds` · 9991aa0 | Missed | Remove the second prepared digit. The third return changes parity. A missed sample and loss after preparation differ. |
| `private-kinds` · 9991aa0 | Missed | Earlier offset table admits 0 through 9. Both 10 and 12 are rejected. |
| `private-kinds` · 9991aa0 | Missed | Write 11 between releases. Return to 11 after outward 22 differs from return to cached 12. |
| `private-kinds` · e9ae97a | Caught | Choose 7 if offered 7 or parities 1 and 4 differ. First exchange passes. Offering 4 on second path separates. |
| `private-kinds` · e9ae97a | Missed | 211222 has same sum, counts and parities 1 and 4 as 212212. Two s before second t require conflict. |
| `private-kinds` · ce1563a | Missed | The position control changed the incoming strip. Write 11 in slot 4 after transfer. The same packet now gives 21 then 11, or 28 then 18 with slot 7 selected. |
| `private-kinds` · ce1563a | Missed | Reverse context cases absent. daeae / xxtyy / vvuuu allows 2,3,4 or absence. dadeae / xtyy / vvuuu allows 2,3,5. |

## 1.1a · Two summarised records

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| Record comparison · 1dabf902 | Caught | Both baseline records and the two-change control leave whole decisions alike. Change only the first value to 11, next below 10. Consecutive rejection passes, peak limit fails. |
| Record comparison · 998a9952 | Caught | First matching selection contains 57 positions in one record and 58 in the other. Same rule, different sets. |
| Record comparison · 998a9952 | Missed | Opposite changes can occur on different pixels during the same movement. No reversal follows. |
| Record comparison · 998a9952 | Missed | The peak criterion was reapplied to the earlier case. Only the later case requires that judgment in the original procedure. |

## 1.1a · Two continuations

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| Continuations · 4c20abf | Caught | Four full states reported after acting. L and R always differ. L and RL separate. |
| Continuations · 4c20abf | Missed | With two marks an adjacent difference flips the mark. A path failure appears by step one with an initial report, two without. |

## 1.1a · Changing the parts

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| Replacing parts · 5f81986 | Missed | The old part keeps x. The proposed new part has (x,z) for independent z. Every use survives. No operation on x alone installs the new record. |
| Replacing parts · ebe5e0c | Missed | A two-bit effect has four rows on the old pair. Three rows exceed the replacement side's two, never the old four. |

## 1.1a · Access during a movement

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| Transmission · b3cfa05 | Caught | Position and stored give the same two releases. Only stored presents 12 and 11 together to slot 4. The write keeps 11. |
| Transmission · b3cfa05 | Missed | Reroute matches every nonmotor part of unchanged and the outward motor history of exchange. Restoring entry 2 between releases can match the return as well. |

## 1.1a · Checks of the recipient and record

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| Arrival check · f35c229 | Missed | Change way 6 to PY. Prefix validation rejects it. After extraction the same change conflicts with way 10. |

## 1.1a · Two kinds of separation

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| Two lists · 999ddd2 | Caught | 66 inputs with an opening exchange and disjoint final pair. One visit list in every case. |
| Two lists · 999ddd2 | Missed | 53, 1177 and 1610. Both sets vary, one joint answer. 58 such inputs in 27 groups. |
| Two lists · 999ddd2 | Missed | 02, 01, 01 and 15, 01, 01. Opposite pairings in three displays. |

## 1.1a · One possibility twice

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| One possibility · d2c850c7 | Caught | Fixed agreement signal 0. A = first B, second B = C, first B differs from second B. Returns 00, A differs from C. |
| One possibility · d2c850c7 | Missed | Two property sets plus displays 1 and 2. All 6,441 final reports recovered without the selected local pairs. |

## 1.1a · Blood trial

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| Blood trial · 641798f | Caught | Selected and answer codes identical on all 6,441 rows. Reverse the visits with both first signs fixed. Same local pairs, two complete answers. |

## 1.1a · Basis question

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| Candidate basis · aebea8c | Missed | Two physical places and m separately withdrawable parts can require 2^m states. |
| Candidate basis · aebea8c | Missed | Omit the reply for 4. Two placements for the receiver and one for the examiner with two known settings. |

## 1.1a · Preparation and access

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| Preparation and access · 04848fb | Missed | Equality, one pin, one send. Reopening a wire after loss leaves the other display unchanged. Releasing a held message updates it. |
| Preparation and access · 04848fb | Missed | Hold the connection pattern fixed. Exchanging the rival’s saved signals 0101 and 0110 should change the next use at place 3. |

## 1.1a · One more light reading

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| One more light reading · ff56ecd | Caught | 25 34 34 45 and 2719. Same four initial sets and lower local pair. New at L gives returning versus new at H. |
| One more light reading · ff56ecd | Missed | 03 03 03 03 and 14 03 03 03. Different journeys, identical singleton report sets. |
| One more light reading · ff56ecd | Missed | 87 and 1. Same result pinning above at 4, different results pinning below. |

## 1.1a · Completed candidate basis

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| Completed basis · 81ecbb1 | Caught | Occasions, durations and continuity all call PulseFile from identical sense.py files. |
| Completed basis · 81ecbb1 | Missed | One origin sends x then y. An origin-only duplicate guard drops y. An effect disabled by the pair can remain enabled. |

## 1.1a · Which earlier arrival?

| Study · revision | Result | Smallest case |
| --- | --- | --- |
| Which arrival · eec8673 | Caught | 0101, orders 1324 and 2314. Anonymous 0 then 1 from places 1,3 versus 3,1. Opposite values at 3. All unrestricted distinct-place disclosure sequences see only the common counts. |
| Which arrival · eec8673 | Caught | Earlier two-sample proposal. A stable known second zero and reports 0,1 can settle the first report even with reuse. Unrun. |
| Which arrival · eec8673 | Missed | In order 1324 alone, an anonymous 0 at 1 or 2 changes the addressed job at 3. |
| Anonymous reports proposal · 2d0e0be | Caught | At entry a = p suffices for possible settlement under arbitrary advancing intervals. Append U − a copies of [a+1,U]. |
| Revised anonymous reports · 89d6bbc | Missed | After a changed waiting destination, independently block or restore its installed copy. A mismatch bypass passes the two uncrossed changes. |
| Expiry and transfer · 022bfe8 | Missed | 6,8 with AB BC cut at B. Clipping the first answer leaves AB. Reapplying the constraint gives A. |
| Expiry and transfer · 022bfe8 | Missed | Five timing receipts have one active use. Add tick 23 for F before blocking C to distinguish selective and total block. |
| Which earlier arrival · 9ba204a | Caught | UX11YZ0XY11 with B restored gives BC internally. All four legal histories still require C. In UX11YZ0X11Y the altered device uses B despite no legal history. |
| Which earlier arrival · 9ba204a | Missed | Two earlier ticks both 0 and delays 1–2. At 1 the cut gives A. After 2 the two receipts still exchange places. The report needs the distinct-tick condition. |
| Which earlier arrival · 9ba204a | Missed | solve on one X with one zero and a single-use iterator for (1,0) drops the origin. A tuple retains it. |
| Which earlier arrival · 9ba204a | Missed | UX11YZ versus U1XYZ1 differ at B alone, then 0XY11 gives a C read versus none. |
| Live handoff proposal · 52a6143 | Caught | 01 00 installs B=0 and A=1 together. Flip only the second retained bit. Its complement inferred from the first would still give A=1. |
| Live handoff proposal · 52a6143 | Missed | 1 00 11 then GH 1. Change the first register after A=1 was delivered. Continuing with G=1 still forces C=0. Rebuilding from current A=0 leaves C open. |
| Direct delivery · 28d946c | Missed | UXY111ZW and UX11YZW1, then 0YZ11. Only C availability differs, 24 versus 28. D versus CD. Every one has multiple possible senders. |
| Two Adas, question · 8c1e0d4 | Caught | For two bits, retaining one apiece leaves equality open individually with no pair of histories merged by both. |
| Two Adas, question · 8c1e0d4 | Missed | Counters modulo three, 1000 and 0001. Solo and either one-way give (1,0) twice. Both ways give (1,0) and (0,1). |
| Two Adas proposal · d19d74d | Caught | 001000000 and 000000100. Vary A’s delivery at seven. B still writes 0 and 1. A common return r at eight gives the same final A = 1−r. |
| Two Adas proposal · d19d74d | Missed | Consecutive highs. After 10 and 01, one more low gives left in both cases. Use 11 versus 01 for that continuation. |
| Two Adas proposal · d19d74d | Missed | On reachable 00, 11, 10 the low update at B can use just the opposite of A. Deliver 0 instead of 1 after the mark in 100. The next A read separates the rules. |
| Separate delivery proposal · fa7c48e | Caught | Drop A’s sixth send after 01101. B’s pulse at seven changes before A’s at eight. Both cannot commit seven before A sends eight. |
| Two Adas results · c62cb26 | Caught | Permit 0ᵏ and 0ᵏ1, also 0ᵏ10 if a calculation stops by k. Comparing with 0ᵏ⁺¹1 decides halting despite a terminating test per past. |
| Two Adas results · c62cb26 | Missed | 1100 and 1010 leave 10 and 00. Absent from the list of earliest equal-length contrasts. |
| Two Adas results · c62cb26 | Missed | After 10 and 11 a strict copy can leave identical stores. A further low separates the required position acts. The replacement needs reset. |
| Four Adas question · d7e5da9 | Caught | Identical ring at 101111 and 011111 gives all 01 versus all 11. Each break merges the histories. One four-state machine suffices. |
| Four Adas question · d7e5da9 | Missed | Four two-place delays with an exclusive-or from the earlier store. Eight reads on zeros recover all eight marks. All 256 conditions, one direction. |
| Four Adas question · d7e5da9 | Missed | 010 and 100. Three copies of the previous mark go to AND. Every deletion matters. One copy suffices. |
| Transmission proposal · bf0c733 | Caught | Four sites at initial high. Old pulses at sites 0 and 3 on step two are opposite. Site 1 switching sender changes delivery with identical emitted records so far. |
| Transmission proposal · bf0c733 | Missed | Read parity of connection count xor rule at site 1. Connections 0000 or 0100, rules 0010 or 0100. Reversal 6 survives a count-preserving rule exchange without using connection position. |
| Broken repetition · 371644a | Missed | Before step six the first four stores still equal the reference. Reunion then rules out any later difference. A first changed act strictly after reunion cannot precede step seven. |
| Fresh comparison · 880957f | Caught | Site zero gets identical masks across schedules. A change of split status forces a different input to site zero in some life in at least one original line. It need not occur at 64. |
| Fresh comparison · 880957f | Missed | Two halves start with 1000 and 1000. Repeat toggle 1000 or rotate the second to 0100. The results are 0000 and 0000 versus 0000 and 1100. Equal toggle counts, unequal final counts. |
| When the copies agree · df1cf51 | Missed | Family 0, four members, eight ordinary bits held. Keys 66 and 94 at generation 1 give 0110 and 1001. At 4 the same maps give 0101 and 1111. |
| When the copies agree · df1cf51 | Missed | Key 66, P founder, settings change from 0000/0010 to 0001/0010 on the last update. The ending selector reads the ordinary store produced with the previous settings. |
| What reached the others? · e70000a | Caught | Checkpoints 29–35. Equal totals of 1,179,648 per group. The first keys are 4,195,328 and 4,162,560 for the four- and sixteen-state rows. |
| What reached the others? · e70000a | Missed | 14958 P with and without replacement at 17. Set the last outside mark to one. Same pulses and acts as before. The two final response bits at member one now differ. |
| Reorganising sensing question · c351d44 | Caught | 14958 Q, member three after steps 18 and 19. The histories 00 and 11 both give local state (1,1,0) before 20. |
| Reorganising sensing question · c351d44 | Missed | Modified Q after 20. Change member one's store from 2 to 0. The candidate pulses at three now agree. All eight receipts remain zero. |
| Reorganising sensing question · c351d44 | Missed | Equal delivered alternatives and equal local store and response with opposite selectors. Their selector difference persists through matched updates. |
| Field prediction · 3d9efe4 | Missed | Preparations 123/456 and 145/236. Pulse 2, masks 16 then 35. Both end at 3 via different middle sites. Exchange loads before the end and both give 5. |
| Field prediction · 3d9efe4 | Missed | First 11 with middle 2 blocked versus 01. Both end at 6. Follow with 14 then 24 strong and 1 intermediate. Inputs to 1 are −2/15 and 7/15. |
| Uniform continuation · 41574be | Caught | Replace weights at five and six by 1/20 and 0. The eight-site prepared loads lose 70 uniformly. A previously active site on the three side of a fresh 3 + 2 gives 4/35 versus −8/35. |
| Uniform continuation · 41574be | Missed | At the return the first site has one less row increment. In group 1234 force 12 then 34 versus 13 then 24, pulse 1. Same row totals, responses 34 versus 24. |
| Partition limit · e4dbb18 | Missed | Two trades, strong 27. At site 1 the drive drops from 1/10 to zero. The 28-occurrence bound covers singletons. |
| Sensing reorganised · 85ce290 | Caught | From blank every first subset gives no intermediate response. With a further common 3, the first 12 versus 2 gives 12 versus silence. |
| Sensing reorganised · 85ce290 | Caught | Count sites ever occupied three consecutive frames. One versus two in X/Y, one versus four in the repeated control. Append 23,12 to both originals. Both now give two. |
| Sensing reorganised · 85ce290 | Missed | Two things, one move per step, same endpoint pair. Moves minus total cyclic three-frame occupancies is odd exactly on exchange. |
| Sensing reorganised · 85ce290 | Missed | 12 24 14 34 13 23 12 13 14 12 versus 12 24 12 14 34 14 13 23 13 12. Equal adjacent site-pair totals, opposite assignments. |
| Order and assignment · 1ad36ee | Missed | 12 13 23 24 versus 12 13 34 24. Same length, first move, last pair, zero three-frame totals. From 1 the endpoints are 2 and 4. |
| Representation plans · 8aee811 | Caught | Exchange 8 and 9 only in exposure. Both preparations survive every original installation together but give opposite responses to 78. |
| Representation plans · 8aee811 | Missed | 3,11 already separates R/C at 1 before further writes. 3,6,7,9,11 ties there first and ends with sums 58/21 and 55/21 against 56/21. |
| Representation plans · 8aee811 | Missed | Two initial xc frames give the size-based admission schedule on all orders. Three in H open its unscheduled third gate. |
| Representation plans · 8aee811 | Missed | Set all other links of a row to a value between the disputed loads. A singleton at the other end separates any unequal link with repeatable absolute edits. |
| Reference question · 4112c9c | Caught | Replace 7 by 15 in the five-site cue. The column triple stays. Each half now has two hits and 1 responds after either collection. |
| Reference question · 4112c9c | Missed | Four sites prepared by rh, ha, hb. Singleton a or b, intermediate, singleton, intermediate. At r a single inhibitory link suffices for exact repetition. |
| Two-picture plan · 4501277 | Missed | Repeating 12345 fails. Equal-sized 124578 and 123457 occupy different columns but both give o with 369. |
| Return question · 1c912b6 | Caught | 12 vs 15 then 13 changes site 2 but o ties. No third picture then separates at o. |
| Return question · 1c912b6 | Caught | Any differing sign at i can be paired with forced o alone elsewhere. This converts a uniform row difference at o to a nonuniform one. |
| Return question · 1c912b6 | Missed | 12 vs 15 then 1, then 238 or 358. Equal second group sizes, opposite replies at o. |
| Return question · 1c912b6 | Missed | At least 257 distinct starting states pulse on each nonempty first probe. Nine binary replies cannot identify one unknown state. Five states per occupied single column after merging singleton pictures. |
| One outlet · c70e959 | Missed | Deleting the direct 1234 increment before response changes drives at 3 from 1/20, −3/10 to 4/5, 9/20. Deleting the subsequent o3 increment preserves the split at 3. |
| Fixed-contact control · b9e0ced | Caught | Blank and 123 have the same row at o but opposite first bits. Including that bit with the singleton probes raises the frozen-row count from 43 to 44. |
| Fixed-contact control · b9e0ced | Caught | X separates AB from CD. Y distinguishes A,B but merges C,D and Z the converse. Adaptive identification works and every fixed order fails. |
| Fixed-contact control · b9e0ced | Missed | Treating 2 and 5 identically on every mask leaves 12 and 15 indistinguishable. |
| Fixed-contact control · b9e0ced | Missed | Late deletion of the first direct increment merges 12 and 15 before the fixed sequence even with later writes enabled. |
| Representation · 571a909 | Caught | Infinitely many raw states and as many future classes. All-high then all-low returns only the latter to its initial state. Cardinality alone gives no unique realisation. |
| Representation · 571a909 | Caught | Late subtraction after blank or 123. Force o with 1 intermediate, then 1 alone. The next o drives are 1/12 and −5/6. |
| Representation · 571a909 | Missed | Allowing 1 in the cue lowers five to three. 1,7,8 separates only after balance. |
| Representation · 571a909 | Missed | The 6t > 9s + 4b size counter survives changing the initial count. Replacing the second xc by xg gives 0000 instead of 1100. |
| Representation · 571a909 | Missed | With two helpers 12 then 36 yields −10/33. The all-pulse claim requires later dots in different columns. |
| Representation · 571a909 | Missed | The 78 permutation survives either installation and disagrees on 48 and 57. |
| Representation · eee29b5 | Caught | After the second response both drives at 1 are −8/3. The gap of 2/7 is elicited by 1,7,8. |
| Representation · eee29b5 | Missed | Read even positions of 000… and 1010… then restart sampling after one step. The agreement fails. |
| Representation · eee29b5 | Missed | 12 vs 13 on three blank sites. Intermediate then 2 alone breaks the exchange symmetry, giving −½ vs ½ at 1. |
| Representation · eee29b5 | Missed | The earlier half-split on 1234 already gives three possible rows at 1 and three response profiles on 2,3,4. |
| Representation · e44d935 | Missed | A twice-only imitation with prior events only cannot fit a,b,bc,ac and both bc,a,b,ac and bc,ac,b,a. First admission forced, second decisions conflict. |
| Coexisting uses · 208e568 | Missed | Insert 23 before testing 12 versus 15 with 13. Site 2 loses its split as both drives decrease by 5/6. With 26 both increase by 1/6 and still separate. |
| Coexisting uses · edcdbbc | Caught | Freeze 14 and 24 after the first simultaneous split. Balanced singleton transmissions persist. On probes 13, 43 twice, 23, omitting the fresh write gives a tie instead of 2. |
| Coexisting uses · edcdbbc | Missed | Forced 16 leaves row 2 unchanged. Forced 26 gives +1/6. |
| Coexisting uses · edcdbbc | Missed | After k writes in C only, k−1 conditional oh, 3k−2 forced o369 and 2k−1 o58 put all two-dot thresholds above k−1/2 and no higher than each excluded load. |
| Coexisting uses · edcdbbc | Missed | After 12 vs 13, force 13 with 5 intermediate, then 123,35. Same two new transmissions. Three 12 then 3 recover the old distinction at sender 1. |
| Continuing use · de80be8 | Missed | In C use 15 and 68 together. The drive sum starts at k/3 and falls by at most 2/3 per write. At least ⌈k/2⌉ writes to o are required. |
| Continuing use · 3cf9586 | Caught | H with k = 0. Omitting only the previous 4j increment reduces j’s next drive from 1/3 to zero. With k > 0 it remains positive. |
| Continuing use · 3cf9586 | Caught | At k/2 writes for even k, disjoint a5,b8 with distinct a,b in 147 force all the addition at o onto 5 and 8, k/4 each. |
| Continuing use · 3cf9586 | Missed | K RR GG at k = 24, t = 9. Intercepted j ties at the boundary, fires after K and ties again after one G while the profile stays right. |
| Scope of protection · 903140f | Caught | Any nonconstant finite pulse test beginning fully forced. One high companion suffices. Large additions from one centre, with one spoke dominant, fix every nontrivial drive sign in all rows through the test. |
| Fixed operation · 249e3b8 | Caught | Forbid just i intermediate with b high. Add ib and all pairs ending ic. Only i differs against the same table followed by silence. The missing choice then all bk for k ≠ i gives b on c a drive difference of 1/d. |
| Coexisting uses · 6693c71 | Caught | H in C, omit both 2 and o after writing. Site 4 on 58 has drive −3/10 + (k+t)/6, positive at k+t = 2. |
| Coexisting uses · 6693c71 | Caught | One-or-two §2. Disable incoming gates and lift a read block. Stored 1 returns. Delete the copy and it cannot. |
| Coexisting uses · 6693c71 | Caught | A and C on 15 require e < (2+R)/6 and e ≥ (k+R)/6. No common forced repair from k = 2. |
| Coexisting uses · 6693c71 | Missed | Earlier detector, last job. Restoring only X’s permission after the changed Y reopens the forecast. |
| Coexisting uses · 6693c71 | Missed | Kerrén 2022 Fig. 4. Phase separation at recall three. First–third mean angle comparison p = .29. |
| Repaired uses · 3ba4423 | Caught | B, three H blocks then picture 12. Site 2 at 1/60. Suppress its input to j and −2/3 becomes 1. Repeat 12 and omit only the earlier direct 12 increase. The interference returns. |
| Repaired uses · 3ba4423 | Missed | Shared increase on 2o from 236o. Totals 1/3, 1/3, 2/3. Only the increase was identical. |
| Repaired uses · 3ba4423 | Missed | Three sites. Two 12s scaled once by 1/4 versus 3/4. After 13, 1 on 3 separates. Half-integral row contrasts prevent a tie on every ordinary continuation. |
| Interference question · 83dd8ca | Caught | B after three H and one 12 substitution. On 58o, 4 fires without 2. The originally specified 2 dependence at 4 is lost on that input. |
| Destination · 1cd2ae6 | Missed | W = 1349 includes 4j = 5. First drives times 12 in A/B and C are −56 and −64. W = 134h gives 4 and −4. |
| Destination · 1cd2ae6 | Missed | k=t=15. First 14 j6 forced, last conditional. Restore just its increase. q goes from 0 to 1. |
| Earlier load · e98c83d | Caught | Prevent every new 4j in C with k=1. At t=2 the scheduled 258o ties. No actual increase remains to prevent. |
| Earlier load · e98c83d | Missed | Transfer only new increases from 4 to 9 while reading W. The first j6 is at t=k, q=−14. Transfer only the old k≥2 and j6 always occurs. |
| Earlier load · e98c83d | Missed | At k=0 omit just first 4j. Before W, all later blocks give both 4j and j6. After W, all later 258o tie. |
| Two losses · 0a104ab | Caught | At second late omission after first early, removing j6 leaves a = −1. After two earlier blocks with the second intact the same paired omission leaves a = 0. |
| Two losses · 0a104ab | Missed | In the intact and early histories the second late omission costs the same 4/12. The next pulse changes only in the former. |
| Joint routes · dcb822e | Caught | Thirteen sites, 11. Intercept only first A at R. Drive in twelfths 41 to 16, AR retained. In 10 it falls from 5 to −20, preventing AR. |
| Joint routes · dcb822e | Missed | Thirteen sites after first joint 11. V alone adds AR again. Next U alone gives −1/4. In 10, U alone adds BR. Joint drive becomes 3/12. |
| Joint routes · dcb822e | Missed | Crossed first final read, intercept X only at R. First response becomes y, next reversal and both single admissions survive. |
| Second use · 29e6b29 | Missed | With k=0 in C, a single 15 in place of 13 prevents the 4j increase. At age 4, placing it third or fourth gives different next j6 responses. |
| Second use · 29e6b29 | Missed | Replace 3 by 9 in both G of all but n intact blocks before a fixed low-4 block. With n ≥ 2, b then equals 2−n. First future j6 is n blocks away. |
| Second use · 29e6b29 | Missed | Cut only the third j input at l. With two l6 changes, the fourth receipt gives 10/12 instead of zero. |
| Suppression and two uses · 56e98e7 | Missed | In 11 after one joint use, admit X alone, prevent Y at contact 3. The next X input falls from 29/2 to −27/4 and the final arrival fails. |
| Memory of contacts · 6dc23cd | Missed | After the first missed h receipt at 11+25r, signed values −6,−4,−2,0,2 recur. All earlier prefixes in this family agree on h after the last such miss at a common age. |
| Memory of contacts · 6dc23cd | Missed | Replace 134h by 134l only before g starts. For every wait the qth g through the first miss gives 42−8q. |
| Counting later uses · 821da8d | Caught | For t≥1 the number of distinct records of p,g paired with picture counts is 1+2^(t−1)+t(t−1)/2, giving 558 at ten. |
| Counting later uses · 821da8d | Missed | At t≥2, 13 repeated max(1,t−3) times then 15 then 13 distinguishes both roles separately, length max(3,t−1) is necessary. |
| Counting later uses · 821da8d | Missed | Strict state-count increase at horizon H+1 strengthens the lower bound at the jump to ceil((H+3)/2). |
| Memory required by a use · 83dec8e | Missed | Two cases counted as shared sizes were (3,2) and (3,3), both at one length. |
| Between contacts · b3e89fc | Caught | One versus two 12s, clear and scale by 1/4. All ordinary future pulses agree despite unequal tables. The 3/4 pair separates after 13. |
| Between contacts · b3e89fc | Missed | Scaling Q by c and later increments by one gives the same pulses as preserving Q and multiplying each later increment by 1/c. |
| Between contacts · b3e89fc | Missed | Two 12s versus two 13s, scale by 1/4 then force 13. Site 1 loses the difference on cue 3. Force 12 and cue 3 to restore it. |
| Intervals and their recipients · 3006226 | Missed | At c≤1/2 omission of the first A increase leaves the second response quiet as before but loses all subsequent first responses under repetition. |
| Intervals and their recipients · 3006226 | Missed | At C=1/4 a report testing uniformity never distinguishes (√2,√3,0) and (√2+1,√3,0) with one freely placed interior weight. |
| Two receipts · 3ac6667 | Caught | Earlier 19 and 12 histories. Adding 2 to 58o silences j while the second response continues. Removing 2 at j restores its increase with 4. |
| Two receipts · 3ac6667 | Missed | For 0<s≤1 the orders T 12 13 12 13 T 23 and 12 13 T 23 T 12 13 give 10 and 01. Identical strengths and, after a singleton, identical states. |
| Intervals · ed59ddf | Missed | Before contraction at three sites, 12 once versus twice separates by forcing 13 then letting 1 respond. |
| One arrival · 5c224c1 | Caught | Tᵢ=(k+1)(m+1)+(m+1)sᵢ+rᵢ. For k≤m the total modulo m+1 gives rᵢ. |
| One arrival · 5c224c1 | Caught | One completed A-only versus B-only cycle. Cue S from A and give C high. Numerators −m−1/m and 1−1/m. |
| One arrival · 5c224c1 | Caught | Six sites. AB alone or AD alone gives 0 or −3/2 in Together and −3/2 or 0 in Apart. Joint exchange reverses the pulse. |
| One arrival · 5c224c1 | Missed | At m=2 one extra A use before closing leaves one subsequent success after omitting the final S pair. |
| One arrival · 5c224c1 | Missed | Initial BC half removed, one early K_B. Removing only the new BC half leaves +1/2. Substituting AC alone gives zero. |
| Returning use · be4e7a9 | Caught | Complete count cycles. One extra ordinary arrival gives one surplus, consumed at the first differing complete success under common later receipts. |
| Returning use · be4e7a9 | Missed | Five-site 10. Withhold first A at R. Compare 101 with 011. Identical tables after two uses and identical states at the next UV. |
| Returning use · be4e7a9 | Missed | Three recipients. Three joint triples and one each alone equal two of each pair after every site has its activity once per cycle. |
| Two uses · f4edb1a | Caught | Remove the extra AC gain at six sites. After cycle three a new B cue still gives −5/3 versus 5/6 at A. |
| Two uses · f4edb1a | Caught | With S high and immediate replacement, m+1 sites distinguish the subsets once either empty or full is excluded. |
| Two uses · f4edb1a | Caught | First A read without the two B reductions. Missed B sees −1/2+1 and fires. |
| Two uses · f4edb1a | Missed | Two A receipts and one use, early or late. Equal states. Withhold the first receipt and one count remains versus zero. |
| Two uses · f4edb1a | Missed | A carried count of one, no receipt, one activity with missing final increase. Still m left. |
| Two uses · f4edb1a | Missed | At 37 unused receipts plus one, losing one of the earlier 37 no longer stops activity 37. |
| Two uses · f4edb1a | Missed | Neither K early. One K brought forward next gives (2,1/2,0). Two give (3/2,0,−1/2). |
| Two uses · f4edb1a | Missed | Single half deletion leaves two nonintegral totals, unreachable from blank. |
| Two uses · f4edb1a | Missed | Blocked S reported [1/2,0]. Effective input was zero. |
| Receipt history · 07f06ec | Missed | Same opportunities 010 at A. Receipts 110 versus 011 agree in final state. Withhold the second in both and the counts become zero versus one. |
| Returning influence · b83af69 | Caught | Six-read exchange. Fixed totals require equal AC and BS changes. At this point B has gained only BS since preparation. |
| Returning influence · b83af69 | Caught | B missed in five sites. Second final S input +1 despite B quiet, against zero on intact. |
| Returning influence · b83af69 | Missed | At the second five-site read remove C or D from DSC. DS gives 4 and SC gives −2. |
| Returning influence · b83af69 | Missed | After block one replace BS and AC by AB and CS. Same totals and x=−1/2, but z=−2 and no B return. |
| Returning influence · b83af69 | Missed | Move the last high C to the B response in the six-read block. Same totals, next (x,y)=(5/2,0) instead of (1,3/2). |
| History summaries · 735a648 | Caught | At G=2E(AB), r=(1,1), k=3 and promised receipts, 12 partial answers and nine rise pairs need just seven labels. |
| History summaries · 735a648 | Missed | Four-triple trade with only a first-cycle opportunity at 3. Equal G, counts one and two. |
| Returning influence · e0ac8ec | Caught | Ordinary six-read variation. B numbers in round two 0 and −½. Both silent thereafter. |
| Returning influence · e0ac8ec | Missed | Eleven six-read reference histories. Ten full comparisons and twelve B pulses on the eleventh. |
| Protecting a dependence · c423b58 | Caught | Six-read ordinary change with B missed and A reached. S gains an extra unit in total. |
| Protecting a dependence · c423b58 | Missed | At steps 5,6,9,10 give ABC, BCS, ACS, AB. Same future responses as the step-9 change with one extra CS. |
| Joint receipt · bc08afb | Caught | Neither AB at 14 nor BS at 16 gives B2's return in round four. Both gains give round two. |
| Joint receipt · bc08afb | Missed | Give C at 9 and S at 7. All original tables restored with conditional positions held. |
| Joint receipt · bc08afb | Missed | C at 8 and C?A at 14. Original tables restored with A's indicator at 14 intact. |
| Joint receipt · bc08afb | Missed | On joint receipt, follow 8 with AC?S then ?B. Keep versus cancel CS. B reads ½ versus zero. |
| Continuing and joint uses · 1cfd301 | Missed | Immediately after 8 give B?S. Retaining versus cancelling CS leaves B's pulse identical but B's total 4 versus 5. |
| Terminal table · cb40f33 | Caught | All received for t cycles. Keep one count fixed with one opportunity. Give every other site t+1. Equal count and differing rise lists at the preserved site now separate even with different earlier counts elsewhere. |
| Using a pulse · 575b406 | Caught | In one cycle A alone receives. Offer B versus A then B. S remains alone. Only A on S changes sign. No site responds to A. |
| Transfer · a38094b | Caught | One A receipt. Exchange the A success and the B failure. Same strengths. S versus SA gives C input 2 versus −2 before a forced restart. |
| Transfer · a38094b | Missed | B=X=S and r_A=0. K successes only at A versus only elsewhere force opposite signs of unbounded size on A. A single fixed binary response cannot encode zero and change on interception in both. |
| History recorder · 972e66f | Missed | Opportunities 10, receipts 11 versus 01. Every omission answer agrees. Only receipt membership after the last zero is needed for single omissions. |
| Delayed use · c32bed6 | Missed | S, ?A, J?S, S, V?A, V?A, J?S then SJ, (JC)^(m−1), S, S?J. Two marked reads suffice for delayed substitution alone. |
| Actual route · 0f19cbe | Caught | m=3. One A receipt, no activities. Remove S at K in an earlier IV. J changes from −1/3 to −4/3 and stays quiet. |
| Actual route · 0f19cbe | Missed | The first J read has the same predecessor S, but every successful omission differs earlier at S. |
| Actual route · 0f19cbe | Missed | One A receipt, no activities. Omit the last J repair on the intact copy. A later empty cycle permits J's first response. |
| Actual route · 0f19cbe | Missed | m=3, one empty cycle. Without the final completion K's input on S rises by 36. A later empty cycle permits K's first response. |
| Destination as relay · 40936f5 | Missed | Remove all marked A receipts at S. Then u=v=1−P. J gives x on every history, still with restoration. |
| Functions of counts · 783625d | Caught | m=3, weights 1 and 2. Two complement cues for B each add ½ to AJ. The AJ pair gains 2 although the two-site AJ group occurs once. |
| Functions of counts · 783625d | Missed | z=0 versus 1. Two S, C?J followed by S, S?J can change how often C fires alone. Only contributing group counts are fixed after compensation. |
| Functions of counts · 783625d | Missed | Equality to 1 is constant strictly above 1. Starting the tail at 1 would identify 1 and 2. |
| Functions of counts · 783625d | Missed | In S, J?A the AJ increase comes before possible A delivery at J. Intercept S at A or the joint gain to isolate this path. |
| One pulse · d33e76c | Caught | x=1, P=0. One fewer opening AJ gain moves (−½,+½) to (−1½,−½). Only the altered reply changes. |
| One pulse · d33e76c | Missed | AJ/−, r_J=1. JC gains seven. Contact 11 of the first later cycle loses J. |
| One pulse · d33e76c | Missed | x=P=0. At 25 C alone, at 27 S alone. Neither step changes a connection. |
| Seven contacts · 133807d | Missed | x=1, r=0. Suppress the opening AJ gain. After completion A has one fewer use, J one extra. |
| Which response · 6db1982 | Missed | A empty. Reversal of J at 7 leaves step 13 at +½ versus −½ for J initially empty versus one use. |
| Which response · 6db1982 | Missed | A with two uses, J empty. J fires at the designated 2m+3. Exactly one site positive. |
| Boundaries and direction · f5fa144 | Caught | 10 then 01. One enduring bright mark goes right, or one enduring dark mark goes left. |
| Boundaries and direction · f5fa144 | Missed | White for x<ct. Advancing white, withdrawing black or a painted surface. Tangential motion also free. |
| Boundaries and direction · f5fa144 | Missed | Remove the common quarter on 2o. Both uses disappear although that addition carried no difference. |
| Second view · 4550c92 | Missed | X=5357 or 535d, M=5355, Y=535d, p=9, q=8, hex images. Same counts. Only the latter lets p move diagonally with q stationary. |
| Second view · 4550c92 | Missed | Fourth view, B1 reaches B3 by ++ or −−. Admitting a fresh division also admits B1. |
| Second view · 4550c92 | Missed | 1010, 0101, 1020, 0301. Equal inputs at B1 and B3. Late selection retrieves B3's earlier amount. |
| Second view · 4550c92 | Missed | Four stripes, right aperture at 3½ sees left from 1. At 4½ sees right from 0. |

| Fourth sample · 37ab9d0 | Missed | q+2L=q+2R. At q+3v the nine velocities give distinct sites. After a quarter turn the column alone misses the left-right separation. |
| Fourth sample · 37ab9d0 | Missed | A single sign along q−p handles the named movies through every square symmetry. Reverse for dark. |

| Video survey · b9ed883 | Caught | M=005f, X=002b, motions 3 and 5. 008c satisfies the candidate bounds and fails coverage for both 002b and 008b. |
| Video survey · b9ed883 | Missed | Single partial snapshot with Y=1208f and a joint-only count of −1 passed. |
| Video survey · b9ed883 | Missed | Membership digest has repeated classes and a count of legal prefixes. No singleton identities. |

| Unknown contact · 298f92f | Caught | M=005f, Y=208f. At (0,0) after (2,2), ordered starts 02af, 012f, 0aaf give yes on dark, no / impossible / yes on light. |
| Unknown contact · 298f92f | Missed | X=3020 or 7020, contact only at (3,0). Both permit up and down on their own legal input. Requiring conflict distinguishes the starts. |

| Unknown contact · 298f92f | Missed | 02ad,0aad with 005f,208f. Identical at site 10. Light at 14 permits site 0 versus sites 0 and 2. |
| Waiting for one sample · 824817f | Missed | ffff or fff7 followed by ffff twice. Same single outputs. Dark 1040 leaves 7077 or 6037. |
| Waiting for one sample · 824817f | Missed | e0e3 f0f3 f0f3 versus f0e3 f0f3 e0f3. Same single outputs. Dark 2020 leaves 0002 or conflict. |

| Moving light · a782f9d | Caught | Two separate bands each require right. A rule requiring opposite shifts defeats separate nonempty intersections. |
| Moving light · a782f9d | Missed | Three 000f or three 001f. Left and right case gives the same provisional T,F and q paths. Only the second has an uncovered light. |


| Camera edge question · b5ba16d | Caught | Same SR,RR,SU at adjacent sites. Losing the rightward case forces separation in only one movie. |
| Camera edge question · b5ba16d | Missed | A left-edge light at (−1,−2) can need a predecessor at (−2,−2) for right. Seeing zero there still leaves down. |

| Open camera · 65dab2e | Caught | In B, h is forced. The requirement {h,z} for Y(h) disappears on minimisation. |
| Open camera · 65dab2e | Caught | One past image, R alone. The possible light at (1,0) reads the earlier left bit. |
| Open camera · 65dab2e | Missed | Project a departing right light to the right site and minimise first. Removing the singleton afterward loses the genuine pair. |

| How many contacts · fd73623 | Missed | In B remove Y(p) only. X(h) stays lit. M(p) now forces z in SR. |
| How many contacts · fd73623 | Missed | k=2,m=1. Both sites in row 0 and the right site in row 1 form a minimal destructive triple. |

| Merged cases · 5f1c327 | Missed | c=k=2, m=1. Remove the extra case carrying the first outgoing motion. Its outside destination can now differ on two zeros. |

| Coverage question · eb0eb0f | Caught | Middle row 1246 then 125 or 1245. Two movements. Only the new 4 changes. At 1 right versus rest. |
| Coverage question · eb0eb0f | Caught | Full 2×3 to right column. With three velocities every two of down, rest, up at three right sites fit. All three strand middle left. |
| Coverage question · eb0eb0f | Missed | Full 2×4 to bottom row. Rest and down jointly fail with three permitted velocities. |
| Coverage question · eb0eb0f | Missed | Full 3×3 to top centre. Three velocities. Rest returns on the two-column crop. |

| Open camera study · 6f6603e | Caught | The ordinary replay compares the Python cases. Removing or changing the reader's JavaScript leaves that check untouched. |
| Open camera study · 6f6603e | Missed | Only a and q lit in all earlier views. Stationary sharing sends a spurious rightward signal through the special gate. |

| Field size theory · 7d88650 | Missed | Ring of k radial steps including four diagonals, 4≤k≤8. Every proper subset fits after adding rest. |
| Field size theory · 7d88650 | Missed | At most k−2 interior positions for k=5,6. Preserve one member of every outward triple among 10−k unused motions. No single failure. |
| Field size theory · 7d88650 | Missed | Add only later 0 to A. Earlier 1 gains a possible route. The contributors to new 2 stay fixed. |

| Field of view · 637cb80 | Missed | One row of six, k=3, both pictures light 0,1,2. Add only later 4. Same all visible-source singles and pairs. 0→1, 1→0, 2→2 fails only after addition. |
| Field of view · 637cb80 | Missed | Bright 4 and added later 0 at k=2. 1→0 required, 1→1 optional. The fixed starting explanation still says stay. |
| Field of view · 637cb80 | Missed | The original call consumed the payload before the exchanged copy was prepared. The intervention preceded its own use only. |

| Visible-source lists · e8477a2 | Caught | Two rows of six. Move the extra later light between the two rows at column 4. Same brightness count and compulsory paths. Up to six requests split. |
| Visible-source lists · e8477a2 | Missed | Full 6×3 horizontal band at top of 6×6. Add later (5,4). Six distinct earlier sources with six distinct in-field destinations can force a split. |

| Order and auxiliary information · 7349f88 | Caught | Earlier 124 versus 126, later 125. Counts and union agree. The compulsory direction and both rest combinations reverse. |
| Order and auxiliary information · 7349f88 | Missed | More than 32 six-bit words. For each place at least n−32 pairs differ there alone. Test valid changes and restoration. |
| Order and auxiliary information · 7349f88 | Missed | Seven-square alternating band. E from 23, W from 44, NE from 04, NW from 64, SE from 03, SW from 63. Six distinct in-field destinations. |
| Joint releases · 8269411 | Caught | One row, three columns, first blank, later centre only. Up from below supplies the top edge. |
| Joint releases · 8269411 | Missed | The six checks allow a gate rejecting two rests at k=1 and accepting a group containing a dark source at k=2. |
| Joint releases · 8269411 | Missed | Raise the reader limit from 3 to 4. The original selector adds a fourth route. Holding the three fixed admits both. |
| Joint releases · 8269411 | Missed | Earlier 22,44,24,42. Later 33,24,42 plus edge marks. All 47 words give the same six allowances at k=4. |
| Wait placement · 3e3f613 | Missed | For rational retention per integer unit, equal alternating suffix sums after R force equal parity at the missed crossing even with zero waits. |
| Extended joint releases · 92d7388 · follow-up | Caught | Both pictures bright, bright, dark on a row of three at k=1. Two westward steps have clear endpoints but leave a later light unsupported. 44 such groups. |
| Extended joint releases · 92d7388 · follow-up | Missed | Disable redraw on target change. At reset, choosing bottom leaves the top ring and B only. Both the prior state check and separate redraw pass. |
| One common exposure · cd7a9d5 | Caught | Three contacts and one wait near t₀. Only BC, 420/719, SAB can cancel the opposite slopes at the last read. |
| One common exposure · cd7a9d5 | Missed | First interval. No two-contact probe covers both 23/50 and 473/1000. Two cover it using ABC, ?B after 1000/1279 or 500/643. |
| Where the waits fall · 89a94f5 | Caught | At round five, BC, AB, ?B. Intact 1/420 and first blocked copy −1/210 despite all continuing b pulses agreeing. |
| Where the waits fall · 89a94f5 | Missed | Rate 1/2, durations 3,0. Missed sweep gave 7/16,1/4 instead of 15/16,3/4. Doubled increments restore magnitudes with identical totals. |
| Where the waits fall · 89a94f5 | Missed | Reader explanation for B only. Blocking A alone leaves both early copies pulsing at round five. |
| Direction in the changing field · 0619ae9 | Missed | Two consecutive unit steps by one light on the seven-site ring. Opposite directions are exactly a return to the starting site. |
| Relative direction · 3b91db1 | Caught | Removing the fourth companion leaves a singleton. On five sites 0134 and 0132 then equal a three-picture history after clearing. |
| Relative direction · 3b91db1 | Missed | The H positions admit at most one legal assignment given B and C. Two would require a four-cycle. |
| Relative direction · 3b91db1 | Missed | Films 0123 and 0143. Same propagation. Moving just the C unit after propagation recovers the opposite ordinary state. |
| Alternating companions · 10951fa | Missed | A start, fourth picture, omit B at A. Drive (2n−25)/(3D) turns positive at 13. |
| Alternating companions · 10951fa | Missed | Film 0123 with B start. At the second propagation response, missing 3 to 4 changes 1/6 to −1/3. Missing 1 to 4 leaves 1/6. |
| Alternating companions · 10951fa | Missed | Move the N unit from YZ to YC. Same final Y drive. Moving the G unit from YW to YC at (1,1) reverses its sign. |
| Alternating companions · 10951fa | Missed | Withhold one of two N inputs. Y still fires. Omitting the entire Y response prevents the YZ increment. |
| Can alternation continue? · c9ba44d | Missed | Size 9, B cue, repeat 0021212121. First period and exit pass. Picture 12 loses B by a tie. |
| Can alternation continue? · c9ba44d | Missed | Size 5, B cue, (01) repeated 17 or 18 times, then x3 with x=1 or 2. Final contact spans all four helper sets. |
| Which way together · 7ad2876 | Caught | Six places, 0145 and 2143. Different tables after the film, same table on visit 3 and same whole state from visit 4. |
| Which way together · 7ad2876 | Caught | Release site 4 on 0154. At eight places 4 and 5 alone give C drives 57/44 and 13/44. Either delivery suffices. |
| Which way together · 7ad2876 | Caught | Cue A instead of B. At n=9, 0112 gives BABA. At n=102, 002 loses the intended B at picture 3. |
| Which way together · 7ad2876 | Caught | Reversals and second-step shift replaced by common rotations. The change-only button check passes. |
| Which way together · 7ad2876 | Missed | B cue, eight places, first flash 0. A drives −6/5 normally, −4/15 with first gain removed, −1/5 redirected. |
| Which way together · 7ad2876 | Missed | Invert the displayed positive Y drive or timing margin. The substring check accepts the wrong sign. |
| Simultaneous lights · 524672d | Caught | End 012. Starts {−1,0,3} and {−1,2,3} give ++− and +−−. With only 1 as source the chosen neighbour is exactly the one previously lit. |
| Simultaneous lights · 83ed384 | Missed | Exchange versus two outside arrivals. Both oppose. Reversing the predicted crossing counts 2 and 0 still passes agreement alone. |
| Simultaneous lights · b48df54 | Caught | On 612→012, force E01 with S1 twice, then clear. The untouched route from S0 opens at 4/50−1/13=1/325. |
| Simultaneous lights · b48df54 | Missed | Set E offset total to zero, reverse P and J signs, accompany E with H. Open E gains a row unit. Same responses without E to S increases. |
| Simultaneous lights · b4ed144 | Missed | All adjacent increments plus h marks recover both pictures. Keep only adjacent pairs lit at the end. 012→013 and 014→013 can then merge. |
| Simultaneous lights · c2e7079 | Missed | Final 012 gives sign counts 2,2,1,1 but agreement 3 to 3. Final 6012 on seven gives 2,4,1,2 and agreement 4 to 5. |
| Simultaneous lights · 048c0ff | Missed | Fix a single recipient. Four possible incoming-neighbour sets suffice. The 2n+1 count concerns the collective replies. |
| Simultaneous lights · f3d105b | Caught | n=21, 01→{−1,2}, then impose {−1,0}. After four pair writes the drives are 0 and 1/32. The response can settle into 1 alternating with {0,2}. |
| Simultaneous lights · f3d105b | Missed | Exterior arrival at 01. Hold only 0 low on 29. Activity becomes 1, {0,2}, 1. The late site responds despite opposition. |
| Simultaneous lights · ddcae8c | Caught | 01→12 at sixteen. Move the 9 gain to 0L alone, then 1L alone. At 14, 15, 28 get 012, 1, empty versus 12, 12, 12. |
| Simultaneous lights · ddcae8c | Missed | Exchange at seven. Subtract the unit from 9 or restore visit 8. Drives at 28 are 1/36 and −2/9. |
| Simultaneous lights · ddcae8c | Missed | Reverse 01→12 at sixteen. The last differing pulses and increments occur at 12. Later updates agree while earlier gains differ. |
| Directed return · 634708b | Caught | After 01→12 only 2 has no gain on a and a positive gain on b. The table alone already singles it out. |
| Directed return · 634708b | Missed | 13→02 and 13→24. Place 2 and both neighbours have identical pictures. Arrivals at 2 require 3 and 1 respectively. |
| Directed return · 6bf57e4 | Caught | At sixteen after 26 or 27 side returns, compare block eight on two unedited histories. The x row is identical. Only 27 also sends o and suppresses x. |
| Directed return · 6bf57e4 | Missed | At twenty-five after 35 returns, o and the outside entries tie at zero after ten groups of 24. The next single response leaves u at zero. |
| Directed return · 6bf57e4 | Missed | At the first effect on x, excluding a alone always preserves the response. Excluding u alone removes it. |
| Directed return · aa99783 | Missed | At sixteen, 25 and 26 both first select 2 on block eight. The two later middles are 3 then 4 versus 3 then {2,4}. |
| Directed return · aa8348a | Missed | After 290 returns, use p at every third contact. The centre gains 22 earlier units. Block 30 gives {1,2} in place of 2. |
| Directed return · aa8348a | Missed | At 414 returns, 0 also receives from 3. Withhold 3 to 2, and 0 and 4 continue. Also withhold 3 to 0, and 4 alone cannot continue. |
| Directed return · aa8348a | Caught | At sixteen, one return, after 15 the intact successor at 0 is already quiet. Earlier interruptions test necessity only while a successor is live. |
| Directed return · d9b10e3 | Caught | At sixteen, k=21, o has gained two on a at its last solitary middle. Only the receiving neighbour needs a gain below two. |
| Directed return · d9b10e3 | Missed | Hold all row totals at k=1. Exchange the a marks through p. The two-contact selection changes from 2 to 0. |
| Directed return · d9b10e3 | Missed | 13→02 and 13→24. A rule choosing the side opposite the other final light needs no earlier picture. |
| Earlier neighbour · 02169ae | Missed | Every forced assignment path has one heading. Opposite headings in the same film are on different paths. |
| Earlier neighbour · 56c7965 | Caught | Two full pictures. Extra rounds pulse only isolated g and h. No strength changes. |
| Moving square · 02617e6 | Caught | On a two-by-four ladder RBRB and RBBR by early column let both colours reach every column. Only RBRB permits red in both first columns together. |
| Moving square · 02617e6 | Missed | Fill rows 0,1,3,4 in columns 0…9 with odd sums early. Move (3,4),(7,4) to (3,2),(7,2). Forcing (3,2) to (3,1) leaves minimum degree two and no completion. |
| Moving square · 02617e6 | Missed | A three-row strip split by two missing middle positions can remain connected after any one deletion. In columns −6…5 with even sums early, omissions −4 and 3 versus −4 and −3 reverse availability of (1,1) to (0,1). |
| Topology · 3e0cac8 | Caught | 1357→2468. Mark 3 with 4, then 3 with 6. Same marked interval and roles after suppressing interior points. Only 3→4 is an edge. |
| Topology · 3e0cac8 | Missed | On the four-by-four lattice fix late 10,01,12,21,23,32 and early 00,11,13,22,31. Add 33 or 02. The step 11→21 is excluded then possible with unchanged endpoint neighbourhoods. |
| Earlier colour · d8761b1 | Caught | In 135→024 at zero rounds with 3 red, 2 already receives red as well as blue. Blocking changes selectivity. |
| Earlier colour · d8761b1 | Missed | Keep vacancy 6 fixed and change red mask 8 to 0. Movement at 2 is unchanged but the colour differs. |
| Moving square · 22c66ca | Missed | Extend the right approach by two. A moves to (3,1). Red at (0,1) can reach (1,1), never the translated A. |
| Moving square · 22c66ca | Missed | Fill x=0,1 and y=−1,0,1. Both paths reach the opposite branch. Neither returns. All horizontal steps can be used together. |
| Moving square · 22c66ca | Missed | Reuse a delivery after a single omitted block. Restored inhibition and the same recalled inputs leave drive equal to group size divided by d, above zero. |
| Moving square · f2be17c | Caught | Exchange the two read weights at the same final turn (0,1). With one return left and the other source silent, the full squares let red through. On P,Q,(−1,1),(0,1) red is instead stopped. |
| Moving square · f2be17c | Missed | (1,0) to (0,0) alone is absent from the 278-site preparation. One parity gives 45 occupied pairs and 219 colourings. Both give 2,025 and 47,961. |
| Without a start · 8c8ae43 | Caught | Four vertices in a path. A set removing duplicates with no degree input keeps every step alike. The middle step alone is impossible. |
| Without a start · 8c8ae43 | Missed | One identically marked step per disjoint square versus two opposite marked steps on the eight-cycle. Same anonymous histories. Exactly one marked step can be used only in the former. |
| Without a start · baf5df2 | Missed | A filled two-by-four has no Z and four adjacent middle L sites. The local substitutes block four possible steps. |
| Without a start · baf5df2 | Missed | Force the two C responses into the exchanged values as they are written. After the solitary t the whole field agrees with the gain exchange. |
| Without a start · 57260d4 | Missed | Withhold R in A, force C at (2,2) alone. The B-to-B block returns. Restoring C at (3,3) alone cannot restore it. |
| Without a start · 57260d4 | Missed | Withhold Z at (0,2) in A in place of (3,2). Different C responses disappear. Both changes permit the same crossing. |
| Relative turn · 5396993 | Missed | Two loops at the ends and a double length loop in the middle. Even connectors with a compulsory central leaf preserve the earlier role at each attachment when the marks move. |
| Relative turn · 5396993 | Missed | With both and neither feasible, a face of the allowed component meeting one mark permits a mixed use. Over two marked encounters one circuit gives 4 modulo 8, two give 0. |
| Relative turn · a4802d3 | Caught | When both and neither are feasible, a mixed use requires a face with one mark. A shared pair of faces with opposite signs forces the marked sum constant. |
| Relative turn · a4802d3 | Missed | With either adjacent grouping, each class-to-class degree is one or two. Primitive connected class sizes are powers of two with at least one singleton. |
| Relative turn · 5842bb1 | Caught | Mark both leaves on the fixed and north drawings. Equal local records on short and long loop starts, unequal cycle lengths within one film. |
| Relative turn · 5842bb1 | Missed | Square with two-step arms at the early corners. Four classes of size two. Under a constant signal the square relation has two incidents at each end and neither movement is invariant. |
| Relative turn · 93e0d96 | Caught | One turn latch per site. Distinct final contact transmissions are in the pairing calculation only. |
| Relative turn · 93e0d96 | Caught | In the source calculation sign inversion was run. Independent reversal of the order of kinds was absent. |
| Relative turn · 54c3829 | Caught | Copy left on the 268-site B. All contacts remain, 26 refinements replace 27 and omission broadcasts are bypassed. |
| Common motion · a3c62c5 | Caught | All individually possible contacts sharing one axis suffices directly. An extra uniqueness computation is unnecessary. |
| Common motion · a3c62c5 | Missed | Three by two. Arrivals (1,0) and (2,1) each allow east but cannot both arrive east. Square with forced arm to (3,0) allows optional agreement with (1,0). |
| Common motion · d14c56a | Caught | Identical occupied sets on the triangular grid force zero total displacement, excluding every common step. |
| Common motion · d14c56a | Missed | The four arm cases all forbid whole translation. On a straight even path bend the last forced step. Only the second film lacks a common direction. |
| Common motion · d14c56a | Missed | At t of the first arm case, changing the shared horizontal report to vertical also changes the southern contact. |
| Detailed video · 7b27776 | Caught | With range r per tick and initial state fixed, a T-tick response cannot require copies farther than rT. |
| Detailed video · 7b27776 | Missed | AB,C,X,C versus C,AB,X,C. X is C high and B intermediate. Equal final pulses give different B responses to grey. Three frames from blank cannot do this. |
| Common motion · 48c2d11 | Missed | Replace (3,0) by (2,1). The later lists {N,W} and {S,W} still agree, but WW joins NW and WS. |
| Detailed video · 59783af | Caught | In a 2 by 3 field the lower left corner can write NE differently. S and W never receive light. Every legal disconnected continuation agrees. |
| Detailed video · 59783af | Missed | Upper and lower periods 3 and 4 at speed one for 12 steps give identical joint frame collections for all four sign pairs. |
| Detailed video · 59783af | Missed | AD BD CD ABC X dark versus AD BD ABC CD X dark. X forces D, others intermediate. Only the first adds ⅓ on all six pairs, with no later pulse difference. |
| Detailed video · 456d669 | Missed | At zero strengths replace the final intermediate display by darkness. Pulse-only verification accepts it. The optical check rejects it. |
| Detailed video · 456d669 | Missed | A sealed complete snapshot claims 888 panels with one committed. Reopening returned 888 until totals were checked against parts. |
| Detailed video · 7c98e63 | Missed | Six 3 by 2 frames with seed 18. The connected and isolated reversals each change one named response, with zero overlap. |
| Detailed video · 402a5b4 | Missed | 4K 06, (10,1078), tick 8. A differing arrival meets light 47. South stays quiet in both. |
| One Ada and the whole · 08817e3 | Caught | A detector comparing two switches implements unequal inputs with private rules. High/high alone cannot be selected even though any three rows work. |
| One Ada and the whole · 08817e3 | Missed | Two facing sites on a one-by-two screen. A single previous pulse and zero strengths separate the next intermediate readings only while connected. |
| One Ada and the whole · 08817e3 | Missed | An unchanged repeated output stops depending on the same pulse at exercise 17. |
| One site and the field · 0aead0b | Missed | Spacing one, 3 by 2 screen, outward North at (1,0). Vary EW by simultaneous bright ends. Three available strengths but a constant watched output. |
| One site and the field · 0aead0b | Missed | The lower count uses freely chosen past pictures. For positive exponents both unbounded sets are countably infinite. |
| One chance · bc77752 | Missed | Three sites. A preceding forced triple can recur in the row rotations. Define its unused code. |
| Bounds · aa930b0 | Caught | A constant bit has period three. Only a least eventual period divisible by three excludes the one-way binary design. |
| Bounds · aa930b0 | Missed | The programmed source counter of modulus three explicitly stores phase. The inference from rhythm alone is at issue. |
| Trace · 13e4da9 | Caught | Camera rows 4 and 6. Two hidden copies of /four/spacing. Independent replacements 2/4 feasible. One shared value 0/2. |
| Trace · 13e4da9 | Caught | At all 95 camera addresses usable is calculated from availability and the shift. The short probe is a calculation on completed playbacks. |
| Trace · 13e4da9 | Caught | Hide return 0.out with after and out selected. Two fillings give the same four-entry table. |
| Trace · 13e4da9 | Missed | Rail first and sealed both send 4. Receipt changes from 4 to 7. |
| Trace · 13e4da9 | Missed | Rail shortcut changed the target from outward destination to offered list. Under the three-message grant 1 of 9 became 0 of 9. |
| Trace · 13e4da9 | Missed | Displayed 4 is one-based already. Internal entry 3 becomes 4 at both the offer display and the selector. |
| Keeping a use · 0567b38 | Caught | Two-use example. Rename first row A to Z. Default Keep moves from four messages to one. |
| Keeping a use · 0567b38 | Caught | For k independent triples, retain just one fixed first instruction. Each label contains a full slice. Cost 2 M(k−1). |
| Keeping a use · 0567b38 | Missed | two_openings.py creates a new register each time. Repeated.include keeps the intersection. |
| Volume · 4c3f1a1 | Caught | Uses, rows 0–3. One consultation works. Restore 16. A common table fits but one consultation fails. |
| Volume · 4c3f1a1 | Missed | First pulse after a uniform write ties. Forcing two together can break the next tie without distinguishing the pasts. |
| Volume · 4c3f1a1 | Missed | The six packet returns read the first destination as the motor’s current position. |
| Volume · 4c3f1a1 | Missed | Withhold both waits effects and blocked sequences. The reversal still displays as matched. |
| Volume · 4c3f1a1 | Missed | Access. Deselect and reselect sent. The two-consultation limit survives, the expiry disappears. |
| Volume · 4c3f1a1 | Missed | A first-only. Result A XOR (if B then D else C). Adaptive choice can start at step three. |
| Volume · 4c3f1a1 | Missed | Old conflicts AB, CD. Add AD and BC. Smallest old divisions cost 2 or 4 after splitting. No 3. |
| Restored procedures · d759121 | Missed | Sender. Hide duration on 0811 as Old message. First and late signals already conflict on source. Free redesign still reports open. |
| Two records · c772c3d | Caught | The old rise and new rise split in late-table.md admits the reduction H₀, H₁, L with late H/L. Separate 2 and 2, sequential 2 then 3. |
| Two records · c772c3d | Missed | Complete coverage of every pair of fields can coexist with separate binary minima and a 2 then 3 requirement. Seven rows suffice. |
| Two records · c772c3d | Missed | Common late possibilities within each middle reading suffice for composition even when they differ between middle readings. |
| Two records · 40f630f | Missed | Replace every empty retained set and matching witness label with 0 10. The grid passes the checker. |
| Two records · 40f630f | Missed | Use Value A as a seventh late field in the two-group table. Nine early combinations meet the stated limit. Keep returns limit. |
| Two records · 40f630f | Missed | For 15 age pairs a single retained set gives at most four answer pairs. Separating sets can differ. |
| Changing separately · 73c58a0 | Caught | Rows A left 0, B right 1, C right 0. Keep B on AB and move A to C after adding Left 0. A disagreement on message 1 vanishes on renaming. |
| Which reply · 2273fc7 | Caught | Fix either two-difference endpoint. The earliest possible departure is blocked at 9, 10, 11, 13, 17, 18 and 19. Four changes suffice using temporary slot 4. |
| Which reply · 2273fc7 | Missed | Move case 50 from 9 to 19 first. Slots 4, 15 and 19 can all stay occupied while three old replies change. |
| Retrieving a comparison · e7a24df | Missed | All 16 selections of four fields. Every selection sufficient for both situation and answers also suffices for the selected lines. |
| Earlier observation · 7ecd342 | Caught | Four sites. Force NE, S, then S with N intermediate. A wire can bypass the comparison at N. Same pulses and strengths. Holding N low instead changes its later response. |
| Earlier observation · 7ecd342 | Missed | R is zero. Copy a one into the waiting R entry. Reading that registration accurately and reporting the setting accurately come apart. |
| An earlier observation · eea6388 | Caught | Keep maker A fixed. Move the recipient from A to B. Return to A stays right. Same maker changes. |
| An earlier observation · eea6388 | Caught | Same two attachments in both histories. Which attached catch is loaded differs. |
| An earlier observation · eea6388 | Missed | In the four displayed cases a one singles out P. In the full family settings 0 and 3 both supply one. |
| An earlier observation · eea6388 | Missed | Admission followed by a failed setting separates admission from completed registration. |
| An earlier observation · eea6388 | Missed | Two calls of recall in both histories. Only which call included R’s response is lost. |
| Agreement and common origin · 3b0627f | Caught | Reopen only the maker’s local operation. Changing which local outlet is scored reproduces all four same-maker answers. |
| Agreement and common origin · 3b0627f | Caught | After the zero reply, put rebuilds links from facts. Muting the recomputed relation leaves the fate of the old entry untested. |
| Agreement and common origin · 3b0627f | Caught | A and B use high, C low. A count of one high registration settles that A and B shared it. |
| Agreement and common origin · 3b0627f | Missed | Background parity fixed by first bit. Final parity gives that bit, initial parity gives the second. |
| Agreement and common origin · 3b0627f | Missed | Cycle of n + 1 distinguishes all low from all high. Individual ambiguity is specific to the n-cycle. |
| Trace and project memory · 1135bce | Caught | An error confined to the saved catalogue acquired the live edition identifier. |
| Trace and project memory · 1135bce | Missed | Reversed displayed line pair, correct underlying cells. All 67 checks agreed. |
| Trace and project memory · 1135bce | Missed | Move switches into dependent conclusions. A failed direct check disappears while its identifier can still be closed. |
| Trace and project memory · 8a2a06e | Missed | Move ageE outside the receiver’s permitted inputs. The same examiner question still fits. |
| Trace and project memory · 8a2a06e | Missed | Erase the collected value on line 51 of steps.csv. The empty string differed from the recorded absence and permitted closure. |
| Shared registration question · 75d2e59 | Missed | A overlaps C and C overlaps B. With just two exclusive channels A and B share one. A change of supplier can leave that result intact. |
| Shared registration question · 75d2e59 | Missed | Loads 1, 1, 2, 2 on two pairs give sums of squared loads 20 or 18. Equal loads erase the contrast. |
| After shared use · 263899b | Missed | With a response above 73, failure starts at (1−1/√2)/12. The 1/24 bound uses 72.5. |
| Breaking Trace · a268e73 | Caught | W equal to 2 or 4 identifies X = 2 and also reveals the pulse. The pair comparison can ignore that identifier. |
| Breaking Trace · a268e73 | Missed | Minimal failures AB and ACD. Checking only failures of shortest length and all old maximal successes misses the loss of ACD. |
| Breaking Trace follow-up · 47bd7c0 | Missed | In 96 copy sequences the 208 suspended rows include 48 starts and 160 continuations. |
| Breaking Trace follow-up · 47bd7c0 | Missed | First local bit always 1. Original answer equals the delayed bit. The two equality results differ exactly when the current local bit is 0, across all four reply pairs. |
| Breaking Trace follow-up · 47bd7c0 | Missed | From AB, C, D to AB, CD the same CD check settles the destination and the move. |
| Breaking Trace follow-up · 47bd7c0 | Missed | The first 85 pinned files omitted the earlier recipient and source of the edited entry. Seven after-use files carry that comparison. |
| Breaking Trace follow-up · 47bd7c0 | Missed | Second setting, low range. Reading 1 at X=1 with a pulse and reading 2 at X=2 without a pulse require opposite branch replies. |
| Which part supplied it · 9c8b962 | Caught | Each of two replies, 0 and 1, fits some constant. No fixed constant fits both in one obtainable record. |
| Which part supplied it · 9c8b962 | Caught | A second equality at write time gives the same stored bit. Even intervening later on that bit and checking all delivered fields by value misses the substitution. |
| Both directions · 31ea6cf | Missed | An earlier four-recipient test already matches all totals. AB then DE against AD then BE gives A drives −2 and ½ on B. |
| Both directions · 31ea6cf | Missed | From d at Y equal to 2, the two pulse lists CY CX Y CX C Y and C CY X CY CX Y match all counts and totals. C responds to Y only in the first. |
| Both directions · 31ea6cf | Missed | Raising CX meetings from one to two changes the two C replies from pulse and silence to two pulses, masking the contrast. |
| Inside one · 3758889 | Caught | Francioni reports asymmetric conditional associations of calcium events. Their origins in vivo remain open. |
| Inside one · 3758889 | Missed | One quiet-C and one strong-C return before the comparison leave d at 2. C then sees (3,2)/k versus (2,3)/k at matching totals 4,7,5. |
| Trace revision · 66d5a9e | Caught | Change the canonical supplied table’s last row from b 0 1 to b 0 0 beside a 0 0. Old rules and note still accepted. Conflict becomes constant. |
| Trace revision · 66d5a9e | Missed | Select normal → edit. Withhold both effects. The comparison still clashes. Its scope says it uses the effects. |
| Trace revision · 66d5a9e | Missed | Swap the interrupted record. Round five disagrees while the text export calls all three original checks fits. |
| Registration · a37d27a | Caught | 01 and 10 followed by 0 give the same final departure. Only 01 requires another write. Three states for a scheduled final result, four to issue each write as well. |
| Registration · a37d27a | Missed | Tab-separated range x followed by a literal bar and y became two options. Identical singletons with different replies were accepted. |
| Registration · a37d27a | Missed | Swap the strict retained lists alone. Both fifth-bit checks still agree. The other continuation lost its correspondence. |
| Registration · 2ea2e5e | Caught | changed_first_delivery, 00 ends at age one for both procedures. The second delivered level change resets the age before counting one. |
| Using a repeat · d7e61eb | Missed | Level 0, age 0. The first delivered 0 agrees with the preset before any prior delivery. |
| Repeat and expiry · 152cbec | Missed | Countably many one-value inlets, finite histories. Only finite subsets can be visited. The full product is uncountable. |
| Repeat and expiry · 152cbec | Missed | An effective unrestricted detector for D would decide whether n belongs to D on x, n−1 copies of y, x. |
| Mistaken comparison · 04f2839 | Caught | Same at 0, 100 → 010. If 0 keeps returning to the first position it now fails. Swapping the incoming routes as well preserves the original use. |
| Mistaken comparison · 04f2839 | Missed | Same at 0 and Same at 1 can both become all closed with one damaged path. A return of 0 requires different acts. |
| Mistaken comparison · 04f2839 | Missed | Three positions, one unknown permutation repeated. Contacts 1, 7 and 13 see the same alignment. |
| Moving memory · 992d991 | Caught | One move. A B A C giving open open closed closed forces Same by contact four. A B C A giving open closed open closed fits opening A A C C or closure B B B A. |
| Moving memory · 992d991 | Missed | One inspection of two switches. Every opposite pair differs somewhere. Neither fixed inspection settles agreement. |
| Moving memory · 992d991 | Missed | If changes are unrestricted by the demand, two states interrupt every contact after the first. If only conflict requires interruption, a constant interruption suffices. |
| Moving memory · 4c5c452 | Missed | Three sites, one move confined to the first gap. Ignore contact one and visit all three sites. Four contacts suffice. |
| Which activity · efcc2bc | Missed | First readings 0000, returns 0111. SSDD and SDSD need stops 2 and 3. Four acts are minimal with both settings repeated. With both return values repeated as well, five suffice using 00111 and SSSDD or SSDSD. |
| Which activity · 8b7562e | Caught | AC with Different at A and AB with Different at ABC. Stop C in both. D gives Same in both. C reverses. |
| Which activity · 8b7562e | Caught | Starts 0,1 and loads 5+ε,6+ε or 6−ε,7−ε for 0 < ε < 1/2. Same order around exact age pulses 5,6,7,8. Opposite matches. |
| Which activity · 8b7562e | Caught | Two four-wheel histories. Release 0010. Correct third locks pick 3 and 4. Reusing the older wheel picks 1 and 2. |
| Which activity · 8b7562e | Missed | Six places with three marked. A finished route needs 144 states. Updating at every fully reported exchange with arbitrary termination needs 240. |
| Which activity · 8b7562e | Missed | Expose an incompatible feature whenever one exists. Both features and all candidates can occur separately. One fixed instruction suffices. |
| Which activity · 60aa4dc | Caught | Charge 1s both at source and at every test. Settings and readings both 00 or both 10 give even expenditure 0 or 2 and opposite first settings. |
| Which activity · 60aa4dc | Missed | Charge one on Different and twice the delivered bit on Same. Every ordinary cost agrees. Inverting only the veto before payment leaves this charge unchanged. |
| Which completion · d190104 | Missed | Cross only on equal results. Every upstream value test agrees with straight delivery. The selected branch can still change on the equal passage. |
| Which completion · 2aae5bd | Caught | Ordinary 00 gives 00 and accepting 11 gives 11. The local operation orders suffice despite different times of performance. |
| Which completion · 2aae5bd | Missed | Starts 00 and 01 give the same three first marks for the same order. The reading loses a starting distinction too. |
| Which completion · 2aae5bd | Missed | Unlinked first recipients commute even on shared neighbours receiving the same operation. At least n(n−1)/2 directed strokes are required with fixed targets. |
| Which completion · be7a5f4 | Missed | Start the A acceptance test after two extra ordinary shifts. Both histories give 0. At the original endpoint they give 1 and 0. |
