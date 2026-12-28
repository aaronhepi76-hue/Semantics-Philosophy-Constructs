"""Use a resettable contact without a preliminary list of all pair readings.

See plan/AFTER-REFUSAL.md. A follow-up on known fixtures. No use of names,
full wiring, scoring, or examiner outputs in proceed() or propose().
"""
from collections import Counter
import json
import gzip
from one_list import assignment, require, long_input, RECORDS


def propose(k, events, groups, fixed=()):
    """One compatible setting or None. Only the recorded groups are available."""
    pairs = tuple(g for g in groups if len(g) == 2)
    triple = [g for g in groups if len(g) == 3]
    require(len(triple) <= 1 and len(pairs) + len(triple) == len(groups), "unsupported groups")
    # To avoid all three being on, at least one must be off.
    branches = [((i, 0),) for i in triple[0]] if triple else [()]
    for extra in branches:
        values, _, _ = assignment(k, events, pairs, 1, tuple(fixed)+extra)
        if values is not None:
            return tuple(i for i, on in enumerate(values[2*k:]) if on)
    return None


def proceed(k, events, contact, previously=(), force_first=None, log=None):
    """One start. Returns possible zero, possible one, groups, proposals, diagnostics.

    A row is recorded before the simulated copy replies. Temporary records
    are discarded unless a log is requested. A new input list never reads
    a transcript of the examiner's comparisons.
    """
    groups = list(previously)
    attempts = diagnostics = 0

    def read(kind, setting):
        row = dict(kind=kind, on=setting)
        if log is not None:
            log.append(row)
        reply = contact(setting)
        require(reply in (0, 1), 'nonbinary reply')
        row['refused'] = int(reply)
        return bool(reply)

    def close(zero, one):
        if log is not None:
            log.append(dict(possible_zero=zero, possible_one=one, retained=tuple(groups)))
        return zero, one, tuple(groups), attempts, diagnostics

    fixed = ()
    if force_first is not None:
        fixed = tuple((i, int(i in force_first)) for i in range(k))
    current = propose(k, events, groups, fixed)
    if force_first is not None:
        require(current == tuple(force_first), 'designated first proposal is incompatible')
    if current is None:
        zero = bool(groups) and propose(k, events, ()) is not None
        return close(zero, False)
    # An initial proposal made under the present rules also witnesses final 0.
    while current is not None:
        attempts += 1
        if not read('proposal', current):
            return close(True, True)
        reduced = current
        for i in current:
            subset = tuple(x for x in reduced if x != i)
            diagnostics += 1
            if read('diagnostic deletion', subset):
                reduced = subset
        require(len(reduced) in (2, 3), 'an observed minimal group is outside the model')
        require(reduced not in groups, 'a known refusal was proposed again')
        require(len(reduced) == 2 or all(len(g) != 3 for g in groups), 'additional triple')
        groups.append(reduced)
        if log is not None:
            log.append(dict(added=reduced))
        current = propose(k, events, groups)
    return close(True, False)


# The following functions belong to the examiner, separate from the process.
def device(wiring):
    wired = tuple(tuple(g) for g in wiring)
    def contact(on):
        return int(any(all(x in on for x in g) for g in wired))
    return contact


def checked(k, events, wiring, expected=None, previously=(), force_first=None, trace=False):
    history = [] if trace else None
    zero, one, groups, acts, diagnostics = proceed(k, events, device(wiring), previously, force_first, history)
    require(all(tuple(g) in wiring for g in groups), "not a true minimal group")
    require(len(set(groups)) == len(groups) and len(groups) <= len(wiring), 'group count')
    require(acts <= 1 + len(wiring) - len(previously), 'too many contacts')
    require(diagnostics <= k * (len(groups)-len(previously)), 'too many deletions')
    require(acts == int(one) + len(groups)-len(previously), 'wrong number of refusals')
    if expected is not None:
        require((zero, one) == expected, f'contact difference {(zero,one)} vs {expected}')
    return dict(zero=zero, one=one, groups=groups, attempts=acts, diagnostics=diagnostics, log=history)


def controls():
    rows = json.loads(gzip.decompress((RECORDS/'seven-controls-640.json.gz').read_bytes()))
    p = rows[2]['input']
    events = tuple(e for j,e in enumerate(p['events']) if (265 >> j) & 1)
    wired = tuple(map(tuple, p['gates']))+(tuple(p['hidden']),)
    # Recreate the earlier refused attempt, then remove the fixed-setting grant.
    first = tuple(json.loads((RECORDS/'worked-contacts.json').read_bytes())['actions'][0])
    third = checked(7, events, wired, (True, True), force_first=first, trace=True)
    result = {'previously_failed_proposal': first, 'new_run': third}
    # Hold all readings constant except the third. Only groups cross the boundary.
    ev = ((1,1,1), (3,3,1), (5,5,1))
    alternatives = (((0,1),), ((0,2),))
    initial = [checked(3, ev, w, (True,False), trace=True) for w in alternatives]
    kept = tuple(item['groups'] for item in initial)
    before = []
    for copy in [kept, kept[::-1], kept]:
        # No contact is given to propose(). Fix both outcomes before checking either.
        before.append(tuple(propose(3, ev[:2], g) for g in copy))
    require(before == [(None, (0,1)), ((0,1), None), (None, (0,1))], 'use of retained group')
    replies = [[None if setting is None else device(wire)(setting)
                for wire,setting in zip(alternatives, turns)] for turns in before]
    require(replies == [[None,0],[1,None],[None,0]], 'swapped output check')
    result['withdrawal_and_exchange'] = dict(full=initial, proposals_before_new_replies=before,
                                           refusal_if_attempted=replies)
    # Negative control. The third switch cancels a refusal.
    def cancels(on):
        return int(0 in on and 1 in on and 2 not in on)
    history = []
    now = proceed(3, ev[:2], cancels, force_first=(0,1), log=history)
    require(now[:2] == (True,False) and cancels((0,1,2)) == 0, "loss of persistence control")
    require(propose(3, ev[:2], (), ((0,1),(1,1),(2,1))) == (0,1,2), 'witness compatibility')
    result['outside_assumption'] = dict(wrong_exclusion=history, allowed_setting=(0,1,2))
    return result


def thousand():
    k, events = long_input(498)
    apparatus = ((0,1),)
    first = checked(k, events, apparatus, (True,False))
    require(first['groups'] == apparatus, 'forced conflict not isolated')
    removals = Counter()
    for i in range(len(events)):
        follow = checked(k, events[:i]+events[i+1:], apparatus, (True,True), previously=first['groups'])
        removals['withdrawals'] += 1
        removals['proposals'] += follow['attempts']
        removals['diagnostics'] += follow['diagnostics']
    require(removals['proposals'] == 1001 and removals['diagnostics'] == 0, 'chain replay')
    return dict(first=first,individual_withdrawals=dict(removals))


if __name__ == "__main__":
    print(json.dumps(dict(seven_and_intervention=controls(), chain=thousand()),indent=2))
