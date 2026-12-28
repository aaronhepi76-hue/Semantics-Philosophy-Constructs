"""Replay the same grouped procedure for every location of one forbidden pair.
No outside dependencies. Every trial begins with all 1,000 controls on.
"""
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from groups import test_case
from one_list import require


def build(k):
    # Masks and the order of halves do not depend on the pair being tested.
    complements = []
    children = []
    ancestors = [0] * k

    def divide(lo,hi,path):
        where = len(complements)
        complements.append(~(((1 << (hi-lo))-1)<<lo))
        children.append(())
        if hi == lo+1:
            ancestors[lo] = path
        else:
            part = (lo+hi)//2
            next_path = path | (1 << where)
            left = divide(lo,part,next_path)
            right = divide(part,hi,next_path)
            children[where] = (right,left)
        return where
    divide(0,k,0)
    return complements,children,ancestors


def locate(full,remove,children,contact):
    current = full
    require(contact(current),'a refusing start is required')
    tests = 1
    stack = list(children[0])
    while stack:
        group = stack.pop()
        trial = current & remove[group]
        tests += 1
        if contact(trial):
            current = trial
        else:
            stack.extend(children[group])
    return current, tests


def examine():
    k=1000
    require(test_case(tuple(range(k)),((499,999),))[:2] == ((499,999),38),
            "direct terminal example")
    full = (1<<k)-1
    remove,children,paths = build(k)
    counts = Counter()
    digest = sha256()
    selected = {(0,1),(0,999),(281,694),(998,999),(499,500),(499,999)}
    for i,j in combinations(range(k),2):
        pair = (1<<i)|(1<<j)
        def reply(on):
            return (on & pair) == pair
        found, contacts = locate(full,remove,children,reply)
        require(found == pair,'wrong pair')
        theoretical = 1+2*(paths[i]|paths[j]).bit_count()
        require(contacts == theoretical and contacts <= 39,'contact bound')
        if (i,j) in selected:
            original = test_case(tuple(range(k)),((i,j),))
            require(1+original[1]==contacts, 'set and bit field versions differ')
        counts[contacts] += 1
        digest.update(bytes((contacts,)))
    require(sum(counts.values()) == 499500 and max(counts) == 39,'incomplete placements')
    return dict(controls=k,placements=sum(counts.values()),contacts_including_first=dict(sorted(counts.items())),
                costs_in_lexicographic_pair_order_sha256=digest.hexdigest(),
                maximum_contact_example=[499,999],mismatches=0)


if __name__=='__main__':
    print(json.dumps(examine(), indent=2))
