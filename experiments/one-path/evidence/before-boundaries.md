# Which differences survive a change of input or storage?

28 December 2026 · Additional checks on the recorded paths

The ordinary paths and the control suppressing all writes are already known. The following predictions are checks on the interpretation of those results.

1. The no-store control in the original implementation disabled every write. Block only the registration of the frame for T, preserving the old strip, the response at T and all later writes. Check both implementations, both recipients and every pair of schedules. The difference present at T should disappear from the retained strip. Also cross the two outputs one port at a time. A change in the untouched recipient would challenge the boundary.
2. Give the first history T={5,6}, the second T={4,6}. The examiner now changes T between histories. The report at T should be empty in both. Try U={6,8} and {6,9}. Check whether the strips are identical, whether three rows can still differ, and whether any of the 15 subsequent V can separate the reports. If the common part remaining after U differs, inspect further responses. Distinguish causing the report to change when T is held fixed from being able to identify a history without access to T.
3. A separate investigator can infer constraints relating an age inside T to one outside. Test the cases {7}, empty, {4} with T and U both {1,4}, and empty, empty, {2} with T and U both {2,5}. Compare every compatible last pair when the two additions are known and when they are unknown. Check the claim that they can restrict unreported ages even though those ages never directly supplied the marks at T or U.
4. A=45, B=56 and C=46 admit distinct hidden senders with the same contact times. In the earlier study this was known for A and B. Inspect C and try B and C using the same sender and transit. Check whether exchanging only spacing in these two episodes still yields the matched previous reports and the same later difference. This is a check on a physical realisation. No claim of access to hidden identity follows.

An unequal raw trace under a supposed match, a second admissible last pair in a claimed unique case, a different future on what should be equivalent remaining conditions, or a changed immediate act when only storage is disabled would defeat the corresponding argument.
