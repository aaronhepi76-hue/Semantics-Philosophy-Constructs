# The full preparation has more silent places than expected

31 December 2026 · Correction to [the proposed count](coverage.md) after building the board and before running the comparison.

The estimate of 550 sites assumed that the relays were also separated by part. Creating one set of relays for every starting point and first step at **every** other point gave 982 sites. A relay for an initial step in one part at a point of the other part can never be reached. No seed lies across parts and propagation is along a shared step only. The 18 potential starts of the first part each grant 12 additional possible turns in the second, and conversely. That adds 432 sites. All of these should remain silent.

Keep this construction. Separately give the designer the invariant part of each contact, given by the parity of the two coordinates plus the time index, solely to **omit** the unreachable turns. That should produce the intended 550. Test both. Changing the number of sites changes the row means, and silence alone does not generally imply no effect. Here both the projected sign calculation and the complete array tests should agree on the first read for both preparations. No prediction of the same numerical drives, the same absolute loads, or the same behaviour under repetition follows.
