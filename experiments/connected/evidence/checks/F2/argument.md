# F2 · revision 1 · Composing what the record can answer now

Analytic result under plan 10 and the definitions in E1 r1. No trials run. The supplied alphabet A is finite and nonempty. Each actual contact on a nonempty word returns its stable bit. At a finite time the distinct contacts give a finite partial map H. Nothing bounds the index of the unknown total map f extending H. Surroundings u,v may be empty. The construction below would be a designer's provision. All claims about it are deductions here. No formation or use by Ada is reported.

## A finite release at every stage

Put h(w) = H(w) on the record and ? elsewhere. The question mark reports a gap in the record and makes no claim about the bit. For each piece x define the finite profile

    P(x) = { ((u,v), H(uxv)) | uxv is in the record }.

For each logged word w, cut it in every way as u x v with x nonempty and give x the indicated entry. Intern equal profiles, giving each an arbitrary identifier. All words that occur in no logged word have the same empty profile Ø. This includes every sufficiently long word. There are at most 1 + Σ |w|(|w|+1)/2 identifiers, summed over distinct logged words. The empty profile is distinct from having the entry ((ε,ε),0).

Pass the identifier of each letter, a binary operation and a readout. The readout returns the entry at (ε,ε) if present, and ? otherwise. The operation is

    P(x) · P(y) = P(xy).

To compute a requested product, Ø absorbs on either side. Otherwise choose any stored factor t for the right identifier. From the left profile keep entries ((u,tv),b), returning the profile of entries ((u,v),b). This needs no new contact or completed multiplication table. Equivalently concatenate two representatives and look up the factor, defaulting to Ø.

**Proof.** Equality of profiles is equality of h in all surroundings. Replacing x by an equal-profile piece in uxyv preserves h by using (u,yv). Replacing y then preserves h by using the new left surrounding. Thus products are independent of representatives, and all bracketings compute the same profile by concatenation. The operation stays inside the finite set. Any nonempty expression built from letter identifiers reads out exactly h on its spelling. This also applies to a next process receiving just identifiers for larger pieces and the two operations.

**Minimality for this use.** Any compositional scheme whose deterministic readout gives the exact three statuses on every word must separate unequal profiles. Otherwise the same identifier in a distinguishing surrounding would have to give two different statuses. In particular every exact semigroup implementation on reachable elements maps onto these profiles by sending the element of x to P(x). The bound can have quadratic order even on one logged word. For a single word every distinct nonempty factor has a different profile, since a completion to that word determines its middle exactly by cancellation. The factors containing b in a^m b a^m alone number (m+1)^2.

This minimum concerns exact status, including which answers are available. A scheme allowed to guess uncontacted bits, discard known answers or consult a separate spelling log at readout has a different specification.

## A separating calculation

Use only H(ab)=1 and H(ba)=0. Each of a and b alone reads ?. The profile of a contains ((ε,b),1) and ((b,ε),0). The profile of b contains ((a,ε),1) and ((ε,a),0). Their products in the two orders read 1 and 0 respectively. The remaining identifiers are the two singleton profiles with an empty-surrounding entry and Ø, five identifiers in all. Both groupings of aba give Ø and read ?. Another process can therefore distinguish the two orders from the issued pieces before any further contact. It has recovered two earlier answers. Neither an unseen whole nor the sender's rule has been predicted.

For an example of actual sharing, H(ab)=H(cb)=1 and H(db)=0 alone give P(a)=P(c) and P(d) different. Replacing the left identifier before multiplication by P(b) changes the readout from 1 to 0 for d, and leaves it unchanged for c. This is a calculation to reproduce by hand, not a claim about an intervention that ran.

## Why a missing entry does not license a merger

For arbitrary f, a bit is forced precisely on a logged word. Outside the log, both values have total extensions agreeing on every reading. Nor can a finite record force universal interchangeability of any distinct x,y. Choose a long enough u that ux and uy are both unlogged and assign them opposite bits. Even extensions accepting only finitely many words suffice for these objections.

Different statuses 0 and 1 at a shared surrounding certify a genuine separation. A difference involving ? alone records unequal coverage. Equal profiles certify substitution for the current status readout. There also exists a completion honoring all those equalities at once, since one could assign the same bit everywhere h gives ?. That existence does not identify the actual completion. Direct compatibility, defined as agreement wherever both entries exist, is weaker than profile equality.

* With H(a)=0, H(b)=1, the pairs (a,aa) and (aa,b) are each separately mergeable in some completion. Accepting only b realizes the first pair, accepting every word except a realizes the second. Together they would force a and b equal. Thus even separate feasibility is nontransitive.
* Even testing every pair within a proposed class can fail. Take H(aa)=0 and H(bc)=1. Each pair among a,b,c can separately be identified. Replace both letters of the pair by a common symbol and accept exactly the words whose resulting spelling matches that of bc. The resulting spelling of aa differs for each of the three choices. Identifying all three at once would force aa and bc equal.
* With H(ab)=1, H(ba)=0, a and b have no shared tested surrounding at all. A single proposed identification a=b nevertheless forces ab=bb=ba under substitution. These two readings and one proposed pair of single letters are minimal by number of readings and length of the proposed pieces. With fewer readings a constant completion permits every merger. Adding equal observed bits on a and b would also leave direct compatibility intact.

**General test of the claim, as a mathematical criterion.** For any family R of proposed identifications, join uxv to uyv for every (x,y) in R and every surrounding. Some total completion honors all of R as true contextual equalities **if and only if** no finite path joins opposite recorded bits. Necessity follows along the path. Conversely, connectedness is a congruence because each step can itself be placed in any surroundings. Assign each component its recorded bit if present and either bit otherwise. This gives the required completion. Applying the criterion to one pair characterizes exactly when its separation is forced. With length-preserving proposals over a finite alphabet one need examine only the finite levels of recorded lengths. In general this argument supplies finite witnesses against feasibility, without a finite search bound. The profile construction requires no such search.

## Recovery depends on the future use

At a fixed release the identifier suffices for all compositions and status readings. To construct a fresh release it suffices to recover H and add new contacts. Indeed even the full issued operations with their letter map determine H. For a logged word of length n its n nonempty prefixes have nonempty and pairwise different profiles. Repetition would allow pumping the intervening segment in the same suffix to obtain infinitely many logged words. Hence with k identifiers no logged word is longer than k−1, and enumeration up to that length recovers the log. Retaining the log directly is simpler. This recovers the distinct word answers, not the order, repetitions or provenance of contacts.

Reinterpreting **a particular old occurrence** under later evidence is a separate requirement. Old identifiers may be translated as a function of that identifier alone exactly when all words with the same old identifier still agree in the new profile, restricted to the possible original spellings. Old profiles can both split and coalesce. For example, starting with H(a)=1, b and aa share Ø. Adding H(b)=1 separates b from aa and unites it with a.

For exact reuse of any old piece in arbitrary surroundings after arbitrary future additions, the retained information must distinguish its possible spellings. If two distinct spellings x,y remain indistinguishable, choose a long u as above and add just ux to the same old log. Now ux reads a bit and uy reads ?. No common translation can work. The spelling need only be recoverable, for example from a shared expression over letters or offsets in a retained whole. A canonical representative alone loses this guarantee. If the requested use is narrower, retain only distinctions witnessed by the allowed future extensions and contexts. A bit already read on a fixed whole never needs revision. A fresh fold from newly supplied letters needs no old occurrence identity.

## Infinite index

Let a open and b close a parenthesis. Accept words ending at height zero without any negative prefix. The two-reading calculation above already applies. For each m, contacts on a^i b^j with 1 ≤ i,j ≤ m give bits 1 exactly on the diagonal. Suffix b^i then separates a^i from every other power in the list. No fixed finite associative realization can give all the true bits, yet every finite stage has the exact associative status operation just proved.

If every word eventually occurs, each fixed word's status stabilizes to its bit and every genuine distinction eventually has a permanent two-bit witness. Identifiers need not stabilize or even come to equate truly interchangeable pieces. For example ab and aabb each contribute zero net height with no negative internal prefix, so they are interchangeable for this f. With records of all lengths through N ≥ 2, the left surrounding a^(N−2) gives a recorded answer for ab and ? for aabb at every such stage. The changing coverage continues to distinguish them. Treating the number of profiles as a lower bound on the true index, or treating these releases as discovery of the sender's law, would overstate the evidence.
