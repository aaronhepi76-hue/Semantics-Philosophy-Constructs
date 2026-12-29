"""Intervene at specific points of the live use, with controls and recovery."""
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from after import Arithmetic, Colour, Recipient
from before import file_earlier, SITES
from every import B, C, FIRST, SECOND, present


PALETTE = ('blue', 'green', 'gold')
MONO = ('grey',) * 3


def route(ada, name='Dax', colours=PALETTE):
    saved = ada.routes.get(name)
    status, act = present(ada, 'Look ' + name)
    if act is None:
        assert saved is None
        return dict(status=status)
    assert act.via is saved
    # The particular target has been set before the fresh signal is offered.
    site, signal = Colour(colours).receive(act)
    assert site == saved.site
    return dict(status=status, read=SITES[site], via_saved=act.via is saved, signal=signal)


def describe(ada):
    names = [c.split('/')[1] for c in ada.joint.columns[3:]]
    return dict(earlier=ada.filing.display(ada.off), names=names,
                worlds=[dict(placement=row[:3], sites=[SITES[i] for i in row[3:]],
                             counts=[row[i] for i in row[3:]]) for row in ada.rows],
                ready={n: SITES[r.site] for n, r in ada.routes.items()},
                status={n: ada.status(n) for n in ada.names})


def renewals():
    observations = {}
    for tag, raw in [('B', B), ('C', C)]:
        earlier = file_earlier(raw)
        ada = Recipient(earlier, Arithmetic())
        assert not ada.routes and not ada.names
        present(ada, FIRST)
        first = describe(ada)
        assert len(ada.rows) == 2 and not ada.routes
        present(ada, SECOND)
        initial_pointer = ada.routes['Dax']
        full = describe(ada)
        assert full['ready'] == {'Dax': 'right', 'Bim': 'middle', 'Ker': 'left'}
        complete = route(ada)
        steps = []
        for off in (1, 3, 1, 0):
            ada.refresh(off)
            state = describe(ada)
            response = route(ada)
            steps.append(dict(suspended=off, **state, result=response))
            if off == 3 and tag == 'B':
                assert response == {'status': 'open'} and 'Dax' not in ada.routes
            else:
                assert response == complete
        assert ada.routes['Dax'] is not initial_pointer
        assert describe(ada) == full and ada.filing is earlier
        observations[tag] = dict(receipts=raw, earlier_rows=earlier.evidence.rows,
                                 first_claim=first, second_claim=full, result=complete,
                                 all_single_suspensions=[earlier.display(w) for w in (1, 2, 4)],
                                 without_repeating_words=steps)
    for key in ('first_claim', 'second_claim', 'result', 'all_single_suspensions'):
        assert observations['B'][key] == observations['C'][key]
    return observations


def pointing():
    earlier = file_earlier(B)
    cases = {}
    for site, answer in [(None, None), (1, 'left'), (2, 'middle'), (0, 'conflict')]:
        ada = Recipient(earlier, Arithmetic(), off=4)
        present(ada, FIRST)
        if site is not None:
            assert present(ada, 'Dax is here', site) == ('pointed', site)
        start = describe(ada)
        ada.refresh(0)
        end = describe(ada)
        response = route(ada, 'Bim')
        if answer == 'conflict':
            assert response['status'] == 'conflict'
        elif answer is None:
            assert response['status'] == 'open'
        else:
            assert response['read'] == answer
        cases['no point' if site is None else SITES[site]] = dict(
            before=start, after=end, result=response)
    free, fixed = (cases[k]['before']['worlds'] for k in ('no point', 'middle'))
    assert len(free) == 4 and len(fixed) == 2
    for key in ('placement', 'counts'):
        assert {tuple(w[key]) for w in free} == {tuple(w[key]) for w in fixed}
    return cases


def reference():
    earlier = file_earlier(B)
    ada = Recipient(earlier, Arithmetic())
    assert 'Dax' not in ada.routes
    present(ada, FIRST)
    assert 'Dax' not in ada.routes
    present(ada, SECOND)
    ref = ada.routes['Dax']
    original = (ada.filing, ada.off, ada.joint, ada.rows, ada.names, ada.routes['Bim'])
    facts = {}
    for label, site in (('original', 2), ('redirected', 0), ('restored', 2)):
        if label == 'original':
            assert ref.site == site
        else:
            ref.site = site
        assert ada.routes['Dax'] is ref
        assert original == (ada.filing, ada.off, ada.joint, ada.rows, ada.names, ada.routes['Bim'])
        facts[label] = dict(dax=route(ada), same_colour=route(ada, colours=MONO),
                            bim=route(ada, 'Bim'))
        assert facts[label]['dax']['read'] == SITES[site]
        assert facts[label]['bim']['read'] == 'middle'
        assert facts[label]['same_colour']['signal'] == 'grey'
    assert facts['original'] == facts['restored']
    # A history or placement reader can rebuild the correct site independently.
    ref.site = 0
    before = route(ada)
    recomputed = {row[ada.joint.columns.index('name/Dax')] for row in ada.rows}
    assert recomputed == {2} and before['read'] == 'left'
    ada.refresh(0)
    assert ada.routes['Dax'] is not ref
    assert route(ada) == facts['original']['dax']
    facts['after_refresh'] = route(ada)
    assert route(ada, colours=('blue', 'green', 'white'))['signal'] == 'white'
    return facts


def language():
    original = file_earlier(B)
    cases = {}
    for tag, claims, result in [
        ('quote_first', ('Quote ' + FIRST, SECOND), 'unknown'),
        ('quote_second', (FIRST, 'Quote ' + SECOND), 'open'),
        ('new_subject', (FIRST, 'Ker has one more than Dax'), 'middle'),
        ('clash', (FIRST, SECOND, 'Ker has one more than Dax'), 'conflict'),
        ('reversed', (SECOND, FIRST), 'right'),
        ('fewer', tuple(s.replace('more', 'fewer') for s in (FIRST, SECOND)), 'left')]:
        ada = Recipient(original, Arithmetic())
        treatments = [present(ada, s)[0] for s in claims]
        if tag.startswith('quote'):
            assert 'quoted' in treatments
        reply = route(ada)
        assert reply.get('read', reply['status']) == result
        cases[tag] = dict(words=claims, treatment=treatments, final=describe(ada), contact=reply)
    return cases


def changed_terms():
    original = file_earlier(C)
    cases = {}
    down = lambda trace: (trace[0], trace[0] - 1)
    edit = lambda term: (term[0], term[1], '-', term[3], term[4])
    for tag, engine, outcome in (
        ('normal', Arithmetic(), 'right'),
        ('veto_would_agree', Arithmetic(return_line=lambda t: (2, 2) if t[0] == 2 else t), 'conflict'),
        ('new_assignment', Arithmetic(return_line=lambda t: (2, 1) if t[0] == 2 else t), 'open'),
        ('beyond_a_unit', Arithmetic(return_line=lambda t: (1, 3) if t[0] == 1 else t), 'right'),
        ('return_only', Arithmetic(return_line=down), 'left'),
        ('term_only', Arithmetic(term_line=edit), 'left'),
        ('missing', Arithmetic(return_line=lambda t: None), 'missing'),
        ('combined', Arithmetic(combined=True, return_line=down, term_line=edit), 'right'),
        ('restored', Arithmetic(), 'right')):
        ada = Recipient(original, engine)
        result, details = present(ada, FIRST)
        after_first = describe(ada)
        first_pairs = {tuple(w['counts']) for w in after_first['worlds']}
        if tag == 'new_assignment':
            assert first_pairs == {(1, 2), (2, 1)}
        elif tag == 'beyond_a_unit':
            assert first_pairs == {(3, 1), (3, 2)}
        elif tag == 'veto_would_agree':
            assert first_pairs == {(2, 1)}
        if tag == 'term_only':
            assert [s['operand'] for s in details] == [0, 1, 2]
            assert all(s['sent'][2] == '+' and s['delivered_term'][2] == '-' for s in details)
        if tag == 'return_only':
            assert [s['operand'] for s in details] == [0, 1, 2]
            assert [s['evaluated'][1] for s in details] == [2, 3, 4]
        if tag == 'missing':
            assert result == 'missing'
        elif tag not in ('new_assignment', 'beyond_a_unit'):
            assert present(ada, SECOND)[0] == 'asserted'
        response = route(ada)
        assert response.get('read', response['status']) == outcome, (tag, response)
        assert original.display() == ((1, 2, 3),)
        cases[tag] = dict(first=after_first, terms_of_first=details, final=describe(ada),
                          old_still_works=original.display(), contact=response)
    assert cases['normal'] == cases['restored']
    return cases


if __name__ == '__main__':
    print(json.dumps({
        'key': 'Receipt and site indices start at 0. A suspension value has bit i for receipt i.',
        'unchanged_words': [FIRST, SECOND], 'receipts': renewals(),
        'points': pointing(), 'reference': reference(),
        'utterances': language(), 'calculation': changed_terms()
    }, indent=2, sort_keys=True))
