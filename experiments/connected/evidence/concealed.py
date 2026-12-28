"""Outside apparatuses, with an explicit gap between a returned bit
and what can enter the parent. None of the private states go to join.py."""
from itertools import permutations, product
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cases import deposit
from receiver import run
from join import record_uses, group, strings, admit, route, apply


def state(w, version, force=False):
    """R is in {0..7} for the variant counting repeated pairs. Q is
    encoded by negative values. X is 99. None means malformed."""
    stack = []
    for c in reversed(w):
        if c == 'a':
            stack.append(0)
        elif c == 'q':
            if version == 'II':
                stack.append(-1)
            else:
                if not stack:
                    return None
                x = stack.pop()
                stack.append(-1-x if 0 <= x <= 7 else 99)
        else:
            assert c == 'p'
            if version == 'II':
                if len(stack)<2:
                    return None
                x, y = stack.pop(), stack.pop()
                stack.append(0 if force or (x == -1 and y == 0) else 99)
            else:
                if not stack:
                    return None
                x = stack.pop()
                if force:
                    stack.append(0)
                elif -8 <= x <= -1:
                    stack.append(min(-x, 7) if version == 'late' else 0)
                else:
                    stack.append(99)
    return stack[0] if len(stack)==1 else None


def response(w, version, extra=False, force=False):
    r = state(w, version, force)
    if r is None:
        return 0
    if extra and r < 0:
        return 2
    return int(0 <= r <= 7 and (version != 'late' or r != 6))


def translate(w, name):
    return w.translate(str.maketrans('pqa', name))


def make(version, name, polarity):
    def contact(text):
        w = text.translate(str.maketrans(name,'pqa'))
        return response(w, version) ^ polarity
    return contact


def audit():
    for w in strings("pqa", 9):
        good = w == "pq"*(len(w)//2) + "a"
        assert response(w,'I') == response(w,'II') == response(w,'late') == int(good)
    controls = {}
    for version in ("I","II"):
        contact = make(version,"pqa",0)
        result, log = run('pqa',contact)
        controls[version] = dict(binary_recipient=result, surveys=log,
          q_readout={s:response(s,version,extra=True) for s in ("q","qa","pqa")},
          force_p={s:response(s,version,force=True) for s in ("pa","pqq","pqa")},
          history={s:state(s,version) for s in ("p","q","a","qa","pqa","qpqa")})
    assert controls['I']['binary_recipient'] == controls['II']['binary_recipient']
    assert len(controls['I']['binary_recipient']['forms']) == 2
    assert [response("qa",v,extra=True) for v in ('I','II')] == [2,0]
    assert [response("pa",v,force=True) for v in ('I','II')] == [1,0]
    deposit("08-outside.json", controls)


def proof_representation(w):
    # Solely for the examiner. A nonempty path has at most one start.
    edges = {"p":"ST","q":"TS","a":"SF"}
    now = edges[w[0]]
    for c in w[1:]:
        add = edges[c]
        if now[-1] != add[0]:
            return "--"
        now = now[0]+add[1]
    return now


def validate(packet, name, flipped):
    alphabet = translate('pqa', name)
    parts = strings('pqa',2)
    refs = {s: admit(packet, translate(s,name)) for s in parts}
    mapping = {}
    for s,k in refs.items():
        assert mapping.setdefault(k, proof_representation(s)) == proof_representation(s)
    # Check the multiplication rule on representatives independently of
    # the survey. Equality for every longer word follows by induction.
    assert len(mapping) == len(set(mapping.values())) == 7
    table = packet["operation"]
    assert all(packet["outlet"][k] == (int(pair=="SF") ^ flipped) for k,pair in mapping.items())
    assert all(mapping[table[i][j]] == proof_representation(u+v)
               for u,i in refs.items() for v,j in refs.items())
    for i,j,k in product(range(len(table)),repeat=3):
        assert table[table[i][j]][k] == table[i][table[j][k]]
    return mapping


def observe():
    modes = ('alone','left','right','one_side','both_short','both')
    deliveries = []
    preparations = []
    for chars in permutations('pqa'):
        name = ''.join(chars)
        for d in (0,1):
            data = record_uses(name,make('I',name,d))
            assert data == record_uses(name,make('II',name,d))
            assert data == record_uses(name,make('late',name,d))
            assert max(map(len,data[-1])) == 8 and len(data[-1]) == 9840
            methods = {mode:group(data,mode) for mode in modes}
            packet = methods['both']['ready']
            validate(packet,name,d)
            preparations.append(dict(name=name, flip=d, packet=packet))
            if name=='pqa' and d==0:
                deliveries = list(data[-1].items())
                deposit('08-grouping.json', methods)
                print('classes, recorded problems',
                      {key:(v['count'], len(v['issues'])) for key,v in methods.items()})
    deposit('08-contacts.jsonl.gz', deliveries)
    deposit('08-prepared.json', preparations)
    return preparations


def reuse(preparations):
    from copy import deepcopy
    pending = []
    for saved in preparations:
        name, d, packet = saved["name"], saved["flip"], saved["packet"]
        index = lambda s: admit(packet, translate(s,name))
        left, right = 'pqpqp','pqpqa'
        l, r = index(left), index(right)
        middle = {s:index(s) for s in strings('pqa',3) if len(s)==3}
        unequal = {'qpq':'qqp','qqp':'qpq'}
        assert index('q') == index('qpq') != index('qqp')
        # Only already-formed references, combination, and output ports
        # enter the route. Keep the actual later words outside it.
        restricted = {k:packet[k] for k in ('operation','outlet')}
        change = deepcopy(restricted)
        change['operation'][l][index('qpq')] = restricted['operation'][l][index('qqp')]
        for piece, ref in middle.items():
            normal = route(restricted, (l, ref, r))
            switched = route(restricted, (l, middle[unequal.get(piece,piece)], r))
            same = route(restricted, (l, index('q') if piece=='qpq' else ref, r))
            changed = route(change, (l, ref, r))
            restored = route(restricted, (l, ref, r))
            assert normal == same == restored
            assert (normal != switched) == (piece in unequal)
            assert (changed != normal) == (piece == 'qpq')
            pending.append(dict(name=name, flip=d, middle=piece, word=translate(left+piece+right,name),
                         inputs=[l,ref,r], normal=normal, switch=switched, equal=same,
                         changed_entry=changed, restored=restored))
    deposit('09-before.jsonl.gz', pending)
    delivered = []
    for i,item in enumerate(pending):
        text = item['word']
        assert len(text) == 13
        values = [make(v,item['name'],item['flip'])(text) for v in ('I','II','late')]
        assert item["normal"] == values[0] == values[1]
        assert (item["normal"] != values[2]) == (item['middle']=='qpq')
        delivered.append(dict(index=i, replies=values))
    deposit('09-after.jsonl.gz', delivered)


if __name__ == "__main__":
    audit()
    reuse(observe())
