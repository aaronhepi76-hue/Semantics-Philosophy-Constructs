# Which earlier result reached this site?

31 December 2026 · [Question](../agenda/which-part-supplied-it.md) · [The interrupted comparison](../reports/breaking-trace/one-answer.md)

A result can affect the future through one of two branches. A later activity can require a contribution from one of two sites. If we establish both claims, have we connected the branch to the site?

No. Even **every** test restricted to one of the two times can give identical answers under the two different connections. Two changes made on the same history can succeed. For a specified class of mechanisms we can say precisely when they do.

## 1. Interrupting one route and then another

Suppose two calculations A and B each produce a 1. One may be a second calculation on the same inputs. Each result sets one later site, left or right. The connections are stable. They are either straight (A to left) or crossed (A to right). Suppose a local activity continues if **either** site is high. It cannot see names. An examiner can see whether the activity continues, and can prevent the contribution of an earlier result or clear a later site. The examiner cannot read the sites directly.

| Change before use | Straight, sites left and right | Crossed, sites left and right | Activity, straight | Activity, crossed |
| --- | --- | --- | --- | --- |
| None | 11 | 11 | Continues | Continues |
| Suppress A before it travels | 01 | 10 | Continues | Continues |
| Clear left after transmission | 01 | 01 | Continues | Continues |
| First suppress A, then clear left | 01 | 00 | Continues | Stops |

In the last line the two interruptions affect the same route on one account. On the other they exhaust both routes. Each individual interruption appears ineffectual. Trying both on different occasions loses the comparison. The middle columns are our deductions, unavailable to the observer.

Permit any substitutions of bits **just before transmission**. A swap of two inputs has no effect on a rule that accepts either. Permit any substitutions **just after transmission** instead. Both sites begin at 1 on either account. No number of separate trials of those two kinds on fresh preparations helps.

If a third route independently keeps the whole machine active, an observer of only that whole response still sees no difference in the last line. The local consequence and the combined consequence answer different questions.

## 2. Which changes have to be available?

Let R(u,v) be the entire reply jointly obtainable by the observer **after** the permitted substitutions, given the two site values u and v. It can include several measurements together. The rule is common to the two accounts. Nothing else records what was replaced. Both ordinary sources start equal, a split such as A = 0, B = 1 can be produced, and the examiner can blindly set either later site to either value while leaving the other alone.

There are exactly three cases.

1. If R(0,1) and R(1,0) differ, the early split alone separates the accounts.
2. If those replies agree but R is not constant, an early split and one later setting together suffice. The rules are symmetric on a pair of bits. Some b must have R(b,0) different from R(b,1). Otherwise symmetry and the two equalities make all four replies equal. After the split, set the left site to b. The two records are now R(b,1) and R(b,0). As above, neither time by itself suffices.
3. If R is constant, no changes of this kind distinguish the routes.

In the middle case, allowing only **clearing** of sites makes R(0,0) different from R(0,1) necessary and sufficient, given the early split. Requiring **both** sites high defeats clearing. After a split one site is already low. For that rule, raising the left site instead supplies the missing comparison. Access to interventions is a physical assumption. An unrelated effect of clearing can defeat the argument.

## 3. Any finite number of parts

Consider two fixed accounts of how an allowed earlier condition e produces later binary sites. They give S(e) and T(e). The observer sees the same deterministic function R of the sites after changes. The only available effects of e on this record are through those sites. Fresh preparations allow any subset of sites to be set blindly to any specified values after e, leaving the rest unchanged. We assume no extra routing response to the fact of intervention.

Call a site relevant to R if there is **some** setting of the other sites at which changing just this site changes R. All those backgrounds are available under the stipulated replacements.

**The two accounts can be separated exactly when some allowed e makes them differ at a relevant site.**

For sufficiency leave that one site alone. Set every other site to the background that exposes its effect. The two alternative values are necessarily 0 and 1. The record differs. Conversely, if only irrelevant sites differ then after any identical substitutions they still differ only at irrelevant sites. Change the remaining unequal coordinates one at a time. No step can change R. This last argument also appears in the [earlier work on carrying a pair](what-a-pair-can-carry.md). What is added here is the separation of the two times at which a cause can be changed.

If sites have more than two values, general relevance of the site no longer suffices. The two **particular values** supplied by S and T must differ in their effect in some common background, at at least one site. If they never do, the same one-coordinate argument applies. For instance a reader testing positive versus zero is sensitive to its site but does not distinguish 1 from 2.

There is no claim that a necessary early change can be delivered in a given field, or that all the later settings are jointly attainable there. If no such settings can be made, the test is equality of the two records under the **actual common changes**. Keep one rival fixed across them all. A different rival for each row need not be a rival to the whole record.

## 4. What remains unidentified even then?

Suppose a selector gives the left site the second result B whenever A and B agree, and A otherwise. Every value it delivers is exactly A. A simple wire carrying A passes **all** the previous comparisons against that selector, including simultaneous changes of A, B and later site settings. On an ordinary equal pair, the selector takes B for its delivered value and uses A in deciding whether the pair agrees. Tracing control of a selection and tracing what travelled through it are different investigations. A further change confined to the selected input after the choice, or independent inspection of the route, would change the access.

The earlier [copy procedure](../experiments/after-use/evidence/activity.py) actually stored the first comparison's result. An alternative could have recomputed the equality immediately before storage, from the identical operands. Even a full examination of the later stored values and their subsequent effects would fail to separate those two ways of filling the entry. A comparison where the first result changes after computation and before storage while its operands stay fixed would separate these specified accounts. The ordinary deterministic equality rule cannot produce such a difference by varying nothing except its own final value. The extra access must be provided or found.

Two distinctions survive. First, one may be able to identify a connection under a class of fixed copying rules. Second, one may be able to show that a result depends on an earlier change under certain conditions. Neither by itself establishes that the present recipient can tell which calculation supplied its input. That requires some contrast that reaches the recipient and matters to its activity. The examiner's decision to disturb a route supplies no such capacity to it.
