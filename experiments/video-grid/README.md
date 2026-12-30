# When do the same two lists give different pairs?

30 December 2026 · [Question](../../agenda/video/question.md) · [Exact comparison](../../agenda/video/survey.md) · [Two ways of counting](../../agenda/video/accounting.md) · [First examples](evidence/gridcheck.json) · [Full CPU totals and checksums](evidence/fixture.json)

## A result to try to break

Take the four by four grid in the plan. Compare movies with different first pictures X and the same middle picture M. The earlier record includes M, all choices of one or two velocities that can cover X and M, both target direction lists, the number of directions at every square and the possible same or different motions on every neighbouring edge. Compare **all** members of each class having this exact record. Then give them the same third image Y.

At two bright neighbours p=(0,0) and q=(1,0) in M, one earlier view permits (up right, left) and the other (up right, right). Both also allow (left, left) and (right, right). Both give exactly the same individual lists even after Y. The earlier views are 02af and 08af, then 005f and 208f in hex. Bit 4y+x represents column x, row y, starting at the top left. See [the follow-up](../../agenda/video/one-more-square.md).

## How to use the notebook

Upload [Ada-video.ipynb](evidence/Ada-video.ipynb) in Colab, select a GPU and run its one cell. The [same source](evidence/Ada-video.py) can be pasted into a blank cell. It mounts Google Drive, saves under `MyDrive/Fable-Video/<run name>-<version>/` and finishes after all 16,384 middle images. The notebook needs no research files. Colab generally supplies CuPy. If CuPy is missing, the cell uses pip in the runtime for the detected CUDA version. Use a separate runtime from any other ongoing survey.

Use one writer per folder. Stop and run the same cell to resume. Each piece covers 64 middle images. The first save comes after one piece, then every eight pieces or about 30 seconds, whichever comes first, and at the end. A kernel call or a slow mount can extend this. A hard disconnect may lose work since the last successful save. Reopening checks the complete chain of committed parts. Leave the part names as written. A missing tail cannot be distinguished from an earlier stop by the remaining parts alone. A new run name creates a separate history.

**Ada-video-live.json** gives cumulative counts, the most recent 64-image piece and interpretable examples with their directions. The reader can check a snapshot or a downloaded copy of the entire dedicated directory, with Python 3.10 or later, offline.

```sh
cd experiments/video-grid/evidence
python3 -ISB read_video.py /path/to/Ada-video-live.json
python3 -ISB read_video.py /path/to/downloaded-run
```

A lone snapshot cannot check the chain. The reader verifies the counts for the exact prefix and latest piece against [CPU comparisons saved by length](evidence/snapshot_checks.json), reruns the first examples and checks their labels. With a directory it checks every part first, reports all committed pieces and warns if the live file is missing, stale or damaged. Device details, elapsed time and reported progress through calibration are descriptive. These checks do not certify how the files were produced. Do not add overlapping snapshots. Mask order has no statistical interpretation.

## What the counts mean

The survey is done by an investigator. There is no reward, success criterion for a learner or choice by Ada. The direct device pass is specified to cover 1,073,741,824 ordered pairs of images and 1,400,342,380,544 positions for comparing a non-singleton class with a last image. A CPU construction enumerates subsets within necessary bounds on the landing sites, then checks actual coverage. For instance 008c is a candidate for X=002b and M=005f with left and right allowed, but it fails full coverage. Singletons cannot contain disagreeing pairs. The forward enumeration and a second CPU run of the direct continuation calculation agreed on all eight counts and least event positions for every one of the 16,384 middle images. They shared the earlier classes. The census found 376,379,106 legal prefixes. Of these, 49,987,052 belong to 21,367,529 classes with at least two members. The largest class has 30 members.

Count a class with a given third image once for each row it satisfies. The rows overlap. They do not count hidden histories, distinct object identities or frequencies in natural films.

| Condition among members of one such class | CPU count |
| --- | ---: |
| At least one member still fits | 176,429,863 |
| Some fit and some fail | 173,873,907 |
| At least two fit | 3,001,746 |
| Two fitting movies allow different ordered pairs of directions | 774,028 |
| They differ on compulsory, optional or impossible sharing | 213,672 |
| One requires sharing, another forbids it | 23,704 |
| Opposite unique nonzero motions at p | 69,753 |
| Different ordered pairs although both single-site lists agree | 25,034 |

## How the checks work

The GPU forms a three-word record for every X. An index selects candidates. Equality of all words is required before merging. The host then sorts the actual duplicates, putting members in ascending X and classes in order of least X. On the device every last image is considered. The same velocity set must work on the first and last two views, reversing the signs for the backward comparison. This is only a necessary condition. The remaining candidates undergo the full three-view coverage test.

A viable velocity set can use *all* complete paths in that set simultaneously, since visible overlaps are allowed. A pair of different motions is possible in a specified order if the pair occurs in some order and each motion appears on its assigned site's list. The first condition supplies a viable common velocity set. The two site conditions supply those particular paths to the maximal masks for that set. Diagonal pairs are encoded separately. This explains the compact exact comparison in [engine.cu](evidence/engine.cu). The CPU [forward calculation](evidence/forward.cpp) keeps nine explicit rows of ordered pairs. Its shared two-view function limits independence. The [coordinate reference](evidence/coord.py) reconstructs paths independently using sets of coordinates.

The notebook compares each piece with a SHA-256 digest over the ordered memberships of all repeated classes, per-middle counts, size histograms, least event positions and selected complete classes. For singleton classes only their count is checked. The CPU answers are for checking. They contribute no flags to the device counts. The first 146 checks use the coordinate reference. The following three layouts repeat a complete piece before the survey to compare the arithmetic. The external investigator uses the quickest of those layouts for the same exact calculation. No calibration trial adds to the count. A disagreement stops the run.


## Reproduction

From `experiments/video-grid/evidence`, Linux little-endian, Python 3.10+, NumPy for the cell and serial check, C++17 with OpenMP for the full calculation. Keep temporary binaries and the 286 MB membership file outside the repository. The direct CPU sweep can take considerably longer than the forward calculation.

```sh
python3 -ISB gridcheck.py | cmp - gridcheck.json
python3 -ISB check_coord.py | cmp - check_coord.json
python3 -B -m unittest test_ledger
python3 -B serial_test.py 3 85 255

work=$(mktemp -d)
export OMP_NUM_THREADS=3
for name in host forward direct
do
  g++ -std=c++17 -O3 -fopenmp "$name.cpp" -o "$work/$name"
done
"$work/host" prefix 0 16384 "$work/grid.bin"
"$work/forward" "$work/grid.bin" 0 16384 "$work/full.txt" 128
python3 -ISB host_records.py "$work" --forward-only | cmp - fixture.json
python3 -ISB host_records.py "$work" --forward-only --snapshots | cmp - snapshot_checks.json
python3 -B test_return.py "$work"
"$work/direct" "$work/grid.bin" 0 16384 "$work/direct.txt"
python3 -ISB host_records.py "$work" | cmp - fixture.json
```

Run `python3 -ISB build.py` to regenerate the single cell after a source change. `compile_cuda.py` needs the CUDA NVRTC library, with `NVRTC` set to its path if necessary. For example, `python3 -ISB compile_cuda.py sm_75 sm_80 sm_89 sm_90`. Compilation and running these functions as ordinary C++ do not establish GPU execution. The serial check exercises logical thread indexing and memory layout, including reverse insertion order. For the distributed cell the CUDA source compiled for sm_75, sm_80, sm_89 and sm_90. The serial test reproduced the full comparison digests for pieces 0, 3, 85 and 255, including two layouts of piece 0. All 11 journal tests passed. The return test replayed all CPU pieces, stopped at 12, resumed to 256, reopened, and checked a clean run and damaged results. Concurrent device behaviour, performance, the Colab runtime and Drive's mounted filesystem require a real run.
