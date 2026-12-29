"""A notation for the examiner. Each event has the same form as in new-switch."""


def parse(text):
    # In this short notation names are letters and a reading ends in 0 or 1.
    result = []
    for token in text.split():
        if token.isalpha():
            result.append(("move", token))
        elif token[:-1].isalpha() and token[-1] in ("0", "1"):
            result.append(("read", token[:-1], int(token[-1])))
        else:
            raise ValueError("expected names such as P and readings such as X0")
    return tuple(result)


def events_text(events):
    return " ".join(e[1] if e[0] == "move" else e[1] + str(e[2]) for e in events)


ALPHABET = parse("X0 X1 Y0 Y1 P Q")
A = parse("X0 Y0 X1 P Q Y1 P Q Y0 X0")
B = parse("X0 Y0 P Q X1 Y1 Y0 P Q X0")
