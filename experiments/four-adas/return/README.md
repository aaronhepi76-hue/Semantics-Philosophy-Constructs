# Checking a saved return and changing one delivery

[Findings](../../../reports/four-adas/what-reached-the-others.md) · [Original protocol](../README.md) · [First plan](../../../agenda/four-adas-return.md) · [Second plan](../../../agenda/four-adas-substitution.md) · [Closure](../../../agenda/four-adas-quiet.md)

Run from this directory using Python 3.11 or later with NumPy. Leave assertions enabled. The full replay also uses a C++17 compiler with OpenMP. These are offline calculations. No GPU, account or access to the writer is required to recreate the CPU studies.

```sh
python3 -B check.py
OMP_NUM_THREADS=4 python3 -B check.py --full
```

The short check replays three examples and checks the published arithmetic and zero-input result. The full check also rebuilds the four arrays of case records, tests the four-member equivalence, reruns the distance and substitution checks and verifies the original-pair comparisons. It uses the CPU rule implementation in [the original kit](../evidence/cpu.cpp) and the separate [scalar reference](../evidence/reference.py). It never runs code from a return.

## What the files mean

- [survey.json](survey.json) stores aggregate comparisons for checkpoints 29 and 35 and the interval after 29 through 35. The later total includes the earlier. Each group gives member count, ordinary **bits** and family. A two-bit store has four values. A four-bit store has sixteen. Here family zero uses position modulo store size on one rule entry. The smaller exact copy is a control. The full version uses site-dependent changes at birth. See [reader instructions](../README.md) for the 620 columns.
- [first.py](first.py) produces [panel.json](panel.json) for keys 1024 through 33791 inclusive. The four arms are the smaller control, the eight-site survey schedule, explicit repetition at eight and the rotation at eight. The last two are local comparisons. The arrays, including four experimental conditions and the four times of recording, are hashed in little-endian unsigned 32-bit order. The original two survey rows are included for comparison. The column ending in all_local tests the stricter local equality across all four lines. It is not the original-pair filter.
- [boundary.py](boundary.py) produces [boundary.json](boundary.json). For each one-sided split check merger in the arrangement without a split. When all four maps have merged the originals must agree. For remaining cases replay the two original histories through 16 or earlier merger. Reverse examples confirmed by all four lines are explicitly replayed, along with 14958. The additional keys in each list have an original-pair merger missed by the four-line condition. All comparisons concern the two settings at all sites.
- [one_contact.py](one_contact.py) produces the [distance record](distance.json). Minus one means different local starts in the original pair at 64. A positive value counts naturally differing deliveries to the first member. All 671 keys satisfy the original four-line condition on the repeated group and split in the moved group.
- [substitute.py](substitute.py) produces the [interventions](contacts.json). The rows for each key start with the **zero-based** time. Each row then contains four entries for P and four for Q. They give a change of act under a free replacement, a change under fixed later inputs, the first further altered receipt and whether its selected sender emitted a different pulse relative to the original host at that same position. A missing further receipt and its flag are both −1. The free stepper computes the whole group again. It also replays its delivered sequence through the scalar reference. No pulse is replaced except the one under test in the free calculation. The original delivered sequences in these paired histories can differ at many positions.
- [quiet.py](quiet.py) produces [quiet.json](quiet.json). Steps are one-based. The zero-input rows list old store, outside bit, new store, connection flip and response flip. A state triple gives the store, connection bit and response bit. A group has three strings, one for each quantity. The first position is member one. Time t is the first boundary at or after step 17 meeting the sufficient condition. The enumeration checks all high sets and all selectors for ring sizes four through eight.

## Archive check

With the corresponding **local copies** of two complete returns, the header and the archive beside the later one, use

```sh
python3 -B survey.py /path/to/return29.json /path/to/return35.json
```

This uses the kit's pinned reader and checks coverage and sums from each block through the later head. It also checks the first complete four- and eight-member rows at checkpoints 2 and 4 and recomputes the 16 first-example labels at the later head. These checks are specific to the original seed and initial save schedule. The files from the running folder and its identifiers remain private. Without those files the arithmetic and CPU study can be checked, but the original return cannot be authenticated independently from the public records. A saved return cannot rule out a competing copy elsewhere.

The same comparison between 35 and 41 is saved in [survey-next.json](survey-next.json). Each interval contains 1,179,648 cases per configuration. Within a row the keys match. At the cutoffs the regular schedule is ten groups into a round, so the sixteen-state comparison begins 32,768 keys earlier than the four-state comparison. Run [arithmetic.py](arithmetic.py) for an offline standard-library check. Its expected final line is “Both intervals, placement panel, receipt distances and substitution counts agree.”

The extra field elsewhere in [quiet.json](quiet.json) lists step, recipient, original and modified sender, original and modified pulse. Changed inheritance lists setting, member, original bit and modified bit. The additional P comparison uses the same history except for changing the **last outside mark** to one in both versions. The receipt at step 17 is still the only investigator substitution in the changed version.

To rebuild the [offline reader](../../../reports/four-adas/One-pulse.html) from the local report and scalar traces, use `python3 -B reader.py > ../../../reports/four-adas/One-pulse.html`. It displays the ordinary store after a step. Other settings can also differ.
