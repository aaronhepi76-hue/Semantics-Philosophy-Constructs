# What can survive a change of generation?

30 December 2026 · Protocol before running · [Question and limits](four-adas.md)

## Conjecture

A change in what one member does in private can depend on the arrangement of two separately transmissible parts. Replacing either part can reverse the act even where replacing both restores it. This can arise after a difference in the order of two outside contacts which has long since disappeared. It need not be present in either parent's private act or in anything the eventual recipient inherited locally.

The explanation to try to break is simple. A contact can change whom a member listens to. A different contact can change what a member does with the next pulse. Which pulse reaches the recipient can therefore depend on *both* earlier changes. They may occur in different members. Each part can remain in use through several generations without any recipient storing a representation of a parent, a pedigree, a question or an answer. This is a conjecture about what can happen here. It gives no reason to expect that every change or a larger group will help.

## Compare the same group with itself

- Compare two runs P and Q of a founding group. Each group has the very same outside access at every site. P gets 10 where Q gets 01. Everything else outside is identical. Record private acts after the same further contacts in isolation, connected and fixed, and connected and changing.
- Start descendants with completely fresh ordinary memories. One inheritance consists of all the choices of sender. Another consists of all the local rule changes. Make four otherwise identical starts PP, PQ, QP, QQ. The first letter gives the source of the connections, the second the rules. PP and QQ continue the parental lines. PQ and QP are experimental replacements.
- From there each group passes on its own final arrangement. Give every one of them the same outside history in a generation, every site the same chance of variation in all groups, and exactly one continuation. Run four matched conditions. Freeze the inheritance. Allow changes during life alone. Allow inherited variation at birth alone. Allow both. There is no reward, grading, training, competition, choice of parents or selection. This is transmission with change under supplied rules. It makes no claim about Darwinian adaptation.
- In each condition inspect the first private act of the same member, site zero, after removing contact with the other members at the end of generations 1, 4, 16 and 64. Use all four acts in order. Report all 16 possibilities, including loss, constancy and reversals. A fresh world for each subsequent generation does not receive these acts. The cuts are at the boundary after the final update.
- If inheritance is removed altogether, identical descendant beginnings and matched variations force identical future acts by induction. Test that control separately. If the recipient inherits the same two settings in each case, without contact it must act identically. If it ever acts differently, an actual incoming pulse difference must have arrived at or before that act. These are consistency checks. We supplied the possible channels of dependence.

The reading of particular interest is that the two unaltered lines act alike and the two replacements both do the opposite. This reverses the effect of replacing one part as the other part varies. It is stronger than showing that changing a block of settings affects something. It does not show that the two parental combinations are better, that the original pairings were discovered by the recipients or that the group as a whole decided anything. In particular four unrelated fair bits would give this pattern one eighth of the time. That arithmetic is no null model for correlated descendants.

## Exact specification

All draws are reproducible. Unsigned arithmetic wraps at 32 bits. Write mix(z) for the following sequence.

```
z ^= z >> 16
z *= 0x7feb352d
z ^= z >> 15
z *= 0x846ca68b
z ^= z >> 16
```

For case number k in [0, 2^64), default seed 230237, let a = mix(low32(k) xor seed), b = mix(high32(k) xor a xor 0x9e3779b9). Reuse k across group sizes and memory sizes. These are paired deterministic examples, with no independence or representativeness assumption. There are only 2^32 possible base rule keys. Count a repeated key as the same base rule, even when the history changes.

Number the N sites from 0 to N−1 on a directed ring. Use N in 4, 8, 16, 32, 64. Ordinary storage has q = 2^d settings per site, d in 2, 4, 8, 16. A site has ordinary state s, connection bit p and rule bit r. It begins each life with s = q−1. Founders begin with p = r = 0. There are q mutable possibilities when p and r are fixed, at most 4q when both can change. A four-state ordinary store and two changing bits can occupy as many local conditions as a fixed sixteen-state store. Matching counts does not match transition laws.

One lifetime has 64 contacts, t = 0 through 63. The common mark x is 1 at t = 0. At other t it is the low bit of mix(b xor (g * 0x85ebca6b) xor (t * 0xc2b2ae35)), with the sole override at g = 0, t = 16,17 described above. g = 0 denotes the founders. Time, site numbers elsewhere, parent labels and all investigator records are unavailable as inputs. Supply the following local rule at site i. The site-specific constant i is wired into one row of that rule. Site labels modulo q coincide when N exceeds q.

- Use the old top bit of s to take the left or right offered value, 0 or 1 respectively, and to supply a pulse to anyone listening. The two offered values are identical across worlds. The private act after the last update uses the same selector on those values, with no communication. Test unequal, reversed and equal offers independently on replay. The resulting value does not enter the next state.
- Incoming m is the old pulse at (i − 1 − p) modulo N. For the isolated founding comparison use zero. All reads precede all updates.
- h = mix(a xor ((4s + 2x + m) * 0x27d4eb2d)). New s is the low d bits of h, toggled by xor with i if s = q−1 and x = m = 1, and xor with r whenever m = 1. All arguments on the right are old. At a changing site toggle p if bits 16 through 18 of h are zero, and r if bits 19 through 21 of h are zero (bit 0 is least significant). These are deterministic local functions. A repeated contact in the same state need not give a fresh draw.
- At a birth with variation, before any update, v = mix(b xor 0xa511e9b3 xor (g * 0x9e3779b9) xor (i * 0x7f4a7c15)). Toggle p if bits 0 through 5 are zero and r if bits 6 through 11 are zero. The same mask applies to every line in a matched comparison. A change persists until changed again. There is no other store between generations.
- Founders producing the inheritance are always allowed lifetime changes. Compare the same founders with both changes disabled throughout and with all incoming pulses zero. In isolation r can change only the response to high, which is absent. Sites there update alike. Include a self-fed alternative in detailed replays. The four descendant conditions are numbered 0 to 3 by adding 1 for changes in life and 2 for changes at birth.

## Record and try to refute

At the end of each requested generation encode the four private acts as an integer with the PP act in bit 0 through QQ in bit 3. Values 6 and 9 are the reversal. PP differing from QQ is a different result. Report both without ranking them. Count whether each of the two inherited maps differs anywhere, whether site zero starts with identical p and r from the two parents, whether the parents agree in their private acts, and whether every isolated founding store s agrees. Count first-generation silence when the entire sequence of outgoing pulses in all four descendants agrees site by site, through the final read inclusive. Check for a later split even there. A difference in p or r can survive an agreement in all ordinary outputs. For replays compare full ordinary states, local settings, delivered pulses and acts separately.

For an apparent reversal with equal local inheritance, find the first difference that actually reached the recipient. Replace its received pulse sequence, keeping the recipient's initial state and mark stream fixed, and attempt to move its act. Clamp the two maps to the settings in the other history before each contact, and compare free movement with playback of its own and the other schedule. Repeat without life changes and without birth changes. Failure to reproduce under authentic playback, a changed act with the entire same local input and start, or any transfer after a complete reset and matched future, defeats the implementation. If a proposed single change is dispensable on replay, withdraw the attribution to that change. Localise effects of whole maps before attributing them to particular connections. Test whether an exchange preserving the counts of both settings still changes the act. Whole-map replacement alone could simply change counts.

A contrasting pair of acts establishes a difference in that occurrence. No claim about needing four members follows. Separately examine the fully fixed four-by-four case. With constant further marks, look for exact repeating private selections that no one-way cascade of smaller groups of the same four-state parts could reproduce. Stop only at an exactly repeated full state, minimise the output period, and use a bound proved before inspecting the outputs. Do not apply the bound to changing connections, inherited information or time-varying inputs. A long transient or a period in unseen storage is insufficient.

Start with discovery cases k from 0 through 255 for each small local comparison. Set aside 256 through 511 for checking claims fixed after the first reading. Run neither set as part of the live GPU stream, which starts at 1024. Reserve 512 through 1023 for independent implementation and recovery checks. A failed search in the declared range refutes a prediction of occurrence in that range only. A new general claim must anticipate a test beyond the cases which suggested it. Record a null result if no such claim arises. Keep proposals, local executions and returned Colab evidence separate.

## Revision before running

Use the [specified record](four-adas-record.md). In family 0, mask the xor with i to d bits. If N is a multiple of q, shifting all sites by q preserves the initial state, the wiring and the update. Thus the q-site ring repeats exactly through crossing and all subsequent generations without birth variation. Agreement of the record in those conditions with its q-site counterpart is compulsory. Birth variations indexed by the unreduced site can break this symmetry.

Add family 1 at every size. Replace i in the single site-specific xor by 1 at site zero and 0 elsewhere. All other grants stay the same. Now the initial high makes exactly one site differ from all others in the low bit. Group size can change while the number of exceptional members stays fixed. Report the two families separately. In the fixed constant-high calculation examine both families separately as well.

Equality of local inheritance refers to the **actual generation at issue**, after birth variations. The first cross establishes that equality for later generations only if changing life rules do not break it. Where it is absent, trace back instead of inferring an incoming difference in that lifetime. For isolated founders compare complete final states too. Transmit their maps to connected children. Even an isolated founder can store earlier changes in its two settings.

Distinguish the number of high connections, the number of high rule bits and the joint counts of the four settings. Look for reversals preserving both separate counts in all four starts. Check joint counts in all four starts separately. A single exchange could show that only one of the two positions matters. A reversal preserving both counts shows dependence on each placement under the fixed comparisons. The two diagonal acts in a reversal agree. Report any split in unmodified lineages separately.
