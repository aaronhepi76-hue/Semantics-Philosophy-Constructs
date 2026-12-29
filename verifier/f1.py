"""Optional comparison with the original formal verifier. See README.md.

The ordinary check and test commands do not import external dependencies.
Only run this comparison with a trusted checkout of Computational-Semantics.
"""
import argparse
from collections import Counter
import gzip
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kernel as k
import records as r

VERSION = "1fe1c1452b334591dbfba8f62c6268b98324b0fc"
PAIRS = list(product((0,1), repeat=2))


def original(src):
    sys.path.insert(0, str(src.resolve(strict=True)))
    import fable_harness.ir as ir
    import fable_harness.kernel as lib
    for mod in (ir, lib):
        k.need(Path(mod.__file__).resolve().is_relative_to(src.resolve()), 'different verifier imported')

    def organization(org, names, count, components):
        ports = [ir.PortDecl(port_id=name, sort=ir.IntRangeSort(kind='int_range',lo=0,hi=top))
                 for name,top in zip(names,(count-1,1,1),strict=True)]
        declarations, relations = [], []
        for i,(tag,pairs) in enumerate(components):
            declarations.append(ir.CompDecl(comp_id=tag, footprint=[names[0],names[i+1]]))
            rows = [[ir.int_val(x),ir.int_val(y)] for x,y in sorted(pairs)]
            relations.append(ir.RelationEntry(comp_id=tag,edit_id='1',boundary_id='fixed',
                                               spec=ir.ExtRel(kind='ext_rel',rows=rows)))
        return ir.OrganizationIR(org_id=org,ports=ports,components=declarations,boundaries=['fixed'],
                                 identity_edit='1',edits=[ir.EditDecl(edit_id='1',repl=[],
                                 edit_tag=ir.EditIdentityTag(kind='identity'))],
                                 compose_table=[],relations=relations)

    def mapping(before,after,values):
        table = [([ir.int_val(i)],ir.int_val(v)) for i,v in enumerate(values)]
        return ir.PortMapEntry(target_port=after,source_ports=[before],expr_map=None,value_map=table)

    def decide(pairs):
        active = ['signs','visits']
        full = [('detail_'+c,{(j,row[i]) for j,row in enumerate(pairs)}) for i,c in enumerate(active)]
        separate = [(c,{(0,row[i]) for row in pairs}) for i,c in enumerate(active)]
        old = organization('Detail',['row','a','b'],len(pairs),full)
        new = organization('Separate',['key','A','B'],1,separate)
        trans = ir.TransportIR(
            transport_id='forget',src_org_id=old.org_id,dst_org_id=new.org_id,
            tau=[ir.EditMapEntry(src_edit='1',dst_edit='1')],
            sigma=[ir.BoundaryMapEntry(src_boundary='fixed',dst_boundary='fixed')],
            lam=[ir.AnchorMapEntry(model_comp=c,target_comps=['detail_'+c]) for c in active],
            pi=[mapping('row','key',[0]*len(pairs)),mapping('a','A',[0,1]),mapping('b','B',[0,1])])
        d,e = [lib.validate_static_and_algebra(org) for org in (old,new)]
        for side in active:
            ok, status, witness = lib.check_f1_single_subset(d,e,trans,[side],'1','fixed','1','fixed')
            k.need(ok is True, f'failed single {side}: {status} {witness}')
        f = lib.verify_f1_portfolio(d,e,trans,active,[('1','fixed')])
        if f.status == 'certified':
            return None
        c = f.counterexample
        k.need(f.status=='refuted' and getattr(c,'direction',None)=='backward'
               and sorted(c.subset_U)==active, f'unexpected verdict {f}')
        values = {b.port_id:b.value.value for b in c.y_witness}
        k.need(set(values)=={'key','A','B'} and values['key']==0,'wrong witness')
        return [values['A'],values['B']]
    return decide


def decode(observations):
    # Number whole lists locally. No value is compared across displays.
    left, right, pairs = set(),set(),set()
    for report in observations:
        s = tuple(tuple(item[:3]) for item in report)
        v = tuple((item[0],item[1],item[3]) for item in report)
        left.add(s)
        right.add(v)
        pairs.add((s,v))
    a,b = sorted(left),sorted(right)
    k.need(0<len(a)<=2 and 0<len(b)<=2,'outside the binary comparison')
    table = tuple(sorted((a.index(x),b.index(y)) for x,y in pairs))
    return table,a,b,pairs


def crosscheck(decide):
    """Compare all finite tables. Translate each witness using the original lists."""
    tests, index = [], {}
    for n in range(1,16):
        pairs = tuple(p for i,p in enumerate(PAIRS) if n >> i & 1)
        w = decide(pairs)
        d = r.dataset('examiner','one group','explicit table',
                      [r.row(i,'table',dict(a=x,b=y)) for i,(x,y) in enumerate(pairs)])
        direct = k.check(d,dict(op='separate',by=[],left='a',right='b'))
        extra = {(x,y) for x,_ in pairs for _,y in pairs}-set(pairs)
        k.need(len(extra)==direct['extra'] and
               (w is None)==(direct['finding']=='holds_on_rows'),'different decisions')
        if w is not None:
            k.need(k.key(w) in {k.key(list(p)) for p in extra},'wrong absent pair')
        index[pairs] = dict(table=[list(p) for p in pairs],f1='certified' if w is None else 'refuted',
                            missing_pair=w, direct_extra=len(extra), groups=0)
        tests.append(index[pairs])

    counts = Counter()
    last = None
    lines = gzip.decompress(r.Sources().raw(r.MOTION)).decode('utf8').splitlines()
    for line,raw in enumerate(lines,1):
        table,left,right,originals = decode(k.parse(raw)['observations'])
        case = index[table]
        case['groups'] += 1
        counts[case['f1']] += 1
        if case['missing_pair'] is not None:
            a,b = case['missing_pair']
            result = left[a],right[b]
            k.need(result not in originals,'translated witness found in original')
            if line==6441:
                last = dict(signs=[list(p) for p in left[a]], visits=[list(p) for p in right[b]])
    k.need(len(lines)==6441,'incomplete archive')
    return dict(single_calls=2*len(tests),joint_calls=len(tests),distinct_tables_in_file=len(
        [t for t in tests if t['groups']]),groups=dict(counts),tables=tests,line_6441=last)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description='Compare against an external trusted F1 checkout.')
    cli.add_argument('src',type=Path,help='src directory of Computational-Semantics at '+VERSION)
    print(json.dumps(crosscheck(original(cli.parse_args().src)),indent=2,sort_keys=True))
