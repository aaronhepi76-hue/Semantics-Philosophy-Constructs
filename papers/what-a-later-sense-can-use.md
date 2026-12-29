# What should remain when the sources close?

29 December 2026 · [The problem](../agenda/later-contacts.md) · [The single-direction bounds](after-the-sources-close.md) · [Common structure](without-a-dictionary.md)

An additional instrument can make old differences important even if the instrument never names a single old entry. Withdrawal can make an old difference important even if the arrival left every current act unchanged. What should we keep? The answer depends on which contacts can follow and which activities must remain possible.

## When new parts constrain only the old pair

For each possible complete structure up to renaming, called a **type**, collect the possible responses of the old pair to every allowed set of points and each requested name. By “response” we mean a definite destination, open, or conflict under the rules of the [single-direction comparison](after-the-sources-close.md#what-is-allowed). For an impossible type record conflict throughout.

Independent later reports can filter the types. To answer at a specified set of points, combine the surviving responses. Conflict contributes nothing. Two different destinations give open. Open stays open. If nothing contributes, the answer is conflict. This procedure is exact because the combined possibilities are a union and these three sorts of response preserve union. The association between a type and a response matters even for two places.

If a later complete report can isolate any one type, and all the same point tests are permitted after both histories, the record so described is also necessary **up to recoding**. Any difference has a witnessing type and test. Give just that late report, the points, and that instruction. Different responses are required. If the test was forbidden after one history, necessity does not follow. Nor does the result specify the number of bits of a conveniently usable storage format.

The old pair and possible points are fixed for this comparison. This summary can fail if we enlarge the number of points, introduce a different sort of common constraint, or want to use the new names in a further act. We need a construction that can also preserve the new part's particular connections.

## When any two parts may be brought into relation

Allow any finite number of views of a common n-entry structure. Each view has its own n local entries. They can be mapped bijectively to the common entries. A view can give partial rows of any supplied operations, including operations of several inputs. The argument also permits other tests on its placement. Fix the available types and the meaning of each report. Let a point equate one entry in a view with one entry in a different view. Allow up to b live points. An instruction can address a name in one view and ask for an act at the corresponding place in any other view.

Assume a joint arrangement is possible exactly when each separate placement meets its local tests, all placements use the same type, and the live points agree. In particular two views with a common cause that prohibits some otherwise possible combinations need an additional constraint. Include it or abandon this assumption.

For each type choose one spelling of its n positions. When a view closes, work out which tuples of those positions the view can give to each small list of its entries. Keep a tuple only if a **whole** permitted placement for that view in that type extends it. Include the empty list to distinguish an impossible type. This is done independently for each view. Never permanently prune one by a removable neighbour.

How long do these lists have to be? If every local restriction tests at most h distinct entries at once, a sufficient length is

> d = min(n − 1, b + 1, h).

For unrestricted local tests take h = n. A partial table with operations of at most r arguments has h ≤ r + 1 because the result is also an entry. This bound is about tuple length. There can be many tuples and many common types.

To see why the three limits apply, take each in turn.

1. To test one possible destination, add a temporary equality between it and the addressed entry. Together with the live points there are at most b + 1 entries to identify in any one view. Within each view choose one retained tuple for **all** its touched entries. Check the equalities and the empty support for untouched views at that type. Any successful choice extends to whole placements independently. Conversely any genuine arrangement passes this test. Iterate over destinations for a definite, open or conflicting direction.
2. Specifying n − 1 entries of a bijection fixes the remaining entry. The full set of placements can be recovered if needed.
3. Even if more entries than h will be touched later, a proposed full placement passes every original local restriction if it passes all retained projections through length h. Each restriction concerns a list of that length or less. A genuine placement realizes the proposed images on that list. Hence the restriction is satisfied by the proposal. This works because the restrictions are a conjunction on visible entries. Eliminating hidden local variables may make the resulting condition depend jointly on more entries.

When the second or third limit is smaller, regenerate just the necessary larger projections by ranging over compatible bijections. No original table is needed. A length zero record includes whether a placement exists. This also handles one-entry views.

### Why smaller lists can lose a distinction

This sufficient length is sharp as a **uniform order of local projections**, across operation tables of the allowed size. For d ≥ 2 use the orientation construction in [the previous proof](after-the-sources-close.md#a-much-smaller-bound-for-two-incomplete-records) with a core of d + 1 and an operation taking d − 1 inputs. The two complete orientations have the same type. They give identical images on every list of at most d − 1 entries. There are still two unused core entries with which to reverse parity. But d − 1 live points suffice to force opposite destinations for the next core entry. For d = 1 and n ≥ 2, a constant operation naming one particular entry in each view singles out a role. Moving the named constant in one view changes the direction without changing empty support. If constants are excluded one can use a sole fixed entry in the common type with a reported loop at the distinguished local entry.

This makes two statements compatible. Even for a movement with one input, the number of simultaneous points needed to *expose* a difference in old matches can grow with n. Each part can nevertheless preserve what matters by keeping projections on just **two** entries per type and doing enough work when the parts are joined. There is no claim of cheap computation or a small universal vocabulary.

## Why an unchanged act can still require a change in memory

Return to the two places. The permanent views say P → Q and W → X. There are m additional parts. Part i reports that its local v goes to its local u. It may also report u stays put. Denote presence of that last report by a bit for part i.

If any bit is present, the joint arrangement is fixed. The common operation is constant at Q. W is P, X is Q, and every v is P and every u is Q. Even keeping the **entire surviving joint arrangement**, including every later position, loses which extra reports were present. All but one of the possible bit strings give that same arrangement.

Now permit an instruction to withdraw any one additional part by its handle alone. An observer may withdraw all but i. W must still go to P if bit i was present. If it was absent, exchange is possible again and the direction is open. These continuations are compatible in both cases. For any two different bit strings there is such an i.

Consequently with the m parts present there must be at least **2 to the power m** distinguishable internal states in any deterministic recipient that always performs these actions correctly with no other store available. At least that number less one are needed *within the single fully determined arrangement*. For this family, one retained bit per known part suffices when withdrawn handles never recur and invalid requests need not be detected. Clear that bit on withdrawal. Requiring a receipt for every withdrawn part, a check on invalid handles, or a record of who is still connected is a different problem. The lower bound uses no replay of the old sources and no information about them in the withdrawal instructions.

This is one obstruction to a single fixed finite machine for every scale of integration. It does not require learning, novel symbols, infinitely precise magnitudes or an unlimited explanatory capacity. It occurs already with two places and one operation.

## What follows for construction

A local record useful for later withdrawals can survive an incompatible addition. No forced act follows from an empty set. Removing the added part can restore what was possible. This is automatic reconsideration under a supplied removal rule. A mechanism that decides **which** part should be given up would require a further account.

For a working apparatus, distinguish at least three provisions. The new view must have a way to deliver its own report in the shared form. The continuing recipient must actually use the retained information when the connection changes. The later act must be able to use the resulting direction. A proof about a table of possibilities supplies none of those events. See [the planned comparisons](../agenda/later-contacts-test.md).
