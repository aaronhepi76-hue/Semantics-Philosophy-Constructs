# What if we omit just the signals that actually arrived?

30 December 2026 · After review at c32bed6, before trials. [A single later use](third-site.md)

In the compact version, at positions II and IV the signal received from A can be described by two bits b₂,b₄. The joint SJ count there is

`P b₂ + (1−P)(1−b₄).`

The only possible earlier increase of y is on a positive y and so cannot change the sign before IV. The unpaired positions I and III have no effect on this count. A common forced cue replaces any pulse difference there. Removing every actual A delivery at these four marked reads sets both bits to zero. At the delayed read J now gives P, compared with its original 1−x on the promised range.

* For x=P, withholding one real signal is enough. For x=P=1 it is II. For x=P=0 it is IV.
* For x≠P even withholding all actual A signals at S in the four positions has no effect on the later response. For example, with m=2 let A alone receive once, with no activities. Then x=1, y=−3/2 and the other recipient has count zero. S changes from 0001 to 0011 on removal of both marked arrivals, but the fourth response still increases SJ. For the opposite case let only the other recipient receive and succeed for two cycles. Now x=0 and y=1/2.

Thus even the real effect of A on S, and the real dependence of J on S, taken separately, do not establish that an actual delivery from A affects this use at J. The particular S activity that depends on the delivery may have no part in the second effect. The same missing link applies to the first half of the longer construction when all the affected reads remain unpaired. Withholding and substituting have distinct implications.

## A simpler comparison

Keep only the promise about a substituted series and a later J response. Use

`S, ?A, J?S, S, V?A, V?A, J?S`

then

`SJ, (JC)^(m−1), S, S?J.`

At the two marked reads A sends x and 1−x. At the second consecutive V?A, A ignores its own previous pulse, leaving V as the input. Thus AV and V occur once each. With t,1−t arriving locally instead, S's two responses are tP and t(1−P), giving t joint increases. J gains two on the V groups and the fixed pairs subtract one in total. The last input is again `r_J + 1 − 1/m − m t`. On 0≤r_J<m the last J response is 1−t. The known gains can be equalised independently of all responses.

The extra two S reads are unnecessary for this delayed comparison. They mattered to the guarantee that an actual A omission changes **some** response at S. In the shorter construction x≠P no longer has even that guarantee. This is consistent with the [lower bound](which-positions.md), which requires that local effect together with the distinction at S.

Check every omission subset of the actually delivered A bits on the two versions, with unchanged physical A pulses. Include the opposite train as a separate intervention. Compare the delayed J read itself and the complete state after the restart. Withholding an arbitrary set need not give a uniform restoration outside the stated cases.
