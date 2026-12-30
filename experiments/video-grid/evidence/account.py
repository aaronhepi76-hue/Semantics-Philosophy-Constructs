"""What to count for a single middle image, a checkpoint and a complete scan."""
import json, hashlib

FIELDS = ("any", "partial", "multiple", "different", "class_change",
          "shared_split", "opposite", "joint_only")
MASK_COUNT = 16384
STEP = 64
END = MASK_COUNT // STEP


def ensure(test, reason):
    if not test:
        raise ValueError(reason)


def movie_digest(doc):
    return hashlib.sha256(json.dumps(doc, separators=(',', ':'), sort_keys=True,
                                     allow_nan=False).encode('ascii')).hexdigest()


def make_piece(rows, prefix_bytes, get_members):
    # Each group of size >1 is ordered by least first mask. Keep one reproducible
    # class and third image per observed event. Tests within a class can overlap.
    lo = rows[0][0]
    ensure(lo % STEP == 0 and [r[0] for r in rows] == list(range(lo, lo+STEP)),
           "Wrong middle image range")
    examples = [None] * len(FIELDS)
    for i, row in enumerate(rows):
        for event, code in enumerate(row[13:21]):
            if code >= 0 and examples[event] is None:
                group, last = divmod(code, 65536)
                examples[event] = [row[0], group, last, get_members(i, group)]
    return dict(id=lo//STEP, membership=hashlib.sha256(prefix_bytes).hexdigest(),
                rows=rows, examples=examples)


def account(pieces):
    hist = {}
    examples = {}
    legal = many = groups = size = 0
    events = dict.fromkeys(FIELDS, 0)
    for piece in pieces:
        for r in piece['rows']:
            legal += r[1]
            groups += r[2]
            many += r[3]
            size = max(size, r[4])
            for name, n in zip(FIELDS, r[5:13]):
                events[name] += n
            for k, n in r[21]:
                hist[k] = hist.get(k, 0) + n
        for k, any_case in zip(FIELDS, piece['examples']):
            if any_case is not None:
                examples.setdefault(k, any_case)
    total = len(pieces)*STEP
    ensure(sum(hist.values()) == groups and sum(k*v for k, v in hist.items()) == many,
           "Membership accounting error")
    return dict(middle_images=total, prefix_positions=total*65536, legal_prefixes=legal,
                singleton_classes=legal-many, prefixes_in_repeated_classes=many,
                repeated_classes=groups, largest=size,
                sizes={str(k): hist[k] for k in sorted(hist)},
                class_and_last_image_positions=groups*65536, events=events, first=examples)
