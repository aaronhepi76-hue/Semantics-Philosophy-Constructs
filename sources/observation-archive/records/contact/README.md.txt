# Before an observation

**What could register a flash?** The simplest example needs two parts. One is active when its input is at least five. The other checks once every four steps. Given 9, 1, 1, 1 the first responds and the second sees a zero. Four ones would have given the second that same zero. Only the investigator receives the whole table.

This is a small simulation of a possible sense for Ada, built separately from the earlier machines. The original work is intact. The later reasoning experiments are set aside.

## Where to start

- **reader/Before-an-observation.pdf** illustrates the example on the first page. The following pages examine what can last, which reports can be combined, and what an earlier button experiment already assumed.
- **records/first.json** contains the values. Under `cuts` compare `instant`, `fade`, `hold`, `blank`, `cut` and `injected`. The quick response is a sequence of internal states visible to us. A delayed contact of "0" means a low reading. An empty string means no reading arrived.
- **lab/sense.py** defines each receiver. **lab/encounters.py** supplies the signals and records the responses. I chose the numbers, paths, timing and alternatives. The receivers changed state. Calling the changes a flash or a missed opportunity is our interpretation. The example leaves open what would make a distinction matter to Ada.
- **EVIDENCE.md** identifies older records, new comparisons and limits. The two archive indexes identify 69 sources. They contain 54 local copies and 15 references. Archived programs are treated as text. The numbered plans retain their original numbering, conjectures and a correction. Some mention possible later studies.

## Check the evidence

From this folder, using Python 3.10 or later, run `python3 -ISB check.py`. This verifies the files, reads the archive and checks the recorded results by calculation. It needs no installation or network. To also reconstruct the seven evidence files in a temporary directory and compare them, use `python3 -ISB check.py --reproduce`. Neither command runs the earlier programs.

The PDF is included. Rebuilding it with `python3 -B reader/paper.py ../copy.pdf` separately requires ReportLab and the Linux font paths in the script.
