# How a table of possible connections can stand for a whole list of assignments

29 December 2026 · [The question](../agenda/the-source-continues.md) · [Which differences must survive?](what-another-reading-needs.md) · [Earlier memory examples](which-switch-could-have-moved.md#how-much-history-can-matter)

If ten lines could be connected to ten different switches in every order, there would be 3,628,800 assignments to consider. If some cost more of a shared allowance than others, keeping just the individual options can lose the distinction. Does the receiver have to keep all the assignments?

For the switch law we can write the exact distinction between two continuing states as a table of possible links, a few counts and a single integer. We can update the table without enumerating the assignments. The construction and bounds are specific to distinct, stable sources and a shared bound on hidden reversals. They would need a new argument for unrelated restrictions on combinations.

## One shared integer

Use m lines and p controls encountered so far. On a possible connection from i to j the reserve s is the number of additional changes that line could report without increasing its earlier shortage, assuming no further operation. An unencountered site is one more column of the table, with as many separate copies as needed. Its reserve and count are zero.

Keep the following information.

* The connections that occur in at least one permitted assignment. On them retain the reserves and each line's last bit, subject to [the one omission for truthful records](what-another-reading-needs.md#the-theorem).
* Which named sites are occupied in every assignment. Call those required. At the other sites keep the number of visible operations c.
* One signed integer K, initially the allowance d. It need not remain positive.

For testing an assignment, give a retained connection a weight w by the following rule.

| Destination of the connection | Weight |
| --- | --- |
| Required site | Its reserve s |
| Site that can be unused | Its reserve s minus the count c there |
| An omitted reserve at a forced site | Zero |

> Use distinct sites, cover the required ones, and choose only retained connections. The combination works exactly when its weights sum to at most K. The difference K minus that sum is the remaining allowance for that assignment.

To see this write rᵢ for the number of successive changes received on i, and a for a connection's greatest shortage so far. By definition a = s + rᵢ − c. Each line contributes rᵢ once. Every required site contributes c once. Every omitted reserve belongs to a single connection present throughout. Consequently

> K = d − sum of all rᵢ + sum of c on required sites − sum of omitted reserves.

This is a derivation. The receiver will not require a hidden copy of the dropped terms. In particular, for any one permitted assignment the remaining allowance plus the sum of its weights determines K. Thus the [exact descriptions](what-another-reading-needs.md#the-exact-distinctions) determine this table and conversely. Provided we use fixed labels, canonical ordering and no unused storage carrying history, the table itself merges precisely those pasts that can be merged.

### A small case

In [the example with X and Y](what-another-reading-needs.md#an-example-with-a-shared-allowance-of-one) both P and Q must be occupied. Each line has undergone two changes and each control two reversals. K is 1 − 4 + 4 = 1. In A the two X entries carry 1 and the two Y entries carry 0. In B the rows are reversed. Every placement uses exactly one unit in both tables. After P operates, K is 2. The two P entries rise by one. On X changing, K returns to 1 and each positive entry in the X row falls by one. In B the assignment to X at Q and Y at P now requires 0 + 2. It fails. In A those entries are 0 and 1. It survives.

The weights describe the effect of a constraint. Choosing a small one is never a preference of the receiver.

## Continue from the table alone

1. **A new control name.** Before its first visible operation give it its own copy of the unencountered column. It is optional with count zero. Keep the common column for further possible sites.
2. **An operation.** At a site that can be free, increase its count and every reserve in its column. All weights are unchanged. At a required site increase the column's reserves and K together. Skip the operation altogether at a site attached by an omitted reserve. Its only possible link is fixed.
3. **A new line.** Retain its first bit and allow every site that can be free, including any as yet unencountered one. Use c as its reserve. Every new weight is zero. An unused site always exists in the open inventory.
4. **An existing line.** If its bit changes, reduce K by one and decrease every positive reserve in its row by one. Store the new bit. Thus a combination pays for the change exactly when the reserve there was zero. An unchanged bit does nothing. Ignore further deliveries on a line with omitted reserve in truthful service.
5. **Test the combinations.** If none are feasible, register conflict for the service that requires it. Remove connections that occur in no feasible assignment. For each newly required site add its count to K and then drop the count. This compensates for exactly one new occurrence of c in every surviving sum of weights. If all remaining allowances are zero and the service is limited to truthful records, drop any newly omissible reserve. Subtract its value from K as it leaves the weights, and drop the corresponding last bit.

The procedure has no point at which it needs to restore an omitted entry. Every formerly excluded assignment stays excluded on any extension, interpreting a new name as one of the positions formerly unnamed. With a truthful-only service, given an impossible input the machine may continue to operate without registering that impossibility. The guarantee deliberately excludes those inputs.

## How to test all the connections without listing all the assignments

Here we use two standard mathematical procedures, a minimum weight assignment and shortest paths between all pairs. The reason for using them is to decide whether **any** assignment allows a given connection under the bound. We keep every such connection. No selected assignment is made into Ada's belief, course of action, or goal.

Make a temporary square table. The p named sites plus m separate copies of the unencountered column give N = p + m columns. Add p bookkeeping rows to the m real lines. A bookkeeping row occupies an unused site with zero weight and is forbidden to take a required site. Each admissible placement can be completed to a permutation of this square table, and every permitted permutation restricts to such a placement. The blank columns are interchangeable. No more than m blanks can ever be used by real lines at this stage.

Find a permutation M of least total weight W among those using present entries. If none exists or W exceeds K, there is conflict. For each column x let i be the row assigned to x by M. For every possible entry (i,y) draw an arrow from x to y with length

> weight(i,y) − weight(i,x).

Following a cycle means moving each of its rows to the next column. Its length is exactly the increase in weight over M. No cycle has negative length. Every change to a different permutation splits into disjoint cycles. This gives a useful identity. The least total weight of a permutation containing (i,y) is

> W + length(x,y) + shortest distance from y back to x.

A missing return path makes it impossible. The cycle containing the arrow has at least the indicated cost and no other cycle can lower it. Conversely take a shortest return path with no repeated vertices. The resulting cycle alone attains the bound. A row already at its requested site uses the empty return.

Thus a **single** assignment calculation plus the distances decides every retained link by comparison with K. A named column can be unused by real lines precisely when at least one bookkeeping row can still occupy it. All remaining allowances are zero just when W = K. Keep none of the arbitrary choices made in finding M. Different equally light permutations give the same tests.

The ordinary Hungarian algorithm and the Floyd–Warshall recurrence require at most a constant times N³ arithmetic operations and N² temporary cells here. Negative entries are permitted. If an implementation must replace a forbidden entry with a number, use (2N+1)C+1 with C an upper bound on the absolute finite entries. A permutation using such a value costs more than every entirely allowed one. Check the selected entries before using the result and never admit these substitutes as real arrows. If matching on a nonempty table actually fails, the original record is inconsistent.

The persistent table has m(p+1) possible positions plus row and column records. This is an existence result for handling the combinations in this law. Bits used by counts and names can grow. A finite mechanism with fixed counters cannot handle every length.

## How large can the unavoidable distinction be?

Take m ≥ 1 and p ≥ 3, with p ≥ m+1. Fix the names. Put one real driver on each of m ordinary controls. Select a further control Z as a spare. We can vary **m(p−2) entries independently**. Every entry has d+2 possible values. These are the charges 0 through d and the exclusion of that link. All current addresses can stay open. The actual samples, physical wiring, visible operation stream and visible reading stream, each considered separately, can all stay identical.

Start all lines low. Put B = d+1. In a fixed order take one round for every pair i,j with j neither i's own control nor Z.

1. Reverse every control B times, with the B reversals of j last. Sample each line after each reversal of its true driver.
2. Before the last block, the B samples of i are all available. Deliver them in order once B−h of the last block's operations have been completed. Choose h anywhere from 0 through B. At h = B they arrive before the block starts. At h = 0 the block has finished.
3. Deliver the other lines in a fixed order after the block. This finishes the round.

At the start of every round all counts of changes and operations agree. The chosen burst makes the shortage for i at j exactly h in its round, and requires no new shortage at any other entry. In all later rounds that earlier maximum persists. At the end every reserve equals the shortage at that entry. The unencountered column is excluded because every line has changed at least d+1 times. Each own driver and Z has cost zero for that line. If an assignment takes an optional connection of cost at most d, any occupant it displaces from another driver's site can move to Z. All remaining lines can keep their own drivers. Every retained link therefore really occurs. Every column can be free.

Changing one of these entries changes a possible assignment or its remaining allowance, whatever the other entries do. Use the assignment just described. It relies on no other variable entry. By [the separation proof](what-another-reading-needs.md#why-less-can-fail), truthful further contacts alone can reveal the difference. Hence even after the same number of contacts on the same two separate streams a continuing receiver can require

> (d+2) raised to m(p−2) different states.

This count is exact **on that family**. The chosen entries determine the whole table. At d = 0 with one spare, the [older binary construction](which-switch-could-have-moved.md#how-much-history-can-matter) is recovered.

### Including the length of experience

Call the length at the end of those rounds L₀ = m + m(p−2)(m+p)(d+1), counting each movement or delivered reading as one event. After the rounds allow 0 through t extra operations independently at each control, with no new readings. The possibilities and remaining allowances are unaffected. Every site can be free, so each count matters to some new line. The lower bound is multiplied by (t+1)^p.

Consider all old records of at most L events on these fixed names with arbitrary finite future contacts including new names. If L ≥ 2L₀, take t equal to the integer part of (L−L₀)/p. The least number of fixed binary places required at the cut, to within constant factors, is

> mp log₂(d+2) + p log₂(L+1).

Indeed p−2 is at least p/3. Also L ≥ p² here, so t+1 exceeds or equals the larger of 1 and √L/2 and its logarithm grows at least as a constant times log₂(L+1). For the other direction simply retain every bounded shortage, with one extra value for excluded links, along with the last bits and the m+p counts of changes and operations. The unencountered shortage follows from the change count. This upper bound can keep past differences the exact description drops. The exact table is a separate, canonical description, without a claim that storing all its entries as separate integers achieves the bit bound. Both arguments exclude fixed machinery, name lengths and temporary working space. They count what must survive across a cut. A shorter record, fewer controls, a changed reporting duty or a restriction on future operations can change that count.
