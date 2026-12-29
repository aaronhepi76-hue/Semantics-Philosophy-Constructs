"""Finite checks over explicit records of one recipient at one cut.

There is no import of a study, no path lookup from claims and no evaluation of
instructions from data. Treat view and answer assignments as hypotheses.
"""
import json
from collections import defaultdict
from itertools import combinations


class Invalid(ValueError):
    """The record or the question is not in the declared finite language."""


def need(test, message):
    if not test:
        raise Invalid(message)


def name(value, where):
    need(type(value) is str and value.strip() and value.strip() == value,
         f'{where} needs a nonempty trimmed string')
    literal(value, where)


def fields(value, required, optional=(), where='object'):
    need(type(value) is dict, f'{where} needs an object')
    need(all(type(k) is str for k in value), f'{where} requires string keys')
    missing = set(required) - value.keys()
    extra = value.keys() - set(required) - set(optional)
    need(not missing and not extra, f'{where} missing {sorted(missing)}, unexpected {sorted(extra)}')


def literal(value, where):
    """Null means no data here. Report observed absence with an explicit value."""
    if type(value) is str:
        try:
            value.encode("utf8")
        except UnicodeEncodeError as e:
            raise Invalid(where + ' contains invalid Unicode') from e
        return
    if type(value) in (int, bool):
        return
    if type(value) is list:
        for x in value:
            literal(x, where)
        return
    if type(value) is dict:
        for k, x in value.items():
            name(k, where)
            literal(x, where)
        return
    raise Invalid(f'{where} contains missing or unsupported data. Use explicit observed values.')


def unique(keys, where):
    need(type(keys) is list and len({key(x) for x in keys}) == len(keys),
         f'{where} needs a list without duplicates')


def key(value):
    """JSON values are typed. A zero, false and '0' must stay different."""
    return json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False, separators=(',', ':'))


def parse(text):
    def pairs(items):
        result = {}
        for k, v in items:
            need(k not in result, f'duplicate JSON field {k!r}')
            result[k] = v
        return result

    def bad(s):
        raise Invalid(f'nonfinite number {s!r}')
    return json.loads(text, object_pairs_hook=pairs, parse_constant=bad)


def validate(data):
    fields(data, ['recipient', 'cut', 'scope', 'rows'], where='record')
    for k in ('recipient', 'cut', 'scope'):
        name(data[k], k)
    rows = data['rows']
    need(type(rows) is list and rows, 'no cases to check')
    seen = set()
    for r in rows:
        fields(r, ['id', 'source', 'view', 'answers'], ['arrivals', 'context'], 'row')
        for k in ('id', 'source'):
            name(r[k], k)
        rid = r['id']
        need(rid not in seen, f'duplicate case {rid!r}')
        seen.add(rid)
        for k in ('view', 'answers'):
            need(type(r[k]) is dict, f'{rid} needs {k} as an object')
            literal(r[k], f'{rid} {k}')
            need(r[k].keys() == rows[0][k].keys(), f'{rid} inconsistent fields in {k}')
        for k, values in r['answers'].items():
            unique(values, f'{rid} acceptable answers for {k}')
            need(values, f'{rid} empty answer set for {k}')
        if 'arrivals' in r:
            arrival = r['arrivals']
            need(type(arrival) is list, f'{rid} needs a list of consumed messages')
            for m in arrival:
                need(type(m) is list and len(m) == 2, f'{rid} malformed consumed message')
                name(m[0], 'inlet')
                literal(m[1], f'{rid} arrival')
        if 'context' in r:
            need(type(r['context']) is dict, f'{rid} context must be a dictionary')
            literal(r['context'], rid + ' context')
    return rows


def project(row, names):
    return {k: row['view'][k] for k in names}


def identity(row):
    return {'id': row['id'], 'source': row['source']}


def bunches(rows, names):
    groups = defaultdict(list)
    for r in rows:
        groups[key(project(r, names))].append(r)
    return groups


def common(answers):
    result = None
    for a in answers:
        result = a if result is None else result & a
        if not result:
            break
    return result


def conflict(groups, limit):
    """Look across all failed groups in order of witness size, up to a budget."""
    # Equal answer sets in one group cannot both be needed in a smallest witness.
    choices = []
    for rows in groups:
        different = {}
        for r, a in rows:
            different.setdefault(a, (r, a))
        choices.append(list(different.values()))
    fallback = min(choices, key=len)
    for n in range(2, len(fallback) + 1):
        for group in choices:
            for subset in combinations(group, n):
                if limit <= 0:
                    return [r for r, _ in fallback], False
                limit -= 1
                if not common(a for _, a in subset):
                    return [r for r, _ in subset], True
    raise Invalid('internal inconsistency finding a conflicting group')


def possible(rows, names, want, limit=50000):
    groups = bunches(rows, names)
    failed = []
    for same in groups.values():
        sets = [(r, frozenset(key(x) for x in r['answers'][want])) for r in same]
        if not common(a for _, a in sets):
            failed.append(sets)
    result = dict(groups=len(groups), conflicting=len(failed),
                  shared_views=sum(len(g) > 1 for g in groups.values()),
                  constant_possible=bool(common(frozenset(key(x) for x in r['answers'][want])
                                                for r in rows)))
    if not failed:
        return 'holds_on_rows', result
    subset, smallest = conflict(failed, limit)
    result['witness'] = dict(view=project(subset[0], names), smallest=smallest,
                             cases=[dict(**identity(r), acceptable=r['answers'][want],
                                         **({'examiner_context': r['context']} if 'context' in r else {}))
                                    for r in subset])
    return 'counterexample', result


def matches(rows, field, want):
    misses = [r for r in rows if key(r['view'][field]) not in {key(v) for v in r['answers'][want]}]
    if not misses:
        return 'holds_on_rows', {'different': 0}
    r = misses[0]
    return 'counterexample', dict(different=len(misses),
        witness=dict(**identity(r), actual=r['view'][field], acceptable=r['answers'][want]))


def received(rows, ports):
    """A missing record and a covered interval containing no receipt differ."""
    unknown = [r for r in rows if 'arrivals' not in r]
    fails = []
    for r in rows:
        if 'arrivals' not in r:
            continue
        actual = {m[0] for m in r['arrivals']}
        if (ports and not set(ports) <= actual) or (not ports and actual):
            fails.append(r)
    stats = dict(matching=len(rows)-len(fails)-len(unknown),
                 different=len(fails), unrecorded=len(unknown))
    if unknown:
        stats['not_recorded'] = identity(unknown[0])
    if fails:
        r = min(fails, key=lambda t: len(t['arrivals']))
        w = dict(**identity(r), consumed=r['arrivals'],
                 missing=sorted(set(ports) - {p for p, _ in r['arrivals']}))
        if 'context' in r:
            w['examiner_context'] = r['context']
        return 'counterexample', dict(**stats, witness=w)
    if not unknown:
        stats['example'] = dict(**identity(rows[0]), consumed=rows[0]['arrivals'])
    return ('undetermined' if unknown else 'holds_on_rows'), stats


def separate(rows, by, left, right):
    """Check a product of the two projections within each key, ignoring multiplicity."""
    groups = bunches(rows, by)
    original = extra = affected = 0
    example = None
    for group in groups.values():
        a, b, seen = {}, {}, set()
        for r in group:
            x, y = key(r['view'][left]), key(r['view'][right])
            a.setdefault(x, r)
            b.setdefault(y, r)
            seen.add((x, y))
        missing = len(a) * len(b) - len(seen)
        original += len(seen)
        extra += missing
        affected += bool(missing)
        if missing and example is None:
            x, y = next((x, y) for x in a for y in b if (x, y) not in seen)
            example = dict(group=project(group[0], by),
                           invented={left: a[x]['view'][left], right: b[y]['view'][right]},
                           sources=[dict(**identity(r), original=project(r, [left, right]))
                                    for r in (a[x], b[y])])
    info = dict(groups=len(groups), affected=affected, original=original, extra=extra)
    if example:
        return 'counterexample', dict(**info, witness=example)
    return 'holds_on_rows', info


def check(data, claim):
    """Evaluate one explicit claim. Expected outcomes are never input here."""
    rows = validate(data)
    need(type(claim) is dict, 'claim needs an object')
    op = claim.get('op')
    args = {'possible': ['from', 'want'], 'matches': ['field', 'want'],
            'received': ['ports'], 'quiet': [], 'separate': ['by', 'left', 'right']}
    need(type(op) is str and op in args, 'unrecognised operation')
    fields(claim, ['op', *args[op]], where='claim')
    for k in args[op]:
        many = k in ('from', 'by', 'ports')
        values = claim[k] if many else [claim[k]]
        if many:
            need(type(values) is list, f'{k} needs a list')
        for field in values:
            name(field, k)
            if k != 'ports':
                region = 'answers' if k == 'want' else 'view'
                need(field in rows[0][region], f'{field!r} is unavailable in {region}')
        if many:
            unique(values, k)
    if op == 'possible':
        finding, details = possible(rows, claim['from'], claim['want'])
    elif op == 'matches':
        finding, details = matches(rows, claim['field'], claim['want'])
    elif op in ('quiet', 'received'):
        ports = claim.get('ports', [])
        need(op == 'quiet' or ports, 'name at least one required inlet')
        finding, details = received(rows, ports)
    else:
        by, left, right = claim['by'], claim['left'], claim['right']
        need(left != right and not set(by).intersection([left, right]),
             'choose distinct fields for grouping and both sides')
        finding, details = separate(rows, by, left, right)
    return dict(finding=finding, claim=claim, recipient=data['recipient'],
                cut=data['cut'], scope=data['scope'], rows=len(rows), **details)


def minimal_views(data, claim):
    """All inclusion-minimal sufficient fixed projections among the offered fields."""
    initial = check(data, claim)
    need(claim['op'] == 'possible', 'only for a possible-answer question')
    names = claim['from']
    need(len(names) <= 10, 'restrict the fixed-subset search to at most ten fields')
    if initial['finding'] == 'counterexample':
        return []
    rows = data['rows']
    kept = []
    for n in range(len(names)+1):
        for choice in combinations(names, n):
            if any(s <= set(choice) for s in kept):
                continue
            if all(common(frozenset(key(v) for v in r['answers'][claim['want']]) for r in group)
                   for group in bunches(rows, choice).values()):
                kept.append(set(choice))
    return [[x for x in names if x in s] for s in kept]

def exact_marks(data, claim):
    """Minimum alphabet for a supplement, if a recorder knows the exact answer.

    Different acceptable alternatives require another problem. Here every
    answer is a singleton. The alphabet may be reused in different views.
    """
    check(data, claim)
    need(claim['op']=='possible', 'only possible-answer claims take a supplement')
    want, names = claim['want'], claim['from']
    rows = data['rows']
    need(all(len(r['answers'][want])==1 for r in rows),
         'marks require one exact answer per case')
    grouped = bunches(rows, names)
    codes = {}
    distribution = defaultdict(int)
    widest = []
    for view, same in grouped.items():
        representative = {}
        for r in same:
            representative.setdefault(key(r['answers'][want][0]), r)
        table = sorted(representative)
        codes[view] = {target: i for i, target in enumerate(table)}
        distribution[str(len(table))] += 1
        if len(table)>len(widest):
            widest = [representative[t] for t in table]
    decoder = {(v,n): target for v, table in codes.items() for target,n in table.items()}
    # The recorder is external. It can see the correct answer before loss.
    for r in rows:
        view, target = key(project(r,names)), key(r['answers'][want][0])
        mark = codes[view][target]
        need(decoder[view,mark] == target, 'failed to recover an answer')
    return dict(width=len(widest), histogram=dict(distribution),
                view=project(widest[0],names), reconstructed=len(rows),
                example=[dict(**identity(r),mark=i,required=r['answers'][want][0])
                         for i,r in enumerate(widest)])
