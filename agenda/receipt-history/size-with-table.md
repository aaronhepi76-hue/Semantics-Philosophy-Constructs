# How much can seeing the complete table save?

Hand prediction for the examiner with [a table supplied free](current-table.md) · [Table dimension](pairings.md) · 30 December 2026

This argument concerns unrestricted named positions, fixed m≥2, k growing. Ask for the largest number of genuinely different answer patterns among histories with **one and the same** ordinary end table. Let d=m(m+1)/2. For a fixed bound p≥1 on omissions, I expect the answer to be of order

`2^(mk) k^[m(p−1)−d/2].`

For arbitrary omissions, equivalent here to p≥k at each site, I expect instead order

`3^(mk) k^[−(d+m)/2].`

“Of order” means upper and lower bounds by positive constant multiples for all sufficiently large k, with m and in the first result p fixed. A common budget of k also allows separation at any one site. No uniform estimate as p or m grows with k is proposed. The probabilities in the proofs count words. They are not a model of how an environment produces contacts.

## A counting fact

Let each of k independent letters be uniformly drawn from a fixed finite alphabet. Give each letter a vector on a fixed rational grid in D dimensions. Suppose these vectors affinely span D dimensions. The greatest proportion of words with any specified vector sum is of order k^(−D/2).

For the upper bound, select D+1 letters with affinely independent vectors. Reveal the positions holding one of these letters and the identities of all other letters. Except for an exponentially small fraction of words, a positive fraction of positions remain to be filled. This follows from the binomial lower tail, or is immediate when all the letters were selected. The required sum and number of positions specify at most one vector of multiplicities of the selected letters. The largest multinomial mass on l uniform draws from D+1 letters occurs at counts differing by at most one, by exchanging a unit between unequal counts. Stirling's formula bounds it by a constant times l^(−D/2). The discarded fraction is smaller.

For the lower bound each coordinate sum has variance at most a constant times k. Chebyshev's inequality and the union bound place a fixed positive proportion of words in a box of side a sufficiently large constant times √k around their expected sum. This box contains at most a constant times k^(D/2) grid points. One sum must occur at least as often as required.

## Fixed positive budget

Apply the counting fact to the 2ᵐ possible subsets and G. The empty, singleton and pair subsets give the required independent letters. For a lower bound keep histories in which all nᵢ≥k/4. The excluded fraction tends to zero by the binomial count on each site. The same box argument gives at least a constant times 2^(mk) k^(−d/2) histories with one common G among the retained ones. Set all rᵢ=p and make every receipt belong to Wᵢ. For each recipient independently choose the remaining p−1 rises in C(nᵢ−1,p−1) ways. This supplies order k^[m(p−1)] further distinctions while holding the whole final table fixed.

For the upper bound, there are at most k^[m(p−1)] ways to choose rises beyond the first for each tuple of W. A site with zero final count requires no W and lowers the exponential base of the number of such tuples, so consider positive counts at every site. Write L for the largest number of positions before a first member of Wᵢ. One recipient has no members in positions 1,…,L. Thus the prefixes of W have at most m·2^(mL−L) choices. Even though there can be many completions of the unknown earlier receipts, the prefix sum of G can have only order (L+1)^d possible grid values. Beyond L every receipt is a member of its W. At fixed final G, the remaining sum is prescribed for each possible prefix sum. For L≤k/2 the counting fact bounds the number of suffixes by a constant times 2^[m(k−L)] k^(−d/2) per sum. Summing is harmless since the series with terms 2^(−L)(L+1)^d converges. For L>k/2 even the unrestricted remaining positions give only an exponentially small proportion, by the missing initial positions of one W. This proves the fixed-budget order.

## All omissions

At every position and site use three letters for the answer record. Zero denotes no membership in W, one membership without a rise, two membership with a rise. The first nonzero at each site must be a two. The number of twos equals the final count. For the counting fact a simultaneous letter has vector (E(U),v), where U is the set with nonzero letters and v is the binary vector indicating the twos. Here D=d+m. Zero and the letters with ones at a singleton or a pair give d independent directions for the first component. Substituting a two for the one at each singleton supplies the remaining m.

For a lower bound require all twos at the first step. Every remaining letter sequence now works. Realise it with only the indicated receipts, making one activity at each one and none at each two. The first step costs only a constant factor for fixed m. Apply the counting fact for the remaining k−1 letters to find a common (G,r). All these answer records are distinct.

For an upper bound treat zero-count sites as before. For the other sites use the same L as for the binary case. There are at most m·3^(mL−L) possible initial segments. The number of possible completions in terms of their prefix vector sums is at most a constant times (L+1)^(d+m). Beyond L the nonzero letters are exactly the receipts, and the remaining twos must supply the rest of r. The counting fact applied to the suffix, with the ternary alphabet, now gives the claimed upper bound by the convergent sum with terms 3^(−L)(L+1)^(d+m).

The free table can therefore remove a polynomial factor from the worst-case number of answer records, yet an exponential number can share **the same table**. This is a statement about an examiner who must answer a large class of different requests, including changes to positions that might have been empty. It is not a lower bound on the resources of a field acting only on current input. A condition promising actual receipts changes the bases of comparison.
