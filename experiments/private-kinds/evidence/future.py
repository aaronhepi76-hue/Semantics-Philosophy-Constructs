"""A receipt of future possibilities for one old subject, with no old lists."""
from collections import defaultdict
from itertools import combinations
import json
from kinds import shape, supporting


def deletions(word):
    return frozenset(shape(word[:i] + word[i+1:]) for i in range(len(word)))


def cut(records, cap, i, j, k):
    if cap < 1 or any(len(x) >= cap for x in records):
        raise ValueError("positive cap and incomplete records required")
    families = defaultdict(set)
    for word, options in supporting(records, cap, i, j, k):
        deck = deletions(word)
        for option in options:
            families[option].add(deck)
    # No cap, old word or source sequence is implicit in the recipient.
    rows = []
    for option, family in sorted(families.items(), key=lambda item: item[0] if item[0] is not None else -1):
        maximal = [sorted(deck) for deck in family if not any(deck < other for other in family)]
        rows.append((option, sorted(maximal)))
    return json.dumps([cap, rows], separators=(",", ":"))


def embeds(small, big):
    return any(shape(big[p] for p in chosen) == small
               for chosen in combinations(range(len(big)), len(small)))


class After:
    """Each further record is from a new inlet. Supplies are only this packet."""

    def __init__(self, packet):
        self.cap, rows = json.loads(packet)
        self.families = {outcome: tuple(frozenset(tuple(word) for word in members)
                                        for members in family)
                         for outcome, family in rows}

    def answer(self):
        return frozenset(outcome for outcome, family in self.families.items() if family)

    def union(self):
        return {outcome: frozenset().union(*family)
                for outcome, family in self.families.items() if family}

    def take(self, record):
        if len(record) >= self.cap:
            raise ValueError("future inlet must be incomplete")
        pattern = shape(record)
        possible = {word for family in self.families.values() for deck in family
                    for word in deck if embeds(pattern, word)}
        for outcome, family in self.families.items():
            self.families[outcome] = tuple(deck for deck in family if deck & possible)
        return self.answer()
