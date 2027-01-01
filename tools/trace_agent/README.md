# Give Trace and a working memory to another GPT agent

This is the 1 January edition of the finite comparison tool for another agent with a file workspace. It includes a command line, linked memory and the paper packaged with the original release on [what Ada registered](../../reports/using-a-repeat/README.md). The agent can examine a proposed distinction, find a pair of records that defeats it, derive a procedure on a small supplied table and save which conclusions use the result. It cannot infer the assumptions, check a prose argument by reading it, or establish what an earlier machine actually did from a fit alone.

The [published ZIP](releases/2027-01-01/Trace-for-GPT.zip) preserves the 125-study index built at 6d8b2df. Rebuilding from a later checkout uses its current public index. The later [activity inquiry](../../reports/which-activity/README.md) is available separately. A reference in the index does not put the referenced paper in the ZIP.

## How to build and verify one handover

From the repository root, use a fresh output path. These commands check the input edition and report, build one ZIP and test the two implementations.

~~~sh
python3 -ISB tools/ada_trace/build.py --check
python3 -ISB tools/read_repeat.py --check
python3 -ISB tools/trace_agent/pack.py --output /tmp/Trace-for-GPT.zip
python3 -ISB tools/trace_agent/pack.py --check /tmp/Trace-for-GPT.zip
python3 -ISB tools/trace_agent/test_pack.py
~~~

The first two checks use the project environment with Pandoc. The ZIP builder itself uses Python's standard library. The last test requires Python 3.10+ and Node 18+. It constructs its own archive and checks it in a temporary directory. It does not execute files from a submitted archive. It checks fresh memory, saved comparisons, flags after an altered result, dependency review, stale edits, reopening the other runtime's files, examples and handover links. It never runs Ada.

## What the receiving agent needs

Give it the one ZIP. Ask it to open HANDOVER.md first, run its self-test and inspect memory/Ada-comparisons.json for the Ada inquiry. That project has 21 entries and 11 checks. The earlier memory/Ada.json covers the first ten entries and is preserved for the editing example. For an unrelated investigation use a new project. Ask for the latest saved JSON back. Nothing synchronises between separate conversations automatically.

- Node 18+ runs the original engine, archive examples and 68 bundled checks. The command line runs offline. It has no link back to this checkout.
- Python 3.10+ runs the portable comparisons, worksheets and linked memory without Node or third-party packages. For archive-only operations use Node.
- The kit contains the exercise inputs and the project paper. It excludes the private notebooks, the live repository journal and other people's workspaces. Automatic review reaches only the dependencies entered. A contradiction in an investigator's table remains distinct from a machine criticising an explanation.

## How the versions stay separate

The program under [ada_trace](../ada_trace/README.md) supplies the Node rules and current public index. Packaging removes the checkout-specific startup check from its command line and exposes the review module's existing dependency function to the portable journal. The tool reports its rules and edition identifiers with `version`. A change in the rules requires review of the Python implementation and saved files before release. Updating just the index is a separate operation.

The kit directory contains packaging inputs. The Markdown templates become ordinary agent instructions in the archive. The study text comes from the current offline edition. The latest memory contains earlier events in order. The earlier example is derived from its first eleven events to preserve the exact version used by the correction example. Do not run a partially assembled directory as a release.
