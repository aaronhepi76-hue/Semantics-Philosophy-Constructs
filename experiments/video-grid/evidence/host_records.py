"""Build the embedded comparison record from the CPU coverage census."""
from pathlib import Path
import sys, struct, json
sys.path.insert(0, str(Path(__file__).resolve().parent))
from account import STEP, END, make_piece, ensure, movie_digest, account


def decode_row(line):
    fields = line.split()
    assert len(fields) >= 23
    return [*map(int, fields[:21]), [list(map(int, p.split('='))) for p in fields[23:]]]


def from_host(grid, lines, direct=None):
    for block in range(END):
        rows = []
        offsets = []
        raw = bytearray()
        for i in range(STEP):
            line = next(lines)
            r = decode_row(line)
            if direct is not None:
                assert [int(w) for w in next(direct).split()] == [r[0], *r[5:21]], r[0]
            assert r[0] == block*STEP+i
            assert sum(t*k for t,k in r[21]) == r[3] <= r[1]
            assert sum(k for t,k in r[21]) == r[2]
            assert max([t for t,k in r[21]] or [0]) == r[4]
            for k in range(8):
                assert (r[5+k] == 0) == (r[13+k] == -1)
            offsets.append(len(raw)+8)
            buf = grid.read(4*(2+r[2]+r[3]))
            assert len(buf) == 4*(2+r[2]+r[3])
            assert struct.unpack_from('<II',buf) == (r[1],r[2])
            raw.extend(buf)
            rows.append(r)
        def members(b, n):
            offset = offsets[b]
            for i in range(n):
                count, = struct.unpack_from('<I',raw,offset)
                offset += 4*(1+count)
            count, = struct.unpack_from('<I',raw,offset)
            assert 1 < count <= rows[b][4]
            return list(struct.unpack_from('<'+str(count)+'I',raw,offset+4))
        yield make_piece(rows, raw, members)
    assert not grid.read(1) and not lines.readline()
    if direct is not None:
        assert not direct.readline()


def snapshot_digests(pieces):
    return [movie_digest([account(pieces[:n]),account(pieces[max(0,n-1):n])])
            for n in range(len(pieces)+1)]


def build(folder, second=True, snapshots=False):
    with (folder/"grid.bin").open('rb') as grid, (folder/"full.txt").open() as lines:
        if second:
            with (folder/'direct.txt').open() as direct:
                pieces = list(from_host(grid, lines, direct))
        else:
            pieces = list(from_host(grid, lines))
    if snapshots:
        return snapshot_digests(pieces)
    with (folder/'full.txt').open() as f:
        calls = films = 0
        for line in f:
            row = line.split()
            films += int(row[21])
            calls += int(row[22])
    return dict(format=1, pieces=[movie_digest(p) for p in pieces], total=account(pieces),
                cpu_optional_trials=calls, legal_triples_with_repeated_prefix=films)


if __name__ == "__main__":
    print(json.dumps(build(Path(sys.argv[1]), "--forward-only" not in sys.argv, "--snapshots" in sys.argv),
                     indent=2, sort_keys=True))
