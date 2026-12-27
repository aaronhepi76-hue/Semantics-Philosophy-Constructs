# Semantics, philosophy and constructs

Research in Computational Semantics and Fable Inquiry. The question here is how sensing, observing and perceiving can contribute to one another.

## What got stronger?

[Read the illustrated study](what-changed/What-changed.pdf) · [Plain text](what-changed/What-changed.txt) · [Working note](what-changed/Working-note.txt)

Imagine two things moving around a circle. On the final look, the strength at the top is 2. Is that stronger or weaker than usual **for the thing now there**?

In one history the thing now at the top previously gave 1, 2 and 2. In the other it gave 3, 2 and 2. So the final 2 is above one earlier average and below the other. Pages 5 to 7 show how the receiver came to use a different past in each case.

- **What the designer supplied.** Two views, a limit on movement, a rule for continuing each individual and a way of comparing strengths. The receiver got no names or marked routes.
- **What happened during the runs.** An earlier observation of position affected which history entered a later comparison. When the intervening history was held fixed, changing that earlier observation ceased to change the comparison.
- **What we infer.** Following an individual can supply the subject of a further observation. Calling that contribution perception is a proposal. The experiment leaves open how Ada could acquire the rule for following something, or know when it fails.

The [selected readings](what-changed/evidence/Readings.txt) show the individual cases. The [evidence guide](what-changed/evidence/Read-me.txt) connects each [plan](what-changed/evidence/plans/) to the [records](what-changed/evidence/records/), including corrections and cases in which the readings left more than one possibility open.

## Reproduce the experiments

From the root of this repository, run the following with Python 3.10 or later.

```sh
python3 -ISB what-changed/evidence/verify.py
```

The check uses the Python standard library and runs offline. It verifies the [file checksums](what-changed/SHA256SUMS), repeats the trials, and compares their results with the saved records. The original records stay in place.

## Scope and provenance

This is an LLM-assisted research study dated 27 December 2026. It draws on [Computational Semantics at the revision used in the study](https://github.com/aaronhepi76-hue/Computational-Semantics/tree/1fe1c1452b334591dbfba8f62c6268b98324b0fc). The two toy worlds and the earlier Ada contact procedure are distinguished in the working note.

This public edition omits private notebooks and personal quotations. All experimental plans, procedures and result files are preserved. The script that prints selected examples trims spaces at the ends of four table rows.
