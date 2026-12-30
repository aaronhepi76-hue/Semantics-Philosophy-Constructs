# Two reasons why a second signal can start to matter

[Start](README.md) · [What simple addition rules out](../../papers/when-two-signals-arrive.md)

Suppose two signals can each make a site respond. If the first signal is already doing this, varying the second makes no difference to the response. In [the earlier study](../coexisting-uses/five.md) we could expose the second signal by stopping the first ourselves. Could ordinary activity produce that change?

We tried four preparations labelled 00, 01, 10, 11. The first digit says which of two preparations we gave the first route, the second which we gave the other route. No site receives the digits. We check the effects of changing each independently. Leave the first route open alone and the same recipient gives the first digit. Leave the second open alone and it gives the second. With neither open it remains quiet. A separate use is always tried on the state **after** the joint activity has changed it.

| Earlier preparation | First joint use in both examples | Later joint use with a signal of context | Later joint use after an earlier exchange |
| --- | ---: | ---: | ---: |
| 00 | 0 | 0 | 0 |
| 01 | 1 | 1 | 1 |
| 10 | 1 | 0 | 1 |
| 11 | 1 | 1 | 0 |

In the middle result the recipient follows the second signal. In the last result, changing the second signal has an effect whichever preparation the first had. **The direction of that effect reverses.** If we regarded both results simply as making the second signal effective, we would miss a substantial difference in what can happen next.

## One indication of context

Take preparation 10. With the first route alone the recipient should respond. With both routes open we want it to be quiet. The second sender is quiet either way. If opening the second route makes no further physical difference, this requirement is impossible. A system can respond differently to two absences only if their circumstances make a difference somewhere.

In the thirteen-site arrangement, opening the second route also makes another site, C, active. This holds even if its ordinary sender, B, stays quiet. On the first joint use in 10 and 11 the first sender A responds a second time alongside the recipient R. The increase on their connection reduces the effect of A the next time. In the presence of C and the usual accompanying activity, A can no longer make R respond on its own. Without C, A can still do it.

* In 10 on the second joint use, the signed input at R, multiplied by twelve, is −2. Withhold only C from R and it rises to 8.
* In 11 on the first joint use, withhold the second sender B at receipt. The input falls from 41 to 4, still positive. Repeat the same interruption on the second joint use. The input falls from 34 to −4. B has become necessary here.
* Intercept A instead on the first joint use. In 10 this prevents the increase between A and R. In 11 there is still enough from B and the accompanying inputs. The increase is still made. A single intervention can have different consequences in different preparations.

In a smaller construction this change did not last. On the third repetition a context signal failed and the old response returned in 10. In the thirteen-site construction the changes to each sender's cue and to its mean cancel in the relevant sums. [The calculation](../../agenda/automatic-suppression/context.md) and the [repetition checks](../../experiments/automatic-suppression/evidence/context.json) separate these cases.

## Two signals can influence their recipient before they reach it in their final roles

The second example has just five sites. Call the two senders X and Y. On a use with only X admitted and active, it is Y that becomes active next, alongside R. Then X is active again. This gives Y an opportunity to change its connection to R **before X makes its final contribution**. The roles reverse with the other admission. If both are active then both can change their connections to R before the final receipt.

Here is preparation 11 after the first complete joint use. At this point give one more use on each of several copies. The last input at R is a sum from X and Y alone.

| Change to this use | Signed total at the final read | R responds |
| --- | ---: | --- |
| Leave both routes open | 0 | No |
| Admit only X at the beginning | 1/2 | Yes |
| Admit only Y at the beginning | 1/2 | Yes |
| Let both proceed, then intercept X only at final receipt | 0 | No |
| As above, intercept Y instead | 0 | No |
| Withhold the earlier changes between R and its two partners | 1/2 | Yes |
| Withhold only the earlier change between X and Y | 0 | No |

In each of the first three rows, just before the earlier change, each sender would contribute 1/4. With two partners the change reduces both contributions to zero. With only X admitted, Y changes its connection with R. R's mean increases, so X now contributes 1/2. The earlier change has determined what the current signal can do.

**When did the new response first become available?** I originally put the change too late. Stop the very first use immediately after contact three. Start a fresh use on a copy. The response already reverses, even though the unfinished original use will give a positive final response. The circumstances in which the field continues an operation and begins another are different.

Contact five, when R responds with X and Y, helps the change persist. Prevent the two increases involving R here. A fresh probe still gives the new pattern. Give the very next forced contact to R and C and the old joint response returns. When the increases are left intact the new pattern instead survives that contact. The signed values before and after contact five can differ even when every pulse in the fresh comparison agrees. [These earlier positions are recorded separately](../../experiments/automatic-suppression/evidence/onset.json).

The first concealment of the second signal was itself dispensable. Intercept X only at the first final receipt across all four preparations, leaving the opportunities for the simultaneous increases intact. On that first receipt R now follows the second signal. The second joint use still shows reversal.

Finally, admitting X alone differs from removing Y throughout. A separate admission still needs the other site to respond earlier. At the second use in 11, withhold Y's opportunity on contact three during an X-only admission. The next signed input at X falls from 29/2 to −27/4 and its arrival at R is lost. The converse holds too.

We supplied 21 further contacts per block. [The full construction](../../agenda/automatic-suppression/crossed.md) lists them. We did not observe the field inventing the order or selecting the two roles.

## What breaks if the separate use actually occurs?

Take the thirteen-site 11 state after one joint use. A separate use of the second route works. But it adds another increase between A and R. The next use of the first route on its own now fails. Remove just that increment and the first use works again.

The five-site case also fails under switching. In 11 after the first joint use, run the first route alone. The next use of the second alone has signed input −1/4. Had we tried it on a copy before the first single use, the input would have been 1/2.

It follows that the ability to exercise either one on copies of the current state does not entail the ability to exercise both in succession. A theory of perception that describes only the contents available now can miss a constraint on what Ada can do with those contents.

[Five-site results](../../experiments/automatic-suppression/evidence/crossed.json) · [Independent calculations](../../experiments/automatic-suppression/evidence/crossed_reference.json) · [What failed](limits.md)
