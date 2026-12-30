# Self-avoiding walks and the entropy of odd moments

[Editable LyX source](WALKS.lyx)

Use the [same six signed symbols](ENTROPY.md#the-six-symbols) as in the random scenery example. The same degree-five map lets us compare two kinds of entropy.

- **Which words are possible?** Using Grimmett and Li's results on self-avoiding walks, we construct non-sofic shifts with the same degree-five image and a Cantor set of topological entropy losses. Any prescribed finite window can have the same allowed words across the family.
- **How much information is lost under a probability law?** A family of measures supported on every one of these shifts has a percolation transition. The measured loss is zero at and below the critical probability and positive above it, even though the supports stay fixed for 0 &lt; p &lt; 1.

In both constructions M₇ preserves all information. The time shift is by ℤ, so [the usual entropy rates equal the sofic entropy rates](ENTROPY.md). All logarithms are base two. The results below are applications of the cited theorems.

## One map on six letters

In each doubleton, give the symbol with parity bit 0 the positive sign and the one with bit 1 the negative sign. Give the two singletons opposite signs of a third generator.

| Input | A | A⁻¹ | B | B⁻¹ | C | C⁻¹ |
| --- | --- | --- | --- | --- | --- | --- |
| M₅ label | 0 | 0 | 1 | 1 | 2 | 3 |

Thus M₅ forgets the signs of A and B and retains that of C. The labels are the four actual moment vectors from the [six-symbol table](ENTROPY.md#the-six-symbols).

## A fixed image with varying topological entropy

Take the groups H<sub>J</sub> of [Kassabov and Pak, Theorem 1.11 and §§3.1, 4.3](https://www.math.ucla.edu/~pak/papers/Nonamenable24.pdf), indexed by subsets J of the positive integers. The four marked involutions a, b, c, d satisfy bcd = 1, so the first three generate. In H<sub>J</sub> × ℤ³ form the subgroup

> K<sub>J</sub> = ⟨A, B, C⟩, A = (a, e₁), B = (b, e₂), C = (c, e₃)

where the e<sub>i</sub> are the coordinate unit vectors. The cubic coordinates keep the six directed steps distinct. Let X<sub>J</sub> consist of the bi-infinite words in these steps for which **no nonempty finite subword evaluates to the identity**. Equivalently, the successive vertices of the path are all different. This shift is called the skeleton.

### The common image

The output Y = M₅(X<sub>J</sub>) is exactly the four-letter shift forbidding just 23 and 32. These pairs are immediate reversals. Conversely, lift every 0 to A and every 1 to B, using the forced lifts of 2 and 3. On any nonempty interval containing a 0 or 1, the sum of the first two coordinates increases. On any other interval the third coordinate moves strictly in one direction. This constructs a bi-infinite lift.

Grouping letters as {0, 1} and {2, 3} gives the transition counts and Perron root

> T = [[2, 2], [2, 1]], λ = (3 + √17)/2, h<sub>top</sub>(Y) = log₂ λ.

Let c<sub>n</sub>(J) count length-n self-avoiding walks from the identity in the six-generator Cayley graph and put μ<sub>J</sub> = lim<sub>n</sub> c<sub>n</sub>(J)<sup>1/n</sup>. By [Aubrun and Bitar, Lemma 3.4](https://arxiv.org/abs/2402.13944),

> h<sub>top</sub>(X<sub>J</sub>) = log₂ μ<sub>J</sub>, Δ<sub>top</sub>(J) = log₂(μ<sub>J</sub>/λ).

The lemma identifies exponential growth rates. A finite self-avoiding walk need not extend to a bi-infinite one.

### Where strictness and continuity enter

**Strictness.** If J ⊊ J′, the marked map H<sub>J′</sub> → H<sub>J</sub> has nonamenable kernel. Its product with the identity on ℤ³ restricts to a surjection K<sub>J′</sub> → K<sub>J</sub>. To see that its kernel is nontrivial, take two noncommuting elements of the first kernel, possible since abelian groups are amenable. Lift each to K<sub>J′</sub> using surjectivity onto H<sub>J′</sub>. Their commutator has zero cubic coordinate and nonidentity first component, and maps to the identity in K<sub>J</sub>.

Apply [Grimmett and Li, *Strict inequalities for connective constants of transitive graphs*, Theorem 3.8(a)](https://arxiv.org/abs/1301.3091) to this normal kernel acting by left translations. Distinct vertices in the same orbit are at least three steps apart. Indeed a word of length one or two with zero cubic displacement must be an immediate reversal if it exists at all. This is their type 3 case. The quotient has six distinct neighbors at each vertex, so the directed quotient counts the same walks as the ordinary Cayley graph downstairs. Consequently

> J ⊊ J′ ⇒ μ<sub>J</sub> &lt; μ<sub>J′</sub>.

**Continuity.** For a convergent sequence of membership vectors J, each fixed marked ball in H<sub>J</sub> eventually stabilizes. This passes to K<sub>J</sub> by testing words in both coordinates. The first cubic coordinate is a height function with edge increments bounded by one and a higher and lower neighbor at every vertex. Left translations act freely and transitively and preserve height differences. This gives a unimodular graph height function with common parameters D = 1, R = 0. By [Grimmett and Li, *Locality of connective constants*, Theorem 5.1](https://arxiv.org/abs/1412.0150), μ<sub>J</sub> varies continuously.

**Keep the allowed blocks fixed.** Use the [nested Cantor family](ENTROPY.md#a-cantor-set-of-entropy-losses) of sets J(r). The loss is continuous and strictly increasing in r, hence its image is a Cantor set. Also X<sub>J</sub> ⊆ X<sub>J′</sub> when J ⊆ J′ because a word nontrivial downstairs stays nontrivial upstairs. Fix L. Each of the finitely many length-L words can enter the language at most once along this chain. Choose a smaller Cantor cylinder avoiding the finitely many cut points. The actual allowed words through length L are now identical, while the losses still form a Cantor set. This argument concerns sets of words. The [earlier measured construction](ENTROPY.md#the-same-finite-blocks-can-hide-different-entropy-rates) matches probabilities.

### A uniform gap

Every μ<sub>J</sub> lies strictly between 4 and 5. For the lower bound, concatenate blocks consisting of A followed by a planar self-avoiding walk of length k ≤ 6 in the B, C directions. Each block enters a fresh plane, and the A steps mark the boundaries uniquely. These words extend in both directions by extra A steps. The counts b<sub>k</sub> of planar walks are

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| b<sub>k</sub> | 1 | 4 | 12 | 36 | 100 | 284 | 780 |

The generating function for finite concatenations is 1/(1 − P(z)), where P(z) = ∑<sub>k = 0</sub>⁶ b<sub>k</sub> z<sup>k + 1</sup>. Since P(1/4) = 4271/4096 &gt; 1, it has a pole strictly before 1/4, giving exponential growth greater than 4.

For the upper bound, the rank-three free group maps properly onto K<sub>J</sub> since A² and C² commute in K<sub>J</sub>. The same type 3 argument gives strict inequality from the free tree's connective constant 5. Thus in bits per site

> log₂(4/λ) &lt; Δ<sub>top</sub>(J) &lt; log₂(5/λ).

The two endpoints are approximately 0.167494 and 0.489422.

### Every input shift is non-sofic

For positive m, n consider A<sup>2m</sup> C² A<sup>−2n</sup> C⁻². If m = n this word closes since the even powers have trivial H<sub>J</sub> component. If m &lt; n the cubic projection is a simple path in the first and third coordinates. Extend it to negative times by C steps entering the start from below and to positive times by C⁻¹ steps leaving the endpoint downward. The two tails have distinct first coordinates, 0 and 2(m − n) &lt; 0, and miss the interior.

For m &lt; m′ the suffix C² A<sup>−2m′</sup> C⁻² therefore distinguishes the prefixes A<sup>2m</sup> and A<sup>2m′</sup>. No finite automaton recognizes this language. Each input shift is non-sofic, while the common image is a shift of finite type.

## A measured phase transition on the same shifts

Now keep the symbolic constraints fixed and vary the probability law. We construct stationary measures ν<sub>p</sub> supported inside **every** X<sub>J</sub>. For 0 &lt; p &lt; 1 both the input support and its degree-five image are independent of p. These can be proper subsets of X<sub>J</sub> and Y. Write Δ(p) for the measured entropy lost under M₅.

Let p<sub>c</sub> be the nearest-neighbor bond percolation threshold on ℤ³. Give each open edge conductance 1, each closed edge 0, and write 𝒞<sub>ω</sub> for the effective conductance from the origin to infinity. Then

> Δ(p) = (1/18) 𝔼<sub>p</sub> 𝒞<sub>ω</sub>,<br>Δ(p) = 0 for 0 ≤ p ≤ p<sub>c</sub>,<br>Δ(p) &gt; 0 for p<sub>c</sub> &lt; p ≤ 1.

In fact Δ(p)/p increases strictly above p<sub>c</sub>. This is a statement about entropy rates of measures, independent of the topological gap just proved.

### From actual moves to three-letter frames

Open each bond independently with probability p. Give each lattice vertex an independent fair color, independent of the bonds. Start at the origin. At each step propose a uniformly chosen neighbor and move there if the bond is open, otherwise stay. Sample the original environment without conditioning on an infinite cluster.

The process of actual displacements and departure colors is stationary. To see this, let η include bonds and colors, let τ<sub>e</sub> recenter at neighbor e, and write a<sub>e</sub> for the indicator of the open bond to e. Translation invariance gives

> 𝔼 [a<sub>e</sub> f(τ<sub>e</sub>η)] = 𝔼 [a<sub>−e</sub> f(η)].

Average over the six directions and add the holding terms (1 − a<sub>e</sub>)f(η). The original law is invariant for the environment viewed from the walker. The stationary sequence of moves and colors therefore has a two-sided extension.

Use the following code for **actual displacements**, including holds. The walk on the percolation cluster may revisit vertices. The encoded path in the Cayley graph will be self-avoiding.

| Displacement | Stay | +e₁ | −e₁ | +e₂ | −e₂ | +e₃ | −e₃ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Visible frame | 010 | 011 | 012 | 013 | 001 | 021 | 031 |

In each frame every 1 carries the departure color via the sign of B. Choose the sign of A once by an independent fair coin and use it for every 0 throughout the sequence. Symbols 2 and 3 have unique lifts. Finally choose the origin uniformly among the three phases of the concatenation, making the process stationary under shifts by one symbol.

Every interval containing a 0 has nonzero first-coordinate displacement. An interval without a 0 lies in one frame, contains only one sign of B and at most one C or C⁻¹. Its displacement is nonzero if it is nonempty. This proves membership in every X<sub>J</sub>.

### How the range becomes an entropy rate

For n aligned frames the visible labels give all displacements. They determine which of the n departure vertices coincide. Conditional on this information, a fair bit remains for each distinct departure vertex and one for the common sign of A. Every frame contains a 1, so each such bit is observable in the input. If R<sub>n</sub> counts distinct departures, the conditional block entropy is exactly 1 + 𝔼<sub>p</sub> R<sub>n</sub>. Forgetting the phase costs at most log₂ 3 bits, and partial end frames cost a bounded amount. Thus

> Δ(p) = (1/3) lim<sub>n → ∞</sub> (𝔼<sub>p</sub> R<sub>n</sub>)/n = (1/3) 𝔼<sub>p</sub> P₀<sup>ω</sup>(T₀⁺ = ∞),

where T₀⁺ is the first positive-time return, with a hold at the origin counting as an immediate return. The second equality counts each vertex at its last departure. The resulting average of the no-return probabilities through times 0, …, n − 1 converges to the escape probability by stationarity and Cesàro convergence.

Wire the boundary of a box of radius R and set potential 1 at the origin and 0 on the boundary. The minimizing potential f at an interior point is the probability of hitting the origin before the boundary. Set it to zero on components meeting neither. The Dirichlet energy and total current are equal by harmonicity. In particular

> 𝒞<sub>R</sub> = ∑<sub>x ∼ 0 : ω(0x) = 1</sub> (1 − f(x)) = 6P₀<sup>ω</sup>(T<sub>∂ R</sub> &lt; T₀⁺).

The last step sums over the six possible first proposals. Increasing the boxes gives 𝒞<sub>R</sub> ↓ 𝒞<sub>ω</sub> and the probability decreases to the escape probability, since a walk confined to a finite set cannot avoid its starting point forever with positive probability. This proves the stated factor 1/18. See [Doyle and Snell, *Random Walks and Electric Networks*](https://arxiv.org/abs/math/0001057) for the network principles.

### Why the loss turns on

- Below p<sub>c</sub> the origin cluster is almost surely finite, so the walk returns.
- At p<sub>c</sub> the same conclusion uses the separate [critical cubic-lattice result](https://github.com/openai/math/blob/main/lean/docs/213.md). The [Lean source](https://github.com/openai/math/blob/main/lean/OAI/Probability/CriticalZ3/Main.lean) states this as `bond_critical_no_infinite`.
- Above p<sub>c</sub> the origin is in an infinite cluster with positive probability. [Grimmett, Kesten and Zhang, *Random walk on the infinite cluster of the percolation model*](https://doi.org/10.1007/BF01195881) prove transience on the supercritical infinite cluster in dimension at least three. Ignoring holds gives precisely the simple random walk on that cluster. There is positive probability of moving on the first proposal and never returning.

Every finite cylinder probability is a polynomial in p. A fixed block requires only finitely many proposals, bonds, colors and phases. Every consistent assignment has positive probability throughout 0 &lt; p &lt; 1. Thus the supports stay fixed, and all finite block laws are analytic in the parameter. The entropy loss cannot be real analytic at p<sub>c</sub>, since it vanishes on a left interval but is positive to the right.

### A quantitative thinning inequality

For 0 &lt; p &lt; q ≤ 1, put r = p/q. Then

> Δ(p) ≤ rΔ(q) − 3r(1 − r)⁵Δ(q)².

In a wired box of radius at least two, condition on the q-network. Keep each open edge independently with probability r. The old minimizing potential f is a trial function on the thinned network, with conditional expected energy r𝒞<sub>R</sub>(q), counting undirected edges once.

For each open edge from 0 to x, the probability it survives and every other edge at x disappears is at least r(1 − r)⁵. On that event reset f(x) to 1, saving (1 − f(x))². The savings add over surviving leaves. By Cauchy–Schwarz the sum of the squared drops over the original open neighbors is at least 𝒞<sub>R</sub>(q)²/6. Consequently

> 𝔼 [𝒞<sub>R</sub>(p) ∣ ω<sub>q</sub>] ≤ r𝒞<sub>R</sub>(q) − ((r(1 − r)⁵)/6) 𝒞<sub>R</sub>(q)².

Take expectations, apply Jensen's inequality, let R increase using 0 ≤ 𝒞<sub>R</sub> ≤ 6, and divide by 18. This gives the displayed bound and strict increase of Δ(p)/p wherever the larger parameter has positive loss.

## Reproduce the finite checks

Run `python3 verify_walks.py` from the repository root. The [verifier](verify_walks.py) checks the original moment labels, the output counts through length eight, the planar counts, and all 7³ three-frame strings with consistent colors and both global signs.

For a short independent check let s<sub>k</sub> be the probability of no return through time k. Then s₀ = 1, s₁ = p, s₂ = 5p/6 and s₃ = 5p/6 − 5p(1 − p)/36. A first return at time three requires a successful move, a hold on one of five other bonds, and the reverse proposal. Hence

> 𝔼<sub>p</sub> R₄ = 1 + (91p + 5p²)/36.

The verifier samples no random numbers. It branches exactly on each previously untested undirected bond and reuses that state on later proposals. It checks this polynomial identity, including 𝔼<sub>1/2</sub> R₄ = 331/144. The infinite-volume and Cantor-set statements use the proofs above.
