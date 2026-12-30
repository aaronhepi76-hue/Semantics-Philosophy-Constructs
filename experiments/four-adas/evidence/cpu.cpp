// Independent CPU implementation of agenda/four-adas-{test,record}.md.
// C++17. Build with -O3 -fPIC -shared. OpenMP is optional.
#include <array>
#include <limits>

namespace {
using U = unsigned;
using K = unsigned long long;
static_assert(std::numeric_limits<U>::digits == 32);
static_assert(std::numeric_limits<K>::digits == 64);
using Lanes = std::array<U, 4>;
constexpr U max_n = 64;
constexpr U contacts = 64;

inline U mix(U z) {
    z ^= z >> 16;
    z *= 0x7feb352du;
    z ^= z >> 15;
    z *= 0x846ca68bu;
    return z ^ (z >> 16);
}

struct Case {
    U a, b, n, mask, top;
    U tag[max_n], source[max_n], offers;
    U read(U s) const { return (offers >> (s >> top)) & 1u; }

    Case(K k, U seed, U size, U d, U family, U pair)
        : a(mix(U(k) ^ seed)), b(mix(U(k >> 32) ^ a ^ 0x9e3779b9u)),
          n(size), mask((1u << d) - 1), top(d - 1), offers(pair) {
        for (U i = 0; i < n; ++i) {
            tag[i] = family == 1 ? U(i == 0) : (i & mask);
            // Families 2 and 3 are explicit copy controls for family zero.
            source[i] = family == 2 ? (i & mask) :
                        (family == 3 && i >= 4 ? ((i - 1) & 3u) : i);
        }
    }

    U mark(U g, U t) const {
        if (t == 0) return 1;
        return mix(b ^ (g * 0x85ebca6bu) ^ (t * 0xc2b2ae35u)) & 1;
    }

    U row(U s, U x, U m) const {
        return mix(a ^ ((4 * s + 2 * x + m) * 0x27d4eb2du));
    }
};

struct Maps {
    Lanes p[max_n], r[max_n];

    void vary(const Case &c, U g) {
        for (U i = 0; i < c.n; ++i) {
            const U v = mix(c.b ^ 0xa511e9b3u ^ (g * 0x9e3779b9u) ^ (c.source[i] * 0x7f4a7c15u));
            for (U j = 0; j < 4; ++j) {
                p[i][j] ^= U((v & 63u) == 0);
                r[i][j] ^= U(((v >> 6) & 63u) == 0);
            }
        }
    }
};

// The first two rows mirror sites N-2 and N-1 before each update.
using Stores = std::array<Lanes, max_n + 2>;

inline U differences(const Lanes &v) {
    return (v[0] ^ v[1]) | (v[0] ^ v[2]) | (v[0] ^ v[3]);
}

// Founders use lanes fixed P, fixed Q, changing P, changing Q.
// Descendants use PP, PQ, QP, QQ. Only the maps survive a life.
template<bool founders, bool changing, bool observe>
U life(const Case &c, U g, Maps &maps, Stores &s) {
    const U n = c.n, mask = c.mask, top = c.top;
    Stores scratch{};
    U pulse_diff = 0, incoming_diff = 0, word = 0;
    if constexpr (observe)
        word |= U((differences(maps.p[0]) | differences(maps.r[0])) == 0) << 8;
    for (U i = 0; i < n; ++i)
        s[i + 2].fill(mask);

    static_assert(contacts % 2 == 0); // Last update writes to s.
    for (U t = 0; t < contacts; ++t) {
        Stores &old = (t & 1) ? scratch : s;
        Stores &next = (t & 1) ? s : scratch;
        old[0] = old[n];
        old[1] = old[n + 1];
        Lanes x;
        x.fill(c.mark(g, t));
        if constexpr (founders) {
            if (t == 16) x = {1, 0, 1, 0};
            if (t == 17) x = {0, 1, 0, 1};
        }
        if constexpr (observe) {
            Lanes m;
            for (U j = 0; j < 4; ++j)
                m[j] = old[1 - maps.p[0][j]][j] >> top;
            incoming_diff |= differences(m);
        }
        for (U i = 0; i < n; ++i) {
            for (U j = 0; j < 4; ++j) {
                const U state = old[i + 2][j];
                U &p = maps.p[i][j];
                U &r = maps.r[i][j];
                // Pick the old sender without data-dependent memory access.
                const U far = 0u - p;
                const U m = ((old[i][j] & far) | (old[i + 1][j] & ~far)) >> top;
                const U h = c.row(state, x[j], m);
                const U exceptional = U(state == mask) & x[j] & m;
                next[i + 2][j] = (h & mask) ^ (c.tag[i] & (0u - exceptional)) ^ (r & m);
                if constexpr (changing) {
                    if (!founders || j >= 2) {
                        p ^= U(((h >> 16) & 7u) == 0);
                        r ^= U(((h >> 19) & 7u) == 0);
                    }
                }
            }
            // Initial pulses all equal one. The 64 new states include the private read.
            if constexpr (observe) pulse_diff |= differences(next[i + 2]);
        }
    }

    if constexpr (observe) {
        U ds = 0, dp = 0, dr = 0;
        for (U i = 0; i < n; ++i) {
            ds |= differences(s[i + 2]);
            dp |= differences(maps.p[i]);
            dr |= differences(maps.r[i]);
        }
        for (U j = 0; j < 4; ++j)
            word |= c.read(s[2][j]) << j;
        word |= U((pulse_diff >> top) == 0) << 4;
        word |= U(ds == 0) << 5;
        word |= U(dp == 0) << 6;
        word |= U(dr == 0) << 7;
        word |= U(incoming_diff != 0) << 9;
    }
    return word;
}

// With m=0, all isolated sites follow the same trajectory within a history.
// p and r still change even though neither can affect the ordinary store.
U isolated(const Case &c) {
    U s[2] = {c.mask, c.mask};
    U p[2] = {}, r[2] = {};
    for (U j = 0; j < 2; ++j) {
        for (U t = 0; t < contacts; ++t) {
            const U x = (t == 16 || t == 17) ? U(t == 16 + j) : c.mark(0, t);
            const U h = c.row(s[j], x, 0);
            s[j] = h & c.mask;
            p[j] ^= U(((h >> 16) & 7u) == 0);
            r[j] ^= U(((h >> 19) & 7u) == 0);
        }
    }
    return c.read(s[0]) | (c.read(s[1]) << 1)
        | (U(s[0] == s[1]) << 6) | (U(p[0] == p[1] && r[0] == r[1]) << 17);
}

U found(const Case &c, Maps &cross) {
    Maps parents{};
    Stores s{};
    life<true, true, false>(c, 0, parents, s);
    U w = isolated(c);
    for (U j = 0; j < 4; ++j)
        w |= c.read(s[2][j]) << (2 + j);

    U dp = 0, dr = 0, dfixed = 0, dchanging = 0;
    U pc[2] = {}, rc[2] = {};
    std::array<U, 4> histogram[4]{};
    for (U i = 0; i < c.n; ++i) {
        const auto &p = parents.p[i];
        const auto &r = parents.r[i];
        dp |= p[2] ^ p[3];
        dr |= r[2] ^ r[3];
        dfixed |= s[i + 2][0] ^ s[i + 2][1];
        dchanging |= s[i + 2][2] ^ s[i + 2][3];
        for (U j = 0; j < 2; ++j) {
            pc[j] += p[2 + j];
            rc[j] += r[2 + j];
        }
        for (U j = 0; j < 4; ++j) {
            cross.p[i][j] = p[2 + (j >> 1)];
            cross.r[i][j] = r[2 + (j & 1)];
            ++histogram[j][2 * cross.p[i][j] + cross.r[i][j]];
        }
    }
    const bool same_joint = histogram[0] == histogram[3];
    w |= dp << 7;
    w |= dr << 8;
    w |= (parents.p[0][2] ^ parents.p[0][3]) << 9;
    w |= (parents.r[0][2] ^ parents.r[0][3]) << 10;
    w |= U(pc[0] == pc[1]) << 11;
    w |= U(rc[0] == rc[1]) << 12;
    w |= U(dchanging == 0) << 13;
    w |= U(same_joint) << 14;
    w |= U(dfixed == 0) << 15;
    w |= U(same_joint && histogram[0] == histogram[1] && histogram[0] == histogram[2]) << 16;
    return w;
}

template<bool changing, bool birth>
void descend(const Case &c, Maps maps, U *out) {
    Stores s{};
    U checkpoint = 1;
    for (U g = 1; g <= 64; ++g) {
        if constexpr (birth) maps.vary(c, g);
        if (g == checkpoint) {
            *out++ = life<false, changing, true>(c, g, maps, s);
            checkpoint *= 4;
        } else {
            life<false, changing, false>(c, g, maps, s);
        }
    }
}

void one(const Case &c, U *out) {
    Maps cross{};
    const U w = found(c, cross);
    for (U mode = 0; mode < 4; ++mode) out[5 * mode] = w;
    descend<false, false>(c, cross, out + 1);
    descend<true,  false>(c, cross, out + 6);
    descend<false, true >(c, cross, out + 11);
    descend<true,  true >(c, cross, out + 16);
}
} // namespace

// Contract: n in {4,8,16,32,64}, d in {2,4,8,16}, family in {0,1} plus the two copy controls,
// first + count <= 2^64 (mathematically), out has count*20 native unsigned words.
extern "C" void compare(unsigned long long first, unsigned count, unsigned seed,
                        unsigned n, unsigned d, unsigned family, unsigned offers, unsigned *out) {
#ifdef _OPENMP
#pragma omp parallel for schedule(static)
#endif
    for (unsigned i = 0; i < count; ++i)
        one(Case(first + i, seed, n, d, family, offers), out + 20ull * i);
}
