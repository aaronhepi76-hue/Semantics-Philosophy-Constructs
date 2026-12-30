// One ring per (case, condition), W = min(N,32) consecutive threads.
// Launch ceil(count * 4 * W / blockDim.x) blocks of a multiple of 32.
// Four low bits at a site mean fixed P,Q and changing P,Q in the founders,
// then PP,PQ,QP,QQ. All arithmetic in the dynamics is unsigned 32-bit.
typedef unsigned U;
typedef unsigned long long Wide;
#define DEVICE __device__ __forceinline__

DEVICE U mix(U z) {
    z ^= z >> 16;
    z *= 0x7feb352du;
    z ^= z >> 15;
    z *= 0x846ca68bu;
    return z ^ (z >> 16);
}

struct Ring {
    U active, members, prev, prev2, offers;

    // Only at a private cut. Bit zero supplies the left offer, bit one the right.
    template<int L>
    DEVICE U take(U selectors) const {
        U result = 0;
        #pragma unroll
        for (int j = 0; j < L; ++j)
            result |= ((offers >> ((selectors >> j) & 1u)) & 1u) << j;
        return result;
    }

    // All still-live lanes perform each collective. Only this ring contributes
    // to its results, even in a partially used final warp.
    DEVICE U where(bool pred) const {
        return __ballot_sync(active, pred) & members;
    }
};

struct Site {
    U s[4], p, r;

    DEVICE void reset(U mask) {
        s[0] = s[1] = s[2] = s[3] = mask;
    }
    DEVICE U pulses(U top) const {
        return (s[0] >> top) | ((s[1] >> top) << 1) |
              ((s[2] >> top) << 2) | ((s[3] >> top) << 3);
    }
    DEVICE void cross() {
        p = ((p & 4u) ? 3u : 0u) | ((p & 8u) ? 12u : 0u);
        r = ((r & 4u) ? 5u : 0u) | ((r & 8u) ? 10u : 0u);
    }
    DEVICE void advance(U a, U mask, U label, U x, U m, U changing) {
        U dp = 0, dr = 0;
        #pragma unroll
        for (int j = 0; j < 4; ++j) {
            U incoming = (m >> j) & 1u;
            U row = 4u * s[j] + 2u * ((x >> j) & 1u) + incoming;
            U h = mix(a ^ (row * 0x27d4eb2du));
            U exceptional = (row == 4u * mask + 3u) ? label : 0u;
            s[j] = (h ^ exceptional ^ ((r >> j) & incoming)) & mask;
            dp |= U((h & 0x00070000u) == 0) << j;
            dr |= U((h & 0x00380000u) == 0) << j;
        }
        p ^= dp & changing;
        r ^= dr & changing;
    }
};

// With m=0 the site label and rule bit never affect ordinary storage.
// Thus each history needs one isolated representative, including both settings.
struct Isolated {
    U s, p, r;
    DEVICE void advance(U a, U mask, U x) {
        U h = mix(a ^ ((4u * s + 2u * x) * 0x27d4eb2du));
        s = h & mask;
        p ^= (h & 0x00070000u) == 0;
        r ^= (h & 0x00380000u) == 0;
    }
};

// K=1 has one site per thread. K=2 has sites 2i and 2i+1 in thread i.
template<int K>
DEVICE U pack(const Site (&site)[K], U top) {
    U bits = 0;
    #pragma unroll
    for (int l = 0; l < K; ++l) bits |= site[l].pulses(top) << (4*l);
    return bits;
}

template<int K>
DEVICE U contact(Site (&site)[K], const U (&label)[K], const Ring &ring,
                 U a, U mask, U x, U old, U changing) {
    U previous = __shfl_sync(ring.active, old, ring.prev);
    // For adjacent pairs, the second predecessor is the same position
    // in the previous pair. The closer predecessor straddles two pairs.
    U farBits = (K == 2) ? previous : __shfl_sync(ring.active, old, ring.prev2);
    U nearBits = (K == 2) ? ((previous >> 4) | (old << 4)) : previous;
    U received = 0;
    #pragma unroll
    for (int l = 0; l < K; ++l) {
        U nearPulse = nearBits >> (4*l), farPulse = farBits >> (4*l);
        U m = (nearPulse ^ ((nearPulse ^ farPulse) & site[l].p)) & 15u;
        if (l == 0) received = m;
        site[l].advance(a, mask, label[l], x, m, changing);
    }
    return received;  // site zero in the reporting lane
}

// Adjacent line differences within each nibble, never across sites.
DEVICE U differences(U bits) {
    return (bits ^ (bits >> 1)) & 0x77u;
}

template<int K>
DEVICE U foundingRecord(const Site (&site)[K], const Ring &ring, U top,
                        const Isolated &ip, const Isolated &iq) {
    Wide pp = 0, pq = 0, rp = 0, rq = 0;
    bool fixedEqual = true, changingEqual = true;
    #pragma unroll
    for (int l = 0; l < K; ++l) {
        // Each site's bit position is the same in all four sets. Their
        // order is irrelevant to equality, intersections and counts.
        pp |= Wide(ring.where(site[l].p & 4u)) << (32*l);
        pq |= Wide(ring.where(site[l].p & 8u)) << (32*l);
        rp |= Wide(ring.where(site[l].r & 4u)) << (32*l);
        rq |= Wide(ring.where(site[l].r & 8u)) << (32*l);
        fixedEqual &= site[l].s[0] == site[l].s[1];
        changingEqual &= site[l].s[2] == site[l].s[3];
    }
    bool allFixed = !ring.where(!fixedEqual);
    bool allChanging = !ring.where(!changingEqual);
    bool sameP = __popcll(pp) == __popcll(pq);
    bool sameR = __popcll(rp) == __popcll(rq);
    // The two marginals and count of (1,1) determine the whole 2x2 table.
    int both = __popcll(pp & rp);
    bool joint = sameP && sameR && both == __popcll(pq & rq);
    bool allJoint = joint && both == __popcll(pp & rq) && both == __popcll(pq & rp);
    return ring.take<6>((ip.s >> top) | ((iq.s >> top) << 1) | (site[0].pulses(top) << 2))
        | (U(ip.s == iq.s) << 6) | (U(pp != pq) << 7) | (U(rp != rq) << 8)
        | ((((site[0].p >> 2) ^ (site[0].p >> 3)) & 1u) << 9)
        | ((((site[0].r >> 2) ^ (site[0].r >> 3)) & 1u) << 10)
        | (U(sameP) << 11) | (U(sameR) << 12) | (U(allChanging) << 13)
        | (U(joint) << 14) | (U(allFixed) << 15) | (U(allJoint) << 16)
        | (U(ip.p == iq.p && ip.r == iq.r) << 17);
}

template<int K>
DEVICE U descendantRecord(const Site (&site)[K], const Ring &ring, U top,
                          U emittedDiff, U receivedDiff, bool sameStart) {
    U finalPulses = pack(site, top);
    emittedDiff |= differences(finalPulses);
    bool sameState = true, sameP = true, sameR = true;
    #pragma unroll
    for (int l = 0; l < K; ++l) {
        const Site &v = site[l];
        sameState &= (v.s[0] == v.s[1] && v.s[0] == v.s[2] && v.s[0] == v.s[3]);
        sameP &= !differences(v.p);
        sameR &= !differences(v.r);
    }
    U silent = !ring.where(emittedDiff != 0);
    U allS = !ring.where(!sameState);
    U allP = !ring.where(!sameP);
    U allR = !ring.where(!sameR);
    return ring.take<4>(finalPulses) | (silent << 4) | (allS << 5) | (allP << 6)
        | (allR << 7) | (U(sameStart) << 8) | (U(receivedDiff != 0) << 9);
}

template<int K>
DEVICE void simulate(const Ring &ring, U lane, Wide key, U seed, U d,
                     U family, U mode, U *row) {
    U a = mix(U(key) ^ seed);
    U b = mix(U(key >> 32) ^ a ^ 0x9e3779b9u);
    U mask = (1u << d) - 1u, top = d - 1u;
    Site site[K];
    U label[K];
    #pragma unroll
    for (int l = 0; l < K; ++l) {
        U i = K * lane + l;
        label[l] = (family ? U(i == 0) : i) & mask;
        site[l].p = site[l].r = 0;
        site[l].reset(mask);
    }
    Isolated ip = {mask, 0, 0}, iq = {mask, 0, 0};
    #pragma unroll 1
    for (U t = 0; t < 64; ++t) {
        U x = (t == 0 || (mix(b ^ (t * 0xc2b2ae35u)) & 1u)) ? 15u : 0u;
        if (t == 16) x = 5u;
        if (t == 17) x = 10u;
        ip.advance(a, mask, x & 1u);
        iq.advance(a, mask, (x >> 1) & 1u);
        contact(site, label, ring, a, mask, x, pack(site, top), 12u);
    }
    U word = foundingRecord(site, ring, top, ip, iq);
    if (lane == 0) row[0] = word;
    #pragma unroll
    for (int l = 0; l < K; ++l) site[l].cross();

    U changing = (mode & 1u) ? 15u : 0u;
    U inspect = 1, index = 1;
    #pragma unroll 1
    for (U g = 1; g <= 64; ++g) {
        #pragma unroll
        for (int l = 0; l < K; ++l) {
            U i = K * lane + l;
            site[l].reset(mask);
            if (mode & 2u) {
                U v = mix(b ^ 0xa511e9b3u ^ (g * 0x9e3779b9u) ^ (i * 0x7f4a7c15u));
                if ((v & 63u) == 0) site[l].p ^= 15u;
                if ((v & 4032u) == 0) site[l].r ^= 15u;
            }
        }
        bool sameStart = !(differences(site[0].p) | differences(site[0].r));
        U emittedDiff = 0, receivedDiff = 0;
        U history = b ^ (g * 0x85ebca6bu);
        #pragma unroll 1
        for (U t = 0; t < 64; ++t) {
            U x = (t == 0 || (mix(history ^ (t * 0xc2b2ae35u)) & 1u)) ? 15u : 0u;
            U old = pack(site, top);
            U received = contact(site, label, ring, a, mask, x, old, changing);
            emittedDiff |= differences(old);
            receivedDiff |= differences(received);
        }
        if (g == inspect) {
            word = descendantRecord(site, ring, top, emittedDiff, receivedDiff, sameStart);
            if (lane == 0) row[index] = word;
            ++index;
            inspect *= 4u;
        }
    }
}

extern "C" __global__ void survey(unsigned long long first, unsigned count,
                                   unsigned seed, unsigned n, unsigned d,
                                   unsigned family, unsigned offers, unsigned *out) {
    U width = n < 32u ? n : 32u;
    Wide tid = Wide(blockIdx.x) * blockDim.x + threadIdx.x;
    Wide slot = tid / width;
    bool valid = slot < Wide(count) * 4u;
    U active = __ballot_sync(0xffffffffu, valid);
    if (!valid) return;  // always a whole number of rings
    U lane = threadIdx.x & (width - 1u);
    U base = threadIdx.x & (32u - width);
    Ring ring = {active, (0xffffffffu >> (32u - width)) << base,
                 base | ((lane - 1u) & (width - 1u)),
                 base | ((lane - 2u) & (width - 1u)), offers};
    Wide key = first + (slot >> 2);
    U mode = U(slot) & 3u;
    U *row = out + slot * 5u;
    if (n == 64u) simulate<2>(ring, lane, key, seed, d, family, mode, row);
    else simulate<1>(ring, lane, key, seed, d, family, mode, row);
}
#undef DEVICE
