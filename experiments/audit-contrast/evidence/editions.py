"""Recreate the two sets of audit instructions. No trial or reviewer data."""
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = {
    "entry": "114ac4bdc135fbbcb55395c22b6a3bb776c4c7bf942eff864abf7ea0f8920c47",
    "checks": "f78c1c6c10c7f2eae24c2e5a9cfbff72edb61a732f5b94ade10b805852edd335",
}


def original(stem):
    value = (ROOT/"original"/(stem+".txt")).read_bytes()
    assert sha256(value).hexdigest() == BASE[stem]
    return value.decode("utf8")


def edition(test=False):
    entry = original("entry")
    checks = original("checks")
    before = "## Can the detail vary?"
    assert checks.count(before) == 1
    if test:
        entry = entry.replace("Audit edition 1.1a", "Audit edition 1.1b-test")
        addition = (ROOT/"addition.md").read_text(encoding="utf8").strip()
        checks = checks.replace(before, addition+"\n\n"+before)
    return {"SKILL.md": entry, "references/checks.md": checks,
            "README.md": "# Audit study copy\n\nFor expressly assigned independent audits only. "
            "Use only the audit entry and checks. Never record a subagent trace.\n"}


def identities(test):
    return {name: sha256(value.encode()).hexdigest() for name, value in edition(test).items()}
