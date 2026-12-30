# Odd moments at larger scales

[Editable LyX source](SCALING.lyx)

Keep the 19 weights in the [original example](README.md) fixed.

> W = {1, …, 9} ∪ {10, 20, …, 100}.

At scale t ≥ 1, the multisets X, Y have lengths 4t, 9t and each sums to 112t. A **symbol** is the difference c = x − y of their multiplicity vectors. Different pairs can give the same symbol. Write A<sub>t</sub> for the set of symbols and put

> D<sub>j</sub>(c) = ∑<sub>v ∈ W</sub> c(v)v<sup>j</sup>, M<sub>d</sub>(c) = (D₁, D₃, …, D<sub>d</sub>)

for odd d. Throughout, D₀ = −5t and D₁ = 0. We may also restrict to 321 ∣ D₃, as in the [level-3853 calculation](README.md#the-eisenstein-ideal-at-level-3853). The results below hold with or without that restriction.

**Theorem.** The map M₇ is injective on A<sub>t</sub> exactly for t = 1, 2. The least odd degree sufficient at every scale is **35**. Both failures of injectivity proved below persist if we also record the bit b(c) = (c(2) + c(4)) mod 2.

The first assertion uses two small exhaustive searches at scale two. The proof of the uniform cutoff is independent of those searches.

## A collision at scale three

Consider the following signed vector on weights 1 through 10, extended by zero elsewhere.

> z = (4, −10, 6, 0, 6, −9, −1, 8, −5, 1).

Write U, V for the multisets given by the positive and negative parts of z. Each has length 25 and sum 126. Direct substitution gives

> (D₀, D₁, D₃, D₅, D₇, D₉)(z) = (0, 0, 0, 0, 0, 17 418 240).

The length 25 is too large for the left side at scale three. To realize z as a **difference of two symbols**, take

> P = (1, 1, 5, 5, 5, 5, 70, 70, 70, 100), Q = (100, 100, 10, 4),<br>A = (1, 3), B = (2, 2).

Use addition and subtraction of multiplicities. The deletions are possible since A ⊆ U and B ⊆ V. Compare

> (X₁, Y₁) = (P + A, Q + V − B), (X₂, Y₂) = (P + B, Q + U − A).

Each pair has lengths 12 and 27, with sum 336 on each side. Subtracting their symbols cancels P, Q, A, B and leaves c₁ − c₂ = z.

| Quantity | Common value |
| --- | ---: |
| D₁ | 0 |
| D₃ | 22,470 = 70 · 321 |
| D₅ | −4,958,370,570 |
| D₇ | −75,293,746,960,530 |
| b | 1 |

Thus D₉ separates these two symbols. This calculation alone says nothing about injectivity of M₉ on the entire scale-three family.

**Padding.** The scale-one pair

> ((6, 8, 8, 90), (1, 1, 1, 1, 1, 5, 5, 7, 90))

has D₃ = 642 = 2 · 321. Add t − 3 copies to both candidate pairs, left to left and right to right. Their difference stays z, so the collision persists at every t ≥ 3.

## Why the first failure is at three

For t = 1 the [original enumeration](odd_moments.py) establishes the claim. For t = 2, suppose two pairs agree under M₇. Cross-add to obtain X + Y′ and X′ + Y, each of length 26 and sum 448. Let d be the difference of their multiplicities. We must prove d = 0.

### Cancel the weights above 10

For j = 1, 3, 5, 7 put

> H<sub>j</sub> = ∑<sub>i = 1</sub>¹⁰ d(10i)i<sup>j</sup> = − ∑<sub>v = 1</sub>⁹ d(v)(v/10)<sup>j</sup>.

The second expression is a difference of two sums with at most 26 terms each in [0, 1], so |H<sub>j</sub>| ≤ 26. Now use

> f₅(u) = u(u² − 1)(u² − 4) = u⁵ − 5u³ + 4u,<br>f₇(u) = f₅(u)(u² − 9) = u⁷ − 14u⁵ + 49u³ − 36u.

At integral arguments these are products of five and seven consecutive integers, hence multiples of 120 and 5040. On [0, 1] each has constant sign and absolute value at most 4 and 36 respectively. The low-weight expression for H<sub>j</sub> therefore gives

> |H₅ − 5H₃ + 4H₁| ≤ 104 &lt; 120,<br>|H₇ − 14H₅ + 49H₃ − 36H₁| ≤ 936 &lt; 5040.

Both combinations vanish. Thus H₇ − H₁ = 21(H₃ − H₁). Since 6 ∣ i³ − i for each integer i, the left side is divisible by 126. Its absolute value is at most 52, so **all four H<sub>j</sub> are equal**.

Divide the weights above 10 by ten. On each side the resulting multiset T has entries in {2, …, 10} and sum at most ⌊448/10⌋ = 44. The two multisets have matching triples

> (∑<sub>i ∈ T</sub> (i<sup>j</sup> − i))<sub>j = 3, 5, 7</sub>

because H<sub>j</sub> − H₁ = 0 and the omitted part i = 1 contributes zero. The first search in [the verifier](verify_extensions.py) enumerates these multisets in sorted order, including the empty one. **All 29,292 triples are distinct.** The weights above 10 must therefore cancel.

### Finish on weights 1 through 10

Cancel identical entries on the two sides. If 26 entries remained on each, their sums could be at most 260, contradicting 448. Each sign of d thus has mass at most 25. The second search gives precisely

> {d ∈ ℤ¹⁰: D₀ = D₁ = D₃ = D₅ = D₇ = 0, ‖d⁺‖₁, ‖d⁻‖₁ ≤ 25} = {0, z, −z}.

For either nonzero choice, each remaining side has 25 entries of sum 126. The one canceled entry would need weight 448 − 126 = 322, which is unavailable. Hence d = 0.

**How the search is certified.** The search uses the following rows, with the first formula for 1 ≤ k ≤ 4.

> B<sub>k</sub>(v) = binom(v + k − 1, 2k − 1), B₅ = 1 − B₁ + B₂ − 2B₃ + 5B₄.

The first four polynomials are odd with successive degrees 1, 3, 5, 7. The last adds the constant row. On weights 1 through 10, all five rows are nonnegative and row k has its first nonzero entry at v = k. The verifier checks these properties. Assign d(i) for i = 10, 9, …, 1, trying every integer allowed by the two remaining budgets. For row min (i, 5) let m be its maximum on the unassigned prefix, or zero if empty. With budgets p, q left after the choice, that prefix can contribute only in [−qm, pm]. Prune if this interval cannot cancel the assigned sum. At i ≤ 5 the prefix on the chosen row vanishes, forcing exact equality. All five rows are checked at each leaf.

**Variant at scale two.** Allowing every number with a single nonzero decimal digit up to 224 would also admit 200. Adding the part 20 to the first search yields 30,501 distinct triples from 30,501 multisets. The required weight 322 is still missing. The results below concern the fixed set W.

## Why 35 is sharp

Form the 19 × 19 matrix F = (v<sup>j</sup>) on columns v ∈ W and rows j = 0, 1, 3, …, 35. A nonzero linear combination of its rows corresponds to a polynomial with at most 19 terms. By Descartes' rule of signs it has at most 18 distinct positive roots. It cannot vanish on all of W, so F is invertible. At a given scale D₀ is known. Appending it to M₃₅ recovers c.

For necessity, remove the final row of F. The remaining matrix has rank 18. Use rational elimination, clear denominators and divide by the common factor to obtain a primitive nonzero integer vector w in its kernel. Then

> D₀(w) = D₁(w) = D₃(w) = ⋯ = D₃₃(w) = 0, D₃₅(w) ≠ 0.

We must still realize the perturbation by actual pairs. Here is a strictly positive pair of multiplicity vectors x<sub>∗</sub>, y<sub>∗</sub> at scale six. Put **one of each weight** on each side, then append the following entries.

| Side | Extra entries | Extra sum | Final length |
| --- | --- | ---: | ---: |
| Left | 1, 7, 9, 30, 30 | 77 | 24 |
| Right | 28 copies of 1 and 7 copies of 7 | 77 | 54 |

The weights sum to 595, so both totals are 672 = 112 · 6. Their cubic difference is 52,644 = 164 · 321.

Let N = 2 max<sub>v</sub> |w(v)|. At scale 6N compare the two pairs of **multiplicity vectors**

> (Nx<sub>∗</sub>, Ny<sub>∗</sub>), (Nx<sub>∗</sub> + 2w, Ny<sub>∗</sub>).

All coordinates are nonnegative. The constant and linear rows preserve the lengths and sums. The cubic restriction holds and the even perturbation preserves the bit b. These symbols agree through degree 33 and differ at 35. Padding as above works at every larger scale.

This proves sharpness across scales without claiming that 6N is the first failure of degree 33. The verifier constructs both pairs with exact integers, keeping multiplicities compressed.

## Counting distinct images

Write B<sub>d, t</sub> = M<sub>d</sub>(A<sub>t</sub>) and r = min (17, (d − 1)/2). For each fixed odd d ≥ 1,

> |A<sub>t</sub>| = Θ(t¹⁷),<br>|B<sub>d, t</sub>| = Θ(t<sup>r</sup>),<br>max<sub>a ∈ B<sub>d, t</sub></sub> |A<sub>t</sub> ∩ M<sub>d</sub>⁻¹(a)| = O(t<sup>17 − r</sup>).

**Projection theorem.** The nonnegative real triples (t, x, y) subject to the four length and sum equations form a fixed rational polyhedral cone. Map its integer points by either

> (t, x, y) → (t, x − y), (t, x, y) → (t, M<sub>d</sub>(x − y)).

For the cubic restriction, adjoin an integral coordinate q with D₃ = 321q. Add a sufficiently large integer multiple of t to each target coordinate other than t to put both real images in the nonnegative orthant. For example 9t suffices for each signed count and 9 · 100<sup>j</sup> t for D<sub>j</sub>. These translations are reversible at fixed t.

Theorem 1.1 of [Danny Nguyen and Igor Pak, *Enumerating projections of integer points in unbounded polyhedra*](https://arxiv.org/abs/1612.08030) gives a short rational generating function for each set of **distinct** images. Keeping t separates scales. Counting preimages instead would weight a symbol by every pair realizing it.

The two counts are eventually quasipolynomial in t. Indeed, the integer points of a rational polyhedral cone form a finitely generated monoid by Gordan's lemma, and so does each image. Only the zero element has degree t = 0. The graded monoid algebra has one basis element per distinct image, so its Hilbert series has denominator a product of factors 1 − s<sup>k</sup> with k &gt; 0. Its coefficients are eventually polynomial on each residue class modulo a common period.

**Upper bounds.** The two constraints on c leave 17 free coordinates. On the common kernel of the constant and linear rows the rank of M<sub>d</sub> is r, by the independence just proved. Each fiber lies in an affine space of dimension 17 − r. On a k-dimensional affine space, some k coordinate projections jointly determine every point. Each coordinate is an integer of size O(t), proving all upper bounds.

**Lower bounds.** Write t = 6a + s with 0 ≤ s &lt; 6. Combine a copies of the positive pair with s copies of the padding pair. Every coordinate is at least a. Write e<sub>v</sub> for the unit vector at weight v. For v ∈ W ∖ {1, 2} set

> u<sub>v</sub> = e<sub>v</sub> + (v − 2)e₁ − (v − 1)e₂.

These 17 independent integer directions preserve length and sum. Perturb the left vector by ∑<sub>v</sub> n<sub>v</sub>(321u<sub>v</sub>), with each integer |n<sub>v</sub>| ≤ ϵ t. A sufficiently small fixed ϵ &gt; 0 keeps every coordinate nonnegative for all large t. The factor 321 preserves the cubic restriction. The resulting symbols are distinct, giving Ω(t¹⁷) choices. Restricting to r directions with independent moment images gives Ω(t<sup>r</sup>) images. This proves the estimates for all large scales.

See [Entropy of odd-moment observations](ENTROPY.md) for the two entropy consequences. Run `python3 verify_extensions.py` from the repository root for the finite checks.
