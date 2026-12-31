"""Keep durable, reviewable consequences of Trace's public checks.

This is a separate journal. A warning cannot accept a changed source, amend a
conclusion, close a prior review, or change the order of interrupted work.
"""
from contextlib import contextmanager
from datetime import datetime, timezone
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import subprocess
import sys
from uuid import uuid4


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "Duplicate key in Trace record")
    return obj


def parse(data):
    return json.loads(data, object_pairs_hook=unique)


def digest(obj):
    return sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def replace(path, text):
    if path.is_file() and path.read_bytes() == text.encode():
        return
    tmp = path.with_name("." + path.name + "-" + uuid4().hex)
    try:
        tmp.write_bytes(text.encode())
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


@contextmanager
def exclusive(folder):
    lock = folder / ".writing"
    try:
        lock.mkdir()
    except FileExistsError:
        raise ValueError("Another Trace review is in progress. Retry after it finishes.") from None
    try:
        yield
    finally:
        lock.rmdir()


def replay(events):
    """Validate sequence, identifiers and references before appending."""
    opened, prev = {}, None
    require(isinstance(events, list), "Invalid Trace review log")
    for i, e in enumerate(events, 1):
        require(e['previous'] == prev and e['hash'] == digest({k: v for k, v in e.items() if k != 'hash'}),
                f"Trace review {i} changed")
        prev = e['hash']
        if e['action'] == 'flag':
            require(e['issue'] == f"TR-{i:04d}", "Out of sequence Trace review")
            opened[e['issue']] = e
        else:
            require(e['action'] == 'close' and e['issue'] in opened and e['reason'].strip(),
                    "Invalid Trace closure")
            del opened[e['issue']]
    return opened


def append(events, edition, action, **fields):
    entry = dict(previous=events[-1]['hash'] if events else None,
                 time=datetime.now(timezone.utc).isoformat(timespec='seconds'),
                 edition=edition, action=action, **fields)
    entry['hash'] = digest(entry)
    events.append(entry)


def plain(s):
    return re.sub(r'([\\\[\]()_*#`])', r'\\\1', escape(str(s).replace('\n', ' ')))


def page(events, opened):
    rows = ["# Conclusions to reconsider",
            "[Resume work](../README.md) · [How reviews work](../guide.md#trace) · "
            "[Claims](claims.json) · [Decisions](reviews.json) · [Open Trace](../../reports/ada-as-a-whole/Trace.html)",
            "A failed check puts a claim and its recorded uses up for review. "
            "The earlier text remains in place. Related studies may contain other independent results.",
            f"## Open reviews ({len(opened)})"]
    if not opened:
        rows.append("No outstanding flags in this journal. Run `python3 -ISB tools/memory.py status` "
                    "to compare the current sources with the register.")
    for key, e in opened.items():
        f = e['finding']
        why = "Check unavailable" if f['kind'] == 'unavailable' else "Disagreement"
        rows += [f"### {key} · {plain(f['id'])}", f"**{why}** · {plain(f['title'])}",
                 f"Expected {plain(f['expected'])}. Observed {plain(f['actual'])}.",
                 *[plain(d) for d in f['details']],
                 f"Recorded in edition `{e['edition'][:12]}`. See [{f['study']}](../studies.md#{f['study']})."]
        if f['affected']:
            rows.append("**Reconsider the following uses**")
            for use in f['affected']:
                rows.append(f"- {plain(use['title'])} [{use['study']}](../studies.md#{use['study']}) "
                            + " · " + " → ".join(use['path']))
        rows.append("For related work, run `python3 -ISB tools/memory.py impact " + f['study'] +
                    "`. A study reference alone leaves its other conclusions open.")
    if events:
        rows += ["## Decision history"]
        for e in events:
            if e['action'] == 'close':
                rows.append(f"- {e['issue']} · closed · {plain(e['reason'])}")
            else:
                rows.append(f"- {e['issue']} · raised · {plain(e['finding']['id'])}")
    return "\n\n".join(rows) + "\n"


def run_check(root):
    """Rebuild from recorded sources in memory. No experiment is imported."""
    home = root / 'tools/ada_trace'
    src = subprocess.run([sys.executable, '-ISB', str(home / 'build.py')],
                         check=True, stdout=subprocess.PIPE).stdout
    # Check for duplicate keys before handing the register to Javascript.
    require(parse((root / 'memory/trace/claims.json').read_bytes()) == parse(src)['review'],
            'Claim register changed during review')
    def scan(data):
        result = subprocess.run(['node', str(home / 'review.js')], input=data, check=True,
                                stdout=subprocess.PIPE)
        return parse(result.stdout)
    report = scan(src)
    require(report['format'] == 'trace-review-1' and report['checked'] > 0,
            'Trace did not check the project')
    edition = home / 'edition.json'
    report['live_ids'] = [f['id'] for f in report['findings']]
    report['stale'] = not edition.exists() or edition.read_bytes() != src
    if report['stale'] and edition.is_file():
        # A saved catalogue can disagree even when the live sources are right.
        # Apply the current register to both, without trusting embedded claims.
        stored = parse(edition.read_bytes())
        fresh = parse(src)
        stored.update(review=fresh['review'], index=fresh['index'])
        for f in scan(json.dumps(stored).encode())['findings']:
            if f not in report['findings']:
                f['details'].insert(0, 'Saved catalogue differs from current sources.')
                report['findings'].append(f)
    return report


def notice_matches(path, report):
    require(path.stat().st_size <= 65536, "Oversized review notice")
    notice = parse(path.read_bytes())
    expected = dict(format='trace-notice-1', edition=report['edition'],
                    flags=report['live_ids'])
    require(notice == expected, "Stale or altered notice. Review the originating edition separately.")


def update(folder, report, *, issue=None, reason=None, notice=None):
    """Same finding on a later scan stays open once. Never auto-close."""
    log = folder / 'reviews.json'
    events = parse(log.read_bytes())
    before = len(events)
    opened = replay(events)
    current = {f['id'] for f in report['findings']}
    for f in report['findings']:
        if any(f == e['finding'] for e in opened.values()):
            continue
        append(events, report['edition'], 'flag', issue=f"TR-{len(events)+1:04d}", finding=f)
    def persist():
        opened = replay(events)
        if len(events) != before:
            replace(log, json.dumps(events, indent=2, ensure_ascii=False) + '\n')
        replace(folder / 'README.md', page(events, opened))
        return opened
    opened = persist()
    if notice is not None:
        notice_matches(notice, report)
    if issue is not None:
        require(issue in opened, "No such open review")
        target = opened[issue]['finding']['id']
        require(target not in current, "The check still fails. Review the source or correct the claim first.")
        require(target in report['claims'],
                "The original check disappeared. Restore it before closing.")
        require(reason and reason.strip() and len(reason) <= 1000, 'Give a short public decision')
        append(events, report['edition'], 'close', issue=issue, reason=reason.strip())
        opened = persist()
    return opened


def review(root, args):
    folder = root / 'memory/trace'
    with exclusive(folder):
        report = run_check(root)
        opened = update(folder, report, issue=getattr(args, 'issue', None),
                        reason=getattr(args, 'reason', None), notice=getattr(args, 'notice', None))
    if report['stale']:
        print('Trace catalogue differs from the live sources. Inspect before rebuilding.')
        require(args.command != 'check', 'Stale Trace catalogue')
    active = {f['id'] for f in report['findings']}
    if not getattr(args, 'quiet', False) or opened:
        print(f"Trace checked {report['checked']} registered claims · {len(opened)} open reviews.")
        for key, e in opened.items():
            f = e['finding']
            state = 'still flagged' if f['id'] in active else 'awaiting decision'
            print(f"{key} · {state} · {f['id']} — {f['title']}")
            for u in f['affected']:
                print('  Reconsider', ' → '.join(u['path']), '—', u['title'])
        if opened:
            print('Evidence and related work in memory/trace/README.md')
    return opened
