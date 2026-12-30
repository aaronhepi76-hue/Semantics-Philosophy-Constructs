# How much must remain available for a later response?

Computational Semantics and Fable Inquiry · 30 December 2026

[Account in words](../reports/memory-of-contacts/README.md) · [Tests](../experiments/memory-of-contacts/README.md) · [Companion proof on exact counts](an-exact-memory-bound.md)

## 1. The common machine and the two outputs

Use the [thirteen-site preparation and schedule](when-a-lost-change-protects.md) in C with k=0. Give 45, 46, j6 once. Use the [eight contacts per block](../reports/memory-of-contacts/two-pictures.md) with 13 or 15 as the first. All finite words are permitted, including repetitions. No investigator edits. Record p and g, respectively j's pulses at steps 3 and 5. The first happens before the second. All updates are exact.

A replacement is deterministic, receives the current picture on each block and must emit the specified output in that block without access to the field, to a record of previous inputs or outputs, or to the future. Count every possible internal configuration. The initial state and rules can be fixed as desired. An external absolute age where explicitly given is free. Replacements in section 3 below receive a different specified input.

### At each block boundary

Write Q for strength and D for the signed input **multiplied by twelve**. Each active neighbour contributes the recipient's row total less twelve times its strength to that neighbour. Self is omitted. A positive D produces an optional pulse. Only two or more jointly active sites change strengths. Each shares one unit equally among its partners.

After t blocks let z count 13s, r count first pulses and m count second pulses. At step 2 the inputs are

| Current picture | D at 2 | D at o |
| --- | ---: | ---: |
| 13 | 32/5 + 2z | 4 + 2z |
| 15 | −52/5 − 2z | −2z |

The constants follow from the [preparation](../experiments/memory-of-contacts/evidence/study.py). Neither picture changes these two rows. At 2 each pair of large final groups adds two to the total and 1/3 to its strength to either 3 or 5. Thus its effect on either input cancels. The group 258o adds one to each sender total and 1/3 on each internal pair. This gives the increments ±2 in the table. The group 58 changes neither row. Hence by induction the two groups arriving are 258o and 58 respectively. At 4 the input on 258o stays positive by the [earlier calculation](when-a-lost-change-protects.md). The same is true for 58o when needed below. On 58 the response of 4 is immaterial while j is quiet.

At j we have

```
r = Q(4,j) − 5            m = Q(6,j) − 6 − t/3
a = r+m−t                 b = 1+t−2r+m
T = 46+r+m+2t             q = T−60−4t = a−t−14
```

Here T is the total at j. Each of 2, 5 and 8 contributes q, while o contributes T. Since r,m≤t, q≤−14. On 13 the input is T+3q=4(a+1). On 15 it is 2q. Exactly p joint increases of 4j result. The input at the second opportunity is 4(b−2p), since the new increase at 4 contributes once to the total and once to the strength to an active neighbour. Thus

```
p = [picture 13 and a≥0]      g = [b>2p]
a′ = a+p+g−1                  b′ = b+1−2p+g.
```

These identities describe an existing update. The field stores no variables with these names.

### Four states for the first, no finite number for the second

Initially (a,b)=(0,1). After n initial 13s this is (0,1−n). An immediate 15 gives (0,3). Both a≥0 and b≥3 persist from there, since g=1. If the first 15 follows n≥1 initial 13s it gives (−1,2−n). Thereafter p=0 and a never increases. In this case g first occurs at block 2n+1 and occurs in every later block. Indeed while g is absent b increases by one per block. Once positive it stays positive. If 15 never occurs then g stays absent.

The [four-state table](../reports/memory-of-contacts/two-pictures.md) follows. All states are reachable. Input 13 separates Lost from the others. Inputs 15 then 13 distinguish Ordinary from Beginning and Protected. Inputs 13,15,13 distinguish Beginning from Protected. With an external age, Beginning can be omitted. At age two the histories 13 13, 15 13 and 13 15 require three distinct states by the same tests.

Consider histories of length 2h with a single 15 after n initial 13s for h≤n<2h. Each has the same age and picture counts, no earlier g, and lost p. On a common future of 13s the first g is 2n+1−2h blocks away. All h waits differ. Even a replacement designed only through an announced horizon H≥4h needs at least h states at the common age. A growing count suffices. Count the initial 13s until the first 15. If n=0 emit g immediately and forever. Otherwise emit zero on that 15 and for n−1 more blocks, then one forever. Keep the finitely many p states too if both outputs are required.

## 2. Enlarging the allowed last picture

Keep the equal-age construction but permit a single terminal test of p on 37. For an already interrupted history with n≥1 and t≥n+1 the input at 2 is 32/5−4t+2z with z=t−1. For t≥2 this is at most 2/5 and is negative for t≥3. At o the input is 4+2z. For t≥3 the resulting group is 58o and therefore

`D at j = T+2q = 18+3n−2t+3 max(0,t−2n).`

For n≥18 the first silent test occurs at t=ceil((18+3n)/2). The first return is at t=3n−17. At n=17 even the minimum is positive. At a common large age u choose 2u/3<n<u, n≥18. These first silent tests all lie in the future and increase strictly with n. Carry out as many further 13s as required, then a single 37, stopping on that test. The earlier of any two first silences separates the pair. The number of required states for p is therefore unbounded under this added permission. The tests at different t use separate copies.

Another way to cause the interruption is to keep 13 but give 4 low at that receipt. For n≥1 j still fires but no pair increases at step 3, and g stays absent on that block. The complete boundary equals the one from removing the increase only after the second opportunity. For subsequent 37 use z=t in the calculation at 2. For t≥4 this also gives 58o. The two histories with 15 and with low 4 need not have equal physical states.

The earlier [change of large groups](../agenda/memory-of-contacts/qualifications.md) makes a different control. Replace 3 by 9 in each pair of large groups in T−n of T earlier intact blocks, then give the low 4 interruption on a normal block, n≥2. Step 2 on 13 stays positive at 2. Compared with the ordinary formula at j the strength to 3 is lower by (T−n)/3. This adds T−n to the effective b. During the intact blocks this effective value is at most one before the second opportunity, since it falls by one per ordinary intact block and is unchanged by the modified ones. After the interruption the raw b is 2−T but its effective value is 2−n. There are n more blocks to the first g. Identical times since interruption can give different waits.

## 3. A later recipient

Insert one contact after step 5 before 456, giving high 6 and permitting either ℓ (written l in the program) or h to respond. On control copies give high 6 alone. The only possible extra change is to the edge between 6 and that recipient. The subsequent 456 overwrites the pulses. Neither 6 nor either potential recipient makes an optional decision elsewhere, and the extra edge has no other endpoint. Hence this change cannot affect the original responses.

For a replacement of the additional recipient, supply only the incoming g stream and the fixed ordinary opportunities. Every attainable g stream has zeros followed by ones, either part possibly empty. Its first one, if present, occurs at an odd block. Index blocks by k from one and let c count increases at this receipt before k. The initial total is 45 at ℓ and 46 at h. Each starts with strength five to 6 and zero to j. Each intended 134h contributes one to h's total but neither of those edges. Hence

| Recipient | Without j | With j |
| --- | ---: | ---: |
| ℓ | −15−11c | 30−10c |
| h | −14+k−11c | 32+2k−10c |

ℓ needs four possibilities for c with no clock. The values zero through three respectively admit three, two, one and zero more successes on an all-ones future. With a clock merge counts one and two. While between zero and three, at an odd age the count is one and at an even age two. At age four, choosing n=2,1,0 gives counts 0,2,3 and three, one, zero future successes. Three states are necessary and sufficient under this grant. Do not use this reduction on unrestricted g streams.

At h, take n=2+11r initial 13s followed by one 15 and then only 13, with r any nonnegative integer in this section. While g=0 h responds at 15,26,37,… by the first column of the table. Before the first g at k=5+22r there have been exactly 2r such responses. Thus at the qth consecutive g up to and including the first miss, the input is

`42 + 24r − 8(q−1).`

The first miss has q=7+3r and k=11+25r. At a common age 550u+5, u≥1, choose integers 22u≤r≤25u. All g streams have begun but every miss is still ahead. From then on the inputs to the replacement are identical and the first misses all differ. This forces at least 3u+1 distinct states at that age even with a clock. An upper bound is given by storing c and k. The field realises their consequences in existing strengths.

The first miss has input −6. From then on, because g=1, a miss increases the next input by two and a response reduces it by eight. The ensuing cycle is −6,−4,−2,0,2. All starting blocks 11+25r agree modulo five. After the latest first miss all histories of the chosen family have identical inputs and responses at identical ages. Their c also coincide, since it is fixed by the age and current input. Other parts of the field may still differ.

The k term arises from participation in 134h. If h participates in just v such groups through k, replace k by v. Substituting 134ℓ leaves the inputs at j unchanged because the edges from j to the two possible fourth members are zero throughout. At n=2 the sixth g receipt in block 10 gives 32+20−50=2. Any single substitution makes it zero, even in the latest block. Earlier positive receipts remain positive. Thus sensitivity to **which other activity took place** can give what looks like sensitivity to the length of silence. The [order controls](../reports/memory-of-contacts/during-silence.md) also vary receipt with v fixed.

## 4. Matching the entire history of changes at the receiver

Keep C and all contacts of section 1 except for two different pictures, A=19 and B=12. Throughout the following prefixes every A gives 258o. A B gives either 258 or 58. Let i,u be the preceding counts of A,B and w the count of B on which 2 sent.

At 2 the total before the picture is 48+3i+3u+w. The two large groups per block contribute 2(i+u), sender responses i+w, and picture 12 contributes u. The large groups omit 1 and 9. On picture A both dots contribute to the input. Picture B itself changes 2's strength to 1 before the read, and its only contributing neighbour is 1. At o the input remains positive on A and is −2i on B. Thus, provided every earlier A gave 258o,

```
D₂(A) = 32/5 + 6(i−u) + 2w
D₂(B) = −39/5 + 3i − 9u + w.
```

Take h≥1 and d from 0 to h. Superscripts in the following word are repetition counts.

`A^(4h) B A^(6d) B^(4h−1) A^(6(h−d)) B^(8h+1).`

Before every A we have i≥u, proving the sender claim by induction. The first B sends 2. During the next B run i=4h+6d. While w=u the condition for one more response is 8(u+1)≤3i, since 3i and 8u are integers. Once a response fails no later B in that run gives one. This leaves w=floor(3(4h+6d)/8) by u=4h, since even the largest such count is below 4h. In the final run i=10h and u≥4h, so −9u+w≤−32h and no B sends 2.

At j each B gives two or three contributions q<0, and each A gives T+3q as before. The first B ends p after 4h blocks. The first g is in block 8h+1. All contacts therefore agree on j's pulse and on each change of all its incident edges throughout the prefix. The agreement excludes the signals actually arriving at j. At age t=22h+1 all histories have 10h As and 12h+1 Bs. The only varying entries are the strengths on 25, 28 and 58. Each extra response at 2 on B replaces an increase of one at 58 by 1/2 on each of these three.

Give every history the same further As. The first input at 2 is 2/5−12h+2w. Each preceding new A with 2 silent increases that input by four through the large groups. After 2 starts responding it increases by six instead. Site o remains active since every new sender group including o adds to its total without changing its connections to 1 or 9. Consequently 2 stays quiet for precisely

`L = ceil((12h−2/5−2w)/4)`

new As. Values of w increase by at least two per step of d. The L are positive, distinct and at most 3h. At j we have a=−4h initially. While 2 stays silent the group 58o gives D=18+t−12h on the first A. This is positive, as is the input at 4. Both p and g are one. The next such D increases by four, b remains fixed and a increases by one per block. When 2 first responds, a=−4h+L<0. The group is now 258o and j stays silent on this first opportunity thereafter. Hence 3h+1 new As separate all h+1 prefixes by the length of the first-pulse run. They fit a finite horizon 25h+2.

Even an examiner who has retained the exact age, the picture counts, all prior pulses of j and the full history of strengths incident on j needs arbitrarily many alternatives elsewhere to reproduce these responses. The examiner does not get a continuing copy of the other sites or their future internal signals. Given those signals, j's existing local rule suffices. The result locates an earlier difference without installing a judgement about its origin.

[Check the separating pairs](../experiments/memory-of-contacts/evidence/order.json) · [The small example with changes and restorations](../reports/memory-of-contacts/earlier-sender.md)
