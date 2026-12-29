# Where does the earlier reading have to remain?

29 December 2026 · [The question](../agenda/before-an-unknown-use.md) · [A single specified act](acting-together.md) · [Different signal ranges](what-the-new-input-can-change.md)

**A machine may keep every distinction it once made and still lose a way of acting.** We can say when a change in the division of labour preserves *every* available use at the next commitment. The result covers any number of parts and any deterministic way of combining their settings. The range of possible new contacts matters.

## One reading, two places to keep it

Two switches act on a shutter. If they differ it opens right. Otherwise it opens left. Originally the earlier bit x is at the first switch. A new version stores it at the second. For any direction depending on x alone the second switch could take over from the first.

Now make a fresh contact y available to the first switch. Suppose the desired effect is to open right precisely when x and y are both high. The original can use both values together and leave the second switch low. Can the new version still do that?

It cannot. Low and low, low and high, high and low must all result in equal settings. These three equalities together imply equal settings on high and high. The shutter then opens left. Keeping x at the second switch preserved the earlier **information taken as a whole**. It did not preserve what the recipient could do with it.

This is the [old four-case example](acting-together.md#the-difference-in-one-example) applied to a proposed replacement. We now allow the physical rule itself to do much more of the work. It could even perform the very conjunction in that example.

## What has to stay possible?

Fix the following.

* A nonempty finite set of possible pasts. Each old module has a specified retained record of its past. Records in different modules can be related in any way. Treat two records as different only if their values are distinguishable to the module.
* A finite nonempty collection of sites. Each has a finite nonempty set of possible settings. A fixed rule F takes **the whole list of settings** to one effect. First suppose every site can affect that result in at least one situation when other settings are held fixed.
* One private new signal at each site. All combinations of signals are possible with every past. In the first result a site with m possible settings has **at least m+1 possible signals** in a finite alphabet. This is a provision about how many distinctions can reach that site. Their names and probabilities play no role.
* Each module controls its own group of sites. The groups partition the sites. Each module can use its own earlier record together with all the new signals of its group. It sets its sites by a local table. No further information can pass between modules before they act. The tables may be any functions on their own inputs.

A replacement may regroup the same sites and may have different retained records. All the other provisions stay fixed. Compare two **given preparations**. Whether the replacement can be installed from the old parts is an additional issue, considered below.

An available use is the function from pasts and new signals to effects produced by some fixed set of local tables. Ask whether each available old use can still be carried out by the replacement. One set of new tables must give the required effect over **all** pasts and new inputs for that use. Different uses may require different tables. There is no suggestion that Ada finds, selects or explains those tables.

The requirement concerns just the **effect**. We impose no matching of private settings, names, wires, earlier actions or stored entries.

## The condition

Every old use remains possible **if and only if** both of these requirements hold.

1. Each old module's sites are together in some one new module. Several old groups can be combined.
2. The old record of each such module can be determined from that new module's record. In other words, two pasts giving the new module the same record must have given that old module the same record too.

Thus if two preparations have **exactly** the same uses, the groups of sites are identical and the records there determine each other. The previous coding can go. An old high might be represented by a new low, for example. No actual transport, decoding or recovery in a particular run follows from this result.

Sufficiency is direct. Each new module can apply the old tables within it after reconstructing the records that they need. The striking part is necessity. An entirely different way of getting the old effects was allowed. Why can it fail?

## Count what one group could make different

Take the group of sites N assigned to one new module. Imagine writing each possible setting of **the group** down the left side of a table, and every setting of the remaining sites across the top. In each cell put the resulting effect. If two rows agree throughout, nothing done with the rest of the sites could distinguish the two group settings by their joint effect. Count them as one row. Let d(N) be the number of different rows. If the group includes everything, there is just one column.

For the shutter, one group setting of low gives left then right as the other setting is varied. High gives right then left. There are two rows.

Fix a record at the new module. For each possible input of **new signals to N**, list the required effects across all remaining signals and all pasts giving this same local record. If the replacement can produce those effects, there can be at most d(N) different lists. Indeed, the module must use just one group setting for each of its inputs. The rest of the apparatus cannot see which new signals it received. So group settings from the same row give the same whole list.

We will use this bound with just one past and then with two. It applies even when the other modules have every earlier distinction at their disposal.

At each site assign one ordinary signal to each possible setting. Reserve one further signal. Extra unused symbols, if any, can repeat an ordinary signal. Our old tables will always copy ordinary inputs to settings when **all** inputs are ordinary. These cases alone display the entire original table of physical effects. We have already required at least d(N) different lists. We show how one more can be required.

## If a group is split

Take an old group M with one site i inside N and another j outside. Choose two settings of M which, for some one setting of the rest, give different effects. Call the settings of M c and e.

Give M this table. On ordinary signals use the indicated settings. One spare signal by itself acts like the corresponding entry of c. If two or more spare signals occur together in M use e for the entire group. The other old groups may do the same using their own such choices.

Keep all the other signals ordinary. Compare the ordinary signal for c at j with the spare at j. With any **ordinary** input to N, those two outside cases give equal effects. Only that one spare could have occurred in M.

Now give i its spare signal. Use the other entries of c in M and the settings elsewhere that distinguish c from e. With the ordinary signal at j, M uses c. With the spare signal there, M uses e. These two outside cases now give different effects.

So this new input to N requires a list unlike **every** ordinary list. This exceeds d(N). A replacement leaving those sites apart cannot supply the result. The same table construction, applied to each group, suffices to detect any split. It does not require knowing the proposed new groups.

## If a distinction is lost even though the group is kept together

Suppose M lies within N. Take two pasts distinguished by the old record at M but combined at N. Use the same settings c and e as above. On ordinary signals copy the settings. At M only, let one specified spare at i, with the other signals of M set for c, select c on the first past and e on the second. This is possible through the old record. Elsewhere the settings follow the signals, with any unused case assigned a fixed legal value.

With all inputs ordinary, each list for N has the same answer on these two pasts at the same outside signals. With the spare at i and the settings distinguishing c from e it must have different answers. We again require at least d(N)+1 lists. Even if the record had been perfectly preserved across the rest of the machine, its absence at N would still prevent that use.

## The exact qualification when settings are redundant

Two settings at one site may have identical effects for every setting elsewhere. One representative of each distinct row at that site suffices. Substituting representatives one site at a time cannot change any effect. Thus the same proof works with **d({i}) ordinary signals plus one spare** at i.

Call a module active for this effect if d(M) exceeds one. Equivalently it contains some site with more than one distinct row. If changing the whole group makes a difference somewhere, changing its entries one at a time must at some point change the effect.

Only active old groups need to be kept together and have their old records recoverable. The proof just given uses c and e only for active groups, and settings of an inactive group have no effect. If the abilities agree in both directions then the active groups coincide, with mutually recoverable records. Groups made entirely of ineffective sites can be rearranged among the remaining sites.

An ineffective setting does **not** make a site irrelevant in an active group. The old group could use the private signal at that site to alter an effective setting elsewhere. The two-spare argument still works. If a site has both an ineffective setting throughout and only one possible private signal, it contributes no variable input or effect and can be omitted from this comparison, keeping the group's old record available to its remaining sites.

## Why the signals matter

Let the first setting select one of m entries, with m at least two. The second setting is a list of m bits. The physical effect is the selected bit. Each site can affect it.

Suppose the first site can receive only m possible new signals. Let it simply select the position of its signal. The second site, with access to the past and its own new signals, can prepare one bit for **every possible first signal**. Those bits can be the exact desired results for that past and its own signals. The joint operation does the rest.

As a result we can split a previously integrated module without losing a single available effect. We can also start with two separate modules, move the only old record from the first to the second and lose no effect. Both examples allow all possible new signals at the second site, however large its finite range. The first site has m distinct rows. Hence in a guarantee covering **every** combining rule we cannot in general replace m+1 by m. Two possible first signals and a list of just two bits already work.

The earlier shutter example shows the converse caution. Two signals at a switch can suffice to expose a lost use there. A worst case statement for every law is different from a requirement of one particular law. [The test for a fixed physical rule](what-the-new-input-can-change.md) makes this precise.

## Could the new arrangement actually be installed?

Suppose the replacement has to be prepared from the earlier records while there is still time to transmit something. It is insufficient to specify a new state for each past if preparing that state requires access which is already gone.

Under the rich signal condition and unrestricted local tables, a replacement with freely chosen records on given new groups can preserve every use precisely under these provisions.

1. Each active old group is contained in a new group.
2. **One permitted procedure** delivers to each new group the tuple of records of all active old groups it contains, in some locally decodable form, before the new inputs and the later use are known.

For necessity, follow any successful installation by local recovery of each required tuple. The theorem guarantees that the decoding functions exist. For sufficiency store the delivered tuples and imitate the old tables. This requires enough storage and the right to apply the corresponding local functions. If every extra distinction can be discarded or made inaccessible after decoding, the least number of final record values for each freely prepared group is the number of different tuples it could receive, including any correlations. Count any other variable information still accessible at use as part of that record. Prescribed replacement records require a means of preparing those records too, even if they contain extra information.

For a finite network of single transmissions in a specified order one can check the condition without assuming a common reader. Give each transmission a partition of possible pasts into as many classes as there are messages or fewer. Every pair of pasts that are alike on all the sender's accessible inputs at that step must be in the same class. Include received messages still available and any local evidence. At each destination the jointly available inputs must distinguish any two required tuples. These conditions are necessary since the same inputs give the same message. They suffice by assigning a symbol to each class and constructing the tables in transmission order. This specialises [the earlier determination condition](what-must-survive.md#1-what-can-be-known-from-a-reading) under the stated access. If intermediate storage is limited, represent those storage operations explicitly as well.

### What pooling would hide

Take n earlier records, each one bit, all combinations possible. Each site originally has its own bit. The new sites are still separate, each has at least three possible new signals, and the final effect is the parity of n binary settings. A sender sees all old bits. Before further use it can send one common message to everybody. Site i also has all the earlier bits up to i−1. There is no other exchange.

How many different messages can be needed? Bring any nonempty selection of the recipients together. They have all the bits before their largest index, so among their own demands they lack only that last bit. This way of counting never requires more than two messages.

Actually the one common message needs **2ⁿ** possibilities. Take two different strings and find the first position i where they differ. That recipient has exactly the same prior bits on both and must obtain different results. So no two strings can share a message. Sending the whole string suffices. Even with just two bits this requires four possibilities. If both recipients retain access to the four-valued message, each has four distinguishable cases even after it has recovered its own bit. Keeping just the two cases for that bit requires losing access to the rest. If each recipient instead had the *other* bit, sending the parity of the two old bits would suffice instead. This is a familiar problem of broadcasting with side information, called index coding. What the theorem supplies is the requirement to recover those bits in the first place, given a demand only on later joint effects.

## Scope for Ada

These are limits on keeping **all** the specified capacities. For one known act, the earlier [joint test](acting-together.md) can require much less. For an ongoing activity one use can change the next contact and what remains accessible. The [continuation argument](continuing-access.md) addresses that different problem. A recipient that can build or maintain new means of access can change the premises.

The result gives a reason to specify where a perceptual distinction is available before a later purpose is chosen. It gives no universal list of physical, mathematical or linguistic concepts. Nor does it assign to the automatic apparatus the investigator's task of comparing all these arrangements.

[Sharper conditions for a given combining rule](what-the-new-input-can-change.md) · [How many comparisons could reveal a loss?](a-fixed-list-of-uses.md)
