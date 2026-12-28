# Local checks and limits

All counts are from CPU work. Reading files or replaying the same input a second time does not add another observation. The programs use deterministic finite devices, each defined by a set of controls and a list of readings. We distinguish a physical position, an address and a control. Address a corresponds to position 2(a+1). Control i hides address 2i when off and 2i+1 when on. Indices in JSON begin at zero. In a mask, bit j means that arrival j remains active. A value of -1 for the smallest separating size means no separation was found.

| File | Contents |
|---|---|
| physical-check.json | Complete direct two-control comparison, duplicate and withdrawal checks. Each wiring uses 1,048,576 lists. |
| worked-contacts.json | Later reenactment of the two proposals plus the investigator's successful third attempt. |
| seven-controls-640.json.gz and seven-controls-summary.json | Seed 2801, seven controls and ten arrivals. Every list and directed single withdrawal checked. |
| large-panels.json.gz and large-summary.json | Study IDs 0–7, 64, 73 and 74. Selected coverage, not a complete first round. |
| one-list.json | Independent implication-graph procedure on panel 73 and the 1,001 readings. |
| after-examples.json | Follow-up to the two failed attempts, exchange of retained restrictions, cancellation control and long list. |
| after-comparison.json and after-rows.json.gz | Outcomes of the fresh-contact procedure by family and panel plus full traces on selected larger lists. |
| group-checks.json | Grouped deletion contacts, five pair locations, all small refusing starts, forced-controls counterexample and cancellation of a refusal. |
| placements.json | All 499,500 pair locations from an all-on starting proposal. The distribution includes the initial proposal, with separate tests of minimality excluded. |

## Which checks were independent?

The smallest physical comparison visits the original positions. The larger examiner uses the reduction to selected hidden positions. The main prediction combines two-variable conditions. The independent single-list check follows implications and verifies a concrete assignment whenever it admits a possibility. Its work for one current list grows with the number of controls, readings and registered pairs. The notebook deliberately runs many lists at once for the examiner.

The separate follow-up reuses the single-list operation to form proposals. For all 640 small panels its examiner generated complete settings directly in an array. Every distribution matched the stored histogram fingerprint, and each answer on the ordinary and altered device matched. The larger follow-up examined only the 11 full lists on each device, enumerating possible sources of every positive observation. Extra hidden ones can be turned to zero without affecting any selected positive source. Reducing unforced switches preserves permission under this device law. No large follow-up claim is made about all their subsets.

In the pilot, 655,360 active lists gave 3,276,800 single withdrawals. The selected larger panels covered 164,904,304,640 reduced states, 5,521,408 active lists and 53,919,744 withdrawals. The original pair model showed no mismatch within its stated assumptions. The hidden triple eliminated the last way of getting a 1 on 18,221 small lists and 43,067 larger lists. These are deliberately changed assumptions.

## Reading the result fields

- `joint_commitment` binds the control count, ordered arrivals, calibration record, possible ends and both settings before the complete comparison. The fixed inputs and programs let a reader reconstruct these data. A digest alone is not independent evidence of historical timing.
- `only_zero`, `both_ends` and `conflicting` classify the original model. An altered device can forbid an otherwise feasible block without changing the possibility of 0.
- `both_proposals_fail_end_still_possible` includes identical proposals. `two_distinct_fail_end_still_possible` requires different settings. These are the examiner’s checks of what would happen. Actual simulated attempts in the original plan use eligible full lists. The additional examples are labelled replays.
- The first proposal after a refusal in the separate study uses no earlier pair survey. Refused proposals, diagnostic removals and compatible successes have different meanings. A group isolated by removal is sufficient to prevent a block only because switching on more controls cannot undo a refusal. No single failure licenses that inference in an arbitrary device.
- A case counts once under `failed_then_succeeded` if a later compatible proposal worked. An intermediate diagnostic success may be incompatible with the actual readings. The fresh-start follow-up stored per-panel totals and a digest of active-list outcomes, retained groups and contact counts. It did not store millions of separate transcripts.
- The small grouped-deletion study covers all distinct nonempty minimal wiring families consisting of any pairs and at most one uncovered triple on 2–5 controls. It checks every refusing initial setting on those devices. The bound counts reset contacts. It does not include the cost of connecting each switch, generating a compatible attempt, or retaining the original readings.

The grouped test preserves the same rule while changing contact order. For each location of one pair among 1,000 controls we replayed the contacts with a bit for each switch. The contacted function knew the pair. The procedure saw only a refusal bit. Every parent group containing either member must be split. Counting two tests per distinct parent gives an independent contact count. The pair at indices 499 and 999, counting from zero, takes 38 deletions. Including its first proposed contact, that is 39. Six placements were also checked with explicit sets. The measured 21–39 range applies to this procedure starting with all controls on, with one forbidden pair. It is not a lower bound for every procedure.

The activity-meter tests used injected counters and temporary local storage. The notebook was executed through all cells in CPU fallback mode. Local tests covered switching between notebook editions at a partial save, damaged files, interruption and lost visible batches. A live Colab GPU and remote storage still require their own checks.
