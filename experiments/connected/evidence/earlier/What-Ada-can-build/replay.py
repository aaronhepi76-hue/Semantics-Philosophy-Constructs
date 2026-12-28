"""Run with python3 -ISB replay.py from the extracted study directory.
No package installation, external data, credentials or network access."""
from pathlib import Path
import hashlib,sys,importlib

if not __debug__:raise RuntimeError('Run with assertions enabled')
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
programs=('first patterns gaps journeys one_history expressions edits '
          'regenerate profiles displays preparations applied hold symbols '
          'boundaries silent_cases counterforms new_use passage_tests visits').split()


def verify(name,base):
    lines=(root/name).read_text().splitlines()
    for line in lines:
        digest,path=line.split('  ',1)
        assert hashlib.sha256((base/path).read_bytes()).hexdigest()==digest,path
    return len(lines)


def entry():
    if (root/'SHA256SUMS').exists():
        print('Files matching the package list',verify('SHA256SUMS',root))
    sig=sorted((root/'plans').glob('*.sha256'))
    assert len(sig)==len(list((root/'plans').glob('*.txt')))==26
    assert all(verify(s,root)==1 for s in sig)
    print('26 individual plans match.')
    import record
    seen=set()
    original=record.record
    def compare(name,content,*,save=False):
        if save:raise RuntimeError('Replay only')
        original(name,content)
        seen.add(name)
    record.record=compare
    for i,name in enumerate(programs,1):
        print(f'Checking {i:02}   {name}',flush=True)
        importlib.import_module(name).run()
    assert seen=={p.name for p in record.DATA.iterdir() if p.is_file()}
    print('All',len(seen),'records reproduced, comparing the expanded contents.')
    print('No record was rewritten.')


if __name__=='__main__':entry()
