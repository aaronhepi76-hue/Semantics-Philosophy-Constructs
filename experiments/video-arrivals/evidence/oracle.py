def detail_reference(frames, s=1, half=24, mode=0):
    """Small CPU replay. Rows increase south, site order is N, E, S, W.

    Return the pulse movie, final pair strengths in sixths, and the 24
    post-dark responses with unavailable optical arguments masked out.
    Modes 0, 1 and 2 use all wires, two horizontal cuts and no wires.
    """
    from itertools import combinations, permutations
    from operator import index
    import numpy as np

    frames = np.asarray(frames)
    s, half, mode = map(index, (s, half, mode))
    if frames.ndim != 3 or frames.dtype != np.uint8 or min(frames.shape[1:]) < 1:
        raise ValueError("expected uint8 frames shaped (ticks, height, width)")
    if s < 1 or not 0 <= half <= 128 or mode not in (0, 1, 2):
        raise ValueError("invalid optical offset, threshold or wiring mode")
    _, h, w = frames.shape
    sites = range(4)
    pairs = tuple(combinations(sites, 2))

    def offset(planes, d):
        """Read each plane d pixels along its own direction, without wrap."""
        out = np.zeros_like(planes)
        out[0, d:, :] = planes[0, :-d, :]
        out[1, :, :-d] = planes[1, :, d:]
        out[2, :-d, :] = planes[2, d:, :]
        out[3, :, d:] = planes[3, :, :-d]
        return out

    old = np.zeros((4, h, w), dtype=bool)
    available = offset(np.ones_like(old), s)
    loads = np.zeros((4, 4, h, w), dtype=np.int64)
    increments = np.array([0, 0, 6, 3, 2], dtype=np.int64)
    pulses = np.empty_like(frames)
    for t, frame in enumerate(frames):
        light = offset(np.broadcast_to(frame, old.shape), s)
        wire = offset(old[[2, 3, 0, 1]], 1)
        if mode == 1:
            for cut in (h // 2 - s, h // 2 + s):
                if 0 < cut < h:
                    wire[0, cut] = wire[2, cut - 1] = False
        elif mode == 2:
            wire.fill(False)

        # The zero diagonal excludes self from the strength sums.
        others = old.sum(axis=0) - old
        drive = others * loads.sum(axis=1) - 3 * (loads * old).sum(axis=1)
        now = available & ((light >= 128 + half) |
                           ((light >= 128 - half) & (wire | (drive > 0))))
        pulses[t] = np.packbits(now, axis=0, bitorder="little")[0]
        add = increments[now.sum(axis=0)]
        for i, j in pairs:
            loads[i, j] += add * (now[i] & now[j])
            loads[j, i] = loads[i, j]
        old = now

    if loads.max() > np.iinfo(np.uint16).max:
        raise OverflowError("final strength exceeds uint16")
    weights = np.stack([loads[i, j] for i, j in pairs]).astype(np.uint16)
    probes = np.zeros((h, w), dtype=np.uint32)
    row = loads.sum(axis=1)
    for bit, (i, j) in enumerate(permutations(sites, 2)):
        # After darkness the two complementary drives have opposite signs.
        a, b = (k for k in sites if k != i and k != j)
        single = row[i] - 3 * loads[i, j]
        probes[available[i] & available[j] & (single > 0)] |= 1 << bit
        probes[available[i] & available[a] & available[b] & (single < 0)] |= 1 << (12 + bit)
    return pulses, weights, probes
