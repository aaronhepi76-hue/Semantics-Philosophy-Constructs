"""Small-case examiner using explicit placements on physical event words."""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product


def placements(word, record, repeats=False):
    """Yield every tuple of event positions that could give this local record."""
    choose = combinations_with_replacement if repeats else combinations
    for positions in choose(range(len(word)), len(record)):
        if all(word[p] == mark for p, mark in zip(positions, record)):
            yield positions


@lru_cache(maxsize=128)
def _occupants(record, cap, alphabet, repeats):
    """For each feasible word, collect possible report indices at each event."""
    by_word = {}
    # Entirely missed events can pad any shorter witness to the cap.
    for word in product(alphabet, repeat=cap):
        fits = tuple(placements(word, record, repeats))
        if not fits:
            continue
        slots = [set() for _ in word]
        for positions in fits:
            for j, p in enumerate(positions):
                slots[p].add(j)
            for p in range(cap):
                if p not in positions:
                    slots[p].add(None)
        by_word[word] = tuple(map(frozenset, slots))
    return by_word


def possible(records, cap, alphabet="abc", repeats=False):
    """Return None on conflict, otherwise all directed report comparisons.

    Key (i, j, k) asks which reports of inlet k might share the event of
    report j on inlet i. Indices start at zero. None in a value means some
    assignment leaves that event without a delivered report on k.
    """
    if cap < 0:
        raise ValueError("negative event cap")
    if not any(records):
        return {}
    alphabet = tuple(dict.fromkeys(alphabet))
    local = [_occupants(record, cap, alphabet, repeats) for record in records]
    common = set(min(local, key=len))
    for words in local:
        common.intersection_update(words)
    if not common:
        return None

    # Given the word, different inlets can choose their placements independently.
    # Combine them at the same event only, before taking the union across words.
    answers = defaultdict(set)
    for word in common:
        for event in zip(*(words[word] for words in local)):
            for i, reports in enumerate(event):
                for j in reports:
                    if j is not None:
                        for k, partners in enumerate(event):
                            if i != k:
                                answers[i, j, k].update(partners)
    return {key: frozenset(options) for key, options in answers.items()}
