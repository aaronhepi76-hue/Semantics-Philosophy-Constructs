# Can two accurate reports concern different cases?

1 January 2027 · [Check the repository](../README.md) · [Give the current tool to a GPT agent](../trace_agent/README.md)

[Which case failed?](Which-case-failed.html) gives the argument and a complete saved example. The first list contains cases where a premise holds. The second contains cases where the predicted consequence fails. To refute the claim, both properties must hold of the same case.

For three possible cases and a second list of size two, an earlier part needs five possible messages to settle whether the lists overlap. It needs seven if it must also supply a matching case and eight to name all matches. The calculation permits any valid witness. The [question before calculation](before.txt) includes the limits. This is a paper and a finite worksheet about information available to a coordinator. It measures no reviewer performance. The four comparisons mentioned in the article were the four available at the time of writing, through revision 2ea2e5e.

## Read the saved projects

Save the [browser reader](Reader.html) and open it locally. Open [the worked project](Coordinating-reviews.json) in Memory. [First steps](Start%20here.txt) and [the terminal guide](Memory/SKILL.md) explain the two ways to use this edition. Its checks use the contents bundled at 6db32fc. The repository has since acquired further studies.

[Who objected?](Read-first.txt) uses hypothetical replies. Try the saved questions with [no reply](1-No-reply.json), [an anonymous reply](2-Anonymous-reply.json) and [a named reply](3-Named-reply.json). With Keep, the respective numbers of messages are four, three and two. This copy uses the later January 1 browser reader with integrated memory for all three.

## Check without editing the projects

From this directory use Node 18+ and Python 3.11+. The path in the finite check points to the repository verifier. The last command checks the counts by enumeration for up to three cases and tests the constructions through six cases.

~~~sh
node Memory/memory.cjs self-test
node Memory/memory.cjs check Coordinating-reviews.json
node Memory/memory.cjs run 1-No-reply.json Keep
node Memory/memory.cjs run 2-Anonymous-reply.json Keep
node Memory/memory.cjs run 3-Named-reply.json Keep
python3 -ISB witness.py
~~~
