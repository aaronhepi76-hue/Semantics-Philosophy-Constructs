"""Reference calculation from the original rows, allowing every total completion."""

from itertools import permutations


def _placements(n, arities, records, points):
    views = tuple(records)
    identity = tuple(range(n))

    def extend(placed, tables):
        if len(placed) == len(views):
            yield placed
            return

        view = views[len(placed)]
        # Rename the common positions to agree with the first view.
        choices = permutations(identity) if placed else (identity,)
        for image in choices:
            trial = {**placed, view: image}
            if any(trial[a][i] != trial[b][j] for a, i, b, j in points
                   if a in trial and b in trial):
                continue

            # Each operation has its own partial function. Unspecified outputs
            # can be filled arbitrarily, provided the union is single-valued.
            merged = [table.copy() for table in tables]
            for op, args, result in records[view]:
                inputs = tuple(image[i] for i in args)
                output = image[result]
                if merged[op].setdefault(inputs, output) != output:
                    break
            else:
                yield from extend(trial, merged)

    yield from extend({}, [{} for _ in arities])


def answers(n, arities, records, points=()):
    """Give every directed answer between distinct views for valid input."""
    pairs = tuple(permutations(records, 2))
    possible = {(a, i, b): set() for a, b in pairs for i in range(n)}
    if not possible:
        return {}

    for placed in _placements(n, arities, records, tuple(points)):
        # Images go from local entries to common positions. Invert the target.
        local = {v: {pos: j for j, pos in enumerate(image)}
                 for v, image in placed.items()}
        for a, b in pairs:
            for i, pos in enumerate(placed[a]):
                possible[a, i, b].add(local[b][pos])

    def response(targets):
        if not targets:
            return "conflict"
        if len(targets) == 1:
            return next(iter(targets))
        return "open"

    return {key: response(targets) for key, targets in possible.items()}
