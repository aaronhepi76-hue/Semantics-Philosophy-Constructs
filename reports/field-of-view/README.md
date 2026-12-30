# Which way did the light go?

30 December 2026 · [Change one reading](Which-way.html) · [Plain text](Which-way.txt) · [Proofs](../../papers/how-much-of-the-picture.md) · [Independent checks](../../experiments/field-of-view/README.md)

**Two neighbouring squares stay bright. In one film their lights must exchange places. In a second film a light at the first square must stay there.** The two films differ in one reading elsewhere. Ada can use this difference to change which earlier value enters a subsequent comparison.

That consequence depends on what we allow the world to do. The previous [six-square comparison](../camera-edges/README.md) ruled out staying while leaving open where a light went. Here we wanted a definite direction and a use for it.

## 1. What makes the difference?

Read across the middle row. The rows above and below it are dark throughout. The dots are measured darkness. A circle means at least one light.

```text
Column      0 1 2 3 4 5 6 7
Earlier     · ● ● · ● · ● ·
Later A     · ● ● · · ● · ·
Later B     · ● ● · ● ● · ·
```

Our rules allow one step in any of eight directions or rest. Each light has to continue somewhere. The camera has edges, so a light can leave and another can enter. Several lights may occupy one square. **Across one film there are at most two different movements, counting rest if it occurs.** No square reports its direction.

1. In both films every light in 6 has to go left to 5.
2. In A, a light in 4 must go right to 5. The two allowed movements are now left and right. Earlier 1 cannot go left because 0 is dark. It must go right to 2. Earlier 2 must go left to 1.
3. In B, the later 4 can come only from the earlier 4. Left and rest are now the two movements. Earlier 1 can only stay. Later 2 can come only from earlier 2.
4. In B one light from 2 must stay, but another from 2 could also travel left. A required path need not be the only available path from that square.

There is no change of brightness at either place that matters to the comparison. If the camera shows only 0 through 3, both staying and the exchange are possible. If it shows the whole field but withholds the later reading at 4, both are still possible. Yet these two states of information differ. On the crop, rest and right can both occur together, for example by adding a path from 1 to 2 to two stationary lights. With 6 visible and just the later 4 missing, left is obligatory and this combination no longer fits.

Now let the film use a third movement. The two alternatives for earlier 1 return in both films. The difference in the distant reading is still there. What it can settle about 1 has changed.

## 2. What actually changed inside the receiver?

We gave the receiver a way to keep the possible movements at each bright square, and to keep only those sets of movements that could serve every measured light. Initially two combinations remain. After the delayed reading it retains just one. The measurements near 1 and 2 and their local lists have not changed.

Two parts of the receiver consult that same result. One sends a newly supplied value at earlier 1 to every place it can reach. The other lets values from each possible earlier source enter a comparison at later 2. It keeps separate outputs for separate possible sources. It cannot assume that all possible paths occur together.

Only **after** the direction calculation, give earlier 1 the value 1, earlier 2 the value 3 and later 2 the fresh value 2. These are separate signals. They tell the receiver nothing about the motions.

| Film | Where the signal from 1 goes | What reaches the comparison at 2 |
|---|---|---|
| A | 2 | 1 to 2, an increase |
| B | 1 | 3 to 2, a decrease |

Exchange the two stored movement results, leaving the local lists fixed. Both effects reverse. Change just one connection carrying that result and just its operation changes. Restore the original and the effects return. Swap the two earlier values and the increases and decreases reverse. Equal values yield no change in value despite the different routes.

We also built a second device. It retains both pictures and calculates the two operations afresh when the values arrive. It can display the same movement result. Changing that display does nothing to either operation. Ordinary answers alone cannot tell us which construction we have. The exchange tests the specified wiring. It can make the control disagree with its own film. In the revised check both exchanged copies are formed before introducing any values. The value at 3 is present on every one of the four controls below, even when the earlier 3 is dark.

## 3. Did we count one operation twice?

For A and B a yes-or-no switch for the path from 1 to 2 could imitate both effects. We therefore changed A in two further ways, separately and together. The two movements remain left and right.

| Additional lights | Possible destinations from 1 | Possible sources for 2 | Must 1 supply 2? |
|---|---|---|---|
| None | 2 | 1 | Yes |
| Earlier 3 | 2 | 1, 3 | Yes |
| Later 0 | 0, 2 | 1 | Yes |
| Both | 0, 2 | 1, 3 | No |

When earlier 3 is lit it must supply 2. When later 0 is lit it can be reached from 1 or supplied by an entry from outside. Only together do these changes let 1 cease supplying 2. A possibility has become optional even though it is still open. The two local lists now do different work. The tested circuit actually reads the shared result in each branch. Both operations only use the collection of **individually** available movements. Neither consults which movements can occur together or which paths are compulsory. For these four cases and the starting pair, a single switch between two sets of movements combined with the local lists would still suffice. The four controls do not refute that rival.

We checked a simpler rival as well. Two equally wide films both show the later 4 bright. In one, an earlier 5 can now supply 4 and a farther 9 must move right to 10. The old 6 still has to go left. The mark at 1 goes right despite 4 being bright. Reading just 4 cannot explain all of these answers.

## 4. How general is it?

**Distance.** Under any fixed allowance from one through eight different movements, a single sample can be arbitrarily far away and still force the two different unique outcomes. For two movements simply put the group 4, 5, 6 farther along with darkness between. The [proof](../../papers/how-much-of-the-picture.md) constructs the other cases. At all nine, on any possible film, one can add any path whose endpoints fit. A distant reading can still make the entire record impossible. That is a different failure.

**Shape.** Two cameras can have the same number of interior positions yet differ in what can happen. With eight movements allowed, consider this film. The first picture is completely lit. The second has only four lights.

```text
              0 1 2 3 4 5 6 7 8 9
Top           · · · ● · · · · · ·
Middle        ● · · · · · · · · ●
Bottom        · · · · · · ● · · ·
```

Follow the eight earlier interior positions. The first can only go left, the next three up to the same target, the next three down to another, and the last right. These are eight different movements. None is rest. Even where a light remains visible, the original light must have left. On a 4×6 camera there are also eight interior positions. Yet **no possible pair of pictures** there can exclude even one movement that passes the endpoint check under this allowance. Trying to force all eight other movements necessarily repeats one. The geometric argument gives the complete answer for all rectangular sizes and every allowance under the law.

**Combinations.** With three movements allowed take two columns of three squares. Start fully lit. Keep only the right column bright. Every individual movement consistent with its endpoints works. So does every eligible pair from different earlier sites. Ask whether the right-hand lights at the top, middle and bottom could all go to the middle of their column. That would use down, rest and up. The old middle left has nowhere to go with those three. Accepting a group whenever every pair works therefore fails. The example alone does not settle what another calculation could reconstruct from the entire collection of pair records. A subsequent review found a stronger counterexample on one row of six. When the only earlier sources recorded are visible ones, an extra light supplied from outside can be invisible to the entire list of singles and pairs. The [next question](../../agenda/field-of-view/catalogue-question.md) gives the two films.

## 5. How much of video understanding is that?

The useful content here is relational. A later input can be compared with different earlier inputs because of a movement constraint. First deciding who owns every brightness reading is unnecessary for this particular operation. Even finding a unique source square does not settle which individual in it continued.

**We supplied** the camera, the order and addresses of observations, the movement law, the common allowance, the calculation and the uses. The allowance makes distant information relevant. The camera does not report that allowance.

**The receiver formed** the surviving movement cases before the extra values arrived. Two separate connections used the result. It retained the positions of the visible lights. There is no minimal memory claim.

**We inferred** how the result varies across sizes, how far an influence could reach, and what the internal exchanges distinguish. The mathematical proof and the search for exceptions were ours. The [earlier changing network](../coexisting-uses/pictures.md) has not thereby been shown to perform this operation.

The next distinction for vision is between a relation that our movement law makes available and one that the earlier changing connections can form and use. In particular, a pattern caused by two sites being active together may be identical when their order reverses. To use direction, something must retain or respond to an asymmetry of order. The [held question about intervals](../../agenda/return-after-time/scope.md) concerns what timing can change even when the **order** stays fixed.
