# What reached Ada before the activation rule?

31 December 2026 · [Findings](../../reports/detailed-video/arrivals.md) · [4K reader](../../reports/detailed-video/Screen-06.html) · [Measurement correction](../../agenda/detailed-video/arrivals.md) · [Recorded address check](../../agenda/detailed-video/camera-return.md)

This second record extends [the first study](../ada-detail/README.md). All local field runs below ended before the experimental pause. The cell is archived for later use. No GPU or mounted Drive result was available here. Continuing an earlier session requires the earlier cell and reader.

## Which rows can be compared?

[Controlled displays](evidence/pixels.json) and [camera records](evidence/camera.json) keep 132 counts per wiring and row. The first 66 have [their previous meanings](../ada-detail/README.md). In each of the six original comparisons, columns 66 to 71 report centres with at least one changed arrival. Columns 72 to 77 require that arrival at a site with intermediate light in both orders. Both use the preceding pulses as actually delivered. The first tick receives zeros. A pulse emitted on the last tick cannot arrive in this comparison.

The last 54 columns are six groups of nine restricted to the **same centres with matching direct categories throughout**. For each group the columns count changes in arrival, arrival on intermediate light, firing, final pulses, strengths, local usability after disconnection and darkness, any of 24 immediate responses, North after South, then North after South with unchanged final pulses. The denominator is width less the number with changed direct categories. Row totals alone cannot recover intersections. The [small 3 by 5 example](evidence/contacts.json) gives equal unrestricted top-row totals but zero versus two arrivals under that restriction.

[paired_rows.py](evidence/paired_rows.py) checks the input descriptors, expands the integer arrays, compares all old columns with the first study and partitions the eligible recipients. [Report](evidence/paired_rows.json) · [Release check](evidence/check_release.json). The same-centre intersections between wiring variants are also in `aligned`. For controlled displays the exterior is the stricter geometric exclusion of all centres with any view of the other strip. The first baseline starts with both strips moving right, the second with both moving left. Both are saved separately.

## Reproduction guide for later use

The registered Python-only replay `python3 -ISB tools/replay.py video-arrivals` covers scalar cases, journal, row comparison and release checks. It does not regenerate large arrays. From `evidence`, the separate CPU instructions below require NumPy and g++ with C++17. The camera calculations also require OpenCV and the exact [NASA MP4 and decoding conditions](../../agenda/detailed-video/camera.md). Compare standard output with the matching JSON file. The original video is separate.

| Programme | What ran before the pause |
| --- | --- |
| `python3 -B replay_pixels.py` | All 26 HD settings and 4K 06, run by tag and gathered in that order into pixels.json |
| `python3 -B camera.py /path/to/rollout.mp4` | Seven [recorded comparisons](../../agenda/detailed-video/extra.md), gathered in case order into camera.json |
| `python3 -B band.py` | Independent 292-row calculation over all 3,840 columns, with padding proved sufficient in the source |
| `python3 -B matched_camera.py /path/to/rollout.mp4` | Both full-frame orders at two spacings from the reference rule. Coordinates are zero-based. The bits of `changed_immediate_bits` follow the [oracle](evidence/oracle.py). |
| `python3 -B exercise.py` | One-cell source, nine small comparisons, layout checks and recovery |
| `python3 -B test_invariants.py` | Timing, last-tick sends, identical totals with different intersections, directions and actual display |
| `python3 -B check_live.py` | Stale, complete and truncated local returns |

## Archived GPU version

[One cell](evidence/Ada-arrivals.ipynb) · [Plain source](evidence/Ada-arrivals.py) · [Builder](evidence/build.py) · [Reader](evidence/read_live.py). The programmed settings are HD, Extended, checkpoint target 30 seconds and one writer. It saves after one completed panel, then on time or 32 panels. A long panel or write can exceed that target. It accepts an optional native recording. See the [first study](../ada-detail/README.md) for survey sizes, optional package installation, authorising a mount, privacy, checkpoint and recovery limitations.

The new folder is `MyDrive/Fable-Ada-Arrivals/arrival-01-<study ID prefix>`. The local reader takes `Ada-arrivals-live.json` for a self-check and latest panel, or a full folder for coverage and totals, optionally `--panel 9 --row 538`. One summary alone cannot verify all its predecessors. Old entries stay under `Fable-Ada-Detail`. The engine compiled for sm_75, sm_80, sm_89 and sm_90. CPU checks of individual operations and local files cannot establish GPU performance or remote durability.
