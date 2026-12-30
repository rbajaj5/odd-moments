"""Exact finite checks and a rational endpoint enclosure. Python 3.10+, no dependencies."""

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, floor, log2


def singlet(i, j):
    return j - i  # unnormalized coefficients of |01> - |10>


def state(pairing):
    # Two singlets give the common normalization 1/2. Positions are 1 through 4.
    (i, j), (k, l) = pairing
    return {w: F(singlet(w[i-1], w[j-1]) * singlet(w[k-1], w[l-1]), 2)
            for w in product((0, 1), repeat=4)}


def dot(x, y):
    return sum(x[w] * y[w] for w in x)


def coherence(x):
    # Expectation of X tensor X tensor I tensor I.
    return sum(a * x[1-i, 1-j, k, l] for (i, j, k, l), a in x.items())


def check_code():
    A, B = ((1, 2), (3, 4)), ((1, 4), (2, 3))
    a, b = state(A), state(B)
    assert dot(a, a) == dot(b, b) == 1
    s = abs(dot(a, b))
    assert s == F(1, 2)
    assert (coherence(a), coherence(b)) == (-1, 0)
    regrouped = {w: a[w[0], w[3], w[2], w[1]] for w in a}
    assert abs(dot(regrouped, b)) == 1  # SWAP(2,4), up to phase
    assert a[0, 1, 1, 0] and not b[0, 1, 1, 0]
    def support(x):
        return {"".join(map(str, w)) for w in x if x[w]}
    assert support(a) - support(b) == {"0110", "1001"}
    assert support(b) - support(a) == {"0011", "1100"}
    assert support(a) & support(b) == {"0101", "1010"}
    conclusive = tuple(sum(x[w]**2 for w in x if not y[w])
                       for x, y in ((a, b), (b, a)))
    assert conclusive == (F(1, 2), F(1, 2))
    for k in range(1, 20):
        # Determinant of the two-state Gram matrix with prior t.
        for t in (F(0), F(1, 7), F(1, 2), F(3, 4), F(1)):
            det = t * (1-t) * (1 - s**(2*k))
            lo, hi = (1 - s**k)/2, (1 + s**k)/2
            assert det <= lo*hi and lo + hi == 1
            assert (det == lo*hi) == (t == F(1, 2))
    print("Overlap:", s, "  conclusive probability: 1/2   XX expectations: -1, 0")
    return s, conclusive


def return_recurrence():
    # p_j = probability of an ordinary return by a simple walk at exactly j.
    # The exposed return mass conditional on initial exposure is p_j/2, j>0.
    paths = Counter({0: 1})
    a, u = [F(1)], [F(1)]
    for k in range(1, 12):
        next_paths = Counter()
        for r, count in paths.items():
            if r:
                next_paths[r-1] += count
                next_paths[r+1] += 3 * count
            else:
                next_paths[1] += 4 * count
        paths = next_paths
        assert sum(paths.values()) == 4**k
        a.append(F(paths[0], 2 * 4**k))
        u.append(1 - sum(a[j]*u[k-j] for j in range(1, k+1)))
    return u[-1]


def exhaustive_c():
    # At each node we have a label prefix. The last site's exposed flag is
    # independent of this prefix. The active set contains prior exposed sites.
    active = set()

    def walk(w, left):
        if left == 0:
            return int(w not in active)
        new = w not in active
        total = 0
        for letter in range(4):
            if new and letter == 0:
                active.add(w)
            if new and letter == 2:
                active.remove(w)
            v = w[:-1] if w and w[-1] == (letter ^ 1) else w + (letter,)
            total += walk(v, left-1)
        return total

    return F(walk((), 11), 2 * 4**11)


def enclosure(c, r, n=48):
    """Positive series for ln 2 and the deficit from one bit. Both tails bounded."""
    assert 0 <= r < 1 and n >= 1
    p = 2*c
    ln_lo = sum(F(2, (2*j+1)*3**(2*j+1)) for j in range(n))
    ln_hi = ln_lo + F(2, 3**(2*n+1)) / (1 - F(1, 9))
    deficit = F(0)
    for j in range(1, n+1):
        x = r**(2*j)
        deficit += p*x / ((1 - (1-p)*x) * (2*j)*(2*j-1))
    tail = r**(2*n+2) / (1-r*r)
    return c*(1 - (deficit+tail)/ln_lo), c*(1 - deficit/ln_hi)


def check_rectangle(c, low, conclusive):
    # Integer projection returns in 12 steps. Exposure and sign are independent.
    count = sum(sum(signs) == 0 for signs in product((-1, 1), repeat=12))
    assert count == comb(12, 6)
    bound = F(count, 4 * 2**12)
    assert bound == F(231, 4096) < F(1, 16)
    assert low > 4*c/5 and 4*c/5 - bound > F(1, 4)
    # The 13-site label path takes 6 steps out and 6 back before the final bit.
    labels = (0,)*6 + (1,)*6 + (0,)
    pos, latest, gaps, depths = 0, {}, [], []
    for j, label in enumerate(labels):
        depths.append(pos)
        if pos in latest:
            gaps.append(j-latest[pos])
        latest[pos] = j
        pos += 1 if label == 0 else -1
    assert len(latest) == 7 and gaps == [2, 4, 6, 8, 10, 12]
    for a in (F(0), F(1, 7), F(1, 2)):
        # Enumerate all hidden paths, conditional on the given 13 labels.
        mass = word = seen = changed = F(0)
        for colors in product((0, 1), repeat=len(latest)):
            for flip, weight in ((0, 1-a), (1, a)):
                bits = [colors[j] for j in depths]
                bits[-1] ^= flip
                prob = weight / 2**len(latest)
                mass += prob
                endpoints = prob * conclusive[bits[0]] * conclusive[bits[-1]]
                seen += endpoints
                if bits[0] != bits[-1]:
                    changed += endpoints
                # A conclusive observation is always correct.
                if bits == [0]*12 + [1]:
                    for bit in bits:
                        prob *= conclusive[bit]
                    word += prob
        assert mass == 1 and seen == F(1, 4)
        assert changed / seen == a
        assert word / 4**len(labels) == a / 2**46
    print("Gap-12 intensity upper bound:", bound, "  conclusive word probability: a/2^46")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    r, conclusive = check_code()
    c = return_recurrence()/2
    assert exhaustive_c() == c == F(211469, 524288)
    print("Eleven-step histories:", 4**11, "  cluster starts per site:", c)
    low, high = enclosure(c, r)
    assert high-low < F(1, 10**28)
    scale = 10**20
    lo, hi = floor(low*scale), ceil(high*scale)
    assert (lo, hi) == (33892943290817749602, 33892943290817749603)
    with localcontext() as ctx:
        ctx.prec = 25
        print("Certified quantum endpoint:", Decimal(lo)/scale, "to", Decimal(hi)/scale)
    # Cross-check numerically with a direct sum over cluster sizes.
    def h(x):
        return -x*log2(x) - (1-x)*log2(1-x)
    p = 2*float(c)
    direct = float(c)*sum(p*(1-p)**(k-1)*h((1+float(r)**k)/2) for k in range(1, 40))
    assert abs(direct-float(low)) < 1e-15
    check_rectangle(c, low, conclusive)
    print("Finite checks passed. The infinite-volume and forcing arguments are in the note.")


if __name__ == "__main__":
    main()
