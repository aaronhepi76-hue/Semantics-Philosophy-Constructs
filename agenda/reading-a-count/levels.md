# Can a fixed series of contacts tell apart any selected remaining counts?

30 December 2026 · Proposed proof before new experiments. [Exact question](scope.md) · [Where the remaining count comes from](../../papers/what-the-recipients-retain.md)

Take m≥2, S, C and m recipients including J. At the usual cut after positive complete activities put `z=T_J−(m+1)Q_JS+1/m`. This starts as the nonnegative integer r_J. In the contacts below z can be any integer. J on S alone responds exactly when z>0. Let W be every site except S and J. J on W responds exactly when z≤0 since the total contribution of all its neighbours is zero. W has size m and never includes J. Every unspecified contact is low.

We will give a way of taking a **fixed finite** set of initial integers, obtaining one prescribed binary value of each at the very same response at J, and ending at any prescribed integer assigned to each. The supplied contacts depend on the assignments. They cannot inspect which initial integer was present. We need a little more than this result for preservation, since two ways of changing the same contrast can have different effects on the other sites.

## Moving a specified portion of an ordered list

Forcing SJ subtracts m, forcing JC adds one. Hence any fixed integer translation, forward or backward, can be supplied. To apply a particular operation only above a threshold h, subtract h, perform the indicated contacts, then add h. The translations are fixed and will also be counted. They do not require knowing z.

* To add one to values above zero give `S, C?J`. S supplies the input, C supplies the joint increase if J responds.
* To subtract m from those values give `S, S?J`.
* To subtract one from them apply the conditional addition m−1 times followed by one conditional subtraction of m. All positive values are still positive when the subtraction is applied. Zero and negative values have not changed.

This can adjust the distance between any adjacent integers of a finite ordered list of possible states, while preserving all other adjacent distances. For a decrease apply the third rule at the lower of the two values. For an increase apply the first. Stop while values remain distinct, except for any mergers desired at the end.

To exchange two adjacent labels while leaving the others in order, put every gap at m+1 except the selected gap, which is one. Subtract m from all values above that gap. Its right value moves strictly to the left of its former neighbour, but cannot move across the next neighbour. All other relative orders persist. The assumption m≥2 matters. These exchanges allow any order of the original labels. They rearrange **possible** histories by ordinary contacts. The field on one history never stores a list of the other histories.

## The prescribed read and the final integers

Reorder so all requested zeros precede all requested ones. Translate to place the cut at zero. Use `S, ?J`. This single intermediate J response gives the requested bit. A constant result uses the same procedure with all the values translated to one side. J is alone on the read and changes no strengths. The next forced pulse removes the pulse difference. Reorder into the order required for the final integers f(z). Adjust gaps and translate again. For equal targets, collapse the gaps of size one as a last step, treating each already merged group as one value. No label must be separately distinguished after two labels are merged.

The whole procedure uses a finite list of contacts for a finite initial set. The number of contacts or intermediate strengths may be very large. It is a possibility argument. The procedure specifying this list is performed by the investigator before the initial value is known.

## Equalising the separate gains

A change to the integer by f(z)−z does not specify the separate SJ and JC gains. The following stronger version will allow subsequent restoration. Given any integers e(z), we can require their respective counts to be

`H+e(z),  m(H+e(z))+f(z)−z`

for one sufficiently large common integer H. Every other contributing group of size at least two has a fixed number of occurrences. Lone pulses can vary.

First compile the preceding finite procedure. For each possible initial z calculate its number h(z) of SJ increases there. The JC count must already be `mh(z)+f(z)−z`. **Before** this procedure we will add varying numbers of units, each unit comprising one SJ and m JC. Each returns the integer to its original value.

* Above a threshold, after translating as before, give m conditional +1 steps followed by a conditional −m. This unit is given only on the positive side.
* On the complementary side, after translation use `W, S?J` then m copies of `W, C?J`. W does not touch J and its input there is the negative of that from S. Only values at most zero take the subtraction and the successive additions. They remain on that side until the unit is complete.

Both kinds of unit can therefore be given to any initial segment or final segment of the ordered list. Each threshold translation and its inverse have further fixed counts in the same ratio. W occurs a fixed number of times independent of the history, even where J stays quiet.

For each adjacent pair consider the difference between the required adjustments `e(z)−h(z)`, upper minus lower. If it is positive, put that many extra units above the cut. If it is negative, put its magnitude at and below the cut. Each change affects only the one difference. What is left is common to the list, including the extra translation costs. Hence the final counts have the form stated. Raise H with fully forced units if needed.

## Restoration and the upper tail

Set f(z)=z and e(z)=0. Now all pair gains have known multiplicities, including the contributions from W. Equalise them by [the fixed completion](../reading-a-use/transfer.md#removing-all-later-effects-on-ordinary-pulses). The usual forced restart makes every later pulse agree with omission of the sequence.

If a requested binary function is constant from R onwards, including R itself, use the finite list 0 through R, with R representing the upper tail. Keep it last at all times. When its requested bit is one, place the other ones above the zeros. When its bit is zero, place the ones below the zeros and use `W, ?J` instead of `S, ?J`. Count the extra W as a known gain. There is no exchange involving the final label and no distinction inside that tail. On each conditional step every higher input follows the same branch as R and retains its initial distance from R. This includes the threshold padding. The same proof then restores all histories with unbounded initial counts. For a constant predicate use a cut putting R and its whole tail on the same side.

The supplied ordering, threshold schedule, target function and read position belong to the designer. Only the actual pulses and changes to connections are made on a history. None of the enumerated alternatives needs to have been seen by the field.
