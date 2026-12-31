"""Package the earlier records without importing, running or changing Ada."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from library import catalogue,FILES,doc,ROOT

def package():
    data=dict(format='ada-inquiry-1',cases=catalogue(),sources=dict(sorted(FILES.items())))
    serial=json.dumps(data,sort_keys=True,ensure_ascii=False,separators=(',',':'))
    data['edition']=hashlib.sha256(serial.encode()).hexdigest()
    return data

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data',type=Path)
    opt=p.parse_args()
    data=package()
    src=json.dumps(data,ensure_ascii=False,separators=(',',':'))
    if opt.data:
        opt.data.write_text(src+'\n',encoding='utf-8')
    else:
        print(src)

if __name__=='__main__':
    main()
