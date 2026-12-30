# When does one distant sample decide a direction?

30 December 2026 · [Short account](../../reports/field-of-view/README.md) · [Interactive comparison](../../reports/field-of-view/Which-way.html) · [Size and distance proofs](../../papers/how-much-of-the-picture.md) · [Replay manifest](SHA256SUMS)

An ordinary camera measures two pictures. Up to k movements, including rest, may occur across the whole film. The same site can house several contributions. An outside source is unmeasured. No labels of actual paths, successful comparisons or hidden speeds enter the receiver. The [domain](../../agenda/field-of-view/scope.md) is narrower than arbitrary vision. Allowing every displacement releases the long-distance constraint. A physically impossible film is a separate outcome.

## What was fixed first

The [initial claims](../../agenda/field-of-view/theory.md), [classification tests](../../agenda/field-of-view/classification.md) and [two operations](../../agenda/field-of-view/direction.md) preceded the size trials, with the endpoint and control corrections at `021ef9e`. The initial interior bound left k=5 through 8 open. Boolean search and an independent search over partially specified films suggested the exact frontier. The simplified full-field witnesses, geometric proof of the exception and checks of the resulting table follow those searches. They are not predictions of the initial theory.

The [extension to every movement limit and arbitrary distance](../../agenda/field-of-view/distance.md) was proposed after the size work. The k=2 pair had already been constructed. The strict tests of that extension follow `54be713`. The smallest width inside one restricted row family in the physical calculation is an additional search result.

## What ran

From the root use `python3 -ISB tools/replay.py field-of-view`. Six outputs are reproduced byte for byte with the standard library. No GPU is needed.

| Comparison | What could refute it and what happened |
|---|---|
| [Two actual uses](evidence/uses.py) · [receiver](evidence/receiver.py) · [results](evidence/uses.json) | The distant update must leave the two local ports unchanged and change the common set of allowed movements. Swapping it after the update and before the payload reversed both effects. Each local interruption reversed one effect. Restoration and the rival with an unread display behaved differently from the full swap. All 128 combinations of two earlier values, the fresh value and the two films were tested with values 0 through 3. The four controls vary the possible outputs separately. A check over 512 partial 2×2 cases and their 1,024 completions includes two conflicts. |
| [Independent physical reconstruction](evidence/direct.py) · [results](evidence/direct.json) | Branch on a path covering a still unserved light. Compare small cases with explicit subsets, including empty and unmeasured ones. The ordinary examples have one or two sets of visible paths. The common crop admits four, the withheld later 4 admits three. There were 1,008 transformed comparisons including exchanges of time order. Among 341 pairs with fixed lit sites 1 and 2, dark ends and dark outer rows, a one-contact switch of the specified kind first occurred at width eight. This restricted search supplies no general minimum width. |
| [Distances](evidence/distance.py) · [results](evidence/distance.json) | An extra route at old 1 or a second supplier at new 2 on either full film defeats the construction. Checked r=4,5,11,37 in all eight orientations at k=1 through 8. Compare the common crop, the withheld contact, the tighter limit when possible, an extra velocity and all nine. Also checked 1,957 ordered selections of zero through six additional nonhorizontal motions at r=4. These checks overlap. They do not prove arbitrary distance. |
| [All small movies](evidence/enumerate_films.py) · [results](evidence/enumerate_films.json) | Count each ordered input pair once per allowance, and separately count eligible assignments of at most one path per earlier site. Every input through one row of length six and on 2×2 and 2×3 was checked at every k. On 2×3 at k=2 there were 4,096 possible pairs, 145 with single failures and 3,533 with some family failure including singles. At k=3 on a particular 3×2 movie every one of 40 singles and 666 eligible pairs fits but a triple fails. |
| [Witnesses and the geometric exception](evidence/certificates.py) · [results](evidence/certificates.json) | Check the named coverings and the impossibility of rest for every row in the proof. Independently enumerate partitions in which every interior light in one exposure has just one neighbouring target. On 3×10, 18 of 135 such assignments force all eight distinct velocities. On 4×6 none of 33 does. These are restricted tilings. The proof establishes why they suffice. |
| [Reader cases](evidence/reader.py) · [results](evidence/reader.json) | Backtracking supplies all relevant possible and required routes in each of 32 scenes. With Chromium and Python Playwright, `python3 -B tools/check_which_way.py` separately exercises the [browser calculation](../../reports/field-of-view/Which-way.html) for both orders of the values at four widths. The ordinary replay cannot establish what the browser drew. |

Coordinates in the table of certificates use column then row. The Python receiver, physical examiner and browser control records use row then column for a point. Displayed route examples reduce a middle-row point to its column. A required edge is one used in every history. An open edge appears in some history. For any one allowed set of movements, removing a given open edge blocks all realisations using that set precisely if it was a light's only support. Intersect those necessities over surviving sets. This computation is used to check the device. Only the open paths drive its two value operations.

## Independent finite exclusions

These optional local checks use C++17 with GCC or Clang and the Z3 command-line program. The [proof](../../papers/how-much-of-the-picture.md) does not rely on those programs.

```sh
cd experiments/field-of-view/evidence
g++ -std=c++17 -O3 examiner.cpp -o /tmp/ada-field-check
python3 -ISB repeat_frontier.py --partial /tmp/ada-field-check --logical z3
```

Either option works on its own. [Runner](evidence/repeat_frontier.py) · [Partial pictures](evidence/examiner.cpp) · [Seventeen cases](evidence/frontier.txt) · [Boolean clauses](evidence/cover_cnf.py)

For candidate v, choose an actual allowed k-set H excluding v. For every k-set J containing v, some measured light must have all its J destinations in the other picture dark and in bounds. This applies in both directions of time. The partial search fixes a light, those dark positions and one H-path to support the light. Every specified light retains support as the search adds nonconflicting requirements. If any supporting movement goes out of view it suffices to use one such exit, since it adds no in-field requirement. After all J fail, take the union of all H-paths avoiding the specified darkness. It simultaneously maximises both sets of lights without reviving a J. Test for an earlier lit mark with its endpoint also present or outside **in that same completion**. This avoids appending an unsupported bright endpoint. The search checks all candidates and H before reporting an exclusion.

The C++ reproduction checks the recorded boundaries and 600 oriented sizes with both sides at most ten, shorter side at most five and k=1 through 8. A separate path construction checks each positive witness. The Boolean version uses variables for both fields, the velocities and witnesses. For each of the 17 boundaries it checks all nine possible candidate velocities and verifies each returned positive assignment against its clauses. The two methods agreed with the paper. Breadth of checking supplies no replacement for the quantified argument.
