# What is a boundary in a film of unlabelled lights?

30 December 2026 · Argument before construction. [Scope](scope.md) · [Different family with persistent divisions](bands.md)

## Rule and grants

An image Bₜ is a set of lit sites on a finite rectangular grid with cyclic edges. All sites are sensed simultaneously, on a fixed camera at integer t from 0 through s. Let V be a finite set of known displacement vectors per exposure. In a permitted history there are at most k different constant displacements. For each in use some unknown set of initially bright sites translates rigidly by that displacement for the duration. A site is lit if any such part illuminates it. Overlap is permitted at every exposure. Empty parts can be deleted and equal displacements can be merged for this purpose. A lit path is a contribution. Neither the number of occupants of a bright position nor a previously individuated object is revealed.

Constant velocity, exact translation, no replacement, no camera motion, a known speed range, positive visibility regardless of overlaps, sampling and the bound k are all laws imposed by the investigator. A dark reading has strong force under those laws. With occlusion by a dark object it could be misleading.

## What the readings force

For each displacement v, let Kᵥ be the intersection over the exposures of Bₜ shifted by −tv. An origin in Kᵥ is lit on its entire proposed path. Each dark sample eliminates its path. For a set H of at most k displacements call H viable if and only if

`for every t,  union over v in H of (Kᵥ + tv) = Bₜ.`

Necessity follows because an actual translating part is contained in Kᵥ. For sufficiency take every possible origin in Kᵥ for each v in H at once. None ever illuminates a dark place. The equality says they supply all the light. Empty sets contribute nothing. This is one explanation permitted by the model. There may be many other hidden masks under those velocities. The array of admissible histories belongs to the examiner until an actual recipient has been built.

At a bright position x on exposure s define Lₓ as the set of v occurring in a viable H for which x−sv belongs to Kᵥ. A path ending at x with that velocity is possible. Conversely every possible such path appears in Lₓ.

* A collection of bright sites **can have a common displacement** if and only if their L sets have a common member. One viable H containing that member suffices, because the maximal origins can be taken together.
* To test multiple assigned displacements simultaneously require that all appear in **one** viable H and their respective K conditions hold. Positive assignments can again be realised together. This does not suffice for questions about absence, the exact numbers of illuminants or whether two contributions are from the same individual.
* For distinct adjacent lit sites p,q form Rₚq, the set of ordered pairs (v,w) whose two positive contributions are possible together there. When no diagonal pair is present, the two sites require separate motions. If all pairs are diagonal the contributions must share a displacement. With both types present keep both. Without a viable account return a conflict before declaring any pair forced. On a film outside this family these classifications need not describe the world.

The boundary here is the exclusion of common motion for the indicated use. It is different from local brightness contrast, belonging to one side of an edge, or separation of two individuals.

## Three exact limitations

**How large a combination can matter?** If a collection has empty intersection of its L sets, at most |V| sites witness it. Choose one excluding each displacement. This is sharp when k≥2. Start with every site except h lit and finish with a full image. Every pair of distinct velocities in V works, provided the velocities are distinct as cyclic displacements. At h+v in the second view all candidates except v are possible. The whole set h+V cannot move together, yet every proper subset can. On a 2×2 cyclic grid with stationary, one horizontal step and one vertical step, three sites already defeat checking pairs alone. Here the use is one common displacement. A different question about compatibility of separately specified motions calls for a different test.

**Can the full map of individual possibilities lose the history?** For any legal film of known length,

`Bₜ = union over x, v in Lₓ of {x + (t−s)v}.`

Every listed path stays bright at all times, and each earlier bright event lies on some actual path ending at the last view. This gives both inclusions. Hence the full labelled map suffices for an outside reconstruction of the movie and therefore of its joint constraints. Inferring the joint result by combining just two local lists is a weaker grant. Even an exact representation of the entire movie does not show that a recipient used the relation of two places.

**Does an unlabelled division determine direction?** For all velocities on a 2×2 cyclic grid use the missing site h above. Change h by d, translating the origin sets by d and reducing every velocity by d. Current positions and all unlabelled groupings can agree. Every possible history nevertheless predicts that the next view repeats the first since adding twice any velocity is zero. A delayed image copy can make that prediction too. This is a property of the cyclic sampling law.

## Proposed use of the relation

Use four rows and four columns with displacements of at most one step per coordinate, stationary included, and k=2. Illuminate columns 0 and 2 of rows 0 and 1. On the next exposure illuminate columns 1 and 3 in the same rows. Repeat these two frames once, for four ordered exposures. Row 2 is dark throughout. In a second movie add one steady light in row 3 column 0. Focus on initially adjacent p=(0,0), q=(0,1), writing column first.

Every path with nonzero vertical component hits row 2 in four frames. The steady light, where present, must stay. Each selected site in rows 0 and 1 allows both horizontal directions. Without the steady light two opposite displacements can coexist. One row can move right and the other left. With the steady light one of the two available displacements must be stationary. Only one moving displacement remains. Hence both one-site lists agree across histories, although the joint use changes. Replacing k=2 by k=3 restores the possibility of the opposite movements. This is a constraint on what the parts can do together supplied by a global assumption.

Before any further reading let a recipient send just the ordered joint relation of p and q at the initial exposure to a second part. The second part receives a fresh, independent signal of passage from p towards its right at the next half-step, never the direction at q. The physical version requires a further grant, namely continued straight uniform interpolation after one period and an aperture placed half a step from p on that horizontal line. No other permitted segment may illuminate the aperture in this example. Granting the direction at p as an extra reading is also a possible separate formulation. A second site must now transmit the possibilities for an independent payload at q without consulting the movie. The allowed q directions after a right indication at p should be both directions without the steady light and right only with it. Reverse the indication, vary the payloads and exchange the retained relation alone. A rival using only the two local lists cannot behave differently across the two movies. A rival recomputing from the full map could, and should ignore that exchange.

At a place with multiple possible occupants these statements concern **possible paths**. They do not assert there is just one actual route or that a tag from a particular hidden owner can be attached without a rule for doing so.
