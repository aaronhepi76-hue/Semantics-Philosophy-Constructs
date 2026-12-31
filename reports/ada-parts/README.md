# What makes up one Ada?

30 December 2026 · [Follow any of eight members through 64 steps](One-pulse-between-Adas.html) · [Step through the four-site network](../returning-use/Inside-one-Ada.html)

**We used the same name for two different constructions.** The network in the second experiment has no little copies of the first inside it. The procedures in which an investigator compares two histories run outside both.

## One member of the group in Colab

Each member has three changing values. There is a memory value, a setting for whom she hears and a setting that changes her response to an incoming 1. We supply the rule that changes those values. In the smallest version the possible combinations are 4 × 2 × 2 = 16. Four memory values require two bits. The other two bits are separate.

![One member and two possible outcomes of the same step](One-member.svg)

At the start of a step every member sends one bit from her **current memory**. In the smallest version 0 and 1 send 0, while 2 and 3 send 1. In general, the lower half of the memory range sends 0 and the upper half sends 1. A member receives this bit from the preceding member or the one two places back. The group has a ring order so that member 1 can receive from the last or the next to last. Everyone also receives the same outside signal. All members update together. A new memory value can affect a neighbour from the **next** step.

The fixed table supplies a new memory value and two possible changes to settings. It uses the old memory, outside signal and received bit. One specified input combination can also use a fixed difference between members. When the response setting and received bit are both 1, the last binary digit of the new value reverses. In the changing condition, the rule can switch either setting for the following step. There is no choice by an interpreter inside the group.

| Memory bits | Memory values | Values including both settings |
| ---: | ---: | ---: |
| 2 | 4 | 16 |
| 4 | 16 | 64 |
| 8 | 256 | 1,024 |
| 16 | 65,536 | 262,144 |

These are capacities for one member. Some rules never reach many combinations. A life in the [group study](../../experiments/four-adas/README.md) has 64 steps. Ordinary memory resets at birth. In the inheritance comparisons the two settings pass on with or without supplied variations. We also compared conditions that held settings fixed during life. Rules, offered inputs and changes at birth come from the experimenter. The case can be followed in the [scalar rule](../../experiments/four-adas/evidence/reference.py) and [GPU program](../../experiments/four-adas/evidence/engine.cu).

## What can one pulse do to the others?

We replayed a case with eight members and the controlled [placement of birth changes](../../experiments/four-adas/evidence/fresh.py). This is a CPU comparison using the Colab rules, distinct from the growing survey. P and Q are two histories descended from different founding inputs. In each, compare the original to a copy with **one local delivery reversed** at step 17 of generation 64. Ada 8 still emits her original bit. The only change made by the investigator is to what reaches Ada 1 on that step.

![Delivery can end at the first member or reach another one](A-pulse.svg)

In P, Ada 1 emits a different pulse and eventually acts differently. No other member changes. In Q, Ada 3 receives a different pulse at steps 18, 19 and 20. Her entire local state agrees between copies after step 19. At step 20 she gets a further difference. In one copy she goes on listening to Ada 1. In the other she begins listening to Ada 2. At step 21 both those senders deliver 0. Her own output remains the same. By the end, two inherited settings have changed in Q, Ada 3's selected neighbour and Ada 1's response setting. The two original histories differ in more than just the connections. The comparison within each history identifies the consequences of the one changed delivery there.

[Full comparison](../four-adas/what-reached-the-others.md) · [Local intervention](../../experiments/four-adas/return/substitute.py) · [Record](../../experiments/four-adas/return/quiet.json)

## Four sites inside one Ada

In the separate experiment there are four sites, each with a high, intermediate or low external input. Its memory consists of the four latest firing results and **six shared numbers**, one for each possible pair. There are 16 possible patterns of who just fired. Those patterns do not tell us the six numbers. The strengths can grow indefinitely in the mathematical model.

![One changing network with four sites and six strengths](Four-sites.svg)

High makes a site fire and low keeps it quiet. At an intermediate input, consider the other sites that just fired. If there are any, their connections to this site must average **less** than all its connections for it to respond. An equal average gives silence. This rule makes a large strength capable of suppressing a response.

After the sites respond, every pair that fired together gains strength. With two sites each pair gains 1. With three it gains ½. With four it gains ⅓. If B responds to A's previous pulse while S fires alongside B, the gain is on B–S. This can make B more responsive to C later. The rule and set of possible connections stay fixed. The actual strengths are made in activity. This study considered one whole four-site network at a time.

**Update on 31 December 2026.** The [detailed movie study](../detailed-video/README.md) connects whole four-site Adas. Each site keeps its internal rule. When the light is intermediate, a pulse from the facing site of an adjacent Ada can also cause it to fire. The wires between Adas are fixed and carry the preceding pulse. [Follow one signal between two whole Adas](../detailed-video/One-arrival.html).

[Field](../../experiments/returning-use/evidence/field.py) · [Actual inputs and responses](../../experiments/returning-use/evidence/same.json) · [Earlier signal and later use](../returning-use/README.md)

## Replay

Run `python3 -ISB tools/draw_adas.py` from the root. The [builder](../../tools/draw_adas.py) replays the founders, both original descendants and the altered member inputs, checks every delivery against the actual emitting neighbour other than the single changed arrival and verifies the original saved results. It also checks the six B responses from the [four-site replay](../../tools/inside_one_ada.py). The [offline page](../../tools/ada_members.html) displays the results. All labels, comparisons between copies, and replays in either direction are the reader's aids. They are separate from what the members themselves receive.
