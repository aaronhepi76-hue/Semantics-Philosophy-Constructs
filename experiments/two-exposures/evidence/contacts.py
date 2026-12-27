"""Two bounded contacts and three supplied ways of acting. No observer inference here."""
from dataclasses import dataclass
from itertools import product

TERMS = ("aa", "ab", "ba", "bb")
KEYS = ("uv", "vu")
SOURCES = ("original", "copy")
ROUTES = ("time", "outside", "pair")
EDITS = ("intact", "local_reply", "local_mark", "outside_bit", "time_wire",
         "pair_wire", "disconnect", "delivered_reply", "delivered_mark")


def worlds():
    return product(SOURCES, TERMS, TERMS, "pq", KEYS)


def swap(mark):
    return {"u": "v", "v": "u", "a": "b", "b": "a"}[mark]


@dataclass(frozen=True)
class Reading:
    letters: str
    reply: str


def lens(term):
    # Fixed boundaries and two ordered output slots are supplied.
    return "".join(term[:2])


def compose():
    # The recipient has a single construction recipe. No choice of test.
    operator, argument = "E", "r"
    return (operator, argument)


def emit(expression, bound):
    if expression != ("E", "r"):
        raise ValueError("Only E(r) is defined")
    left, right, ending = bound
    return {"p": left, "q": right, "either": "b" if "b" in (left, right) else "a"}[ending]


def contact(emitted, key):
    return key["ab".index(emitted)]


def expose(log, term, source, key, edit="intact"):
    """The evaluator can access the binding. Only the two deliveries return to the recipient."""
    visible = lens(term)
    if edit == "delivered_mark":
        visible = swap(visible[0]) + visible[1]
    log.append(["letters", visible])
    expression = compose()
    log.append(["assembled", *expression])
    if source == "original":
        bound = term
    elif source == "copy":
        # A fixed ending and two delivered marks. No access to the outside ending here.
        bound = (visible[0], visible[1], "p")
    else:
        raise ValueError(source)
    value = emit(expression, bound)
    log.append(["evaluator", *bound, value])
    letter = contact(value, key)
    if edit == "delivered_reply":
        letter = swap(letter)
    log.append(["reply", letter])
    return Reading(visible, letter)


def independent(one, two):
    same_letter = one.letters[0] == two.letters[0]
    same_reply = one.reply == two.reply
    return same_letter == same_reply


def remember(first, edit):
    left = first.letters[0]
    letter = first.reply
    if edit == "local_reply":
        letter = swap(letter)
    if edit == "local_mark":
        left = swap(left)
    return (left, letter)


def comparison(route, previous, current, outside, edit):
    """No term ending, translation, reference type, right slot or future reading available."""
    earlier_x, earlier_z = previous
    x, z = current
    if route == "outside":
        return outside, {"outside_used": outside}
    if route == "time":
        mark_changed = x != earlier_x
        reply_changed = z != earlier_z
        used = not reply_changed if edit == "time_wire" else reply_changed
        return mark_changed == used, {"mark_changed": mark_changed,
                "reply_changed": reply_changed, "reply_change_used": used}
    if route == "pair":
        # Fixed arbitrary pairing. This branch never compares z with earlier_z.
        pairs = (("a", "u"), ("b", "v"))
        before = (earlier_x, earlier_z) in pairs
        after = (x, z) in pairs
        used = not before if edit == "pair_wire" else before
        return used == after, {"first_pair": before, "second_pair": after,
                              "first_pair_used": used}
    raise ValueError(route)


def episode(source, first, second, ending, key, route="receive", edit="intact"):
    """Return an investigator's log. A recipient has no access to this log."""
    log = []
    one = expose(log, (*first, ending), source, key, edit)
    if route != "receive":
        outside_one = Reading(one.letters, one.reply)
        local = remember(one, edit)
        log.append(["local_memory", *local])
    two = expose(log, (*second, ending), source, key)
    if route != "receive":
        outside = independent(outside_one, Reading(two.letters, two.reply))
        sent = not outside if edit == "outside_bit" else outside
        log.append(["outside", outside, sent])
        agree, parts = comparison(route, local, (two.letters[0], two.reply), sent, edit)
        choice = "ab" if agree else "ba"
        log.extend([["operation", parts], ["agreement", agree], ["choose", choice]])
        next_letters = "aa" if edit == "disconnect" else choice
        expose(log, (*next_letters, ending), source, key)
    return dict(source=source, first=first, second=second, ending=ending,
                key=key, route=route, edit=edit, events=log)
