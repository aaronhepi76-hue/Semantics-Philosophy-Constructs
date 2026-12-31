# In what sense is one neuron like a network?

31 December 2026 · [The argument for Ada](README.md)

There are two reasons to take this suggestion seriously. One is that predicting how a single cell responds can be surprisingly difficult. The other is that different regions of a single cell can actually do different things. The second is the stronger reason for reconsidering what we call one Ada.

A dendrite is a branching extension of a neuron. Many of the signals a neuron receives arrive there. The cell body is also called the soma. An electrical impulse travelling along an axon is one possible output. Some neurons also release signals to other cells from the branches themselves. A measurement at the cell body can therefore be a poor measure of what another cell receives.

## 1. What is being counted when people count layers?

**[Beniaguev, Segev and London, 2021](https://doi.org/10.1016/j.neuron.2021.07.002)** is a likely source of the comparison. I do not know which publication prompted the suggestion. In their [abstract](https://pubmed.ncbi.nlm.nih.gov/34380016/) the authors report needing five to eight layers of a particular artificial network to reproduce, at millisecond resolution, the relation between inputs and firing in a detailed **model** of a cortical pyramidal cell. They also report generalisation to new inputs. Without NMDA receptors in the model, a network with one hidden layer sufficed. These receptors can make the effect of a signal depend strongly on the local electrical state.

There are three distinct claims here.

1. Particular artificial networks approximated a particular model to a chosen precision.
2. A part of the model made this approximation harder.
3. A real neuron contains exactly that many stages, or every possible exact description must use them.

The reported comparison bears on the first two. No conclusion of the third kind follows. For instance, two operations running in parallel may have to be described in several successive steps by a machine that cannot do them together. A count of steps on the second machine does not tell us where the first machine performs them.

### Change what the predictor has to reproduce

- **[Poirazi, Brannon and Mel, 2003](https://pubmed.ncbi.nlm.nih.gov/12670427/), abstract.** A two-layer description of a model hippocampal pyramidal neuron captured **average firing rate** under the stated conditions. Signals were combined locally along thin branches, then the results were combined at a second stage. Agreement on a mean leaves the precise order of spikes open.
- **[Ujfalussy and colleagues, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6226578/), Figs. 3–5 and 6A.** In a detailed cortical cell model under patterns intended to resemble those in an animal, a simple account already captured about 90% of the variation in voltage at the cell body below firing threshold. Adding parallel channels improved prediction more than increasing the number of subunits from one to 23 in their Fig. 6A comparison. Small remaining differences could still determine whether a threshold is crossed. This was a different cell model, measurement and input distribution from those in the 2021 study.
- **[Aizenbud and colleagues, 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13367794/), Figs. 1–4 and methods.** They held an artificial network architecture fixed and compared how difficult it was to predict the firing of model cells based on human and rat reconstructions. Branching and surface area predicted the measure across reconstructions. The authors also varied properties assigned to the contacts directly. The main comparisons used passive dendrites with nonlinear synapses. Applying the same rat synapse assumptions narrowed the species difference. The authors examined sensitivity to network depth. The result concerns a measure of model behaviour under those assumptions. Inferring a cause of human understanding would require much more.

### One exact check using a published comparison

In [Cazé and colleagues, 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11303820/), Table 1, four places can receive a signal. Write 14 for a signal at 1 and 4 only.

| Should fire | Should stay quiet | Either response allowed |
| --- | --- | --- |
| 14, 23 | 13, 24 | 12, 34 |

With fewer than two signals the answer is quiet, and with more than two it is fire. Could a single fixed weighted sum followed by a threshold do this? Add the two sums required to fire. Now add the two required to stay quiet. The same four weights occur once each on both sides. One total would have to exceed the other. That is impossible.

Now consider two proposed rules.

- Fire when at least one of 1 and 3 is active **and** at least one of 2 and 4 is active.
- Fire when both 1 and 4 are active **or** both 2 and 3 are active.

They agree on all fourteen specified cases. They give opposite replies on 12 and 34. The authors presented all six pairs. The two unconstrained results do not count against the criterion. Figures 3 and 4 show responses from mouse cerebellar cells, including failures to match the ideal pattern. The investigators gave the inputs their meanings.

This is a deduction about that table. Even completing the table would leave other implementations. Replace the first rule by four detectors of pairs 12, 14, 32 and 34, and let any one activate the output. The two descriptions then agree on **all** sixteen cases. Looking inside the cell is a different undertaking.

## 2. What happens inside an actual cell?

**The location of an input can change how it is combined.** [Polsky, Mel and Schiller, 2004](https://pubmed.ncbi.nlm.nih.gov/15156147/), abstract, compared nearby and distant inputs in rat cortical pyramidal cells. Nearby inputs on one thin branch combined according to a curved response with a steep middle region. Distant inputs even on the same branch, and inputs on different branches, added approximately linearly in that comparison. The visible fork of a branch need not mark the exact boundary of an operation.

**Order can matter even with the same inputs.** [Branco, Clark and Häusser, 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC6354899/), Figs. 1–3, reversed the order in which small sites along one dendrite were activated. Inward sequences gave a larger response in the cell body and larger local calcium signals. Blocking NMDA receptors greatly reduced the voltage difference. This is a distinction in the response to a sequence. It leaves open how long anything is retained after the response.

**A locally initiated event can contribute to the whole response.** [Smith and colleagues, 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC6319606/), Figs. 2–5, examined cells in mouse visual cortex. They distinguished locally generated events from impulses travelling back from the cell body. Manipulations that suppressed local events also reduced the selectivity of voltage at the cell body for the angle of a visual pattern. The manipulations also affect other aspects of the cell's response. They do not isolate the origin of each impulse.

**Human tissue adds a genuine example.** [Gidon and colleagues, 2020](https://pubmed.ncbi.nlm.nih.gov/31896716/), abstract, recorded a form of calcium-dependent dendritic impulse in human cortical tissue outside the body. The amplitude was greatest near threshold and smaller with stronger stimulation. I use this evidence for the response shape. Attributing a particular logical judgement to the donor or to the cell would go well beyond it.

### Two reasons against dividing a cell into independent little processors

[Cash and Yuste, 1999](https://pubmed.ncbi.nlm.nih.gov/10069343/), abstract, found approximately linear addition for most tested combinations in rat hippocampal cells. Active processes could produce the apparently simple response by balancing opposing influences. Simplicity of the result need not imply simplicity of its production.

[Francioni, Padamsey and Rochefort, 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6974354/), Results on widespread calcium events and coupling, found strongly correlated activity across the upper branches of particular cells in awake mouse visual cortex. The association was asymmetric. Most large events seen in the upper branches were also seen at the body, while many events seen at the body had no corresponding event detected in those branches. The measurements alone do not identify where every signal started. Widespread events can dominate this kind of measurement. That does not exclude smaller electrical differences or settle what would occur in other cell types.

## 3. A particularly relevant case for the earlier work on motion

A starburst amacrine cell in the retina has branches extending in several directions. A bar moving across the cell will be moving towards the centre on one side and away from it on the other.

- [Euler, Detwiler and Denk, 2002](https://pubmed.ncbi.nlm.nih.gov/12192402/), abstract, found a preference for outward motion in dendritic calcium signals while voltage measured at the body showed no corresponding direction selectivity. Those are different measurements. This does not establish identical full electrical histories.
- [Poleg-Polsky and colleagues, 2018](https://pubmed.ncbi.nlm.nih.gov/29539419/), abstract, measured calcium at many individual output sites in mouse retina. Small sets of outputs behaved as functional groups. Inhibition increased separation and directional selectivity while reducing how cleanly the signal stood out from fluctuations. What happened in the cells receiving many such outputs was also studied with simulations. The measured calcium signals and predicted downstream behaviour have different status.
- [Acarón Ledesma and colleagues, 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10901804/), Figs. 3–5 and discussion, found a contribution from a slower electrical change spread across the cell. Timing relative to more local input helped explain whether a strong calcium response occurred towards a branch tip. Local timing was estimated from the moving bar's position. The common influence could participate in a directional response despite carrying little directional selectivity itself.

For Ada this suggests a precise change of question. Previously we asked whether a report from a centre could settle which way something moved. We should also ask **which receiving activity has access to which part of that centre**. A common signal can help a part make a distinction missing from the common signal. We have no demonstration that our [camera construction](../detailed-video/README.md) uses this biological mechanism.

## 4. Can one region change what another will respond to later?

**How strongly a local signal affects the whole can itself change.** [Losonczy, Makara and Magee, 2008](https://pubmed.ncbi.nlm.nih.gov/18368112/), abstract, showed in rat hippocampal cells that the coupling between a local dendritic event and the cell body could change selectively for a branch. A later difference could reside in how an event travels.

**A broad influence can matter without specifying the place.** [Jain and colleagues, 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11540904/), Figs. 1, 3 and 5, found changed subsequent responses at previously stimulated spines, small protrusions on dendrites, with little corresponding increase next door. Some delayed molecular activity spread much more widely and was also detected where the same increase in responsiveness failed to appear. Interfering with the delayed activity mattered. It could help make a change possible while leaving open what singled out the affected place. The [2025 correction](https://doi.org/10.1038/s41586-025-09295-2) concerns the methods and states that the results and conclusions are unaffected.

**Comparing a current condition with an earlier one.** [Bittner and colleagues, 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC7289271/), Figs. 1–3, found that the spatial extent of a voltage change tracked running speed around the earlier event that produced it. They detected no comparable relation to speed on later laps. Some proposed local and widely shared signals are features of the model. The accompanying slice evidence concerns a separate preparation.

**Taking a branch away changes several things.** [Cichon and Gan, 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4476301/), Figs. 2–4 and Extended Data 4, found changes in subsequent responses related to the timing of earlier local activity in motor cortex. Removing a branch affected activity in the main stem. As the authors point out, its removal also removed inputs. This makes a poor isolated test of whether a particular impulse from that branch was the cause.

**Different parts of similar neurons can depend on different conditions for change.** [Wright and colleagues, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12906676/), Figs. 2–4, compared upper and lower branches during motor learning in mice. Suppressing activity at the cell body altered the proportions of growing and shrinking spines on basal branches. A corresponding shift was not detected on apical branches. Changes in activity and spine size complicate the interpretation. The measurements do not jointly fix every other condition at a branch.

**The later activity matters.** [Hayashi-Takagi and colleagues, 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4634641/), Fig. 4, found that changing a set of recently strengthened contacts after learning a balance task disrupted performance on that task while sparing another previously learned motor task in the comparison. This connects local change with an actual later use. The intervention involved a population of contacts. It cannot identify a single earlier calculation or establish that all information about the task vanished.

### The closest memory study I found

[Sehgal and colleagues, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11893454/), Figs. 3–7, studied whether experiences would become linked. In mice, reactivating dendritic regions tagged during the first experience between two separated experiences changed the pattern of later behaviour in a way consistent with linking them.

Three limitations bear directly on our question.

1. The electrical check in Fig. 6c–e showed small voltage responses under branch-directed activation. The methods restricted that comparison to 12 visibly responding cells from more than 50 screened, five with the branch-directed intervention and seven with the broader one. The later behaviour in Fig. 6f was a separate measurement. A small immediate effect and a later difference cannot be joined into a single observed trajectory with the entire cell-body response fixed.
2. The imaging of layer V cell bodies and upper branches used separate animals in the relevant methods. The authors discuss the uncertainty of causal direction. Whole-cell overlap remains a live issue.
3. The comparison forcing the two experiences onto disjoint branches in Fig. 7 was **a simulation**. It is not direct evidence that a particular biological branch was necessary for the link.

This is good reason to investigate whether a local change influences how a later contact is integrated. It leaves open whether a recipient has access to what an earlier operation actually registered.

### What the computational models add

[Legenstein and Maass, 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC6623094/), Fig. 2 and Fig. 9B, distinguish the strength of individual inputs from the strength with which an entire branch contributes. In one comparison fixed and changing branch strengths were made to give similar firing at one input size. Their responses diverged at other sizes. The model provides the branch mechanism. A matched response at one setting does not tell us which mechanism maintains it.

## 5. What I would change in our account

I would keep the earlier definition of [an Ada as a chosen boundary around an activity](../ada-as-a-whole/README.md#2-what-is-the-individual-unit). I would require a statement of **who receives each output** whenever the argument treats that boundary as a single unit. A combined report may predict what one neighbour gets exactly and leave out the difference another neighbour uses.

There is no basis here for equating a field site with a neuron, assigning a fixed number of layers to a neuron or inferring that it observes its own past. There is a reason to examine how the same surviving physical difference can be used from different positions. [The two-way calculation](../../papers/when-the-return-stops.md) does this in the original field.

## Reading scope

This is a directed examination of primary studies and computational models. I searched Europe PMC by title, abstract terms and DOI for single-neuron models, integration by branches, local and widespread activity, order sensitivity, motion direction, local plasticity and memory linking. I checked article text at Europe PMC or PubMed Central where figures or methods are identified. The entries marked abstract are limited to the indexed abstracts. I did not reanalyse raw biological data. The [earlier literature study](../sensing-reorganised/literature.md) concentrated on patterns, connections between cells, adaptation and persistent effects. This one asks where an effect occurs **inside** a candidate unit. No result in a cell licenses importing its mechanism into Ada.
