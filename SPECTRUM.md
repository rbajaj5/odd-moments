# The full entropy-loss interval for a fixed twelve-site law

[Editable LyX source](SPECTRUM.lyx)

The [six-symbol example](ENTROPY.md#two-explicit-rates-with-matching-blocks) gives two stationary processes with the same distribution on twelve consecutive symbols and input entropy rates 2 and 2.4 bits per site. Their degree-five observations are independent and uniform on four labels. Here is the entire range of rates consistent with those two requirements.

**Interval theorem.** Let X range over stationary processes on these six symbols indexed by ℤ. Fix both the input law on twelve consecutive sites specified below and the entire independent uniform output law of M₅ X. Then the set of measured entropy losses Δh = h(X) − h(M₅ X), in bits per site, is

> [0, C], C = 211469/524288 = 0.4033451080322265625.

Every value is attained by a process that is mixing under the time shift. Input rates range from 2 to 2 + C. Degree seven recovers every input symbol, so this loss is also the difference between the degree-seven and degree-five entropy rates. A [single thirteen-site word](SPECTRUM.md#a-single-word-identifies-the-parameter) distinguishes all members of the family constructed below.

The two proofs can be checked separately. The interval calculation uses probability and finite combinatorics. The [forcing argument](SPECTRUM.md#what-cohen-forcing-adds) uses only the two explicit functions of the parameter derived here.

The [quantum extension](QUANTUM.md) keeps the same classical input and label constraints and encodes the hidden bit in a pair of pure states. Orthogonal states recover this interval. For two singlet pairings with overlap 1/2 the maximum decreases to about 0.338929433 bits per site.

## The fixed observations

Use two symbols over label 0, two over label 1, and one each over labels 2 and 3. These are the [actual moment fibers](ENTROPY.md#the-six-symbols). At labels 0 and 1 the parity bit selects the symbol. These times are called exposed. The map M₅ reveals the label and M₇ recovers the full symbol.

To specify the twelve-symbol law, take independent uniform labels I<sub>i</sub> in {0, 1, 2, 3}. Interpret them as A, A⁻¹, B, B⁻¹ respectively and walk from the identity in the free group on A, B. Use the position **before** each step. Give each distinct exposed vertex a fair independent bit, used again for each of its exposed visits. An unexposed visit reveals no bit.

Write R<sub>n</sub> for the number of distinct exposed vertices at times 0 through n − 1. For n ≤ 12 the block entropy is fixed at

> H<sub>n</sub> = 2n + 𝔼 R<sub>n</sub>.

Given the labels, the walk is determined and exactly R<sub>n</sub> independent bits remain. By stationarity the conditional entropies H(X₀ ∣ X<sub>−j</sub>, …, X₋₁) decrease to the entropy rate. Taking j = 11 gives every extension the bound

> h(X) ≤ H₁₂ − H₁₁ = 2 + C, C = 𝔼 R₁₂ − 𝔼 R₁₁.

The fixed output has entropy rate 2, giving the lower bound. The full output law matters here. Specifying only twelve letters of the input does not require the label process to remain independent at longer distances.

## Computing the endpoint

Let u<sub>k</sub> be the probability of no further exposed visit to the starting vertex during times 1 through k, conditional on exposure at time zero. Counting distinct exposed vertices at their last exposed visit gives 𝔼 R<sub>n</sub> = (1/2) ∑<sub>k = 0</sub><sup>n − 1</sup> u<sub>k</sub>.

Let p<sub>j</sub> be the return probability at time j for simple random walk on the four-regular tree. Given initial exposure, the chance of being at the root at time j &gt; 0 is still p<sub>j</sub> by symmetry of the four initial directions. The outgoing label there is independently exposed with probability 1/2. Put a₀ = 1 and a<sub>j</sub> = p<sub>j</sub>/2 for j &gt; 0. Decomposing by the last exposed visit to the root gives

> u₀ = 1, u<sub>k</sub> = 1 − ∑<sub>j = 1</sub><sup>k</sup> a<sub>j</sub> u<sub>k − j</sub>.

Indeed, the event that time j is the last such visit through k has conditional probability a<sub>j</sub> u<sub>k − j</sub>. After arriving at the root and conditioning on exposure, the outgoing label is again uniform on the two exposed directions. The events for 0 ≤ j ≤ k partition the sample space. In particular C = u₁₁/2.

The radial walk leaves zero for 1 and otherwise moves inward with probability 1/4, outward with probability 3/4. This yields the following exact increments.

| Block length n | Extra bits 𝔼 R<sub>n</sub> − 𝔼 R<sub>n − 1</sub> |
| ---: | ---: |
| 2 | 1/2 |
| 4 | 7/16 |
| 6 | 107/256 |
| 8 | 839/2048 |
| 10 | 26579/65536 |
| 12 | 211469/524288 |

The [verifier](verify_spectrum.py) independently enumerates all 4¹¹ histories. For each, it checks whether the current vertex has been exposed and averages over the final outgoing label.

## A recurrent walk with the same local laws

Use the [radius-five construction](ENTROPY.md#two-explicit-rates-with-matching-blocks). On the 485 reduced words of length at most five, complete the partial right translations by A, B to permutations P, Q. Fix the completions once and for all and use right actions. In the direct product of this permutation group with ℤ, take the subgroup generated by (P, 1) and (Q, 1), with letters ordered as before.

A nonempty reduced word of length at most 10 splits as uv with both halves of length at most five. Starting at u⁻¹, the completed translations follow the free path to the identity and then to v ≠ u⁻¹. Odd-length words cannot be relations because the integer coordinate changes by one at every step. Hence all return tests through 11 steps agree with the tree, and the coincidences among 12 successive departure positions are the same.

The integer coordinate S<sub>i</sub> is a simple symmetric random walk. Each level contains at most 485! group elements. By the L² maximal inequality, 𝔼 max<sub>i ≤ n</sub> |S<sub>i</sub>| ≤ 2√n. Thus the expected number of vertices visited is bounded by 485!(1 + 4√n), which is sublinear.

## A family filling the interval

Fix 0 ≤ q ≤ 1/2. Use the same independent labels on the recurrent walk. Conditional on the labels of a finite interval, run the following rule independently at each vertex.

1. Start its first exposed visit in the interval with a fair bit.
2. If the next exposed visit there is fewer than 12 time steps later, copy the previous bit.
3. If the gap is at least 12, flip the previous bit with probability q, using independent choices at these transitions.

Both transitions preserve a fair bit. Restricting to a smaller interval discards a prefix and suffix of each vertex's chain and leaves exactly the declared law. Recentering the walk preserves all coincidences. The consistent block laws define a stationary process. In any twelve consecutive sites every gap is at most eleven. The return tests above therefore give exactly the prescribed input law, while the labels remain independent over all time.

Let V<sub>n</sub> count distinct exposed vertices of the recurrent walk in the block and let B<sub>n</sub> count exposures with no exposure at that vertex in the preceding eleven times **within the block**. The first visits contribute V<sub>n</sub> bits and the long gaps contribute B<sub>n</sub> − V<sub>n</sub> independent binary choices. Given the exposed bits, each flip is recoverable. Thus, with h₂(q) = −q log₂ q − (1 − q) log₂(1 − q) and the continuous endpoint convention,

> H(X₀, …, X<sub>n − 1</sub> ∣ I₀, …, I<sub>n − 1</sub>) = 𝔼 V<sub>n</sub> + h₂(q) 𝔼(B<sub>n</sub> − V<sub>n</sub>).

The range bound gives 𝔼 V<sub>n</sub>/n → 0. From time 11 onward the probability of a fresh exposure relative to the preceding eleven sites is exactly C by the fixed block law. Hence 𝔼 B<sub>n</sub> = (n − 11)C + O(1) for n ≥ 12. Since the labels are a function of the input, dividing the conditional entropy by n and passing to the limit gives

> h(X) − h(M₅ X) = C h₂(q).

The binary entropy h₂ increases continuously from 0 to 1 on [0, 1/2], filling the interval. In particular q = 0 attains zero loss and q = 1/2 attains the upper bound.

**Uniqueness at the upper endpoint.** If a stationary process attains the upper bound, all conditional entropies given at least eleven previous symbols must equal the one given eleven. Equality in conditioning implies that each longer finite past predicts the next symbol exactly as its last eleven sites do, almost surely. The twelve-site law already determines those transitions on positive-probability histories and the initial eleven-site distribution. Hence it determines the maximizing process uniquely.

**Mixing.** For cylinder events U, V on separated intervals, condition on the labels I throughout their span. The two conditional marginal probabilities depend only on their respective label blocks, so their covariance vanishes. If the exposed vertex sets are disjoint, the conditional joint law also factors because distinct vertices use independent chains. Consequently

> |Pr(U ∩ V) − Pr(U) Pr(V)| ≤ Pr(a vertex is exposed in both intervals).

An intersection requires equal integer coordinates at some pair of times. For fixed interval lengths and gap n, the central binomial bound for the projected walk and a union bound give O(n<sup>−1/2</sup>). Approximation by cylinder events now gives measure-theoretic mixing.

For q &gt; 0 the support is the same shift of finite type throughout the family. Its constraints are precisely consistency of bits at repeated exposures separated by at most eleven steps. Longer gaps allow either bit with positive probability. At q = 0 the support is that of the [non-sofic recurrent example](ENTROPY.md#why-the-input-support-is-non-sofic).

## A single word identifies the parameter

Number the positions from 0 to 12. Take the thirteen labels 0⁶ 1⁶ 0 and the thirteen bits 0¹² 1. All visits are exposed. The first twelve steps go out six levels and retrace the path. The integer coordinate distinguishes the seven levels even though the permutation construction only used a radius-five ball. Seven vertices receive first bits. The five interior repeats have gaps 2, 4, 6, 8, 10, forcing copies. Only the final return to the starting vertex permits a flip.

The probability p<sub>w</sub> of this **one input word** is therefore

> p<sub>w</sub> = 4⁻¹³ 2⁻⁷ q = 2⁻³³ q, Δh = C h₂(2³³ p<sub>w</sub>).

This reconstruction holds within the displayed family. The formula does not determine entropy from one word for arbitrary stationary processes.

## What Cohen forcing adds

Write p(q) = 2⁻³³ q and d(q) = C h₂(q). Although each word probability determines its associated entropy loss within the family, a functional dependence need not be polynomial.

**Perfect-set theorem.** Let J = [1/8, 3/8]. For every countable subfield K of the reals there is a nonempty perfect set T ⊂ J with the following property. For every k ≥ 1, every ordered tuple of distinct q₁, …, q<sub>k</sub> ∈ T, and every nonzero P ∈ K[X₁, Y₁, …, X<sub>k</sub>, Y<sub>k</sub>],

> P(p(q₁), d(q₁), …, p(q<sub>k</sub>), d(q<sub>k</sub>)) ≠ 0.

If c is one Cohen real over a ground model V, then in V[c] this conclusion holds for K = ℝ<sup>V</sup>, the field of all ground-model reals. Interpret the same process construction in the extension, allowing new parameters. The statement concerns joint algebraic independence of the displayed numbers over K. It makes no assertion of probabilistic independence or independence from ZFC.

### Why the forbidden sets are nowhere dense

First, q and h₂(q) satisfy no nonzero polynomial identity on any open subinterval of (0, 1/2). Analytic continuation along the interval would carry such an identity down to 0⁺. But

> h₂(q) = (q/(ln 2)) (ln(1/q) + 1 + O(q)).

Among the terms a<sub>ij</sub> q<sup>i</sup> h₂(q)<sup>j</sup> with nonzero coefficients, take the least i + j and, among those, the greatest j. After dividing by q<sup>i + j</sup>(ln(1/q))<sup>j</sup>, that term has a nonzero limit and all others vanish. This is impossible. The nonzero rational rescalings 2⁻³³ and C do not affect the argument.

Now substitute the two functions p<sub>w</sub>(q<sub>i</sub>), Δh(q<sub>i</sub>) into a nonzero polynomial in 2k variables. Its zero set is closed and nowhere dense on [1/8, 3/8]<sup>k</sup>. Indeed, if it vanished on a product of open intervals, fixing all but one parameter would force every coefficient in that pair of variables to vanish. Iterating gives the zero polynomial.

### A perfect set over a countable field

Use a finite full binary tree of closed intervals with rational endpoints and positive length. Start with root J. Each pair of children is disjoint and lies in the interior of its parent. At depth n require length at most 2<sup>−n</sup>. All leaves are at the same depth.

For a polynomial P as above and a separation level l, write F<sub>P</sub> for the displayed expression as a function of the k parameters. Require that the tree reach depth at least l and that F<sub>P</sub> stay nonzero on every ordered product of k leaf intervals with pairwise distinct ancestors at depth l. At depth l we count each leaf as its own ancestor. This property persists under further subdivision.

To enforce this requirement, first extend the tree to depth at least l. Choose one interior point per leaf. For each relevant ordered tuple of leaves, the bad choices form a nowhere dense set in the product of all leaf interiors, since the projection onto those distinct coordinates is open. There are only finitely many tuples. Choose points avoiding them all. Shrink around each point so all these nonvanishing conditions hold on the resulting closed products, then put two rational-endpoint children inside each neighborhood.

For countable K, enumerate all polynomial and level pairs and perform this step successively. The limit set, the intersection over levels of the unions of their intervals, is nonempty and perfect by disjoint splitting and shrinking lengths. Every finite tuple of distinct limit points separates at some common level. The requirement for that level and any given polynomial proves the assertion. This is the perfect-set method of Mycielski.

### One Cohen real over the ground model

Work in V. Order these trees by end extension, so a stronger condition appends whole levels and preserves the previous levels. There are countably infinitely many ways to append a level to any given tree. Enumerate these choices for each tree. The forcing is thus isomorphic to finite sequences of natural numbers ordered by extension. Coding each entry m by m ones followed by a zero identifies it with the dense suborder of finite binary strings consisting of the empty string and those ending in zero. This is forcing-equivalent to adding one Cohen real.

The construction above gives a dense open requirement for each polynomial with coefficients in ℝ<sup>V</sup> and each separation level. A generic filter meets every such requirement in V. Trees of arbitrarily large depth are dense, so their generic union produces a perfect set in the extension.

**Why new branches are covered.** On each of the finitely many relevant closed leaf products, compactness gives a positive rational lower bound ε for |F<sub>P</sub>| in V. In particular the bound holds at every rational tuple in that product. The rational tuples, the coefficients and the values of the explicit functions at rational arguments are unchanged in V[c]. Continuity and density then give the same weak inequality |F<sub>P</sub>| ≥ ε on the entire product in the extension. Thus the bound applies even to tuples on new branches. Finally, every polynomial over ℝ<sup>V</sup> in finitely many variables has a finite coefficient list already in V.

The forcing argument only enters the assertion about the field of all ground-model reals. It leaves the endpoint calculation and the rates of previously specified processes unchanged.

## How to check the argument

Run the following commands from the repository root with Python 3.10 or newer and assertions enabled.

~~~sh
python3 verify_extensions.py
python3 verify_spectrum.py
~~~

- [The original verifier](verify_extensions.py) recovers the six actual symbols and their labels from the odd moments.
- [The interval verifier](verify_spectrum.py) checks the radius-five permutations and all 118,096 nonempty reduced words of length at most ten. It computes all twelve entropy increments in two ways, including the enumeration of all 4,194,304 eleven-step histories. The final increment must be exactly 211469/524288.
- For the specified thirteen labels, the verifier checks normalization, both twelve-site marginals and the distinguishing word at q = 0, 1/7, 1/2. At q = 1/2 the word has probability 2⁻³⁴.
- The limiting arguments to check by hand are consistency on restriction, the sublinear contribution of first visits, and the mixing bound. For the forcing statement, check joint nonvanishing on products of separated intervals and the rational lower bound for new branches. The scripts only address finite calculations.

## Sources

- Paul J. Cohen, [The Independence of the Continuum Hypothesis](https://doi.org/10.1073/pnas.50.6.1143), for the forcing method.
- Jan Mycielski, [Independent sets in topological algebras](https://doi.org/10.4064/fm-55-2-139-147), for the classical perfect-set method.
- Azul Fatalini and Ralf Schindler, [The transcendence degree of the reals over certain set-theoretical subfields](https://arxiv.org/abs/2412.00616), introduction, for the folklore perfect-set argument with one Cohen real. The application to the two functions here uses the nonvanishing argument above.
