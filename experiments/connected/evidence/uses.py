"""Crossed use of a registered end and of an old answer, then withdrawal."""
from itertools import permutations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cases import compare, deposit
from receiver import ends, replacements, ContactError
from outside import Device


def device(w, unary, conspicuous, default):
    g, h, z = w
    rules = {z: (0, (1-default,)), h: (int(unary), (default,)*(1+unary)),
             g: (2-unary, (default ^ int(conspicuous),)*(4-2*unary))}
    return Device(rules, default)


def register(w, dev):
    result, log, _ = compare(w, dev)
    probe = w[0]+w[-1]
    # Record one further occurrence separately. It never enters the parse.
    # The main receiver has itself tried this word before freezing.
    response = dev.reply(probe)
    assert any(s == probe and y == response for _, s, y in log)
    return dict(w=w, default=result['default'], old_bit=response,
                forms=result['forms'], end_rows=[ends(w, a) for a in result['forms']],
                log=log)


def use(w, end_row, saved_bit, default):
    # First route. The only access to the past is through supplied endpoints.
    copies = replacements(w, end_row, w[-1])
    # Second route. A designer's direct rule specific to this pair.
    g, h, z = w
    direct = [z, g+z if saved_bit != default else g+z+z, g+h+z]
    return dict(by_end=copies, by_bit=direct)


def crossed():
    ready = []
    for letters in permutations("ghz"):
        w = ''.join(letters)
        for d in (0, 1):
            for bright in (True, False):
                rows = [register(w, device(w, u, bright, d)) for u in (0, 1)]
                ready.append((w, d, bright, rows))
    deposit('04-prepared.jsonl.gz', ready)
    tests = []
    for w, d, bright, rows in ready:
        g, h, z = w
        both = ([z, g+z+z, w], [z, g+z, w])
        if not bright:
            assert rows[0] == rows[1]
            options = [replacements(w, e, z) for e in rows[0]['end_rows']]
            assert sorted(options) == sorted(both)
            tests.append(dict(w=w, default=d, available=options, limits='no decision'))
            continue
        for i in range(2):
            original, other = rows[i], rows[1-i]
            assert len(original['end_rows']) == 1
            copied = {}
            for name, use_other_end, use_other_bit in [
                    ('same', 0, 0), ('end', 1, 0), ('bit', 0, 1), ('both', 1, 1),
                    ('restored', 0, 0)]:
                row = list(original['end_rows'][0])
                if use_other_end:
                    row[1] = other['end_rows'][0][1]
                bit = (other if use_other_bit else original)['old_bit']
                received = use(w, row, bit, d)
                assert received['by_end'] == both[i ^ use_other_end]
                assert received['by_bit'] == both[i ^ use_other_bit]
                copied[name] = received
            dev = device(w, i, True, d)
            assert copied['same'] == copied['restored']
            tests.append(dict(w=w, default=d, unary=i, actual=copied,
                              middle_value=dev.reply(both[i][1])))
            assert tests[-1]['middle_value'] == 1-d
    deposit('04-crossed.jsonl.gz', tests)


def filter_wholes(forms, claimed):
    surviving = []
    for a in forms:
        try:
            for w in claimed:
                ends(w, a)
        except ContactError:
            continue
        surviving.append(a)
    return surviving


def matched():
    def apparatus(b, other=False):
        return Device(dict(q=(1 if b else 2, (0,)*(2 if b else 4)),
                           r=(2, (0, 1, 0, 0) if other else (0, 0, 0, 1)),
                           u=(int(b), (0,)*(1+b)), v=(0, (1,))), 0)
    w = 'qruvv'
    a, b = [apparatus(j) for j in (0, 1)]
    first, log, _ = compare(w, a)
    x, y, _ = compare(w, b)
    assert (first, log) == (x, y)
    assert len(first['forms']) == 2
    left, right = 'qvu', 'uqv'
    extra = {s: (a.reply(s), b.reply(s)) for s in (left, right)}
    assert all(pair == (0, 0) for pair in extra.values())
    assert sorted(left) == sorted(right)
    assert a.value(left) == 0 and b.value(right) == 0
    assert a.value(right) is None and b.value(left) is None
    old = compare('qruuv', a)
    assert old[0]['fixed'] == first['fixed'] and old[0]['forms'] == [a.arities()]
    # Identical alphabet and identical attempts when the guarantee is withdrawn.
    raw, raw_log, _ = compare('qruuv', a, catalogue_only=True, bound=4)
    assert (raw, raw_log) == compare('qruuv', b, catalogue_only=True, bound=4)[:2]
    assert raw['forms'] is None
    extra_forms = ([], [left], [left, right], [right], [], [left])
    current = first['forms']
    prepared = []
    for claims in extra_forms:
        by_order = filter_wholes(first['forms'], claims)
        by_counts = [r for r in first['forms'] if all(
            sum(r[letter] for letter in s) == len(s)-1 for s in claims)]
        current = filter_wholes(current, claims)
        assert len(by_counts) == 2
        prepared.append(dict(whole=claims, full=by_order, counts=by_counts, deletion=current))
    assert [len(p['full']) for p in prepared] == [2, 1, 0, 1, 2, 1]
    assert [len(p['deletion']) for p in prepared] == [2, 1, 0, 0, 0, 0]
    assert prepared[1]['full'] == [a.arities()]
    assert prepared[3]['full'] == [b.arities()]
    deposit("05-before.json", dict(old=first, readings=log, extra=extra, prepared=prepared,
                alternative_opening=old[0], untrusted=raw, untrusted_readings=raw_log))
    outputs = []
    for step in prepared:
        output = {name: [replacements(w, ends(w, f), 'v') for f in step[name]]
                  for name in ('full', 'counts', 'deletion')}
        outputs.append(output)
    assert outputs[1]['full'][0][1:3] == ['qvv', 'qrvvv']
    assert outputs[3]['full'][0][1:3] == ['qv', 'qrvv']
    assert outputs[1]['full'] == outputs[-1]['full']
    varied = []
    for j in (0, 1):
        d = apparatus(j, True)
        response, new_log, _ = compare(w, d)
        assert response['forms'] == [d.arities()]
        varied.append(dict(result=response, log=new_log, ruv=d.reply('ruv')))
    assert [p['ruv'] for p in varied] == [1, 0]
    deposit("05-use.json", dict(outputs=outputs, changed=varied))


if __name__ == '__main__':
    crossed()
    matched()
