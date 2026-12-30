"""Exact finite checks for SCALING.md and ENTROPY.md. Run with Python 3.10+."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, gcd, lcm

from odd_moments import TOTAL, WEIGHTS, eisenstein_index, family, moments

INDEX = eisenstein_index(3853)
POWERS = (0, *range(1, 36, 2))
Z = (4, -10, 6, 0, 6, -9, -1, 8, -5, 1)


def difference(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def counts(values):
    assert set(values) <= set(WEIGHTS)
    return tuple(values.count(v) for v in WEIGHTS)


def parity(c):
    return (c[1] + c[3]) % 2


def power(c, j):
    return sum(a * v**j for a, v in zip(c, WEIGHTS, strict=True))


def check_pair(x, y, scale):
    """Check admissibility including the cubic restriction, using counts."""
    for a, size in ((x, 4), (y, 9)):
        assert all(isinstance(i, int) and i >= 0 for i in a)
        assert sum(a) == size * scale and power(a, 1) == TOTAL * scale
    c = difference(x, y)
    assert power(c, 3) % INDEX == 0
    return c


def scale_three():
    u = [i for i, a in enumerate(Z, 1) for _ in range(a)]
    v = [i for i, a in enumerate(Z, 1) for _ in range(-a)]
    assert len(u) == len(v) == 25 and sum(u) == sum(v) == 126
    assert moments(u) == moments(v)
    # Delete A from U and B from V before forming the two right sides.
    u.remove(1)
    u.remove(3)
    v.remove(2)
    v.remove(2)
    p = [1, 1, 5, 5, 5, 5, 70, 70, 70, 100]
    q = [100, 100, 10, 4]
    a = check_pair(counts(p + [1, 3]), counts(q + v), 3)
    b = check_pair(counts(p + [2, 2]), counts(q + u), 3)
    assert difference(a, b) == Z + (0,) * 9
    assert parity(a) == parity(b) == 1
    shared = (0, 22470, -4958370570, -75293746960530)
    for c in (a, b):
        assert tuple(power(c, j) for j in (1, 3, 5, 7)) == shared
    gap = power(a, 9) - power(b, 9)
    assert gap == 17418240
    print("Scale 3, shared moments:", shared, "ninth difference:", gap)


def high_parts(parts, budget):
    """Enumerate multisets of normalized weights with sum at most budget."""
    yield ()
    for i, v in enumerate(parts):
        if v <= budget:
            for rest in high_parts(parts[i:], budget - v):
                yield (v,) + rest


def basis(v):
    rows = [comb(v + k - 1, 2*k - 1) for k in range(1, 5)]
    a, b, c, d = rows
    return rows + [1 - a + b - 2*c + 5*d]


def low_differences(budget):
    """Exhaust the kernel on weights 1 to 10 with each sign budgeted."""
    rows = list(zip(*(basis(v) for v in range(1, 11))))
    for i, row in enumerate(rows, 1):
        assert min(row) >= 0 and not any(row[:i-1]) and row[i-1] > 0

    def visit(i, pos, neg, tail):
        if not i:
            assert all(sum(a*b for a, b in zip(row, tail)) == 0 for row in rows)
            yield tail
            return
        row = rows[min(i, 5) - 1]
        fixed = sum(a*b for a, b in zip(row[i:], tail))
        limit = max(row[:i-1], default=0)
        for value in range(-neg, pos + 1):
            p, q = pos - max(value, 0), neg + min(value, 0)
            current = fixed + row[i-1] * value
            # The unassigned prefix can contribute only in [-q*limit, p*limit].
            if -p*limit <= current <= q*limit:
                yield from visit(i - 1, p, q, (value,) + tail)

    yield from visit(10, budget, budget, ())


def scale_two():
    assert WEIGHTS == (*range(1, 10), *range(10, 101, 10))
    assert 26*4 < 120 and 26*36 < 5040 and 2*26 < 21*6
    high = tuple(v // 10 for v in WEIGHTS if v > 10)
    for parts, total in ((high, 29292), (high + (20,), 30501)):
        seen = set()
        for p in high_parts(parts, 448 // 10):
            key = tuple(sum(v**k - v for v in p) for k in (3, 5, 7))
            assert key not in seen
            seen.add(key)
        assert len(seen) == total
        print("Scale 2, maximum weight", 10*max(parts), "distinct triples:", total)
    assert set(low_differences(25)) == {(0,)*10, Z, tuple(-a for a in Z)}
    assert 26*10 < 448 and 126 + 200 < 448
    print("Scale 2, low differences: zero and the two signs of z")


def sharp_degree():
    """Construct a degree-33 collision using the integer kernel vector."""
    pad = check_pair(counts((6, 8, 8, 90)), counts((1,)*5 + (5, 5, 7, 90)), 1)
    assert power(pad, 3) == 2 * INDEX
    x = counts(WEIGHTS + (1, 7, 9, 30, 30))
    y = counts(WEIGHTS + (1,)*28 + (7,)*7)
    assert min(x) == min(y) == 1
    assert power(check_pair(x, y, 6), 3) == 164 * INDEX

    # Nonzero pivots certify rank 19. Stop back substitution one row
    # early to find a vector killed by the constant and all odd rows to 33.
    rows = []
    for k in POWERS:
        row = [Fraction(v**k) for v in WEIGHTS]
        for j, prev in enumerate(rows):
            row = [a - row[j]*b for a, b in zip(row, prev)]
        pivot = row[len(rows)]
        assert pivot
        rows.append([a / pivot for a in row])
    assert len(rows) == len(WEIGHTS) == 19
    z = [Fraction(0)] * 18 + [Fraction(1)]
    for i in reversed(range(18)):
        z[i] = -sum(a*b for a, b in zip(rows[i], z))
    denominator = lcm(*(a.denominator for a in z))
    z = tuple(int(a * denominator) for a in z)
    assert gcd(*z) == 1
    assert all(power(z, j) == 0 for j in POWERS[:-1]) and power(z, 35) != 0

    # Use an even perturbation to keep the parity bit unchanged.
    n = 2 * max(map(abs, z))
    left, right = (tuple(n*i for i in a) for a in (x, y))
    shifted = tuple(a + 2*b for a, b in zip(left, z))
    c = check_pair(left, right, 6*n)
    d = check_pair(shifted, right, 6*n)
    assert parity(c) == parity(d)
    assert all(power(c, j) == power(d, j) for j in POWERS[:-1])
    assert power(c, 35) != power(d, 35)
    print("Rank 19, degree-33 collision separated by degree 35 at scale", 6*n)


def six_symbols():
    """Check every scale-one fiber, then select the four visible labels."""
    left = [(moments(x), counts(x)) for x in family(4, TOTAL)]
    right = [(moments(y), counts(y)) for y in family(9, TOTAL)]
    assert (len(left), len(right)) == (51, 6398)
    by_seven = {}
    raw = 0
    for (x, u), (y, v) in product(left, right):
        key = difference(x, y)
        raw += key[1] % INDEX == 0
        c = difference(u, v)
        assert by_seven.setdefault(key, c) == c
    assert raw == 3090 and len(by_seven) == 266583
    by_five = defaultdict(list)
    for (_, d3, d5, d7), c in by_seven.items():
        by_five[d3, d5].append((parity(c), d7))
    assert Counter(map(len, by_five.values())) == {1: 265583, 2: 500}
    assert all(len({b for b, _ in fiber}) == len(fiber) for fiber in by_five.values())
    restricted = {k: sorted(v) for k, v in by_five.items() if k[0] % INDEX == 0}
    assert Counter(map(len, restricted.values())) == {1: 2466, 2: 2}
    labels = [(378780, 4221055500), (511032, 5127140640),
              (-719040, -9119900280), (-574590, -5675824830)]
    assert [restricted[k] for k in labels] == [
        [(0, 39592983415020), (1, 39592983641820)],
        [(0, 45030316131192), (1, 45030316735992)],
        [(1, -97036790002320)], [(0, -47480141105670)]]
    print("Scale 1, doubletons: 500 total, 2 in the cubic restriction")
    return labels


# Right multiplication on the free group. Opposite letters are 0/1 and 2/3.
def step(word, s):
    return word[:-1] if word and word[-1] == (s ^ 1) else word+(s,)


def words(n, prefix=()):
    if len(prefix) == n:
        yield prefix
    else:
        for s in range(4):
            if not prefix or s != (prefix[-1] ^ 1):
                yield from words(n, prefix+(s,))


def check_window(radius):
    # Complete partial right translations on the ball to permutations.
    ball = [w for k in range(radius+1) for w in words(k)]
    pts = set(ball)
    perm = {}
    for s in (0, 2):
        g = {w: step(w, s) for w in ball if step(w, s) in pts}
        g.update(zip(sorted(pts - set(g)), sorted(pts - set(g.values()))))
        assert set(g) == pts == set(g.values())
        perm[s] = g
        perm[s ^ 1] = {y: x for x, y in g.items()}
    seen = 0
    for n in range(1, 2*radius+1):
        for w in words(n):
            j = n//2
            start = tuple(s ^ 1 for s in reversed(w[:j]))
            end = start
            for letter in w:
                end = perm[letter][end]
            assert end == w[j:] and end != start
            seen += 1
    assert seen == 2*(3**(2*radius)-1)
    # The integer coordinate changes by +1 or -1. Odd-length words
    # cannot be relations, so equality extends one more time step.
    print("Ball size:", len(ball), "nonidentity tests:", seen,
          "guaranteed matching block length:", 2*radius + 2)


def finite_walk(alphabet, n=7):
    # Count distinct exposed sites two ways. Also count every possible
    # hidden word conditional on the steps through length n on the free tree.
    raw = 0
    first = 0
    laws = defaultdict(Fraction)
    for a in product(range(4), repeat=n):
        pos = ()
        sites = []
        for s in a:
            sites.append(pos)
            pos = step(pos, s)
        exposed = list(dict.fromkeys(sites[i] for i in range(n) if a[i] < 2))
        raw += len(exposed)
        # Given exposure at time zero, check for no later exposure at e.
        if a[0] < 2 and not any(a[i] < 2 and not sites[i] for i in range(1, n)):
            first += 1
        obs = tuple(alphabet[s] for s in a)
        # Verify the hidden words, with one bit for each distinct exposed site.
        visits = [exposed.index(sites[i]) for i in range(n) if a[i] < 2]
        hidden = {tuple(bits[i] for i in visits)
                  for bits in product(range(2), repeat=len(exposed))}
        m = 2**len(exposed)
        assert len(hidden) == m
        laws[obs] += Fraction(len(hidden), m * 4**n)
    assert len(laws) == 4**n and set(laws.values()) == {Fraction(1, 4**n)}
    # An independent radial recurrence. Return mass at lag j > 0, conditional
    # on exposure now, equals p_j(e) by symmetry of the free tree.
    # Exposure at the return contributes a further factor of 1/2.
    d = Counter({0: 1})
    ret = [Fraction(1)]
    for j in range(1, n):
        t = Counter()
        for r, count in d.items():
            if r:
                t[r-1] += count
                t[r+1] += 3*count
            else:
                t[1] += 4*count
        d = t
        ret.append(Fraction(d[0], 2*4**j))
    # Conditional probability of no later exposed visit through k from
    # the last-visit decomposition sum_{j=0}^k ret[j]*u[k-j] = 1.
    u = [Fraction(1)]
    for k in range(1, n):
        u.append(1-sum(ret[j]*u[k-j] for j in range(1, k+1)))
    assert Fraction(2*first, 4**n) == u[-1]
    assert Fraction(raw, 4**n) == sum(u)/2
    if n == 7:
        assert Fraction(raw, n*4**n) == Fraction(913, 2048)
    print("Free tree length", n, "exact hidden bits per site", Fraction(raw, n*4**n))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run Python with assertions enabled.")
    scale_three()
    scale_two()
    sharp_degree()
    check_window(5)
    finite_walk(six_symbols())
    print("All finite checks passed.")
