# Measuring the device

An early copy of the notebook was available before this instrumentation change. Its research version remains the same. It sampled activity just after a panel. A busy calculation and a slow save may both be missed that way. Keep cases, predictions, census, recorded outcomes, file layout and restart compatibility unchanged.

Measure the whole survey in consecutive three-second intervals. Attempt one independent reading at a randomly chosen time in each interval. Use a separate clock and random source. Never wait for an activity reading to perform a calculation or accept a case. Mark missing readings and show the largest interval unobserved. A card may expose no utilisation counter. The mean describes reported device activity, not fraction of all resources used. Allow measurement to be absent. The GPU is still timed directly on the specified layouts.

Report the rate of states in completed panels, discounting any states already counted in a restored partial. Include CPU and storage time and distinguish this rate from the short device check. Test with artificial idle, busy, unavailable and delayed readings. Verify restart between editions and identical rows with and without a meter in local temporary storage. No live measurement is available here.
