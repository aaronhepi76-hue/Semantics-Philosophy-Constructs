"""A continuing clerk. It receives no file paths, world types, verdicts or hidden states."""
from pathlib import Path
import sys
import json
sys.path.insert(0, str(Path(__file__).resolve().parent))
from clerk import validate, imagine, docket, as_opened, release
from inquiry import Review


def send(**fields):
    print(json.dumps(fields, sort_keys=True), flush=True)


def ask(question):
    send(question=question)
    return json.loads(input())


def main():
    header = json.loads(input())
    book = header["book"]
    validate(book)
    # Only the book and the declared mode precede the ordinary orders.
    if header["mode"] not in ("old", "narrow", "wide", "review", "continue"):
        raise ValueError("unknown mode")
    review = None
    for turn, line in enumerate(sys.stdin):
        job = json.loads(line)
        mode = header["mode"]
        if mode == "continue":
            mode = ("old", "narrow")[turn] if turn < 2 else "review"
        if mode == "review":
            if review is None:
                review = Review(book)
            space = review.decide(job, ask, retain=True)
        elif mode == "old":
            space = as_opened(book)
        else:
            space = imagine(book, mode)
        record = docket(book, job, space)
        send(phase=mode, models=space.models, groups=len(space.groups), **record)
        response = record["response"]
        reply = json.loads(input()) if response["ask"] is not None else None
        send(issued=release(response, reply))


if __name__ == "__main__":
    main()
