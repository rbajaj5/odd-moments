# Odd moments and cancellation

<p align="center" dir="rtl">לשם שמים</p>

How many odd power sums determine a multiset of positive numbers? For multisets of size at most $d$, the first $d$ odd power sums suffice. For differences of two multisets, the same method recovers exactly what survives cancellation.

The finite example below has a sharp answer. Among 326,298 pairs, odd powers through degree seven distinguish all 266,583 signed multiplicity vectors. Degree five falls short.

Five extensions use the same 19 weights.

- [Larger multisets](SCALING.md) have lengths $4t,9t$ and sum $112t$ on each side. Degree seven works exactly at $t=1,2$. The [counterexample at $t=3$](SCALING.md#a-collision-at-scale-three) survives the cubic congruence and an extra parity bit. [Degree 35 is sharp](SCALING.md#why-35-is-sharp) across all scales.
- [Entropy of odd-moment observations](ENTROPY.md) applies work of Nguyen–Pak and Kassabov–Pak. The degree-seven loss for uniform independent signed symbols grows as $14\log_2 t+O(1)$ bits per site. At the original scale, [two processes](ENTROPY.md#two-explicit-rates-with-matching-blocks) have identical distributions on 12 consecutive sites yet have rates of 2 and 2.4 bits per site. Degree five sends both to the same independent process. Degree seven preserves each rate.
- [The full entropy-loss interval](SPECTRUM.md) fixes that 12-site law and the complete degree-five output law. Mixing processes realize every loss in $[0,211469/524288]$ bits per site. A single 13-site word identifies the parameter in this family. A separate [Cohen forcing argument](SPECTRUM.md#what-cohen-forcing-adds) gives a perfect set of parameters whose word probabilities and losses are jointly algebraically independent over the ground-model reals in the extension.
- [Quantum NLP and the entropy of two pairings](QUANTUM.md) encodes the hidden bit in two nonorthogonal four-qubit states. The sharp von Neumann entropy-loss interval for this encoding runs from zero to about 0.338929433 bits per site. A [rectangle of attainable pairs](QUANTUM.md#a-rectangle-of-attainable-pairs) gives a [Cohen forcing corollary](QUANTUM.md#algebraic-independence-in-a-cohen-extension) for a measured word probability and the quantum loss.
- [Self-avoiding walks and percolation](WALKS.md) builds on Grimmett–Li and Grimmett–Kesten–Zhang. On six symbols the same degree-five image admits a Cantor set of topological entropy losses. A family of probability measures on these shifts has zero loss up to the bond percolation threshold on $\mathbb Z^3$ and positive loss above it.

## Recovery from odd power sums

Write $S_j(U)=\sum_{u\in U}u^j$, counting repetitions.

**Proposition.** Let $U$ and $V$ be multisets of at most $d$ positive real numbers each. If $S_j(U)=S_j(V)$ for every odd $j$ from $1$ to $2d-1$, then $U=V$.

**Proof.** Put $P_U(z)=\prod_{u\in U}(1+uz)$. Taking formal logarithms gives

$$
\log\frac{P_U(z)}{P_U(-z)}
= 2\sum_{k\ge 0}\frac{S_{2k+1}(U)}{2k+1}z^{2k+1}.
$$

The logarithms for $U$ and $V$ agree through degree $2d$ because all even coefficients vanish. Exponentiating and clearing denominators shows that

$$
P_U(z)P_V(-z)-P_V(z)P_U(-z)
$$

is divisible by $z^{2d+1}$. Its degree is at most $2d$, so it vanishes identically. Comparing the negative roots with multiplicities gives $U=V$.

**Modular version.** Let $p>2d$ be prime and take entries from the integers in $(0,p/2)$. Equality of the same sums modulo $p$ determines the multiset. The logarithm and exponential truncated through degree $2d$ have invertible denominators. No two allowed residues are negatives of one another, so the factors $1+uz$ and $1-vz$ are coprime over the field of $p$ elements.

The degree bound is sharp for triples. The triples $(1,5,5)$ and $(2,3,6)$ both sum to 11 and have cubic sum 251. Their fifth sums are 6,251 and 8,051.

## What survives cancellation?

Let $m_X(v)$ be the multiplicity of $v$ in $X$. For an ordered pair $(X,Y)$ define

$$
c(v)=m_X(v)-m_Y(v),\qquad
D_j=S_j(X)-S_j(Y)=\sum_v c(v)v^j.
$$

Adding the same multiset to both sides preserves every $D_j$. Conversely, if the two sizes are bounded by $a$ and $b$, the first $a+b$ odd differences determine $c$.

To see this, suppose $(X,Y)$ and $(X',Y')$ agree on those differences. Then the multiset unions $X\sqcup Y'$ and $X'\sqcup Y$ agree on the corresponding odd sums. Each has size at most $a+b$. By the proposition the two unions are equal, which gives the same signed multiplicity at each value.

## A sharp finite example

Take the positive integers with exactly one nonzero decimal digit. Require both multisets to sum to 112, with four entries in $X$ and nine in $Y$. The only possible weights are 1 through 9, the multiples of 10 through 90, and 100.

There are 51 choices for $X$ and 6,398 for $Y$. The [verifier](odd_moments.py) enumerates their Cartesian product and counts distinct vectors of moment differences.

| Odd degrees retained | Distinct vectors |
| --- | ---: |
| 1 | 1 |
| 1, 3 | 49,074 |
| 1, 3, 5 | 266,083 |
| 1, 3, 5, 7 | 266,583 |

The verifier also counts the distinct vectors $c$ directly. Since the moment differences are functions of $c$, equality of the two counts at degree seven proves injectivity on this finite family.

Here is an explicit obstruction at degree five.

| Entries | First sum | Third sum | Fifth sum | Seventh sum |
| --- | ---: | ---: | ---: | ---: |
| 1, 4, 4, 4, 6, 6, 8 | 33 | 1,137 | 51,393 | 2,706,177 |
| 3, 3, 3, 3, 7, 7, 7 | 33 | 1,137 | 51,393 | 2,479,377 |

Append 9 and 70 to each row to obtain two admissible choices for $Y$. Use the same $X$ in both pairs. The differences agree through odd degree five and diverge at degree seven.

## The Eisenstein ideal at level 3853

For prime $N\ge 5$, let $\mathbb{T}$ be the integral Hecke algebra on weight-two cusp forms for $\Gamma_0(N)$. The Eisenstein ideal $I$ is generated by $1+w_N$ and $T_\ell-(1+\ell)$ for primes $\ell\ne N$, where $w_N$ is the Atkin–Lehner involution.

Write $n$ for the numerator of $(N-1)/12$ in lowest terms. The prime-level index theorem gives

$$
\mathbb{T}/I \cong \mathbb{Z}/n\mathbb{Z}.
$$

See [*Modular curves and the Eisenstein ideal*](https://doi.org/10.1007/BF02684339), *Publ. Math. IHÉS* **47** (1977), chapter II, §9, pp. 95–96, Proposition (9.7).

Trial division through $62=\lfloor\sqrt{3853}\rfloor$ confirms that $3853$ is prime. Thus

$$
[\mathbb{T}:I]=\frac{3853-1}{12}=321=3\cdot107.
$$

The Chinese remainder theorem now gives

$$
\mathbb{T}/I\cong\mathbb{Z}/321\mathbb{Z}\cong\mathbb{F}_3\times\mathbb{F}_{107}.
$$

**Application to cubic differences.** View $D_3$ as a scalar in this quotient. Every pair in the finite example has $D_1=0$, so $v^3\equiv v\pmod 3$ gives $D_3\equiv 0\pmod 3$. The remaining condition is $107\mid D_3$. Exactly **3,090 of the 326,298 ordered pairs** satisfy it. None has $D_3=0$ over the integers.

The verifier evaluates the index formula and checks the congruences directly. The structure of the Hecke quotient follows from the cited theorem.

## Reproduce the counts

Run from the repository root with Python 3.10 or newer. The verifier uses only the standard library and exact integer arithmetic.

```sh
python3 odd_moments.py
```

Expected output

```text
Pairs: 326298
Signed multiplicity vectors: 266583
Distinct vectors through degrees 1, 3, 5, 7: [1, 49074, 266083, 266583]
Smallest sufficient odd degree in this family: 7
Eisenstein index at level 3853: 321
Pairs with cubic difference zero in the quotient: 3090
```

## Verify the extensions

Run the [additional verifier](verify_extensions.py) from the repository root with assertions enabled.

```sh
python3 verify_extensions.py
```

It checks the scale-three collision, both scale-two searches, a degree-33 collision separated at degree 35, the scale-one fibers and the finite random-walk calculations. It uses only the Python standard library. The counting asymptotics, the limiting entropy rates and the [Cantor set of losses](ENTROPY.md#a-cantor-set-of-entropy-losses) are proved in the notes.

Run `python3 verify_spectrum.py` for the [interval checks](verify_spectrum.py). The verifier computes the upper endpoint by exhaustive enumeration and a return recurrence, then checks the 13-site word. The [proof and audit guide](SPECTRUM.md#how-to-check-the-argument) separate the finite checks from the limiting and set-theoretic arguments.

Run `python3 verify_quantum.py` for the [quantum checks](verify_quantum.py), including the singlet overlap, an exact enclosure for the upper endpoint and the thirteen-site measurement. See the [audit guide](QUANTUM.md#audit-guide) for the scope of these checks.

Run `python3 verify_walks.py` for the [walk checks](verify_walks.py), including the planar walk counts, the seven possible displacement codes and the exact number of distinct sites expected across four departures.
