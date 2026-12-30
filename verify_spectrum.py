"""Finite checks for SPECTRUM.md. Run with Python 3.10+ and assertions enabled."""

from collections import Counter
from fractions import Fraction
from itertools import product

from verify_extensions import check_window, step

LENGTH = 12
EXPECTED = Fraction(211469, 524288)
EVEN_INCREMENTS = (
    Fraction(1, 2), Fraction(7, 16), Fraction(107, 256),
    Fraction(839, 2048), Fraction(26579, 65536), EXPECTED,
)


def fresh_exposures():
    # Walk the entire four-ary label tree to depth 11. At depth i the next
    # exposure is fresh iff no earlier exposed vertex is the current vertex.
    # Its outgoing label is independent, with exposure probability 1/2.
    fresh = [0] * LENGTH
    exposed = set()

    def visit(word, i):
        unseen = word not in exposed
        fresh[i] += unseen
        if i == LENGTH - 1:
            return
        if unseen:
            exposed.add(word)
        for s in (0, 1):
            visit(step(word, s), i + 1)
        if unseen:
            exposed.remove(word)
        for s in (2, 3):
            visit(step(word, s), i + 1)

    visit((), 0)
    return [Fraction(n, 2 * 4**i) for i, n in enumerate(fresh)]


def renewal():
    # Radial path counts on the degree-four tree. Conditional on exposure
    # at zero, symmetry leaves each return probability unchanged.
    paths = Counter({0: 1})
    a, u = [Fraction(1)], [Fraction(1)]
    for k in range(1, LENGTH):
        nxt = Counter()
        for r, count in paths.items():
            if r:
                nxt[r - 1] += count
                nxt[r + 1] += 3 * count
            else:
                nxt[1] += 4 * count
        paths = nxt
        a.append(Fraction(paths[0], 2 * 4**k))
        u.append(1 - sum(a[j] * u[k - j] for j in range(1, k + 1)))
    return [v / 2 for v in u]


def color_law(labels, bits, q):
    """Conditional bit probability on the free tree, also valid on the witness path."""
    word = ()
    probability = Fraction(1)
    latest = {}
    bit_stream = iter(bits)
    for i, s in enumerate(labels):
        if s < 2:
            bit = next(bit_stream)
            if word not in latest:
                probability *= Fraction(1, 2)
            else:
                j, previous = latest[word]
                if i - j < LENGTH:
                    probability *= int(bit == previous)
                else:
                    probability *= (1 - q if bit == previous else q)
            latest[word] = i, bit
        word = step(word, s)
    assert next(bit_stream, None) is None
    return probability


def check_witness():
    # On this out-and-back path the integer coordinate distinguishes depths
    # 0,...,6. Group cancellation identifies all the returning visits.
    labels = (0,) * 6 + (1,) * 6 + (0,)
    depths = (0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1, 0)
    witness = (0,) * 12 + (1,)
    # Either 12-site window uses one fair bit per distinct depth.
    # Build the target distributions independently of the flip rule.
    colors = list(product((0, 1), repeat=7))
    targets = [
        {tuple(bits[j] for j in window): Fraction(1, 2**7) for bits in colors}
        for window in (depths[:-1], depths[1:])
    ]
    assert all(len(target) == 128 for target in targets)
    for q in (Fraction(0), Fraction(1, 7), Fraction(1, 2)):
        prefix, suffix = Counter(), Counter()
        for bits in product((0, 1), repeat=13):
            mass = color_law(labels, bits, q)
            if mass:
                prefix[bits[:-1]] += mass
                suffix[bits[1:]] += mass
        assert sum(prefix.values()) == sum(suffix.values()) == 1
        assert [prefix, suffix] == targets
        p = color_law(labels, witness, q) / 4**13
        assert p == q / 2**33
        print(f"q={q}, both 12-site marginals agree, 13-site word probability: {p}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check_window(5)
    rates = fresh_exposures()
    assert rates == renewal()
    assert tuple(rates[1::2]) == EVEN_INCREMENTS
    assert sum(rates[:7]) / 7 == Fraction(913, 2048)
    print("Checked all", 4**11, "eleven-step histories.")
    print("Maximum loss:", rates[-1], "=", float(rates[-1]), "bits per site")
    check_witness()
    print("All finite spectrum checks passed.")
