"""Package earlier records. Never import an experiment or execute Ada."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from library import catalogue,FILES,ROOT,source
from age_proof import certify

def encode(data, *, canonical=False):
    return json.dumps(data,sort_keys=canonical,ensure_ascii=False,separators=(',',':'))

def digest(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()

def part(name):
    return (HERE/name).read_text(encoding='utf-8')

def package():
    book=json.loads((ROOT/'memory/studies.json').read_bytes())
    index={id:dict(title=r['title'],aliases=r['aliases'],comparison=r['comparison'],
                   studies=[k for k in r['depends'] if k in book],
                   paths=[p for p in r['refs'] if not p.startswith('memory/')])
           for id,r in book.items()}
    cases=catalogue()
    for c in cases:
        assert c['study'] in index
        if c['id']=='uses':
            c['ageOrders']=certify(c['whole'])
            c['ageEvidence']={k:source(f'experiments/late-reading/evidence/pairs/{k}.csv')
                              for k in ['starts','later']}
        c['fingerprint']=digest(encode(c,canonical=True))
    data=dict(format='ada-inquiry-2',cases=cases,sources=dict(sorted(FILES.items())),
              logic=digest(part('reason.js')+'\n'+part('readings.js')+'\n'+part('equality.js')+'\n'+part('blanks.js')+'\n'+part('orders.js')+'\n'+part('occasion.js')+'\n'+part('gaps.js')+'\n'+part('challenge.js')+'\n'+part('plan.js')+'\n'+part('tables.js')+'\n'+part('carry.js')+'\n'+part('examples.js')+'\n'+part('refine.js')+'\n'+part('stages.js')+'\n'+part('transition.js')+'\n'+part('ask-reader.js')+'\n'+part('replies.js')+'\n'+part('age-check.js')),index=index)
    data['review']=json.loads((ROOT/'memory/trace/claims.json').read_bytes())
    # Saved questions keep their original comparison logic. A review notice
    # also identifies the selector and the actual reader packaged with it.
    data['reader']=digest(encode({p.name:part(p.name) for p in
                            [HERE/'review.js',HERE/'recalculate.js',HERE/'reader.html',*HERE.glob('reader*.js')]},canonical=True))
    data['edition']=digest(encode(data,canonical=True))
    return data

def html(src):
    template=part('reader.html')
    labels=json.loads(src)['cases']
    assert all(c['id'].isalnum() for c in labels)
    template=template.replace('<!-- ROUTES -->',''.join('<span hidden id="'+c['id']+'"></span>' for c in labels) + '<span hidden id="ages"></span><span hidden id="repair"></span><span hidden id="words"></span><span hidden id="changes"></span><span hidden id="passage"></span><span hidden id="rectangle"></span><span hidden id="lookup"></span><span hidden id="replies"></span><span hidden id="regroup"></span><span hidden id="seven"></span><span hidden id="repeated"></span><span hidden id="twogroups"></span><span hidden id="revision"></span><span hidden id="keep"></span><span hidden id="table"></span><span hidden id="bounds"></span>')
    for slot,name in [('STYLE','reader.css'),('TABLES','tables.js'),('CARRY','carry.js'),('STAGES','stages.js'),('TRANSITION','transition.js'),('ASK','ask-reader.js'),('REPLIES','replies.js'),('AGE_CHECK','age-check.js'),('EXAMPLES','examples.js'),('REFINE','refine.js'),('READINGS','readings.js'),('EQUALITY','equality.js'),('GAPS','gaps.js'),('BLANKS','blanks.js'),('ORDERS','orders.js'),('OCCASION','occasion.js'),('CHALLENGE','challenge.js'),('PLAN','plan.js'),('BOUNDS','bounds.js'),('ENGINE','reason.js'),('REVIEW','review.js'),('RECALCULATE','recalculate.js'),('UI','reader.js')]:
        assert template.count('/*APP_'+slot+'*/')==1
        text=part(name)
        if slot=='STYLE':text+='\n'+part('occasion.css')
        if slot=='UI':
            assert text.count('/*GAP_VIEW*/')==1
            text=text.replace('/*GAP_VIEW*/',part('reader-gaps.js'))
            text=text.replace('/*BLANKS_VIEW*/',part('reader-blanks.js'))
            text=text.replace('/*ORDERS_VIEW*/',part('reader-orders.js'))
            text=text.replace('/*OCCASION_VIEW*/',part('reader-occasion.js'))
            assert text.count('/*PLAN_VIEW*/')==1
            text=text.replace('/*PLAN_VIEW*/',part('reader-plan.js'))
            text=text.replace('/*BOUNDS_VIEW*/',part('reader-bounds.js'))
            text=text.replace('/*REVIEW_VIEW*/',part('reader-review.js'))
            text=text.replace('/*TABLE_VIEW*/',part('reader-tables.js'))
            text=text.replace('/*CARRY_VIEW*/',part('reader-carry.js')+'\n'+part('reader-refine.js')+'\n'+part('reader-stages.js')+'\n'+part('reader-ages.js')+'\n'+part('reader-repair.js')+'\n'+part('reader-lookup.js')+'\n'+part('reader-replies.js')+'\n'+part('reader-transition.js'))
        template=template.replace('/*APP_'+slot+'*/',text)
    for c in ['<','>','&','\u2028','\u2029']:
        src=src.replace(c,'\\u%04x'%ord(c))
    assert template.count('/*APP_DATA*/')==1
    return template.replace('/*APP_DATA*/',src)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    outputs=p.add_mutually_exclusive_group()
    outputs.add_argument('--data',type=Path,help='write only a comparison catalogue elsewhere')
    outputs.add_argument('--write',action='store_true',help='build the two files in the repository')
    outputs.add_argument('--check',action='store_true',help='check the two files without overwriting')
    opt=p.parse_args()
    data=package()
    src=encode(data)
    if opt.data:
        opt.data.write_text(src+'\n',encoding='utf-8')
    elif opt.check or opt.write:
        for dest,text in [(HERE/'edition.json',src+'\n'),
                          (ROOT/'reports/ada-as-a-whole/Trace.html',html(src))]:
            if opt.write:
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_text(text,encoding='utf-8')
            elif not dest.is_file() or dest.read_bytes()!=text.encode('utf-8'):
                raise SystemExit(f'Stale file or changed sources for {dest.name}. Review before rebuilding.')
        print('Edition',data['edition'][:12],len(data['cases']),'cases,',len(data['index']),'studies,',
              len(data['sources']),'direct source files,',sum(len(x['checks']) for x in data['cases']),'record checks.')
    else:
        print(src)

if __name__=='__main__':
    main()
