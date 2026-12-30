from account import *  # standalone
from coord import *  # standalone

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
    return describe_video(account(pieces), account(pieces[-1:]), status, evidence)


def describe_video(total, recent, status, evidence):
    examples = {k: unpack_case(k,v) for k,v in total['first'].items()}
    return dict(status=status, checked=evidence, covered=total,
                final_piece_of_this_snapshot=recent, meanings=INTERPRETATION,
                count_unit="One earlier summary class of size at least two, with one possible third image. Events overlap.",
                direction_ids=DIRECTIONS, target="p=(0,0), q=(1,0) at M",
                reading="X then M then Y. Hex, bit 4*y+x. Each pair gives the direction at p then q. Empty means illegal.",
                earliest=examples,
                caution="Cumulative, ordered by middle mask. Do not add snapshots or estimate prevalence in ordinary films.")
