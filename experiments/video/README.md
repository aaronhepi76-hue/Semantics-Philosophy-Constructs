# Boundaries and the direction of a contribution

30 December 2026 · [Report](../../reports/video/README.md) · [Interactive films](../../reports/video/Watch.html) · [Argument](../../papers/what-must-travel-with-a-moving-light.md) · [Larger CPU and Colab comparison](../video-grid/README.md)

## How to reproduce the small studies

Use the repository root with Python 3.11 or later and assertions enabled.

```sh
python3 -ISB tools/replay.py video video-grid
```

The first job reproduces each small record byte for byte. The second reconstructs the Colab source and tests the coordinate reference and first examples. It does not launch an external service or repeat the full four-by-four census. [Full local reproduction and saved-state checks](../video-grid/README.md)

## Which conclusion is in which record?

| Record and program | Earlier ground and possible failure | Result and its limits |
| --- | --- | --- |
| [Three bands](evidence/bands.json) · [source](evidence/bands.py) | [A division made before use](../../agenda/video/bands.md). A later identical pair of images could ignore the earlier cut. | 65,536 row pairs, 266,304 representative combinations of shift sets through three transitions, 14,227 feasible. All 582,144 routed site records checked. A retained division changes both sources in 16 of 32 exchanges. A rival ignores it. The combinations represent shift sets, not all possible films. |
| [Moving lights](evidence/paths.json) · [source](evidence/paths.py) | [Cover rule](../../agenda/video/paths.md) and [separating cases](../../agenda/video/discrimination.md). Independent assignments could refute permissions. | Every three-frame binary movie on 2×2 and 3×1, 269 legal among 4,608. Tests include 68 missing-site cases, four equally bright endings and 34 stripe settings. A common movement is possible with either stripe arrangement. It becomes compulsory with the steady light in the specified cases. |
| [Literal assignments](evidence/literal.json) · [source](evidence/literal.py) | [Earlier memory](../../agenda/video/retention.md) and [hand objection](../../agenda/video/retention-review.md). Can the same proposed state demand different outputs on the same legal continuation? | Two proposed summaries fail. At X=a2af versus a8af, M=555f, Y=8aaf even both final lists agree and joint permissions differ. A smaller case appears in the [grid census](../video-grid/evidence/gridcheck.json). |
| [Fourth sample](evidence/contact.json) · [source](evidence/contact.py) | [An actual use](../../agenda/video/one-more-square.md) and [review](../../agenda/video/square-review.md). Try removing a row under darkness. | At M=005f, Y=208f, 22 assignments among 26,181 fit those two images. Exactly 12 possible X. Simple row deletion fails on 02af and 08af. A symmetry handles darkness here. Across 128 placements and orientations, 1,024 exchange trials change and restore the mark. The one-bit rival also works. |
| [Failure of the whole pair table](evidence/dark.json) · [source](evidence/dark.py) | [New common images](../../agenda/video/square-review.md). Seek a stronger separation. | Among 8,685 assignments, 18 fit M=0b03 and Y=a0f0. At (0,2) dark, 3020 allows up, 7020 permits up and down. Same positive pairs, different effects. The search stopped on a witness. |
| [One contact at any site](evidence/distribution.json) · [source](evidence/distribution.py) | [Preparatory record](../../agenda/video/waiting-for-one-sample.md). Any wrong mark direction, legal state or conflict refutes the case calculation. | For ten specified M, all 139,196 legal triples and all 33 conditions each, including silence, checked for all 16 mark sites. 1,953,595 of 4,593,468 conditions conflict. The record distinguishes this from a feasible case with no path at a requested site. Additional placements cover 704 distinct films. |
| [Actual neighbour delivery](evidence/neighbor.json) · [source](evidence/neighbor.py) | [Which links and when](../../agenda/video/contact-tests.md). Could a mark or difference arrive early? Could an earlier exchange leave the route unaffected? | Four rounds are necessary in the axial example and suffice. Two with diagonal links after preparation. The receiver exchanges supplier flags, a forced landing and a control. An alternative case can mask an effect. A mark of value zero has its own enable signal. A single earlier bit works on just the named starts with suitable decoding. |
| [Two losses](evidence/orbit.json) · [source](evidence/orbit.py) | [Cycle argument and both hand examples](../../agenda/video/two-dark-sites.md). Are all one-contact responses enough? | For cycles of length two and four, 42,656 three-view cases with reports agree with literal assignments. 81 disagreements with independent single tests. Four complete films tested under all 529 distinct blank, single, contradictory and two-site reports. Incomplete views and a third velocity yield limits. |
| [Cross-check](evidence/joint_check.json) · [source](evidence/joint_check.py) | [Common inputs and restrictions](../../agenda/video/which-next-contact.md). Test actual individual outputs against a different construction. | Compare the explicit network with all 627 assignment-based one-contact answers for the two named pairs of later views. Two marks and two graphs give 2,508 deliveries. Separately use the network's prepared records to compute two-contact answers and check every output on the four films. The extra operation has no timed delivery claim. |
| [Which assumption matters](evidence/permissions.json) · [source](evidence/permissions.py) | Review of the fourth sample. Does raising the velocity limit while holding all pictures fixed change the source, the neighbour, or both? | The first picture excludes down-left at p. A third velocity admits alternative motions at q with all five views unchanged. Provisional landing masks can also hide a case that failed earlier. |

## Reading the records

In the binary four-by-four case, number cells from 0 to 15 starting at top left, moving right before down. A 1 at bit 4y+x lights column x of row y. X, M, Y are times 0, 1 and 2. A further contact is at time 3. Except in the separate stripe and early direction checks, a mark at q in M is followed to time 4. The mark is a signal supplied independently of brightness. All grids close across their edges. The three-band program uses views 1, 2, 3, 4 and positive intensities from 1 through 3.

| Velocity ID | Left | No horizontal motion | Right |
| --- | --- | --- | --- |
| Up | 0 | 1 | 2 |
| No vertical motion | 3 | 4 | 5 |
| Down | 6 | 7 | 8 |

In the two sample records the local abbreviations N and W name the two upward diagonals. U is straight up. Use the coordinate legends in the files. The diagrams use full names. The larger scan lists exact nonempty velocity choices. The later per-case calculations allow either velocity of a pair to be unused. Combining all viable cases gives the same permissions, while counting them would have a different meaning.

The hypotheses about images and the links implementing the later route were supplied. The practical difference is which earlier contacts set up which subsequent transmissions. The meaning attributed to those transmissions and these counts belong to the investigators.
