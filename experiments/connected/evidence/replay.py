"""Check the inputs, replay all 115 new records and run the audit programs.
Use python3 -ISB replay.py --full to include the 104 earlier records."""
from pathlib import Path
import argparse
import hashlib
import re
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
PAST=ROOT/'earlier/What-Ada-can-build'
MAIN=('cases correction uses earlier_contacts timing concealed collision again census fresh '
      'partial erase more five route together remaining same live senses four across keep one_more sample').split()
CHECKS=[
    ('A1','check',PAST),('A3','check_06_13',PAST),('B1','probe_tests',PAST),
    ('C1','initial'),('C1','literal'),('D1','check_many'),('D1','check_many','--reverse'),
    ('D2','review',ROOT),('E2','check',ROOT),('F1','check',ROOT),('F3','audit',ROOT),
    ('G3','check',ROOT),('H1','check_partial',ROOT),('I1','check_erase',ROOT),
    ('I2','check_more',ROOT),('J2','check_joint',ROOT),('J3','check_bridge',ROOT),
    ('J3','negative',ROOT),('K1','check_remaining',ROOT),('K2','verify',ROOT),
    ('K3','check_senses',ROOT),('K3','mutations',ROOT),('L1','check_four',ROOT),
    ('L1','challenge',ROOT),('M2','check',ROOT),('M3','check',ROOT),('M3','sensitivity',ROOT),
    ('O2','check'),('P1','check',ROOT),('P1','challenge',ROOT),
    ('Q1','recount'),('Q2','check',ROOT)]


def check_list(path,base):
    seen=set()
    for row in path.read_text(encoding='utf-8').splitlines():
        key,rel=row.split(None,1)
        assert rel not in seen,rel
        seen.add(rel)
        p=base/rel
        assert p.resolve().is_relative_to(base.resolve())
        assert hashlib.sha256(p.read_bytes()).hexdigest()==key,rel
    return seen


def verify():
    if (ROOT/'SHA256SUMS').exists():
        inventory=check_list(ROOT/'SHA256SUMS',ROOT)
        print('Inventory verified',len(inventory),flush=True)
    print('Earlier inventory',len(check_list(PAST/'SHA256SUMS',PAST)),flush=True)
    plans=list((ROOT/'plans').glob('*.sha256'))
    assert len(plans)==len(list((ROOT/'plans').glob('*.txt')))==33
    for p in plans:
        assert check_list(p,ROOT)=={'plans/'+p.stem+'.txt'}
    for p in (ROOT/'checks').glob('*/inputs.sha256'):
        check_list(p,ROOT)
    print('33 plans and reviewer input lists match.',flush=True)


def run(file,verbose,*args):
    proc=subprocess.run([sys.executable,'-ISB',file,*args],cwd=file.parent,
                        stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    content=proc.stdout.decode('utf-8')
    if verbose or proc.returncode:
        print(content,end='')
    if proc.returncode:
        raise RuntimeError(f'{file.name} exited with {proc.returncode}')
    return content


def audit(key,name,verbose,*args):
    program=ROOT/'checks'/key/(name+'.py')
    if key=='O2':
        # This independent enumeration writes two certificates. Regenerate
        # only in a temporary directory and compare both against originals.
        with tempfile.TemporaryDirectory() as folder:
            dest=Path(folder)/program.name
            dest.write_bytes(program.read_bytes())
            run(dest,verbose)
            for item in ('results.txt','witnesses.txt'):
                assert (dest.parent/item).read_bytes()==(program.parent/item).read_bytes(),item
    else:
        run(program,verbose,*args)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true',help='also replay the earlier archive')
    parser.add_argument('--records-only',action='store_true',help='omit the reviewer checks')
    parser.add_argument('-v','--verbose',action='store_true')
    opt=parser.parse_args()
    if sys.version_info<(3,11) or not __debug__:
        sys.exit('Use Python 3.11 or later with assertions enabled.')
    verify()
    seen=set()
    for name in MAIN:
        print('Records',name,flush=True)
        log=run(ROOT/(name+'.py'),opt.verbose)
        items=re.findall(r'^(\d\d-\S+\.json(?:l\.gz)?) \d+ [0-9a-f]{16}$',log,re.M)
        assert items,name
        seen.update(items)
    complete={p.name for p in (ROOT/'records').iterdir() if p.is_file()}
    assert seen==complete and len(seen)==115,(seen^complete,len(seen))
    print('Reproduced all 115 new records. Expanded JSON contents matched.',flush=True)
    if not opt.records_only:
        for key,name,*args in CHECKS:
            print('Review',key,name,*[a for a in args if isinstance(a,str)],flush=True)
            audit(key,name,opt.verbose,*args)
        print('All',len(CHECKS),'review commands passed.',flush=True)
    if opt.full:
        for name in ('replay','check_first_five'):
            print('Earlier study',name,flush=True)
            log=run(PAST/(name+'.py'),opt.verbose)
            if name=='replay':
                assert 'All 104 records reproduced' in log
        print('All 104 earlier records and their separate initial check passed.')
    verify()


if __name__=='__main__':
    main()
