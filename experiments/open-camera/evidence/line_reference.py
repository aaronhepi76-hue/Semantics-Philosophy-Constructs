"""Independent finite line check for camera-edges/theory.md §4 at 543003d.

Use the stated old images, constant S or R, a fully measured line and
positive union. Enumerate complete scenes before testing any new reading.
Reject the predictions on any mismatch of eligible paths, endpoint sets,
conflicts or routes from 1 at time -1. Extend the dark-mask comparison to
every simultaneous set of lights and blanks on the possible landing span.
This tests d=1,2,3 only. Run with python3 -ISB line_reference.py.
"""
import json
from itertools import product


def scenes(images):
    # Every path must touch the last picture. Each last light independently
    # has S only, R only, or both. Check all other times by exact equality.
    last = sorted(images[0])
    for choices in product((1, 2, 3), repeat=len(last)):
        paths = {(x + v, v) for x, pair in zip(last, choices)
                 for v in (0, 1) if pair & (1 << v)}
        if all({y - k*v for y, v in paths} == picture
               for k, picture in enumerate(images, 1)):
            yield paths, choices[last.index(1)]


def check(d, hole):
    images = [set(range(1 - d - k, d + 1)) for k in range(1, d + 1)]
    if hole:
        images[0].remove(0)
    span = range(-d, d + 2)

    def encode(sites):
        return sum(1 << (x + d) for x in sites)

    def decode(mask):
        return [x for x in span if mask & (1 << (x + d))]

    eligible = set()
    pictures = {}
    count = 0
    for paths, mark in scenes(images):
        eligible.update(paths)
        landing = encode({y for y, v in paths})
        # Identical new pictures meet exactly the same readings. Preserve
        # both mark alternatives if they occur in different scenes.
        pictures[landing] = pictures.get(landing, 0) | mark
        count += 1

    still = sorted(y for y, v in eligible if v == 0)
    right = sorted(y for y, v in eligible if v == 1)
    assert still == [x for x in range(-d, d + 1) if not hole or x != 0]
    assert right == [x for x in range(1 - d, d + 2) if not hole or x != 1]
    assert {(y, v) for y, v in eligible if y - v == 1} == {(1, 0), (2, 1)}
    assert count > 0
    all_sites = (1 << len(span)) - 1
    possible, forced = 0, all_sites
    for picture in pictures:
        possible |= picture
        forced &= picture
    assert possible == all_sites
    assert decode(forced) == list(range(1 - d, 0)) + list(range(2, d + 1))

    # Once forced lights are available, the two extreme old positions
    # -d and 1 at lag d still need {-d,0} and {1,d+1}. In the full film
    # the central light at lag 1 also needs {0,1}. Test sufficiency too.
    pairs = [[-d, 0], [1, d + 1]]
    if not hole:
        pairs.append([0, 1])
    marks = []
    tested = 0
    for dark in range(all_sites + 1):
        conflict = bool(dark & forced) or any(
            dark & encode(pair) == encode(pair) for pair in pairs)
        prediction = 0 if conflict else sum(
            1 << v for v in (0, 1) if not dark & encode([1 + v]))
        allowed = all_sites ^ dark
        light = allowed
        while True:
            actual = 0
            for picture, mark in pictures.items():
                if not picture & dark and picture & light == light:
                    actual |= mark
            assert actual == prediction, (d, hole, dark, light, actual, prediction)
            tested += 1
            if light == 0:
                marks.append(str(actual))
                break
            light = (light - 1) & allowed
    assert tested == 3 ** len(span)
    assert marks[0] == "3" and marks[encode([0, 1])] == ("2" if hole else "0")
    return "".join(marks), {
        "choices_tested": 3 ** len(images[0]), "compatible_scenes": count,
        "distinct_new_pictures": len(pictures), "stationary": still,
        "moving_landings": right, "possible": decode(possible),
        "forced": decode(forced), "minimal_dark_pairs": sorted(pairs),
        "ternary_reports": tested,
    }


if __name__ == "__main__":
    maps, cases = {}, {}
    for d, hole in product((1, 2, 3), (0, 1)):
        key = f"{d}-{hole}"
        maps[key], cases[key] = check(d, hole)
    print(json.dumps({"maps": maps, "cases": cases}, indent=2, sort_keys=True))
