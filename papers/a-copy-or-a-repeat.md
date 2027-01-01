# Did the source make another setting?

1 January 2027 · [The earlier zero](../reports/using-a-repeat/records.md#1-a-second-zero-can-change-what-is-counted) · [An act on every repeat](acting-on-a-repeat.md)

A detector has made a setting of 0. It can make another setting of 0, or a copy can be made of its earlier output. In either case a fresh 0 reaches the recipient. How could the recipient respond to a repeat at the detector while ignoring the extra copy?

This is a problem about the source of the new contact. [The earlier exact repeat rule](acting-on-a-repeat.md) responds to **both** contacts.

## 1. What a recipient cannot make up

Suppose every setting emits its value with no other effect available to the recipient. A copier can repeat the last delivery unchanged. Let all other conditions at the recipient agree. After the first 0, a copy and a new 0 give exactly the same two deliveries. One calls for no response, the other for a response. No further work on what has already reached this recipient can guarantee the required distinction.

This is a limit on that access. A later contact that depends on the intervening source operation could distinguish the histories. A different act taken by the recipient could sometimes obtain such a contact. Neither is granted here.

## 2. Let the setting change a connection

Give the detector two exits, L and R. On each completed setting it emits its current value and alternates the exit for the next one. Start at L. A downstream copier can only repeat **the entire last delivery on its old exit**. Allow any number of copies. Every real setting is delivered once in order, with copies only between completions or after the last one. A copy cannot occur initially. There are no losses, late copies from older settings or other changes. All new values are possible.

The diagram in symbols is

    completed setting → one of two alternating exits → possible copy → recipient

The detector has no input saying that the new value agrees with the last one. The exit alternates on every completion. The copier preserves the exit. Thus a contact on the same exit as the previous delivery is a copy. A contact on the opposite exit is a new setting. On that contact the values can be compared.

We supplied a source effect tied to completion, and a restriction on copying. This is real extra information. The construction cannot explain how an arbitrary sensor acquired such a connection. It does show why adding a new **kind of access** can do something that increasing the recipient's memory could never do by itself.

The arrangements in the [occasion records](../experiments/occasions/README.md) did not use this construction. They are the reason for distinguishing a completed operation from the delivery of a value.

## 3. An unexpected saving if only one act matters

Take two values. Require just one act, triggered by a new source setting of the same value as its immediate predecessor. The recipient can do this with **three states in all**. One is the unused start. Call the other two A and B.

| Incoming contact | State to leave afterwards | Act if previously in |
| --- | --- | --- |
| 0 on L | A | B |
| 1 on R | A | B |
| 1 on L | B | A |
| 0 on R | B | A |

For the first delivery there is no act. A copy keeps both value and exit and therefore leaves the same state. A real repetition changes the exit alone, changing the state. A changed value on a new setting changes both value and exit, leaving the same state. Thus the old state and the new signal together can make exactly the desired difference.

After 0 on L and after a sequence ending in 1 on R, A alone says neither what the last value was nor which exit carried it. The reason this can work is that the same future contacts are not all possible after these two pasts.

**For q ≥ 2 possible values the exact number remains q + 1.** Choose any cyclic ordering of the values. Write next(v) for the successor of v, always different from v. In addition to an unused start have one state A(v) for each value. Enter A(v) after v on L or next(v) on R, whatever the old state. From A(v) act only on v on R or next(v) on L.

- If the earlier form was v on L, the only possible L contact is a copy of v. The rule for next(v) on L cannot fire. Among the R contacts only v is a genuine repeat.
- If the earlier form was next(v) on R, the same argument interchanges the sides. A copy on R cannot be v.

To see why fewer states fail, take the empty history and histories ending on R in each of the q values. A contact of v on L is possible after **every one** of these histories. It should trigger only after v on R. The q + 1 histories must therefore have distinct preparations.

A larger device that also retains each exit and value could issue the same act. This construction shows what can suffice. A successful output alone does not show the recipient used the smaller arrangement.

## 4. What if a copy must also do something distinct?

Give the receiver three required effects, one for a copy, one for a new repetition, and a third for a first or changed setting. Keep the alternating exits and all other conditions fixed.

Now **2q + 1 states** are necessary and sufficient, for q ≥ 1. Remember the last value and its exit, or empty. All these possibilities are reachable.

For two histories ending in different exits offer a copy of one terminal contact. That form is also possible as a new delivery after the other exit. The copy therefore requires a distinct response. For histories ending at the same exit with different values, offer one of those values on the opposite exit. Only one is a repetition. Empty is separated from a history ending on L by offering a copy of the L contact, which could be first. It is separated from one ending on R by repeating its value on L.

This claim is specific to three required effects. In section 3 the response to a changed value and to a copy was the same. Making that difference matter doubles the number of occupied states required for q ≥ 2.

At the 2q + 1 minimum each last form has a single retained state. Compare

    0L, 0R, 0R
    0L, 0L, 0R

There are two source settings of 0 in each history. Both end in the same state. Only the second history ends with a new source repetition. Again the act need not remain recoverable even though the recipient just performed it.

## 5. Break the source assumption

Allow one setting to go missing. A delivered 0 on L followed by a copy of it now looks exactly like 0 on L, a lost setting on R and another 0 on L. Even if we somehow knew the last delivery was new, consider these source histories.

| Settings made | What was delivered | Does the final source value repeat the previous source value? |
| --- | --- | --- |
| 0, 0, 0 | 0 on L, 0 on L | Yes |
| 0, 1, 0 | 0 on L, 0 on L | No |

In both cases the middle delivery is lost. The complete available record agrees. No receiver with just this access can guarantee the answer.

A copy **before** the apparatus that alternates the exits can also produce a new setting. That is a real new setting there, even if there was no new exposure further upstream. A switch connected to a mere request can alternate on an unsuccessful request. What it tells us depends on the operation that actually moves it.

The construction makes no claim that a physical detector in the earlier studies acquired an extra sense. It answers the narrower question of where a difference between a copy and a fresh setting could enter, and exactly which distinctions the recipient must keep for these uses.
