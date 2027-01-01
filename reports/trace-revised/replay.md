# Repeating the checks

1 January 2027 · [Read the argument](README.md) · [Reader guide](../../tools/ada_trace/README.md)

Use the project root. The reader needs no network and does not run Ada. The command line below uses Python 3, Node.js and, for rendering the reports, Pandoc 3.1.11.1. The optional screen checks also use Python Playwright and Chromium. The ordinary project status and command line check named claims and can add a warning to the local project journal. Use a clean copy to repeat checks without touching working files.

## An original question, two previous editions

The old challenge ran on `75d2e59`. Follow [the original replay instructions](../breaking-trace/replay.md) with that exact copy for the original failures. The first public repairs are in `0bab416`. Do not test those original expectations against a changed reader. The saved questions, original checks and their results have been kept.

```sh
python3 -ISB tools/ada_trace/build.py --check
node tools/ada_trace/check_recalculate.js
node tools/ada_trace/cli.js --recalculate reports/breaking-trace/questions/arrival-2.json
```

Ordinary Open accepts a question under the rules which created it. The new reader offers a separate recalculation for the two recognised prior versions. It checks the source, question structure and permitted controls. The output names the old and new rules. Saving a recalculated question gives a current copy. Keep the earlier file for the historical reading.

The 24 saved questions are from the first version. For the second the check constructs equivalent packets with its rule identifier, after checking source identities. These are not a second set of independent historical records. A table provided by the investigator is itself the source. This check cannot authenticate how its contents were obtained.

## Missing information and memory

```sh
node tools/ada_trace/check_equalities.js
node tools/ada_trace/check_orders.js
node tools/ada_trace/cli.js --starts 3 2 1 0
node tools/ada_trace/cli.js --starts 3 2 1 0 --stages
python3 -ISB tools/ada_trace/check_coverage.py
node tools/ada_trace/cli.js --writes 0101 -000
python3 -ISB tools/ada_trace/check_writes.py
```

For a table of your own, use a heading, rows and an optional set of finite ranges after an empty line. Save these lines in a plain text file.

```text
Row|Input|Reply
A|?a|?x
B|?b|?y
C|?x|0
D|?y|1

?a|0|1
?b|0|1
?x|0|1
?y|0|1
```

Use one separator for both the table and ranges. With tabs, a bar inside a value is a literal. With bars as separators, tabs are refused.

Use `node tools/ada_trace/cli.js --blanks FILE '?a' '?b'` with the file's path in place of FILE. The expected numbers are 2 working assignments out of 16, with one ordered starting pair. Add 2 to each range to obtain 10 of 81 assignments with five ordered starting pairs. If you omit the ranges, a contradiction from identifying the two starts still follows but existence is unresolved under unknown domains. With all ranges omitted, `--unrestricted` in place of `--blanks` explicitly allows as many new names as needed. Do not treat unknown hardware as providing such names.

- The equality check tries 4,096 labelled three-row tables with a single input and 25 choices of restrictions per table, including choices on unused names. These 102,400 comparisons contain repeated effective problems. The equality argument rejects 29,220. Enumeration finds another 960 impossibilities. Of these, 900 have both ranges supplied, out of 65,536 such comparisons. The remaining 60 omit a range for a name absent from the rows. Every blank actually present in these 960 comparisons has a finite range. The two techniques serve different purposes. A separate mixed-range example exercises finite cases when other ranges are unknown. The same check covers 5,404 questions about whether two blanks can agree and a further 10,808 comparisons with only one range supplied. It tests both orders. In the display, repeated spaces within a value use the visible escape `\u0020` for each space. Downloads retain the actual strings.
- The order check enumerates all functions on 2 to 7 symbols and compares the two-step counts and the possible pairs through 24 steps. It checks 36 settings of the ordinary worksheet and the 32 patterns of three binary deliveries with two registration permissions. [The proof](../../papers/which-order-survives.md) supplies the general conclusion.
- The memory check groups early histories by their exact replies to common continuations. It also groups them by the proposed descriptions. It tests each direction of the claimed agreement. Its 579 partition comparisons include early cuts, different stopping conditions and suppressed registrations. Counts of comparisons include repetitions across lengths. The separate recorder supplied with the comparison result is checked against 10,922 delivery and permission sequences of lengths one to seven. [Precise cases and limits](../../tools/ada_trace/check_coverage.py)
- For the repeated write, one digit gives each delivered symbol and one digit or a dash gives each resulting content. The dash is reserved for empty. The reader takes up to 256 positions, using digits 0 through 9. For deliveries 0101 and contents -000 it returns one certain write at position 2 and one optional write at position 4. Either can be the last. The independent check groups 196,073 combinations of delivery string and write positions into 150,755 distinct records. It uses every length through 10, 7 and 6 with two, three and four values respectively. It checks both ways of identifying the final write, the maximum for each length, the timing of a substitution and specific archived values. The general proof is in [When another write leaves the value unchanged](../../papers/when-writing-changes-nothing.md).

The separate reader test compares 55,986 proposed binary records, lengths one through six, against all permitted sets of writes. It accepts 626 and rejects the rest. The larger calculation above starts from actual permitted assignments. These counts have different denominators.

## Evidence, project memory and presentation

```sh
node tools/ada_trace/checks.js
node tools/ada_trace/check_readings.js
python3 -ISB tools/ada_trace/check_sources.py -v
python3 -ISB tools/test_trace_memory.py
python3 -ISB tools/test_memory.py
python3 -ISB tools/memory.py check
python3 -ISB tools/memory.py trace scan
python3 -ISB tools/ada_trace/book.py --check
python3 -ISB tools/read_registration.py --check
python3 -B tools/ada_trace/check_revision_reader.py
python3 -B tools/ada_trace/check_reader.py
python3 -B tools/ada_trace/check_book.py
```

The source checks alter copies only. One variant compares each interruption against the wrong order's result. The report of the fifth reply should then disagree with the actual sequences. The check follows this through to the two dependent uses and the combined comparison. The earlier independent comparison must stay clear. Removing a record, leaving an empty order or supplying unrecognised instructions cannot be counted as agreement. A change only to the sixth reply leaves this specific fifth-reply comparison alone. Swapping the two retained orders leaves both within-row checks intact but defeats their link to the other continuation. The reader checks the two expected lists, the named comparison, the later terms and the column order. This guards the displayed correspondence. It cannot independently certify how those records were produced.

The switch reader recognises complete specified phrases, including two different phrasings of the same requirement. A familiar fragment followed by a qualification is refused. This is deliberately restricted translation. No test claims general understanding of prose.

There are 68 recorded checks on the existing edition, including the new direct comparison. A clean scan covers only the claims explicitly registered. It does not certify every conclusion in these papers. The browser can export a notice, but cannot write back to the repository. The project verifies the current evidence and keeps an existing warning open even after the evidence is restored, pending a recorded review.

After intentional edits, build the reader with `python3 -ISB tools/ada_trace/build.py --write`, then its volume with `python3 -ISB tools/ada_trace/book.py --write`. Render the current paper with `python3 -ISB tools/read_registration.py`. Review the sources and project memory before relying on a rebuilt copy.
