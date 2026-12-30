# Could equal states be an accident of the chosen numbers?

30 December 2026 · Hand predictions before the timing trials. [Proposed minimum](minimum.md) · [Specific example](strict.md) · [Earlier interval result](../../papers/which-intervals-can-matter.md)

Treat a **common continuation** as the same ordered contacts and allowed waits for two copies. Labelled pulses are the observed consequences. Distinguish the following.

* Two intact states can be exactly equal. No common continuation of this machine can then separate them.
* With unequal states it can still be impossible to separate them using any ordinary contacts without further waits. A new common wait might expose the difference.
* Agreement through the repeated ten contacts alone says much less.

Throughout, the examiner may compare each intact history with its copy missing the original arrival at B. If the two intact states are equal but the effects on the two comparisons differ, nothing in the intact state tells the machine which history led there. A difference in the effects of past interventions is not automatically a further present content.

## Exact equality at a common rate

If time is in integer units and the common retention per unit is r with 0<r<1, let each factor be a nonnegative integer power of r. Allow the same total time in each schedule. Equality requires equal sums of suffix retentions from j=2 through N. These are polynomials in r. Distinct orders of durations give distinct polynomials. The exponents including repetitions are ordered, so knowing their multiset and total determines the durations by successive subtraction. Exact equality for two distinct orders of the same waits therefore cannot persist over an interval of rates. For strictly positive durations every coefficient in the difference is 0, 1 or −1. After removing a common power of r the rational root theorem should exclude every rational rate in (0,1). Check the need for the strict positivity assumption.

There should nevertheless be an exact example with integer times. In the four-boundary example take durations of 24,20,1,2 versus 20,24,2,1. The equality condition becomes

`r²⁰(r²+r³+r⁴+r⁵)=1.`

Use the unique positive root between 93/100 and 95/100. Here q=r²⁰ is strictly between 1/4 and 1/3. For p=r²⁴, use 4r⁴<r²+r³+r⁴+r⁵ for 0<r<1. This should give the strict opposite effect on alternate rounds. Test these inequalities and the actual table identity exactly, without relying on rounded comparisons. Also examine whether fewer waits can ever make the same point under these additional conditions.

## Unequal states with every ordinary future the same

At the original p=1/5,q=3/10,s=1/2,t=10/21, I obtain the transition table (5/2,3/2,2,5/2,1,1) in the order AB,AC,AS,BC,BS,CS. At entry to round five I expect none of the twelve signed singleton inputs dᵢ(j)=Tᵢ−3Qᵢⱼ to be a multiple of 1/2. Check the closest. On four sites, every ordinary update moves each d by an integer multiple of 1/2. A two-neighbour input is the negative of the complementary singleton. Common previous pulses and membership in the same open half-unit intervals would guarantee the same labelled pulses for **all** further ordinary contacts with no new waits. Verify this proof and try a boundary example where it fails.

Perturb t alone by +1/10000 in both permutations. The full tables should now differ by (21/20)(1/10000)E and the earlier crossing parities should persist. Check every interval, on both sides of the unperturbed comparison, to establish a nonzero range of perturbations. Try to break the agreement with one more permitted common wait. At the positive perturbation try 394/395 followed by forced SAB twice, A, then ?B. The two SAB groups should subtract one in total from the current d_B(A). The later test should separate the two intact trajectories. Use fresh copies. The earlier effect is to be studied under the original repetition.

## Failure conditions

A hidden delivery change or an intact pulse difference before a claimed equality defeats that example. A lasting phase split on fewer boundaries with all premises intact defeats the corresponding minimum. An ordinary future producing even one different labelled pulse defeats the claim of unrestricted agreement without gaps. Check the distinction between equal states, continuing pulse agreement under a specified future, and equal consequences under every allowed future. None alone identifies a biological mechanism or a time judgement.
