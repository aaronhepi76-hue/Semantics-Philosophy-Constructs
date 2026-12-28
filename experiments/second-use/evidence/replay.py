"""Repeat the study without writing or modifying any evidence.
Run with CPython 3.11 or later, python3 -ISB replay.py
The optional --deep also regenerates the longer, unsuccessful count search.
"""
from pathlib import Path
from hashlib import sha256
import sys,json
if sys.version_info<(3,11) or not __debug__:
    raise SystemExit("Use Python 3.11 or later with assertions enabled.")
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from bench import emit,encode
import readings,pairings,late,transfer,possibilities,hidden,matched,displays
import counting,scope,partner


def verify_files():
    manifests=[*sorted((ROOT/'plans').glob('*.sha256'))]
    if (ROOT/'SHA256SUMS').exists():manifests.append(ROOT/'SHA256SUMS')
    for path in manifests:
        for row in path.read_text().splitlines():
            digest,name=row.split("  ",1)
            assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name


def replay(deep=False):
    verify_files()
    a,b=readings.run_first()
    emit('one.json',a,False)
    emit('one.jsonl.gz',b,False)
    a=pairings.example()
    summary,b=pairings.survey()
    a.update(summary)
    emit('two.json',a,False)
    emit('two.jsonl.gz',b,False)
    del a,b
    emit('three.json',late.named(),False)
    paths,c=late.sweep()
    emit('paths.json',paths,False)
    emit('three.jsonl.gz',c,False)
    emit('rival.json',transfer.counts_rival(paths,c),False)
    del paths,c
    emit('four.json',transfer.pilot(),False)
    f,g=transfer.inventory()
    emit('four-paths.json',f,False)
    emit('four.jsonl.gz',g,False)
    del f,g
    plans=possibilities.freeze()
    emit('possibilities.json',plans,False)
    f,g=possibilities.trials(plans)
    emit('five.json',f,False)
    emit('five.jsonl.gz',g,False)
    s,rows=hidden.survey_states()
    t,checks=hidden.varied()
    emit("last.json",dict(table=hidden.table(),case=hidden.cases(),survey=s,checks=t),False)
    emit("last-pasts.jsonl.gz",rows,False)
    emit("last-moves.jsonl.gz",checks,False)
    emit("matched.json",matched.witnesses(),False)
    emit("counting.json",counting.run(),False)
    emit("scope.json",scope.scope(),False)
    emit("partner.json",partner.run(),False)
    deep_log=json.loads((ROOT/'records'/'deep.json').read_bytes())
    if deep:
        rebuild=displays.search(11)[0]
        assert encode(rebuild)==encode(deep_log)
        print('Length-eleven fixed-endpoint search reproduced.',flush=True)
    else:
        assert encode(deep_log['levels'][:6])==encode(s['search']['levels'])
        print('Used the recorded extended search. Add --deep to repeat it.')
    verify_files()
    print('All requested checks agree. No saved record was rewritten.')


if __name__=='__main__':
    if sys.argv[1:] not in ([],['--deep']):raise SystemExit("Only --deep is supported.")
    replay(bool(sys.argv[1:]))
