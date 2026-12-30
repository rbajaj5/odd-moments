"""Verify odd-moment recovery for a finite family of pairs of multisets."""

from fractions import Fraction
from itertools import product
from math import isqrt

TOTAL = 112
WEIGHTS = tuple(d * place for place in (1, 10, 100) for d in range(1, 10)
                if d * place <= TOTAL)
DEGREES = (1, 3, 5, 7)


def family(size, total, start=0):
    """Yield each nondecreasing tuple of the specified size and sum once."""
    if size == 0:
        if total == 0:
            yield ()
        return
    for i in range(start, len(WEIGHTS)):
        x = WEIGHTS[i]
        if x * size > total:
            break
        for tail in family(size - 1, total - x, i):
            yield (x,) + tail


def moments(values):
    return tuple(sum(v**j for v in values) for j in DEGREES)


def encode(values):
    """Pack multiplicities into base 14, independently of the power sums."""
    return sum(values.count(v) * 14**i for i, v in enumerate(WEIGHTS))


def check_examples():
    assert moments((1, 5, 5))[:3] == (11, 251, 6251)
    assert moments((2, 3, 6))[:3] == (11, 251, 8051)

    first = (1, 4, 4, 4, 6, 6, 8)
    second = (3, 3, 3, 3, 7, 7, 7)
    assert moments(first) == (33, 1137, 51393, 2706177)
    assert moments(second) == (33, 1137, 51393, 2479377)
    for row in (first, second):
        y = row + (9, 70)
        assert len(y) == 9 and sum(y) == TOTAL
        assert all(v in WEIGHTS for v in y)


def eisenstein_index(level):
    """Evaluate the prime-level index formula for the cuspidal Hecke algebra."""
    if level < 5 or any(level % d == 0 for d in range(2, isqrt(level) + 1)):
        raise ValueError("The level must be prime and at least 5.")
    return Fraction(level - 1, 12).numerator


def verify():
    if not __debug__:
        raise RuntimeError("Run Python with assertions enabled.")
    check_examples()
    left = [(moments(x), encode(x)) for x in family(4, TOTAL)]
    right = [(moments(y), encode(y)) for y in family(9, TOTAL)]
    assert (len(left), len(right)) == (51, 6398)

    level = 3853
    index = eisenstein_index(level)
    assert index == 321 == 3 * 107
    zero_in_quotient = 0
    signed_counts = set()
    prefixes = [set() for _ in DEGREES]
    for (sx, cx), (sy, cy) in product(left, right):
        # Each signed count lies in [-9, 4]. Adding a fixed offset of 9
        # to every digit gives ordinary base-14 digits in [0, 13].
        # Thus cx - cy encodes the signed vector injectively.
        signed_counts.add(cx - cy)
        delta = tuple(a - b for a, b in zip(sx, sy))
        cubic = delta[1]
        assert cubic != 0 and cubic % 3 == 0
        vanishes = cubic % index == 0
        assert vanishes == (cubic % 107 == 0)
        zero_in_quotient += vanishes
        for k, seen in enumerate(prefixes, 1):
            seen.add(delta[:k])

    sizes = [len(seen) for seen in prefixes]
    assert len(signed_counts) == 266583
    assert sizes == [1, 49074, 266083, 266583]
    assert zero_in_quotient == 3090
    # The moment vector is a function of the signed counts.
    # Equal image and domain sizes therefore imply injectivity.
    degree = DEGREES[sizes.index(len(signed_counts))]
    assert degree == 7
    print("Pairs:", len(left) * len(right))
    print("Signed multiplicity vectors:", len(signed_counts))
    print("Distinct vectors through degrees 1, 3, 5, 7:", sizes)
    print("Smallest sufficient odd degree in this family:", degree)
    print(f"Eisenstein index at level {level}:", index)
    print("Pairs with cubic difference zero in the quotient:", zero_in_quotient)


if __name__ == "__main__":
    verify()
