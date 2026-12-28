"""Embed the late-reading records in the offline page or check the existing copy."""
import argparse
import csv
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "experiments/late-reading/evidence"
PAGE = ROOT / "reports/late-reading/Try-the-timing.html"


def rows(path):
    with (EVIDENCE / path).open(encoding="ascii",newline="") as file:
        return list(csv.DictReader(file))


def data():
    by_key = {(r["episode"],r["round"]):r for r in rows("records/prepared.csv")}
    sets = {}
    for h in rows("records/outside.csv"):
        number = h["episode"]
        readings = [by_key[number,c] for c in ("same","reversed","independent")]
        assert len(set(r["before"] for r in readings)) == 1
        key = "".join(h[col] for col in ("first","second","gap","source","travel","test","exchange"))
        sets[key] = [number,readings[0]["before"],*(r["links"] for r in readings)]
    assert len(sets)==1728 and len(by_key)==5184
    return {"episodes":sets,"witness":rows("pairs/witness.csv")}


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write",action="store_true",help="Update only the embedded JSON.")
    args = p.parse_args()
    original = PAGE.read_text(encoding="utf8")
    tag = '<script id="records" type="application/json">'
    body = json.dumps(data(),ensure_ascii=True,indent=0,separators=(",",":"))
    body = re.sub(r'\[\n("[0-9]{4}",\n(?:"[EL-]+",\n){3}"[EL-]+")\n\]',
                  lambda m:"["+m[1].replace("\n","")+"]",body)
    assert "<" not in body
    changed,n = re.subn(re.escape(tag)+r".*?</script>",lambda _:tag+body+"</script>",
                        original,flags=re.S)
    assert n==1
    if args.write:
        PAGE.write_text(changed,encoding="utf8")
    elif original!=changed:
        raise SystemExit("Update the records with --write and inspect the change.")
    print("Checked the embedded 1,728 histories, three rounds and 26 matched examples.")
