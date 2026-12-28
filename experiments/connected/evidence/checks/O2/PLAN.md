# O2 r1 | Independent comparison before execution

The sender receives one of the 15 nonempty relations on binary earlier x and later y. Its only handoff is a deterministic code. The reader has that code and the eventual public input, including any delivery. The reader may implement any fixed lookup table. There is no other storage, learning from absence or auxiliary channel.

For each relation, enumerate every Boolean f and g and every allowed public delivery. Require the exact truth status of f(x) = g(y) over the whole relation on absence and over the selected row on delivery. An invalid delivery has a separate error output only under D. A allows absence only, B adds any valid row, C allows valid rows only, D requires either row even when invalid. The delivery, if provided, follows the handoff and precedes use.

For each protocol I will form a graph on relations. Two relations cannot share a code if one common public input requires different outputs. I will check possible partitions by exhaustive backtracking with repeated color names removed, and certify minimality independently by looking for a largest family of pairwise conflicts. I will check each selected class against a single reader table, output a public conflict witness for every edge and test a tempting compressed encoding. A candidate upper bound fails upon any conflicting common input within a class. A lower bound fails as a proof if its certificate lacks even one required conflict, and a smaller working reader would refute the bound. In particular, differences between disjoint valid delivery domains by themselves cannot force a conflict in C.

This is a mathematical comparison with no measurements of Ada. The binary domains, the observation supplied to the sender, the reader inputs, the output requirements and the algorithm are investigator grants. There is no prior search result in this assignment and no claim about a mechanism formed by Ada.

Run from the study root with python3 -ISB checks/O2/check.py
