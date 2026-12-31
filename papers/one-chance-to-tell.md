# If any two can be told apart, can we find out which one happened?

31 December 2026 · Deductions from [the single field](what-one-site-can-reveal.md) · [Compare the shared screen after darkness](one-outlet-for-a-whole-screen.md)

**No.** Finding a separate test for each pair and finding one procedure for a whole family are different requirements. The difference matters even if the examiner may decide what to do next in light of every answer so far.

For a field with four sites the examiner can tell any two distinguishable pasts apart by watching a single chosen site. Yet there is one finite family of pasts for which watching even three sites on the first contact can lose the answer permanently. This remains true if the examiner may see every site on all subsequent contacts. Even three carefully coded binary answers about the entire first firing pattern need not suffice.

What is so special about the first contact? In some states the difference between two pasts can still affect what happens **now**, and that very activity can remove the only remaining difference. After a common dark step the situation changes. One specified site and one predetermined sequence suffice for any known finite family of remaining differences.

## The question and the permissions

Take the isolated field with \(n\ge3\) labelled sites. A past leaves a symmetric table \(Q\) of nonnegative link strengths and a set \(P\) of sites that last fired. Each site can receive low, intermediate or high independently. Low forces silence and high forces a pulse. On intermediate, site \(a\) pulses precisely if the total strength from the other members of \(P\) to \(a\) is strictly below their number times the mean strength in row \(a\), excluding the diagonal. An empty comparison ties. Write \(S(Q,P)\) for the sites that would fire if all received intermediate.

All decide together. When a set \(A\) fires, it replaces \(P\). If at least two fire, each pair inside \(A\) gains \(1/(|A|-1)\). Denote this entire addition by \(W_A\), zero for fewer than two. Use exact arithmetic throughout.

States are reachable from blank. The examiner knows a finite list of alternative generating histories, including the rule. Their actual identity is hidden. The histories can be padded **at the beginning** with all-low contacts to make lengths equal. There is one continuing field. No copies, rewind, link edits, inspection of \(P\) or \(Q\), or report of earlier inputs are granted. The first new measurement is of the pulses in response to a new contact. The examiner may choose all intensity categories before each response. Unless explicitly allowed a readout is the pulse of a named site. A choice made on the basis of a readout cannot alter that same response.

The aim is to distinguish the ordinary response classes represented in that family. States in the same class need not be distinguished. By [the earlier theorem](what-one-site-can-reveal.md#theorem-1-the-exact-ordinary-description), a class is specified by

1. the table up to adding one common constant to all off-diagonal links, and
2. the current set \(S(Q,P)\).

The criterion holds even with only one fixed site observed. Thus **every pair of different classes** admits some finite separating continuation at that site. The earlier theorem does not give the examiner the identity of the pair.

## 1. Once current activity has cleared, one sequence works

After an all-low contact, a single sequence fixed in advance can distinguish **all** the remaining different classes of a given finite family at any one specified site \(o\).

Keep track, on paper, of the pairs of different classes **after clearing** whose observed responses still agree. We will preserve a nonuniform table difference for every such pair until its recorded responses differ.

* Suppose some such pair has a nonconstant difference in row \(o\). Use the row construction from the earlier theorem. For each group in a generating history of the first table that wrote to \(o\), force all its other cyclic rotations about \(o\) among the other \(n-1\) sites. Each neighbour then receives the same total in that row. All copies receive the same additions. Force one neighbour alone, chosen where the second minus first difference is below its row mean. Then give only \(o\) intermediate and all others low. The first copy ties, the second fires. This last test writes no link in any copy.
* Repeat until every still unresolved pair has a constant difference in the watched row. If a pair remains, some other row \(i\) is nonconstant in its difference. Otherwise symmetry would make every edge difference the same. Use the current generating histories including every added group. Retain repeats. Repeat the construction at \(i\). On the comparison keep \(i\) intermediate, force \(o\) high and all remaining sites low. Exactly one member of the chosen pair adds a unit to \(oi\).
* For any still unresolved pair, equal additions leave its previous difference intact. Unequal additions now make its watched row nonconstant, since it was constant and \(o\) has at least two neighbours. This is why the order of the two operations matters. We may return to the first step and separate at least one more pair.

There are finitely many pairs. All choices use the known alternatives and their calculated responses. There is no branch depending on which alternative is actually present. One common finite sequence suffices. Any differences confined to present activity before the clearing step have been deliberately surrendered.

## 2. Why every site can matter on the first contact

Here is a family that forces the first contact to be all-intermediate. Choose distinct sites \(i,o\). Let \(K\) contain the remaining sites. Give the link \(io\) strength 4, every \(ik\) with \(k\) in \(K\) strength 3 and every other link strength 1. These strengths are reachable by forcing pairs. To prescribe a last pair include one of its writes last. To end with an empty set or singleton append it for free.

In every row other than \(i\), just the link to \(i\) is stronger than all the equal remaining links. In row \(i\) just the link to \(o\) is stronger. Consequently on intermediate a site fires exactly when its exceptional neighbour is absent and at least one of its weaker neighbours is present. If the exceptional neighbour is present, even all the weaker neighbours together could only produce a tie.

Use the following last sets, taking all listed choices of \(k\) in \(K\). The last line requires two distinct remaining sites.

| Last set \(P\) | Set \(S\) that can answer now |
| --- | --- |
| Empty | Empty |
| \(i,k\) | \(i\) |
| \(o\) | \(K\) |
| \(o,k\) | \(K\) together with \(o\) |
| \(k\) | All except \(k\) |
| \(k,l\) with \(k\ne l\) | All |

Rows can coincide as response classes. Keep one representative of each class. There is a pair of rows differing only at \(i\), another pair differing only at \(o\), and a pair for each \(k\) differing only there. For the last assertion use the last two lines when \(|K|\ge2\) and the empty and third lines otherwise.

If we force even one site high or low on the first contact, its pair has exactly the same new pulses everywhere. Those two tables were equal already. Both new states are now identical, including everything an examiner could subsequently read. Therefore **every** successful strategy must begin by giving all sites intermediate.

Now take the first two rows. The first new pulse sets are empty and \(\{i\}\). If the examiner misses site \(i\), these reports agree. Neither case writes a link. With \(i\) the only previous pulse, no row can fire on intermediate. The response classes have merged. A later look at \(i\) cannot obtain the lost difference.

Take the union over choices of the exceptional site \(i\), with any suitable \(o\) for each. Even an examiner who knows the entire family and chooses which proper subset to watch first must leave some \(i\) unseen. This proves the necessity of watching all \(n\) on the first contact if raw site reports alone are allowed. It applies also if the subsets are read sequentially from the same response, by considering the branch on which all inspected bits are zero.

Conversely give all intermediate and see the whole first pattern. Pairs with different present sets are distinguished immediately. Others have received the same write, so any nonuniform table difference between them survives. Clear activity and apply section 1. **All sites once and a single site thereafter suffice.** A common predetermined continuation even works without branching. Apply section 1 to the finite union of tables after the first contact and clearing step. No distinction already recorded needs to be made again.

## 3. Could we measure something cleverer on the first contact?

Allow an arbitrarily designed code of the new pulse set, computed without further memory. Count binary answers of fixed width or a binary decision tree of bounded depth. There is no free extra length, timing or stopping signal. It cannot inspect the old state or change the field. For \(n\ge4\), the worst case still needs at least **\(n\) binary answers** on that contact, even if they encode the entire pattern jointly and the code is designed after seeing the list of alternatives.

For every set \(A\) with \(2\le |A|<n\), construct a past ending in

\[
P=A,\qquad Q=C-W_A .
\]

Here \(C\) denotes a single sufficiently large uniform strength on all links. Include also the alternative \(Q=C,\ P=\varnothing\).

**Reachability.** For a fixed size \(r\) from 2 to \(n-1\), forcing every \(r\)-set once adds the same positive rational amount \(\binom{n-2}{r-2}/(r-1)\) to each edge. Take a common positive integer multiple of all these amounts, large enough to use each family at least twice. For a given \(A\), use only the family of size \(|A|\) repeated to that total. Omit one occurrence of \(A\), putting another occurrence of \(A\) last. This generates the specified state. The uniform alternative can end in darkness.

**The response.** Give every site intermediate. Outside \(A\) the row ties. Inside \(A\) each of the other \(|A|-1\) members has a link reduced by \(1/(|A|-1)\), more than the reduction \(1/(n-1)\) of the row mean. Precisely \(A\) fires. This writes back exactly what was missing. The empty alternative remains empty. All the resulting tables equal \(C\). Their next intermediate drives all tie, whatever just fired. All subsequent ordinary tests therefore agree.

Include the forcing family of section 2 in the alternative list. Any other first contact merges a pair in that family even if we can see every new pulse. With all intermediate, the new family just constructed requires a different report for every one of

\[
1+\sum_{r=2}^{n-1}\binom nr=2^n-n-1
\]

possibilities **on that first contact**. For \(n=4\) this is eleven different reports, while three bits can carry only eight. For every \(n\ge4\), \(2^{n-1}>n+1\), so \(n-1\) bits fail. The bound is on binary width, not a claim that \(2^n\) different messages are necessary.

## 4. The three-site exception for joint codes

For three sites the preceding count requires four messages. In fact **two coded bits suffice**, though watching any two particular sites need not.

A current intermediate response cannot be all three. If the last set has one member, that member sees nobody. If it has two, the remaining site sees its entire row. Empty or full last sets give ties. Use one message for the empty response. For each site \(i\) use one further message for either the singleton \(i\) or the pair of the other two, \(j,k\). Assign the forced triple the empty code too. That report is unused on a forced triple later in the procedure. For the empty first report clear the field. For any other message, force \(i\) low and give **both** \(j\) and \(k\) intermediate. The same code now distinguishes all four possible responses, since \(i\) is known to be quiet.

Consider two histories with the same first report. If their tables **after** the first contact still differ nonuniformly, equal second reports imply equal second writes. Their nonuniform difference therefore survives for section 1. If their tables after the first contact agree up to a uniform offset, identical first pulse sets would imply they had been equivalent at the outset. Only a singleton \(i\) versus the pair \(j,k\) needs checking.

In that case the intermediate test at \(j\) compares one neighbour’s link after the singleton and the opposite link after the pair. It separates the two cases unless \(ji=jk\). The test at \(k\) separates them unless \(ki=jk\). Both cannot tie, since a uniform table after the singleton means the table was uniform before it, making that first pulse impossible. The reports separate the cases.

Clear activity and apply section 1. The same code remains sufficient because the final separating comparisons there have only the watched site free to fire. The second contact here can depend on the first message. No such branch is needed in the full-site procedure.

## What this changes

A useful way to ask whether a difference is available is to name **when it can last be read**. For a family already cleared, an arbitrarily long preparation can help. In the constructed family an unlimited time thereafter cannot compensate for an inadequate first report. This is an exact difference between two regimes of the same rule.

The argument establishes a limit on an examiner's access. It gives Ada no list of pasts, code, decision procedure or explanatory ability. A persistent record of earlier activity, another copy, direct inspection of stored values, or permissible recovery from outside the field changes the question. The proof applies to independent per-site intensities in one field. The shared-pixel screen has different permissions. Only its [cleared case](one-outlet-for-a-whole-screen.md) is covered by the separate screen theorem.
