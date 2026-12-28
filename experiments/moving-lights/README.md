# What can perception pass on?

[All studies](../README.md) · [Paper](evidence/What-reaches-an-explainer.pdf) · [Text](evidence/What-reaches-an-explainer.txt) · [How the checks differ](evidence/Read-me.txt)

**Can we recover what Ada kept from what she last reported?** Look at rows 3 and 22 of the [original movements](evidence/records/motion.jsonl.gz). The reports match. The examiner can reconstruct four possible paths in one case and two in the other. Counting paths, reading a report and inspecting the state are three different operations.

- The designer supplied two sets of brightness sums, movement limits, rules of continuation and a way of recording visits. The [receiver](evidence/receiver/circle.py) received neither names nor true paths.
- As the displays arrived, the receiver continued possible histories and made comparisons. The [direct check](evidence/check_receiver.txt) reproduced each last report and state from the displays alone.
- The investigator regrouped the [6,441 sequences](evidence/read_records.txt). Of 308 last reports, 244 occur with several final states. Of 1,230 final states, 518 occur with several last reports. These are counts in this collection. The pairing of a particular report with a particular past may already have been lost.

The five receiver files and four movement records come from [What got stronger?](../what-changed/README.md). This is a reanalysis with two additional boundary tests. The [follow-up](../second-use/README.md) adds a way of keeping two marks attached.

From the repository root run `python3 -ISB tools/replay.py moving-lights`. The original plans are in [the parent study](../what-changed/evidence/). The later selection of examples is described in the reading guide.
