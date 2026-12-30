# Can the second site's response be used by a third?

30 December 2026 · Before trials. [Why the earlier record can disappear](which-positions.md) · [Where a delayed effect is impossible](large-margins.md) · [Single removal on a different arrangement](one-cut.md)

Consider positive complete cycles with m≥2. S previously delivered a pulse to A. Now look for a consequence going in the reverse direction, and then on to a third site J chosen from the other recipients. B in the earlier transfer problem is now S. Work after all the activities and before the final forced restoration at the end of any positive number of cycles. There is no access to the earlier pulse record.

Write `a = T_A − (m+1)Q_AS = r_A−1/m`, `y = T_S − (m+1)Q_SA`. Write x for one if a>0, zero otherwise, P for one if y>0, zero otherwise. Each of a,y is an integer less 1/m. V contains every site except A and S. A group listed without a question mark is forced high. `J?S` gives J high and S intermediate. Other sites are low.

## First keep the entire transmitted pattern

Give the following fixed contacts.

| Position | Contacts | A's pulse on the middle contact | S's response on the last contact |
| --- | --- | --- | --- |
| I | `V, ?A, ?S` | 1−x | (1−x)P |
| II | `S, ?A, ?S` | x | xP |
| III | `S, V?A, ?S` | x | (1−x)(1−P) |
| IV | `V, V?A, ?S` | 1−x | x(1−P) |

S receives the previous pulses of neighbours. V gives A input −a. S gives A input a. In III the group gives A an increase of one in a if x=1, otherwise no increase. In IV the input at A is then −(a+x), so the indicated opposite test is still correct. The last two groups with conditional A participation therefore consist of V once and AV once. V and AV change nothing at S. In III and IV, S receives a sum of zero from its whole neighbourhood if A joins, and −y if A stays quiet. In I and II either it receives y or nothing. There is exactly one S pulse at the four designated reads. On every history, withholding an actual A pulse can change S at one of them, by direct activation if P=1 or by suppression if P=0.

Give J an intermediate contact alone immediately after every S read. These extras can produce only singleton pulses and are followed by forced contacts. At the first read, `D_J(S)` has risen from `r_J−1/m` by one on V. No subsequent group in this construction lowers it, so J copies each S pulse. Withhold a pulse of S at J alone and the corresponding response is lost. Thus the signal reaches a third part. None of these operations combines the four positions. Replacing the four arriving A bits at S alone by the train `(1−t,t,t,1−t)` gives exactly the table with x replaced by t. This requires added signals as well as removals on the diagnostic copy. The true A and all group gains remain unaltered.

## Give J a single response depending on the whole distinction

Instead of the extra J reads, force J alongside the intermediate contact at S in II and IV only. Now the marked S reads are `?S, J?S, ?S, J?S` respectively. The **previous** senders at each of them are as above. The timing is crucial. J joins S only after S has received its input. A joint SJ in II raises y by one only when y was already positive. Thus in this version the four S responses remain exactly as in the table, including for the locally substituted train with bit t. The group SJ fires together just t times. The first three V groups without A and the one with A raise `D_J(S)` by four. A joint SJ lowers it by m.

After those contacts, force SJ three times, then JC exactly 3m−3 times. These are ordinary pairs and alter `D_J(S)` by −3 in total. Force S alone. At the following contact give S high and J intermediate. J receives the single input

`r_J + 1 − 1/m − m t.`

**Whenever 0≤r_J≤m−1, J fires exactly when t=0.** The times of the earlier S responses are no longer needed to read the result. Even on the diagnostic copy the last joint firing supplies the remaining 1−t increase of SJ. The fixed multiset of groups that changed strengths is now independent of x, t and P. As in the [first proof](transfer.md#removing-all-later-effects-on-ordinary-pulses) we can equalise all gains by a fixed completion. The original restoration replaces the final pulses. Every later ordinary response agrees with the corresponding original history without insertion.

A more selective test of the part played by S is possible on intact histories with t=x=1. Suppress only S's response at its one active marked read while leaving J high. This removes the SJ increment and makes the last J response appear. The surviving sparser pulse set after the suppressed read is replaced by the next forced cue. In the other direction force the corresponding S response with J high when t=0. This changes the selected increment and removes J's final response. A designer has supplied the timing that makes either of those two increases affect the same connection. No separate record of the four times was installed.

At r_J=m, t=1, J's last input is 1−1/m and the guarantee fails. J then supplies an unwanted additional increase. This is a limit on the construction itself. The [separate obstruction](large-margins.md) addresses the general question for a delayed distinction.

## A known finite range of any size

The following is a proposed extension. Leave out the single complementary restoration just described. Take an integer q≥1 such that mq>R, where 0≤r_J≤R is the required range. Repeat the four positions q times with J high at II and IV. After each repetition force

`AS, (AC)^(m−1), (SC)^m.`

These pairs lower a by one and leave y unchanged in total, since AS lowers both by m. They leave the row of J unchanged. Thus each next repetition again reads x. The value y may have increased by one in a repetition. It can have either sign on entry, and it still cannot tie. Each repetition contributes exactly one joint SJ when the train stands for t=1, none when t=0.

The change in `D_J(S)` so far is 4q−mqt. Make the constant part one by forcing `(SJ)^(4q−1)` then `(JC)^((m−1)(4q−1))`. The input to J on S is now

`r_J + 1 − 1/m − m q t.`

Give S alone followed by J alone at intermediate level. This one J pulse is 1−t. There is no pair increase at that read. We must still neutralise the gain on the earlier SJ contacts. Repeat q more times, this time giving J high alongside S's intermediate reads at I and III instead of II and IV. Force the same three sets of pairs after each repetition. This yields one opposite SJ gain per repetition if t=0. An SJ gain in I can only make an already positive y more positive. One in III with y negative can change the sign before IV, but on that branch A's supplied pulse is present at IV and the input to S is zero in either case. The combined number of joint responses of SJ is q in every case. All other varying coactivity groups add a fixed total too.

The intact insertion is fixed before any activity. It may use the upper bound R. It never uses the value r_J. For the diagnostic substitution to share the same final compensation, the replacement at S has to supply the **same** bit t in both halves. If the diagnostic is confined to the first half, the changed J response is still real. The correction in the second half would then use the original signal x. Compensation need not hold on that altered copy. A final fixed equalisation and the ordinary forced restart complete the comparison.

For arrangements using just q such joint events to separate two fixed shifts at J on S, this range calculation is sharp. To give opposite strict-threshold answers throughout the consecutive values 0 through R, the two shifts must differ by more than R. Their difference here is mq. This is a condition on this form of read, not a bound on all schemes.
