"""Finite checks for WALKS.md, using the six symbols from verify_extensions."""

from fractions import Fraction
from itertools import product

from verify_extensions import six_symbols


# The signed letters 1, 2, 3 denote A, B, C and negatives denote inverses.
VISIBLE = {1: 0, -1: 0, 2: 1, -2: 1, 3: 2, -3: 3}
LIFT = (1, 2, 3, -3)
DIRECTIONS = (1, -1, 2, -2, 3, -3)
ORIGIN = (0, 0, 0)
FRAMES = dict(zip((0,) + DIRECTIONS,
                  ("010", "011", "012", "013", "001", "021", "031"),
                  strict=True))


def move(x, step):
    if step == 0:
        return x
    y = list(x)
    y[abs(step) - 1] += 1 if step > 0 else -1
    return tuple(y)


def path(word):
    x = ORIGIN
    yield x
    for step in word:
        x = move(x, step)
        yield x


def avoids(word):
    return len(set(path(word))) == len(word) + 1


def check_output(labels):
    """Check counts, actual moment labels and positive lifts through length 8."""
    assert len(set(labels)) == 4
    counts = []
    for n in range(1, 9):
        accepted = 0
        for w in product(range(4), repeat=n):
            valid = all((a, b) not in ((2, 3), (3, 2)) for a, b in zip(w, w[1:]))
            lift = tuple(LIFT[j] for j in w)
            assert avoids(lift) == valid
            assert all(labels[VISIBLE[s]] == labels[j] for s, j in zip(lift, w))
            accepted += valid
        counts.append(accepted)
    assert counts[:2] == [4, 14] and counts[-1] == 28642
    assert all(counts[i] == 3*counts[i-1] + 2*counts[i-2] for i in range(2, 8))
    print("Visible word counts:", counts)


def check_bridges():
    plane = (2, -2, 3, -3)
    counts = [sum(avoids(w) for w in product(plane, repeat=k)) for k in range(7)]
    assert counts == [1, 4, 12, 36, 100, 284, 780]
    mass = sum(Fraction(c, 4**(k+1)) for k, c in enumerate(counts))
    assert mass == Fraction(4271, 4096) > 1
    print("Planar counts:", counts, "bridge sum at 4:", mass)


def encode(displacements, colors, sign):
    """Colors are indexed by walk vertices, including repeated departures."""
    result = []
    for x, d in zip(path(displacements), displacements):
        for label in FRAMES[d]:
            if label == "0":
                result.append(sign)
            elif label == "1" and colors[x]:
                result.append(-2)
            else:
                result.append(LIFT[int(label)])
    return tuple(result)


def check_frames():
    inverse = {word: d for d, word in FRAMES.items()}
    assert len(inverse) == 7
    for w in product(FRAMES, repeat=3):
        vertices = tuple(dict.fromkeys(list(path(w))[:-1]))
        lifts = set()
        for sign, bits in product((1, -1), product(range(2), repeat=len(vertices))):
            colors = dict(zip(vertices, bits))
            word = encode(w, colors, sign)
            assert avoids(word)
            labels = "".join(str(VISIBLE[s]) for s in word)
            assert tuple(inverse[labels[i:i+3]] for i in range(0, 9, 3)) == w
            lifts.add(word)
        assert len(lifts) == 2**(1 + len(vertices))
    print("Checked all 343 three-frame displacement strings with colors and both signs.")


def survival(n, p):
    """Annealed first-return tail. Sample a bond only on its first proposal."""
    def visit(x, remaining, bonds):
        if remaining == 0:
            return Fraction(1)
        total = Fraction()
        for step in DIRECTIONS:
            y = move(x, step)
            bond = tuple(sorted((x, y)))
            if bond in bonds:
                choices = ((bonds[bond], Fraction(1)),)
            else:
                choices = ((True, p), (False, 1-p))
            for opened, prob in choices:
                target = y if opened else x
                if target != ORIGIN:
                    total += prob * visit(target, remaining-1, bonds | {bond: opened})
        return total / 6

    return visit(ORIGIN, n, {})


def check_percolation():
    # Both sides are polynomials of degree <= 3, so four evaluations suffice.
    for p in map(Fraction, (0, "1/3", "1/2", 1)):
        tails = [survival(k, p) for k in range(4)]
        assert tails == [1, p, 5*p/6, 5*p/6 - 5*p*(1-p)/36]
        assert sum(tails) == 1 + (91*p + 5*p*p)/36
        if p == Fraction(1, 2):
            assert sum(tails) == Fraction(331, 144)
            print("Expected distinct departures in four frames at p = 1/2:", sum(tails))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run Python with assertions enabled.")
    check_output(six_symbols())
    check_bridges()
    check_frames()
    check_percolation()
    print("All finite walk checks passed.")
