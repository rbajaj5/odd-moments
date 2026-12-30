# Odd moments and cancellation

<p align="center" dir="rtl">לשם שמים</p>

How many odd power sums determine a multiset of positive numbers? For multisets of size at most $d$, the first $d$ odd power sums suffice. For differences of two multisets, the same method recovers exactly what survives cancellation.

The finite example below has a sharp answer. Among 326,298 pairs, odd powers through degree seven distinguish all 266,583 signed multiplicity vectors. Degree five falls short.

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
```
