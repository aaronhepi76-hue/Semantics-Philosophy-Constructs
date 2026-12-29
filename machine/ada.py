"""Use the existing machines from a terminal or a finite text file."""
from __future__ import annotations

from argparse import ArgumentParser
from contextlib import nullcontext
from dataclasses import asdict
import json
from pathlib import Path
import subprocess
import sys

HOME = Path(__file__).resolve().parent
STUDIES = HOME.parent / "experiments"
DEMOS = {
    "shutters": "one-machine",
    "switches": "new-switch",
    "withdraw": "later-contacts",
    "comparison": "private-inlets",
}


def observed(label, value):
    """Only the terminal reader sees this. Participants have no access to it."""
    print(label, json.dumps(value, ensure_ascii=True), file=sys.stderr, flush=True)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def source(stream):
    for line, raw in enumerate(stream, 1):
        item = raw.strip()
        if item and not item.startswith("#"):
            yield line, item


def settings(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, "repeated field " + key)
        obj[key] = value
    return obj


def signals(values):
    require(type(values) is list and all(type(x) is str for x in values),
            "expected a list of strings")
    return tuple(values)


def packet(pair):
    if pair is None:
        return None
    require(type(pair) is list and len(pair) == 2, "expected [pin, letter] or null")
    return signals(pair)


def install(engine, name, data):
    from host import Program, Row

    require(type(data) is dict and {"start", "receive", "rows"} <= data.keys()
            and data.keys() <= {"start", "receive", "rows", "tape", "left"},
            "a program needs start, receive, rows and optionally tape, left")
    require(type(data["rows"]) is list, "rows must be a list")
    receive = signals(data["receive"])
    require(len(set(receive)) == len(receive), "duplicate receiving state")
    rows = {}
    for fields in data["rows"]:
        require(type(fields) is list and len(fields) == 7, "each row has seven fields")
        old, symbol, incoming, after, write, move, send = fields
        require(type(old) is str and type(symbol) is str, "invalid state or symbol")
        key = old, symbol, packet(incoming)
        require(key not in rows, "duplicate condition in table")
        rows[key] = Row(after, write, move, packet(send))
    engine.add(name, Program(data["start"], frozenset(receive), rows),
               signals(data.get("tape", [])), left=signals(data.get("left", [])))


def tables(stream, inspect):
    sys.path.insert(0, str(STUDIES / "one-machine" / "evidence"))
    from host import Engine

    machine = Engine()
    actions = {"remove": (1, machine.remove), "offer": (3, machine.offer),
               "change": (3, machine.change), "wire": (4, machine.wire),
               "unwire": (2, machine.unwire)}
    for line, item in source(stream):
        try:
            parts = json.loads(item, object_pairs_hook=settings)
            require(type(parts) is list and parts and type(parts[0]) is str,
                    "each line must contain one instruction array")
            command, *args = parts
            if command == "add":
                require(len(args) == 2, "use add, name, program")
                install(machine, *args)
            elif command == "step":
                require(len(args) == 1, "step needs one process name")
                event = machine.step(args[0])
                if inspect:
                    observed("step", asdict(event) if event else {"blocked": args[0]})
                if event and event.send and event.to is None:
                    print(json.dumps([event.part, *event.send]), flush=True)
            else:
                require(command in actions, "unknown instruction")
                count, operation = actions[command]
                require(len(args) == count, f"{command} needs {count} fields")
                operation(*signals(args))
        except (ValueError, RecursionError) as e:
            raise ValueError(f"line {line}: {e}") from e


def rail(stream, inspect):
    """Single subject. Three bounded input alphabets and no access to the source."""
    sys.path.insert(0, str(STUDIES / "private-inlets" / "evidence"))
    from recipient import Machine, seal, start

    receiver = Machine(8)
    stage = "take"
    assembly = None
    for line, item in source(stream):
        try:
            action, *args = item.split()
            if action in ("out", "back"):
                require(not args and stage == action, "expected " + stage)
                result = assembly.move(action)
                if inspect:
                    read = {k: result[k] for k in
                            ("phase", "reference", "value", "destination", "contact")}
                    read["motor_input"], = [e["incoming"] for e in result["route"]
                                            if e["part"] == "motor" and e["incoming"]]
                    observed("release", read)
                target = result["destination"]
                print(action, "held" if target is None else target, flush=True)
                stage = "back" if action == "out" else "end of file"
                continue
            require(stage == "take", "expected " + stage)
            if action == "transfer":
                require(not args, "transfer takes no argument")
                private = receiver.operands()
                require(0 <= private.amount <= 24, "total must be on the 0 to 24 scale")
                partners = receiver.calculate()
                sent = seal(private, partners)
                if inspect:
                    observed("possible", dict(entries=sorted(i + 1 for i in partners if i is not None),
                                              missing_allowed=None in partners, conflict=not partners))
                    observed("sent", json.loads(sent))
                # Only the packet reaches the moving parts.
                assembly = start(sent)
                del receiver, partners, private, sent
                stage = "out"
                continue
            require(action in ("light", "word", "number") and len(args) == 1,
                    "expected light STRIP, word WORD, number n(DIGIT) or transfer")
            value, = args
            if action == "light":
                require(len(value) == 32 and all(c in "01234567" for c in value),
                        "use a 32-digit strip with intensities from 0 to 7")
                receiver.take("A", tuple(map(int, value)))
                require(len(receiver.positions) <= 8, "too many active light readings")
            elif action == "word":
                require(len(receiver.speech.words) < 5, "the grammar admits five words")
                receiver.take("B", value)
            else:
                require(receiver.arithmetic.count < 6, "only six numbers can be used")
                report = receiver.take("C", value)
                if inspect:
                    observed("calculation", report)
                del report
        except ValueError as e:
            raise ValueError(f"line {line}: {e}") from e
    if stage == "take":
        raise ValueError("missing transfer")
    require(stage == "end of file", "missing release " + stage)


def main():
    cli = ArgumentParser(description=__doc__,
                         epilog="See machine/README.md for example inputs, assumptions and limits.")
    sub = cli.add_subparsers(dest="mode", title="ways to use the apparatus")
    for name, fn, desc in (
        ("rail", rail, "send light strips, words and numerals to the three-inlet receiver"),
        ("tables", tables, "run your own data tables on the local interpreter"),
    ):
        parser = sub.add_parser(name, help=desc, description=desc)
        parser.add_argument("file", help="input file or - to read from standard input")
        parser.add_argument("--inspect", action="store_true", help="examiner's readings on standard error")
        parser.set_defaults(run=fn)
    for name, study in DEMOS.items():
        sub.add_parser(name, help="run the original " + study + " demonstration")
    raw = sys.argv[1:]
    if raw and raw[0] in DEMOS:
        example = STUDIES / DEMOS[raw[0]] / "evidence" / "demo.py"
        return subprocess.run([sys.executable, "-ISB", str(example), *raw[1:]]).returncode
    if not raw:
        cli.print_help()
        return 0
    args = cli.parse_args(raw)
    try:
        file = nullcontext(sys.stdin) if args.file == "-" else open(args.file, encoding="utf-8")
        with file as stream:
            args.run(stream, args.inspect)
    except (OSError, ValueError) as e:
        cli.error(str(e))
    return 0


if __name__ == "__main__":
    sys.exit(main())
