"""One exact direct comparison, independent of the earlier evolving-groups run."""
from pathlib import Path
import re, time
from account import *  # standalone
from coord import *  # standalone
from device import *  # standalone
from ledger import VideoStore  # standalone

INTERPRETATION = {
    "any": "At least one earlier movie works with this new image.",
    "partial": "Some earlier movies in this class fit the new image and some fail.",
    "multiple": "Two or more earlier movies in this class fit the new image.",
    "different": "Two legal movies give different sets of direction pairs.",
    "class_change": "They differ on whether sharing a direction is possible or compulsory.",
    "shared_split": "Sharing is compulsory in one and impossible in another.",
    "opposite": "The first square must move in opposite nonzero directions.",
    "joint_only": "Two legal movies agree on both individual lists and disagree on pairs."
}
DIRECTIONS = ['up left', 'up', 'up right', 'left', 'still', 'right',
              'down left', 'down', 'down right']


def accept_movie(piece, fixture):
    pid = piece['id']
    ensure(type(pid) is int and 0 <= pid < END, "Invalid piece number")
    ensure(movie_digest(piece) == fixture['pieces'][pid],
           f"CPU comparison failed on middle images {pid*STEP} through {(pid+1)*STEP-1}")


def unpack_case(k, example):
    idx, group, y, xs = example
    m = idx*4+3
    summaries = {ref_prefix(x,m) for x in xs}
    ensure(len(summaries)==1 and next(iter(summaries))[0], "Class membership mismatch")
    ensure((ref_events(xs,m,y)>>FIELDS.index(k)) & 1, "Event mismatch in "+k)
    return dict(middle_index=idx, class_in_middle=group,
                M=f'{m:04x}', Y=f'{y:04x}',
                earlier=[dict(X=f'{x:04x}', pairs=[list(z) for z in ref_ordered(x,m,y)])
                         for x in xs])


def video_live(pieces, status, evidence):
    total = account(pieces)
    examples = {k: unpack_case(k,v) for k,v in total['first'].items()}
    recent = account(pieces[-1:])
    return dict(status=status, checked=evidence, covered=total,
                final_piece_of_this_snapshot=recent, meanings=INTERPRETATION,
                count_unit="One earlier summary class of size at least two, with one possible third image. Events overlap.",
                direction_ids=DIRECTIONS, target="p=(0,0), q=(1,0) at M",
                reading="X then M then Y. Hex, bit 4*y+x. Each pair gives the direction at p then q. Empty means illegal.",
                earliest=examples,
                caution="Cumulative, ordered by middle mask. Do not add snapshots or estimate prevalence in ordinary films.")


def show_video(info):
    s = info['covered']
    print(f"{info['status']}   {s['middle_images']:,} / {MASK_COUNT:,} middle images   "
          f"{s['legal_prefixes']:,} legal prefixes   "
          f"{s['events']['joint_only']:,} same two lists, different pairs", flush=True)
    if info['status']=='complete':
        print("Each count is for a class and third image. Counts may overlap.")
        for key, n in s["events"].items():
            print(f"{n:>14,}   {INTERPRETATION[key]}")
        ex = info["earliest"]["joint_only"]
        print("First case with equal lists. After the two different starts, both movies have",
              ex['M'], "then", ex['Y'], "(hex).")
        for k in ex["earlier"]:
            print("Start", k['X'], '   ',
                  [(DIRECTIONS[a], DIRECTIONS[b]) for a,b in k["pairs"]])
        print("The survey checks which distinctions survive a proposed memory. "
              "The tracking rule and the grid were supplied.")



def run_video(machine, folder, study, fixture, check_seconds, save_every=8):
    check = lambda p: accept_movie(p, fixture)
    ensure(type(save_every) is int and 1 <= save_every <= END and 0 < check_seconds <= 600,
           "Use a positive checkpoint interval up to 600 seconds")
    store = VideoStore(folder, study, check, machine.device)
    print("Live file", Path(folder)/"Ada-video-live.json")
    print("Recovered", len(store.pieces), "of", END, "verified pieces")
    evidence = dict(recovered=len(store.pieces), comparison="Every 64 middle images against the CPU census")
    def publish(status):
        details = video_live(store.pieces, status, evidence)
        if status == 'complete':
            ensure(details['covered'] == fixture['total'], "Complete totals differ")
        doc = store.snapshot(details)
        show_video(doc)
        return doc
    if len(store.pieces) == END:
        return publish("complete")
    print("Checking the GPU against independent coordinate calculations.", flush=True)
    evidence["reference_films"] = machine.test()
    # Replays are calibration of this examiner's work layout only.
    layouts = {}
    for sections, threads in [(1,128), (4,256), (8,128)]:
        at = time.monotonic()
        piece = machine.piece(3, sections, threads)
        check(piece)
        layouts[(sections,threads)] = time.monotonic()-at
    layout = min(layouts, key=layouts.get)
    evidence.update(layout=list(layout), repeated_test_piece=3, repeated_layouts=3)
    print(evidence["reference_films"], "reference films and three arrangements of piece 3 agree.")
    print("Survey layout", layout, "   These preliminary repeats are excluded.", flush=True)
    pending = []
    last = time.monotonic()
    for pid in range(len(store.pieces), END):
        try:
            block = machine.piece(pid, *layout)
            check(block)
            pending.append(block)
        except KeyboardInterrupt:
            print("Pausing at the last fully checked piece.")
            if pending:
                store.commit(pending)
            return publish("complete" if len(store.pieces)==END else "paused")
        if (pid==0 or pid==END-1 or len(pending)>=save_every or
                time.monotonic()-last >= check_seconds):
            # A hard disconnect during publication is handled on the next run.
            # Never retry a possibly committed write in this live instance.
            store.commit(pending)
            pending = []
            result = publish("complete" if pid==END-1 else "running")
            last = time.monotonic()
    return result


def video_colab(source, fixture, study, label, seconds):
    ensure(isinstance(label,str) and re.fullmatch("[A-Za-z0-9_-]{1,40}",label) is not None,
           "Run name may contain letters, numbers, hyphens and underscores")
    cp = video_cupy()
    gpu = MovieGPU(cp, source)
    print("Device", gpu.device, flush=True)
    from google.colab import drive
    drive.mount("/content/drive")
    folder = Path("/content/drive/MyDrive/Fable-Video")/(label+"-"+study[:10])
    return run_video(gpu, folder, study, fixture, seconds)
