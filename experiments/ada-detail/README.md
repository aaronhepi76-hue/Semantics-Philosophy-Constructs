# Many Adas facing a shared screen

31 December 2026 · [Report](../../reports/detailed-video/README.md) · [Watch one delivery](../../reports/detailed-video/One-arrival.html) · [Theory and proofs](../../papers/where-the-picture-can-matter.md) · [GPU notebook](evidence/Ada-detail.ipynb) · [Identical cell as text](evidence/Ada-detail.py)

**What was run here?** A CPU replay of the specified local operations, including 26 controlled HD settings, one controlled 4K setting and seven native HD video settings. No physical GPU or mounted Colab Drive was available in this run. No GPU throughput or predicted duration is inferred. The wider study in the notebook is separate.

## Start with one case

In [one_place.json](evidence/one_place.json), look at `scrambled.individual[0]`. At tick 24 all four optical bytes of (818,538) match in two films. One incoming bit changes. Only the NS link differs later. On the subsequent test it yields differences of +9 and −3 in the integer rule. Remove just this delivery and both now give +9. A second copy swaps just that arrival. The response swaps. In the original order the differing delivery at 18 reaches a site already forced high. The address was chosen after viewing HD results. The test is a fresh exact replay of a 41 by 41 patch with ample margin for 33 ticks. No large movie state is imported. [Plan after selection](../../agenda/detailed-video/one-recipient.md)

## Design and changes

| Question or possible refutation | What to inspect |
| --- | --- |
| Was an order effect possible without other recipients? | [Question](../../agenda/detailed-video/question.md) · [Shortest isolated case](../../agenda/detailed-video/scope.md) |
| Could a signal outrun the proposed bound or pass the separating cut? | [Reach](../../agenda/detailed-video/reach.md) · [Small exact cases](evidence/witness.json) |
| Does movement, as opposed to a particular timing, control the named response? | [Mark position and stationary lights](../../agenda/detailed-video/motion.md) · [Controls](evidence/witness.py) |
| Does an apparent strength difference ever change an available pulse? | [Immediate tests](../../agenda/detailed-video/probes.md) · [Edges and shared pixels](../../agenda/detailed-video/raster.md) · [Three optical copies](../../agenda/detailed-video/three.md) |
| Does a movie from a camera give a result without supplied motion? | [Source and first two intervals](../../agenda/detailed-video/camera.md) · [Third interval and reporting repairs](../../agenda/detailed-video/extra.md) |
| Do both starting directions, joint outcomes and individual row counts survive saving? | [Second baseline, same-centre tests and altered display](evidence/test_invariants.json) · [Saved row checks](evidence/sanity.json) |

The [original four-site rule](../return-order/evidence/field.py) is copied byte for byte as [field.py](evidence/field.py). Each centre has its own independent table. Interactions between centres occur only through the supplied facing wires. The program keeps old and new pulses separate, so position in a computation grid does not determine the time of an arrival. The examiner supplies wiring, frames, parameters, repeated copies and the later optical intervention. It records and compares what actually fires. Neither comparisons nor timing measurements feed back into an Ada.

Early controlled passes retained only one starting direction for the remote contrast. Later comparisons added its reverse, the intersection of equal last pulses and differing test at a single centre, all 66 row counts and the intersections across wiring variants. The archived replay regenerates the complete records. Its earlier totals and row digests were compared before replacement. The seven camera cases retain the original two windows including the uninformative opening, and a separately declared follow-up. No natural image is redistributed.

## One cell on Colab

1. Upload [Ada-detail.ipynb](evidence/Ada-detail.ipynb), select a GPU runtime and run the one cell. Authorise the Google Drive mount for checkpoints. If required, the cell installs the matching CuPy package. No input file is required.
2. Default `HD` is 1920 by 1080. `4K` is 3840 by 2160. `Small` is 960 by 540. Every controlled comparison starts with four movies and three wiring variants, or twelve fields. Each field contains one Ada per centre. Fields do not exchange information. The movies use generated grayscale textures. Each controlled panel starts from blank.
3. `First look` has 26 panels, `Study` has 1,231 and the default `Extended` has 9,923. The last contains 28,952,971,776,000 individual viewing updates at HD. An update is one Ada receiving one picture. This number excludes calibration and later displays. The repetition lengths and speeds change with width for the full-width films.
4. To use an existing recording instead, set `VIDEO_FILE` to its absolute local path in Colab or the Drive mount. Select `FIRST_FRAME` and `FRAME_COUNT`. The default takes up to 96 frames starting at zero. Request 6 to 512. The cell uses native resolution, OpenCV grayscale conversion and every decoded picture in that interval. File size, device memory, host memory, image dimensions and the last readable frame can limit it. The recording replaces the generated survey. It gets four orders and two wiring variants. At 96 frames, the three study lengths have 30, 78 and 198 panels. Very short clips can have fewer distinct permutations.
5. Each fresh GPU session that needs to compute checks nine small films against the independent arithmetic, repeats three with another layout, then compares four executions at the selected size. Disagreement stops the run. The timing choice concerns the examiner alone. These repeats do not count toward the survey.

`Ada-detail.ipynb` is the released cell from `92167a2`. Its SHA-256 is `53e40f8d42aeed0a6aa40e64f8fddd8c72c8344a246fa15ebfbde082b276458e`. Rebuild it from the source modules and [engine.cu](evidence/engine.cu) with [build.py](evidence/build.py) on a disposable copy.

## Progress and recovery

The output directory is `MyDrive/Fable-Ada-Detail/movie-01-<study ID prefix>` with the default run name. One writer per directory. Use a different run name for a separate repeat. Changing the study configuration or decoded pictures changes its identity. To continue an interrupted run, use the same inputs and version. The cell reads the consecutive parts before resuming. Keep the directory dedicated to these files and give Drive time to finish synchronising.

The first completed panel is saved, then a batch at roughly 30 seconds or 32 panels, whichever comes first. A panel can span that interval. Slow writes and the initial calibration also take time. An ordinary interrupt during computation attempts to save complete pending panels. An abrupt runtime loss can lose work since the last synchronised part. No guarantee of remote persistence follows from a successful local rename.

* `Ada-detail-live.json` contains settings, last saved panel, example addresses and counts, cumulative summaries, cases to return to, units and the last part identifier. It can be read alone. It can lag a part.
* `part-00000000-v1.json` and following parts contain complete panel records. Consecutive parts refer to the preceding checksum. Missing intermediate data, changes of identity, altered files and detectable forks stop recovery. Checksums cannot detect losing both the end of the chain and all outside records of its existence.
* The recording's frames, name and path are excluded. Timing, sizes, a digest of the decoded grayscale data, pixel addresses, derived measurements and the device description remain. Treat the measurements as potentially informative about the source.
* [read_live.py](evidence/read_live.py) reads a **local copy** without running a movie, mounting Drive or writing results. Pass the live file to check its own checksum, settings, latest panel and coverage. Pass the complete directory to verify the stored sequence and reconstruct its totals. The directory may contain a valid longer prefix than the published summary. The reader reports both. [Local restart test](evidence/test_journal.json) · [Reader test](evidence/check_live.json)

```text
python3 -B read_live.py /path/to/Ada-detail-live.json
python3 -B read_live.py /path/to/copy-of-study-folder --panel 9 --row 538
```

## Reading the results

All indices start at zero, with row numbers increasing downwards. In [pixels.json](evidence/pixels.json) use `tag`, then `result.readings`. Wiring order is connected, separated, isolated. In [camera.json](evidence/camera.json) use `case` and `readings`. Wiring order is connected, isolated. The arrays do not store a joint reconstruction of objects.

Each contrast contains seven counts, always of **centres**. First count any difference in the four local light categories, then any firing during viewing, then final pulses, any strength, strengths that can affect some legal continuation in isolation after dark, any change among the available immediate comparisons and the displayed North pulse after South. A centre can contribute to several counts. `same_last_changed_test` counts the intersection at the same centre. These original seven counts omit incoming pulses. [Check the separate delivery question](../../agenda/detailed-video/arrivals.md). The first two counts are not ordered by size. A centre can receive the same light and respond differently.

* Controlled movies are ordered ++, +−, −+, −− for the upper and lower strip signs. Each comparison starts from ++ and changes the far strip, near strip or both, followed by a comparison of the two opposite-sign arrangements and the far and near reversals from −−. Near means the side containing the centre. `exterior` and `minus_exterior` use only centres with identical own direct histories under far reversal, at distances strictly greater than the optical spacing. They exclude closer centres even if their histories happen to agree.
* Recorded comparisons use recorded order, interior reversed, interior shuffled, last picture held. Contrast order is 01, 02, 03, 12, 32, 31. The first three movies have the same first and last pictures and full collection. The still need not. `changed_in` counts neither wiring, connected alone, isolated alone and both at matched locations. The live summary counts repeated fixed contrasts only once per spacing and threshold. Its two cumulative pattern counts also refer to the first shuffle only, although those patterns can depend on the shuffle. The folder reader now gives seed zero and all saved shuffles separately.
* The 17 bins in `patterns` code the four displayed North responses. A pulse in movies 0, 1, 2, 3 contributes 1, 2, 4, 8 respectively. Bin 16 means the test was unavailable. Bin 6 selects the two middle movies and bin 9 the two outer movies. The meaning of those movies differs between generated and recorded inputs.
* Use `detail_rows(piece,height)` from [summaries.py](evidence/summaries.py) on a controlled result, a camera entry or a raw saved panel. The array is wiring by 66 counts by height. Columns 0–27 are the first four contrasts. 28–44 are the bins. 45 is the error count, which must be zero. 46–59 are the remaining two contrasts, 60–65 the same-last intersections. `rows_sha256` covers the uncompressed little-endian 32-bit counts in the local archive. The [standard library reader](evidence/sanity.py) also verifies these totals.

`example` or `minus_example` names one selected address with its own explicitly labelled measure. A panel flagged for an event need not use that example for the event. In particular never infer a same-centre intersection from two marginal totals. [Movie parameters](evidence/movies.py) · [Display rule](evidence/field_device.py) · [Arithmetic](evidence/oracle.py) · [Independent input and outcome checks](evidence/check_device.py)

## Reproduction

From the repository root with Python 3.11 or later, `python3 -ISB tools/replay.py ada-detail` repeats the small field cases and sixteen recovery tests, regenerates the cell in memory, and checks the saved numerical rows, counts, digests and key totals. This light replay does **not** simulate the HD arrays or open a video.

For full CPU replay use a disposable copy of `experiments/ada-detail/evidence`. The reference environment was Python 3.12.14, NumPy 2.3.5, GNU C++ 14.2 with C++17 on little-endian Linux. The native video path used OpenCV 4.12.0. The full arrays can occupy several GB. Each program below writes results to standard output. Run with assertions enabled. Compare against the corresponding JSON. Compressed bytes and decoded frames can depend on the installed libraries. Check row digests and input digests before interpreting any mismatch.

```sh
python3 -B test_oracle.py
python3 -B test_invariants.py
python3 -B exercise.py
python3 -B check_live.py
python3 -B one_place.py
python3 -B replay_pixels.py hd-09
python3 -B replay_pixels.py > replayed-pixels.json
python3 -B camera.py /absolute/path/to/rollout.mp4 > replayed-camera.json
```

* [test_oracle.py](evidence/test_oracle.py) compares the independent array rule with [field.py](evidence/field.py), including all 24 individually realised probes when available. [Results](evidence/test_oracle.json)
* [exercise.py](evidence/exercise.py) assembles the single cell, executes its non-Colab functions locally with [host.py](evidence/host.py) and [host.cpp](evidence/host.cpp), then checks interruption, recovery and direct comparison against an uninterrupted replay. [Results](evidence/exercise.json)
* [replay_pixels.py](evidence/replay_pixels.py) defaults to the 26 HD films and 4K case 06. Individual tags give subsets. [camera.py](evidence/camera.py) requires the separately obtained [original MP4](../../agenda/detailed-video/camera.md) and checks its digest. Case numbers 0–6 can be passed as the second argument.
* The CPU path runs the per-pixel functions from the CUDA source serially. It uses a serial sum instead of the GPU parallel sum. No hardware test is implied. With the NVIDIA runtime compiler available, `python3 -B compile_cuda.py sm_75 sm_80 sm_89 sm_90` checks compilation without running a GPU. `NVRTC` can designate the local compiler library.
* Rebuild the [offline reader](../../reports/detailed-video/One-arrival.html) from the root with `python3 -B tools/read_detail.py`. With Playwright and Chromium, `python3 -B tools/check_detail.py` compares every step of both orders, both wire settings and both films at six widths without external page requests.

The large records account for 50,114,764,800 controlled and 11,147,673,600 recorded viewing updates, excluding repeated validations and the later test images. All counts refer to computations in prepared copies. They are neither independent psychological observations nor criteria of success for Ada.
