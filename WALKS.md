# Self-avoiding walks and the entropy of odd moments

Use the [same six signed symbols](ENTROPY.md#the-six-symbols) as in the random scenery example. The same degree-five map lets us compare two kinds of entropy.

- **Which words are possible?** Using Grimmett and Li's results on self-avoiding walks, we construct non-sofic shifts with the same degree-five image and a Cantor set of topological entropy losses. Any prescribed finite window can have the same allowed words across the family.
- **How much information is lost under a probability law?** A family of measures supported on every one of these shifts has a percolation transition. The measured loss is zero at and below the critical probability and positive above it, even though the supports stay fixed for $0<p<1$.

In both constructions $M_7$ preserves all information. The time shift is by $\mathbb Z$, so [the usual entropy rates equal the sofic entropy rates](ENTROPY.md). All logarithms are base two. The results below are applications of the cited theorems.

## One map on six letters

In each doubleton, give the symbol with parity bit 0 the positive sign and the one with bit 1 the negative sign. Give the two singletons opposite signs of a third generator.

| Input | $A$ | $A^{-1}$ | $B$ | $B^{-1}$ | $C$ | $C^{-1}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $M_5$ label | 0 | 0 | 1 | 1 | 2 | 3 |

Thus $M_5$ forgets the signs of $A$ and $B$ and retains that of $C$. The labels are the four actual moment vectors from the [six-symbol table](ENTROPY.md#the-six-symbols).

## A fixed image with varying topological entropy

Take the groups $H_J$ of [Kassabov and Pak, Theorem 1.11 and §§3.1, 4.3](https://www.math.ucla.edu/~pak/papers/Nonamenable24.pdf), indexed by subsets $J$ of the positive integers. The four marked involutions $a,b,c,d$ satisfy $bcd=1$, so the first three generate. In $H_J\times\mathbb Z^3$ form the subgroup

$$
K_J=\langle A,B,C\rangle,\qquad A=(a,e_1),\quad B=(b,e_2),\quad C=(c,e_3)
$$

where the $e_i$ are the coordinate unit vectors. The cubic coordinates keep the six directed steps distinct. Let $X_J$ consist of the bi-infinite words in these steps for which **no nonempty finite subword evaluates to the identity**. Equivalently, the successive vertices of the path are all different. This shift is called the skeleton.

### The common image

The output $Y=M_5(X_J)$ is exactly the four-letter shift forbidding just $23$ and $32$. These pairs are immediate reversals. Conversely, lift every 0 to $A$ and every 1 to $B$, using the forced lifts of 2 and 3. On any nonempty interval containing a 0 or 1, the sum of the first two coordinates increases. On any other interval the third coordinate moves strictly in one direction. This constructs a bi-infinite lift.

Grouping letters as $\{0,1\}$ and $\{2,3\}$ gives the transition counts and Perron root

$$
T=\begin{pmatrix}2&2\\2&1\end{pmatrix},\qquad
\lambda=\frac{3+\sqrt{17}}{2},\qquad h_{\mathrm{top}}(Y)=\log_2\lambda.
$$

Let $c_n(J)$ count length-$n$ self-avoiding walks from the identity in the six-generator Cayley graph and put $\mu_J=\lim_n c_n(J)^{1/n}$. By [Aubrun and Bitar, Lemma 3.4](https://arxiv.org/abs/2402.13944),

$$
h_{\mathrm{top}}(X_J)=\log_2\mu_J,\qquad
\Delta_{\mathrm{top}}(J)=\log_2(\mu_J/\lambda).
$$

The lemma identifies exponential growth rates. A finite self-avoiding walk need not extend to a bi-infinite one.

### Where strictness and continuity enter

**Strictness.** If $J\subsetneq J'$, the marked map $H_{J'}\to H_J$ has nonamenable kernel. Its product with the identity on $\mathbb Z^3$ restricts to a surjection $K_{J'}\to K_J$. To see that its kernel is nontrivial, take two noncommuting elements of the first kernel, possible since abelian groups are amenable. Lift each to $K_{J'}$ using surjectivity onto $H_{J'}$. Their commutator has zero cubic coordinate and nonidentity first component, and maps to the identity in $K_J$.

Apply [Grimmett and Li, *Strict inequalities for connective constants of transitive graphs*, Theorem 3.8(a)](https://arxiv.org/abs/1301.3091) to this normal kernel acting by left translations. Distinct vertices in the same orbit are at least three steps apart. Indeed a word of length one or two with zero cubic displacement must be an immediate reversal if it exists at all. This is their type 3 case. The quotient has six distinct neighbors at each vertex, so the directed quotient counts the same walks as the ordinary Cayley graph downstairs. Consequently

$$
J\subsetneq J'\quad\Longrightarrow\quad \mu_J<\mu_{J'}.
$$

**Continuity.** For a convergent sequence of membership vectors $J$, each fixed marked ball in $H_J$ eventually stabilizes. This passes to $K_J$ by testing words in both coordinates. The first cubic coordinate is a height function with edge increments bounded by one and a higher and lower neighbor at every vertex. Left translations act freely and transitively and preserve height differences. This gives a unimodular graph height function with common parameters $D=1,R=0$. By [Grimmett and Li, *Locality of connective constants*, Theorem 5.1](https://arxiv.org/abs/1412.0150), $\mu_J$ varies continuously.

**Keep the allowed blocks fixed.** Use the [nested Cantor family](ENTROPY.md#a-cantor-set-of-entropy-losses) of sets $J(r)$. The loss is continuous and strictly increasing in $r$, hence its image is a Cantor set. Also $X_J\subseteq X_{J'}$ when $J\subseteq J'$ because a word nontrivial downstairs stays nontrivial upstairs. Fix $L$. Each of the finitely many length-$L$ words can enter the language at most once along this chain. Choose a smaller Cantor cylinder avoiding the finitely many cut points. The actual allowed words through length $L$ are now identical, while the losses still form a Cantor set. This argument concerns sets of words. The [earlier measured construction](ENTROPY.md#the-same-finite-blocks-can-hide-different-entropy-rates) matches probabilities.

### A uniform gap

Every $\mu_J$ lies strictly between 4 and 5. For the lower bound, concatenate blocks consisting of $A$ followed by a planar self-avoiding walk of length $k\le6$ in the $B,C$ directions. Each block enters a fresh plane, and the $A$ steps mark the boundaries uniquely. These words extend in both directions by extra $A$ steps. The counts $b_k$ of planar walks are

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $b_k$ | 1 | 4 | 12 | 36 | 100 | 284 | 780 |

The generating function for finite concatenations is $1/(1-P(z))$, where $P(z)=\sum_{k=0}^6 b_k z^{k+1}$. Since $P(1/4)=4271/4096>1$, it has a pole strictly before $1/4$, giving exponential growth greater than 4.

For the upper bound, the rank-three free group maps properly onto $K_J$ since $A^2$ and $C^2$ commute in $K_J$. The same type 3 argument gives strict inequality from the free tree's connective constant 5. Thus in bits per site

$$
\log_2(4/\lambda)<\Delta_{\mathrm{top}}(J)<\log_2(5/\lambda).
$$

The two endpoints are approximately 0.167494 and 0.489422.

### Every input shift is non-sofic

For positive $m,n$ consider $A^{2m} C^2 A^{-2n} C^{-2}$. If $m=n$ this word closes since the even powers have trivial $H_J$ component. If $m<n$ the cubic projection is a simple path in the first and third coordinates. Extend it to negative times by $C$ steps entering the start from below and to positive times by $C^{-1}$ steps leaving the endpoint downward. The two tails have distinct first coordinates, 0 and $2(m-n)<0$, and miss the interior.

For $m<m'$ the suffix $C^2 A^{-2m'} C^{-2}$ therefore distinguishes the prefixes $A^{2m}$ and $A^{2m'}$. No finite automaton recognizes this language. Each input shift is non-sofic, while the common image is a shift of finite type.

## A measured phase transition on the same shifts

Now keep the symbolic constraints fixed and vary the probability law. We construct stationary measures $\nu_p$ supported inside **every** $X_J$. For $0<p<1$ both the input support and its degree-five image are independent of $p$. These can be proper subsets of $X_J$ and $Y$. Write $\Delta(p)$ for the measured entropy lost under $M_5$.

Let $p_c$ be the nearest-neighbor bond percolation threshold on $\mathbb Z^3$. Give each open edge conductance 1, each closed edge 0, and write $\mathcal C_\omega$ for the effective conductance from the origin to infinity. Then

$$
\boxed{\Delta(p)=\frac{1}{18}\,\mathbb E_p\mathcal C_\omega},
\qquad
\begin{cases}
\Delta(p)=0 & 0\le p\le p_c,\\
\Delta(p)>0 & p_c<p\le 1.
\end{cases}
$$

In fact $\Delta(p)/p$ increases strictly above $p_c$. This is a statement about entropy rates of measures, independent of the topological gap just proved.

### From actual moves to three-letter frames

Open each bond independently with probability $p$. Give each lattice vertex an independent fair color, independent of the bonds. Start at the origin. At each step propose a uniformly chosen neighbor and move there if the bond is open, otherwise stay. Sample the original environment without conditioning on an infinite cluster.

The process of actual displacements and departure colors is stationary. To see this, let $\eta$ include bonds and colors, let $\tau_e$ recenter at neighbor $e$, and write $a_e$ for the indicator of the open bond to $e$. Translation invariance gives

$$
\mathbb E[a_e f(\tau_e\eta)]=\mathbb E[a_{-e} f(\eta)].
$$

Average over the six directions and add the holding terms $(1-a_e)f(\eta)$. The original law is invariant for the environment viewed from the walker. The stationary sequence of moves and colors therefore has a two-sided extension.

Use the following code for **actual displacements**, including holds. The walk on the percolation cluster may revisit vertices. The encoded path in the Cayley graph will be self-avoiding.

| Displacement | Stay | $+e_1$ | $-e_1$ | $+e_2$ | $-e_2$ | $+e_3$ | $-e_3$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Visible frame | 010 | 011 | 012 | 013 | 001 | 021 | 031 |

In each frame every 1 carries the departure color via the sign of $B$. Choose the sign of $A$ once by an independent fair coin and use it for every 0 throughout the sequence. Symbols 2 and 3 have unique lifts. Finally choose the origin uniformly among the three phases of the concatenation, making the process stationary under shifts by one symbol.

Every interval containing a 0 has nonzero first-coordinate displacement. An interval without a 0 lies in one frame, contains only one sign of $B$ and at most one $C$ or $C^{-1}$. Its displacement is nonzero if it is nonempty. This proves membership in every $X_J$.

### How the range becomes an entropy rate

For $n$ aligned frames the visible labels give all displacements. They determine which of the $n$ departure vertices coincide. Conditional on this information, a fair bit remains for each distinct departure vertex and one for the common sign of $A$. Every frame contains a 1, so each such bit is observable in the input. If $R_n$ counts distinct departures, the conditional block entropy is exactly $1+\mathbb E_p R_n$. Forgetting the phase costs at most $\log_2 3$ bits, and partial end frames cost a bounded amount. Thus

$$
\Delta(p)=\frac13\lim_{n\to\infty}\frac{\mathbb E_p R_n}{n}
=\frac13\,\mathbb E_p P_0^\omega(T_0^+=\infty),
$$

where $T_0^+$ is the first positive-time return, with a hold at the origin counting as an immediate return. The second equality counts each vertex at its last departure. The resulting average of the no-return probabilities through times $0,\ldots,n-1$ converges to the escape probability by stationarity and Cesàro convergence.

Wire the boundary of a box of radius $R$ and set potential 1 at the origin and 0 on the boundary. The minimizing potential $f$ at an interior point is the probability of hitting the origin before the boundary. Set it to zero on components meeting neither. The Dirichlet energy and total current are equal by harmonicity. In particular

$$
\mathcal C_R=\sum_{x\sim 0\,:\,\omega(0x)=1}(1-f(x))
=6P_0^\omega(T_{\partial R}<T_0^+).
$$

The last step sums over the six possible first proposals. Increasing the boxes gives $\mathcal C_R\downarrow \mathcal C_\omega$ and the probability decreases to the escape probability, since a walk confined to a finite set cannot avoid its starting point forever with positive probability. This proves the stated factor $1/18$. See [Doyle and Snell, *Random Walks and Electric Networks*](https://arxiv.org/abs/math/0001057) for the network principles.

### Why the loss turns on

- Below $p_c$ the origin cluster is almost surely finite, so the walk returns.
- At $p_c$ the same conclusion uses the separate [critical cubic-lattice result](https://github.com/openai/math/blob/main/lean/docs/213.md). The [Lean source](https://github.com/openai/math/blob/main/lean/OAI/Probability/CriticalZ3/Main.lean) states this as `bond_critical_no_infinite`.
- Above $p_c$ the origin is in an infinite cluster with positive probability. [Grimmett, Kesten and Zhang, *Random walk on the infinite cluster of the percolation model*](https://doi.org/10.1007/BF01195881) prove transience on the supercritical infinite cluster in dimension at least three. Ignoring holds gives precisely the simple random walk on that cluster. There is positive probability of moving on the first proposal and never returning.

Every finite cylinder probability is a polynomial in $p$. A fixed block requires only finitely many proposals, bonds, colors and phases. Every consistent assignment has positive probability throughout $0<p<1$. Thus the supports stay fixed, and all finite block laws are analytic in the parameter. The entropy loss cannot be real analytic at $p_c$, since it vanishes on a left interval but is positive to the right.

### A quantitative thinning inequality

For $0<p<q\le1$, put $r=p/q$. Then

$$
\Delta(p)\le r\Delta(q)-3r(1-r)^5\Delta(q)^2.
$$

In a wired box of radius at least two, condition on the $q$-network. Keep each open edge independently with probability $r$. The old minimizing potential $f$ is a trial function on the thinned network, with conditional expected energy $r\mathcal C_R(q)$, counting undirected edges once.

For each open edge from 0 to $x$, the probability it survives and every other edge at $x$ disappears is at least $r(1-r)^5$. On that event reset $f(x)$ to 1, saving $(1-f(x))^2$. The savings add over surviving leaves. By Cauchy–Schwarz the sum of the squared drops over the original open neighbors is at least $\mathcal C_R(q)^2/6$. Consequently

$$
\mathbb E[\mathcal C_R(p)\mid\omega_q]
\le r\mathcal C_R(q)-\frac{r(1-r)^5}{6}\mathcal C_R(q)^2.
$$

Take expectations, apply Jensen's inequality, let $R$ increase using $0\le\mathcal C_R\le6$, and divide by 18. This gives the displayed bound and strict increase of $\Delta(p)/p$ wherever the larger parameter has positive loss.

## Reproduce the finite checks

Run `python3 verify_walks.py` from the repository root. The [verifier](verify_walks.py) checks the original moment labels, the output counts through length eight, the planar counts, and all $7^3$ three-frame strings with consistent colors and both global signs.

For a short independent check let $s_k$ be the probability of no return through time $k$. Then $s_0=1$, $s_1=p$, $s_2=5p/6$ and $s_3=5p/6-5p(1-p)/36$. A first return at time three requires a successful move, a hold on one of five other bonds, and the reverse proposal. Hence

$$
\mathbb E_p R_4=1+\frac{91p+5p^2}{36}.
$$

The verifier samples no random numbers. It branches exactly on each previously untested undirected bond and reuses that state on later proposals. It checks this polynomial identity, including $\mathbb E_{1/2}R_4=331/144$. The infinite-volume and Cantor-set statements use the proofs above.
