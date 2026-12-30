"""A read-only inspector for an explicitly supplied folder or a saved JSON return."""
import argparse
import ast
from pathlib import Path

from ledger import *  # standalone


def expected_code():
    # The notebook in this fixed kit is trusted. Never load programs in a return folder.
    path = Path(__file__).with_name('Ada-evolving-groups.py')
    return ast.literal_eval(path.read_text().split('\nCODE_ID = ')[-1].splitlines()[0])


def pin(path, archive=False):
    path = Path(path)
    file = path/"Ada-return.json" if path.is_dir() else path
    data = read_json(file)
    sp = data['protocol']
    need(sp == signature(expected_code(),sp["seed"]), "Use the matching version of the kit")
    root = start_header(sp)
    seq = data["checkpoint"]
    need(type(seq) is int and seq >= 0, "Bad checkpoint number")
    status = data["status"]
    common = dict(seq=seq,root=root,head=data["head"],seed=sp["seed"],published=data["published_utc"],
                  capture=(data["block"]["capture"] if data["kind"]=="return" else data["capture"]),
                  status=status["mode"],history=data["history"])
    if data["kind"]=="return":
        b = data["block"]
        check_block(b,root)
        need(b['seq']==seq and (root if seq==0 else sha(dump(b)))==data["head"],
             "Payload does not match the stated head")
        view = dict(**common,lo=b["lo"],end=b["hi"],science=b["science"],
                    groups=row_digest(b['totals']),repeats=repeated_counts(b['totals']),
                    examples=b["examples"],recent=b["recent"],previous=b['previous'],
                    current=row_digest(b["delta"]),pairs_update=repeated_counts(b["delta"]))
    else:
        need(data["kind"]=="live" and data["root"]==root and data["fields"]==list(HIGHLIGHTS)
             and data["paired_fields"]==list(PAIR_FIELDS), "Bad live file")
        view = dict(**common,lo=data['begin'],end=data['end'],groups=data['groups'],
                    science=data['science'],repeats=data["repeats"],previous=data["previous"],
                    examples=data["latest_examples"],recent=data["latest_examples"],
                    current=data["latest_groups"], pairs_update=data["latest_repeats"])
        for groups,totals in [(view['groups'],data["cumulative"]),(view['current'],data['interval'])]:
            need(sum_rows(groups)==totals,"Live totals disagree")
    end, lo = view["end"],view["lo"]
    need(0 <= lo <= end <= LIMIT and ((seq==0 and end==0) or (seq>0 and lo<end)),
         "Invalid cursor range")
    for start,groups,pairs in ((0,view['groups'],view['repeats']),
                               (lo,view["current"],view["pairs_update"])):
        required = {str(i):count_at(end,i)-count_at(start,i) for i in range(len(GROUPS))}
        need(set(groups)=={k for k,v in required.items() if v}, "Unexpected coverage")
        need({i for i in groups if duplicate(GROUPS[int(i)])}==set(pairs), "Missing copy stratum")
        for i,row in groups.items():
            qty = required[i]
            need(len(row)==len(HIGHLIGHTS) and row[0]==qty and
                 all(type(x) is int and 0 <= x <= qty for x in row),"Impossible group counts")
            if i in pairs:
                need(len(pairs[i])==EXTRA and all(type(x) is int and 0 <= x <= qty for x in pairs[i]),
                     "Bad pair totals")
                for offset in (0,6):
                    a,b,c,d,e,f=pairs[i][offset:offset+6]
                    need(a+b+c+d==qty and f<=min(c,e) and e-f<=a,"Bad paired controls")
                    if offset:
                        need(c+d==row[8],"Split count discrepancy")
    check_samples(view['recent'],lo,end)
    hist = view["history"]
    need([v[0] for v in hist]==list(range(max(1,seq-31),seq+1)), "Wrong recent checkpoint list")
    need(all(type(h) is int and 0<h<=end and re.fullmatch('[0-9a-f]{64}',tag)
             for _,h,tag in hist) and all(x[1]<y[1] for x,y in zip(hist,hist[1:])),
         "Invalid head list")
    if seq:
        need(hist[-1]==[seq,end,view["head"]], "Unrecognised head")
        parent = [1,0,root] if seq==1 else hist[-2]
        need([lo,view["previous"]]==parent[1:], "Prior head discrepancy")
        need(data["first_case"]==describe_first(view["recent"]["example"],sp["seed"]),
             "Independent reconstruction of the first life failed")
    else:
        need(view['head']==root and not view['recent'] and data["first_case"] is None,
             "Invalid opening summary")
    if archive:
        directory = file.parent
        need(read_json(directory/'protocol.json')==sp, "Folder has a different protocol")
        h,b,chain = load_archive(directory,sp,full=True,through=seq)
        need(h==view['head'] and b["science"]==view['science'] and
             recent_heads(chain)==hist and row_digest(b["totals"])==view["groups"]
             and repeated_counts(b["totals"])==view["repeats"]
             and row_digest(b["delta"])==view["current"]
             and repeated_counts(b["delta"])==view["pairs_update"]
             and b["capture"]==view["capture"] and b["recent"]==view["recent"],"Archive and view disagree")
        view["anchors"] = [(0,0,root)] + [(i+1,p,t) for i,(p,t,_) in enumerate(chain)]
    return view


def sum_rows(groups):
    return dict(zip(HIGHLIGHTS,[sum(col) for col in zip(*groups.values())]
                    if groups else [0]*len(HIGHLIGHTS)))


def difference(new, old):
    need(new["root"]==old["root"], "Different studies")
    need(new["seq"]>=old["seq"] and new["end"]>=old["end"], "Older return")
    if old['seq']==new['seq']:
        for field in ("head","end","groups","repeats","science"):
            need(old[field]==new[field],"Competing versions of a checkpoint")
    elif old['seq']:
        known = new.get('anchors',new['history'])
        need((old['seq'],old['end'],old['head']) in [tuple(x) for x in known],
             "Earlier checkpoint is not linked. Use --archive with the original folder.")
    def subtract(field):
        result = {}
        for key,a in new[field].items():
            prior = old[field].get(key,[0]*len(a))
            delta = [x-y for x,y in zip(a,prior,strict=True)]
            size = count_at(new['end'],int(key))-count_at(old['end'],int(key))
            need(all(0 <= j <= size for j in delta), "Impossible delta")
            if size:
                result[key]=delta
        return result
    return subtract("groups"),subtract("repeats")


def inspect():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file",type=Path,help="Ada-live.json, Ada-return.json or run directory")
    cli.add_argument("--previous",type=Path,help="Older pinned summary, same run")
    cli.add_argument("--archive",action="store_true",help="Verify files through this head")
    cli.add_argument("--replay",choices=(*NAMES,"all"),help="Full independent CPU replay")
    cli.add_argument("--groups",action="store_true",help="Print every visited group")
    args = cli.parse_args()
    view=pin(args.file,args.archive)
    print("Snapshot",view['published'],view['status'],"checkpoint",view['seq'],"past",view['end'],"cases")
    if view["capture"]:
        print("Checkpoint recorded",view["capture"]["utc"],view["capture"]["device"])
    print("Verified through the archived head." if args.archive else
          "Snapshot only. Earlier anchors in a summary are reported links.")
    rows,paired=view["groups"],view["repeats"]
    if args.previous:
        rows,paired=difference(view,pin(args.previous))
        print("New since the earlier saved file")
    print(json.dumps(sum_rows(rows),indent=2))
    if args.groups:
        for key in sorted(rows,key=int):
            print(*GROUPS[int(key)],dict(zip(HIGHLIGHTS,rows[key])))
            if key in paired:
                print("Both changes",dict(zip(PAIR_FIELDS,paired[key][6:])))
    print("Examples",", ".join(view["examples"]))
    if args.replay:
        labels=view['examples'] if args.replay=="all" else [args.replay]
        for label in labels:
            need(label in view["examples"], "No such example in this snapshot")
            example=view['examples'][label]
            verify_sample(example,view["seed"],full=True)
            print("Replayed",label,example['group'],example['k'],
                  "mode",example['condition'],"generation",example['generation'])


if __name__=="__main__":
    inspect()
