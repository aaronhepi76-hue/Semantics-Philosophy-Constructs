"""Find arities of exactly the marks occurring in non-default expressions.

infer(word, ask) receives a complete prefix term containing all marks and a
callable returning a stable bit on any nonempty string of those marks. Each
operation uses only its children's returned bits. Malformed strings give one
common bit. The receiver never sees a parse, an arity, or a validity flag.
"""


def infer(word, ask):
    from itertools import product

    if not word:
        raise ValueError("The opening must be nonempty")
    n = len(word)
    marks = tuple(dict.fromkeys(word))

    def read(attempt):
        reply = ask(attempt)
        if reply not in (0, 1):
            raise ValueError("This comparison needs a delivered bit")
        return reply

    # Two concatenated complete expressions cannot be a single expression.
    default = read(word + word)

    def bright(attempt):
        return read(attempt) != default

    def parse_opening(passes):
        # The suffix is a forest of complete trees. Each endpoint gives a
        # candidate obtained by taking one more of those trees as a child.
        ends = []
        found = {}
        for i in range(n - 1, -1, -1):
            for count, end in enumerate([i + 1] + ends):
                if passes(i, end):
                    if found.setdefault(word[i], count) != count:
                        raise ValueError("Conflicting arities in this opening")
                    ends[:count] = [end]
                    break
            else:
                raise ValueError("No boundary passed at this position")
        if ends != [n]:
            raise ValueError("The opening did not reduce to one tree")
        return found

    if bright(word):
        # All marks occur in a bright expression. Replace [i:j] with the
        # opening once, then surround the result with the same context.
        def nested(i, j):
            left, right = word[:i], word[j:]
            once = left + word + right
            return bright(once) or bright(left + once + right)

        return parse_opening(nested)

    if n == 1:
        return {}

    def using_context(left, right):
        # The context takes every dark complete expression to a bright one.
        def passes(i, j):
            piece = word[i:j]
            return bright(piece) or bright(left + piece + right)

        return parse_opening(passes)

    example = next((c for c in marks if bright(c)), None)
    if example is None:
        # The last mark is a dark leaf. Look for a bright operation on
        # all-dark arguments. If it exists, omit one child to form a hole.
        leaf = word[-1]
        for c in marks:
            for k in range(1, n):
                if bright(c + leaf * k):
                    return using_context(c + leaf * (k - 1), "")
        return {}

    # A bright singleton and the dark opening represent both possible bits.
    # A bright parent with an opening as a child makes every mark visible.
    # Otherwise a visible head must pass on all-bright arguments.
    visible = {}
    for c in marks:
        for k in range(n):
            for parts in product((example, word), repeat=k):
                if bright(c + "".join(parts)):
                    if word in parts:
                        pos = parts.index(word)
                        return using_context(c + "".join(parts[:pos]),
                                             "".join(parts[pos + 1:]))
                    visible[c] = k
    return visible
