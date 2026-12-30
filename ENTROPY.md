# Entropy of odd-moment observations

What can degree seven reveal that degree five misses? In the [original alphabet](README.md), a single bit resolves every ambiguity left by degree five. Whether that bit contributes to the entropy **rate** depends on how often it repeats.

We use $A_t$, $M_d$ and $B_{d,t}=M_d(A_t)$ from [Odd moments at larger scales](SCALING.md). The map acts one site at a time. All logarithms are base two, and rates are in bits per site. The stationary processes below are indexed by $\mathbb Z$. By [Kerr and Li, Theorems 5.3 and 6.7](https://arxiv.org/abs/1008.1429), their ordinary topological and measure entropies agree with the corresponding sofic entropies for every sofic approximation of this acting group.

## What the fiber sizes tell us

At scale one the [verifier](verify_extensions.py) counts **signed symbols** in each fiber of $M_5$.

| Alphabet | Symbols | One-element fibers | Two-element fibers | Distinct outputs |
| --- | ---: | ---: | ---: | ---: |
| All of $A_1$ | 266,583 | 265,583 | 500 | 266,083 |
| $321\mid D_3$ | 2,470 | 2,466 | 2 | 2,468 |

The two members of every doubleton have different values of $b(c)=(c(2)+c(4))\bmod 2$. They also have different seventh moments. Thus $M_7$ and $(M_5,b)$ each give a one-site inverse on their images. Either map is a conjugacy on every subshift of $A_1^G$ for any countable sofic acting group $G$, preserving both sofic entropies for any fixed approximation and, in the measured case, the pushed-forward invariant measure.

For independent uniform symbols on $A_1$, each doubleton contributes one bit conditional on its output. The measured loss under $M_5$ is exactly $1000/266583$ bits per site. For the full topological shift the loss is $\log_2(266583/266083)$. These quantities differ because the image of the uniform law is nonuniform.

At scale two, doubling both members of a doubleton keeps their $M_5$ values equal and makes both parity bits zero. Degree seven still recovers every symbol. At scale three, [the explicit collision](SCALING.md#a-collision-at-scale-three) gives a fair binary independent process whose image under $(M_7,b)$ is constant. The loss is exactly one bit per site.

## Loss as the multiset size grows

For each $t$, consider the full shift on $A_t$ and, separately, its product measure with uniform symbols. Write $\Delta h_d$ for input entropy minus output entropy under $M_d$, in either setting. For fixed odd $d\ge1$ and $r=\min(17,(d-1)/2)$,

$$
\Delta h_d(t)=(17-r)\log_2 t+O(1),\qquad
\Delta h_7(t)=14\log_2 t+O(1).
$$

The same estimates hold with the cubic restriction. They use the [distinct-image counts and fiber bounds](SCALING.md#counting-distinct-images) from the projection framework of Nguyen and Pak and the dimension argument there.

Indeed, write $a=|A_t|$, $b'=|B_{d,t}|$ and $m$ for the largest fiber size. Every output sequence lifts, so the topological loss is $\log_2(a/b')$. For a uniform input symbol $C$ the measured loss satisfies

$$
\log_2(a/b')\ \le\ H(C\mid M_d(C))\ \le\ \log_2 m.
$$

The first inequality follows from $H(M_d(C))\le\log_2 b'$. The second holds conditionally on each output. Both bounds have the claimed leading term. At $d\ge35$ the loss is exactly zero. These full-shift and product-measure calculations also apply to any countably infinite sofic acting group by the [full-shift and Bernoulli formulas in Bowen, §7](https://arxiv.org/abs/1711.02062).

## The same finite blocks can hide different entropy rates

**Claim.** For every fixed $L\ge1$, there is a family of stationary processes on the **same six symbols** of $A_1$ with the following properties.

- Their distributions on consecutive blocks of length $L$ agree exactly.
- Their $M_5$ images all have the same law, the uniform independent process on four labels.
- Their measured entropy losses under $M_5$ contain a Cantor set. The map $M_7$ preserves each input rate.

The family can depend on $L$. Agreement of all finite block laws simultaneously would determine the entire process.

### The six symbols

Use the two doubletons and two singletons in the cubic restriction. Each row specifies one visible label by $(D_3,D_5)$, since $D_1=0$. Each seventh moment in that row specifies one input symbol. In the first two rows the two entries are ordered by bit $b=0,1$.

| Label | $D_3$ | $D_5$ | $D_7$ |
| ---: | ---: | ---: | --- |
| 0 | 378,780 | 4,221,055,500 | 39,592,983,415,020 or 39,592,983,641,820 |
| 1 | 511,032 | 5,127,140,640 | 45,030,316,131,192 or 45,030,316,735,992 |
| 2 | −719,040 | −9,119,900,280 | −97,036,790,002,320 |
| 3 | −574,590 | −5,675,824,830 | −47,480,141,105,670 |

Let $H$ be an auxiliary group with a symmetric generating list $s_0,s_1,s_2,s_3$. Choose independent uniform labels $I_i$ at all integer times, and independent fair colors $\xi(h)$ at the vertices of $H$, independently of the labels. Define a two-sided walk by

$$
W_0=e,\qquad W_{i+1}=W_i s_{I_i}.
$$

At time $i$ output the symbol $X_i$ in row $I_i$. For labels 0 and 1 choose the member with bit $\xi(W_i)$. Call these visits **exposed**. Labels 2 and 3 use their unique symbols. This is a variant of [random walk in random scenery](https://arxiv.org/abs/math/0608219).

The law is stationary. After a time shift by $k$, left translation by $W_k^{-1}$ recenters the walk. Given the labels, this translation merely permutes the independent colors. The degree-five observation recovers exactly the labels, of entropy rate 2. The group $H$ controls repeated visits. The acting group is always the integer time shift.

### A formula for the lost entropy

Let $R_n$ count the distinct vertices exposed at times $0,\ldots,n-1$. Given the labels in that block, precisely one independent bit per such vertex can be read from the symbols. Consequently

$$
H(X_0,\ldots,X_{n-1})=2n+\mathbb E R_n,\qquad
\ell(H)=h(X)-2=\lim_{n\to\infty}\frac{\mathbb E R_n}{n}.
$$

Define $u_k$ to be the probability, conditional on exposure at time zero, of no exposed visit to $e$ at times 1 through $k$. Count each exposed vertex at its last exposed visit in the block. By translating the walk at each candidate time we get

$$
\mathbb E R_n=\frac12\sum_{k=0}^{n-1}u_k,\qquad
\ell(H)=\frac12 u_\infty,\qquad u_\infty=\lim_{k\to\infty}u_k.
$$

At each exposed visit to $e$, the outgoing label is uniform on $\{0,1\}$ independently of the past. The future restarts with the same conditional law. Given initial exposure, the number of exposed visits to $e$, including time zero, thus has mean $1/u_\infty$, infinite when $u_\infty=0$.

Write $G_H(h)=\sum_{n\ge0}\Pr(W_n=h)$. After a first step to $s_i$, the expected number of subsequent visits to $e$ is $G_H(s_i)$ by symmetry of the transition matrix. At each such arrival the next label exposes the vertex with probability $1/2$. Averaging over the two possible first labels gives

$$
\frac{1}{u_\infty}=1+\frac{G_H(s_0)+G_H(s_1)}{4},\qquad
\boxed{\ell(H)=\frac{2}{4+G_H(s_0)+G_H(s_1)}}.
$$

Use $\ell(H)=0$ in the recurrent case. This quantity measures the rate of newly observed colors in the time process. It is distinct from the asymptotic entropy of the walk's endpoint.

### A Cantor set of entropy losses

We use [Martin Kassabov and Igor Pak, *Monotone parameters on Cayley graphs of finitely generated groups*, Theorem 1.11 and §§3.1, 4.3](https://www.math.ucla.edu/~pak/papers/Nonamenable24.pdf). Their groups $H(J)$, indexed by subsets of the positive integers, have four marked involutions. We use two properties.

1. For $J\subsetneq K$ there is a surjection $H(K)\to H(J)$ preserving the marked generators, with nonamenable kernel.
2. Each fixed-radius marked ball is determined by a finite initial segment of the membership sequence of $J$.

**Strict change under quotients.** A marked quotient $\pi:H\to Q$ projects the walk step by step. Hence

$$
G_Q(\pi(s_i))=\sum_{h:\,\pi(h)=\pi(s_i)}G_H(h).
$$

For nontrivial kernel there is a lift other than $s_i$, and every lift is reachable with positive probability. If $H$ is transient both selected Green values strictly increase on passing to $Q$, possibly to infinity. The formula above gives $\ell(Q)<\ell(H)$.

**Continuity.** Restrict to sets containing 1. All these groups project onto $H(\{1\})$, which is nonamenable by the kernel property applied to the empty set. By Kesten's criterion the symmetric walk on that common quotient has operator norm $\rho<1$ on $\ell^2$. Every probability of being at a specified marked vertex upstairs is bounded by the corresponding projected probability, hence by $\rho^n$ at step $n$. The Green series therefore converge uniformly and all these walks are transient. Finite partial sums depend only on finite marked balls, so $\ell(H(J))$ is continuous in $J$.

**Keep the block law fixed.** Given $L$ labels, the law of the hidden colors depends only on which visited vertices coincide. A marked ball of radius $L$ determines all these equalities. Fix a sufficiently long membership prefix including 1 to keep this ball unchanged. The input block laws then agree through length $L$.

Take a rescaled middle-thirds Cantor set $C\subset(0,1)$ and index the unused coordinates by a countable dense subset of $(0,1)$ disjoint from $C$. For $r\in C$ include coordinate $q$ exactly when $q<r$. This map into subsets is continuous since no $q$ belongs to $C$, and strictly nested by density. The resulting loss is continuous and strictly increasing in $r$. A continuous injection from compact $C$ into the real line is a homeomorphism onto its image, proving the claim.

### Two explicit rates with matching blocks

Here is a separate pair that needs no infinite family of groups. Use the marking $a,a^{-1},b,b^{-1}$ on the free group $F_2$. The radial walk on its four-regular tree moves inward with probability $1/4$ and outward with probability $3/4$. Starting at distance one, the probability of ever hitting the root is $1/3$, by the biased gambler's ruin formula. Thus $G(e)=1/(1-1/3)=3/2$ and $G(s)=G(e)/3=1/2$ for every neighbor $s$.

For a recurrent comparison take the ball of radius $R\ge1$ in this tree. Complete the partial right translations by $a,b$ within the ball to permutations $A,B$ by any bijections between unused domains and ranges. Use right actions. In the product of the permutation group with $\mathbb Z$ take

$$
H_R=\langle (A,1),(B,1)\rangle,
$$

marked by these two elements and their inverses in the same order as above. Its integer coordinate is a simple symmetric walk and returns to zero infinitely often. The zero fiber is finite, so some state is visited infinitely often. Irreducibility gives recurrence.

| Auxiliary walk | Lost bits per site | Input and $M_7$ rate | $M_5$ rate |
| --- | ---: | ---: | ---: |
| Free group $F_2$ | $2/5$ | $12/5$ | 2 |
| Recurrent group $H_R$ | 0 | 2 | 2 |

**Why the blocks match.** Every nonempty reduced word $w=uv$ of length at most $2R$, split into nearly equal halves, moves a point. Start at $u^{-1}$, follow $u$ to the root and $v$ out to $v$. This path stays in the ball and $v\ne u^{-1}$ by reducedness. No odd-length word can be a relation in $H_R$ either, by its integer coordinate. Thus words of length at most $2R+1$ give identical return tests in the two groups. Comparing any two positions in a block of $2R+2$ visits needs at most $2R+1$ steps. The exposed positions therefore have the same coincidence pattern and the full input block laws agree.

At $R=5$ this gives agreement through **12 consecutive sites**. The [verifier](verify_extensions.py) checks a moved point for each of the 118,096 nonempty reduced words of length at most 10 on the 485-point ball. It also checks the seven-site free-tree value $\mathbb E R_7/7=913/2048$ by direct enumeration and an independent return recurrence. The limiting rates follow from the proof.

**How far apart can the rates be?** Fix the same 12-site input law and the entire independent uniform output law. The [full interval proof](SPECTRUM.md) gives all losses from zero to $211469/524288$ bits per site. The free-group loss $2/5$ lies strictly inside this interval. The construction varies the color rule on long returns, keeping the recurrent group fixed.

## Why the input support is non-sofic

A sofic symbolic shift over $\mathbb Z$ has a regular language of allowed finite blocks. Here the support language is nonregular whenever the auxiliary group $H$ is infinite.

Require the first and last labels of a block of length at least two to be 0, with first color zero and last color one. Remove those endpoint symbols and project the interior symbols to a word $w$ of step labels. Such a block has positive probability precisely when

$$
s_0\,\mathrm{eval}_H(w)\ne e.
$$

If the two vertices agree, their colors must agree. If distinct, they can receive the required colors and the intermediate observations can be chosen consistently. Regular languages are closed under intersection with endpoint conditions, removal of fixed endpoints, letterwise projection and complement. A regular support would therefore give a finite automaton recognizing words with product $s_0^{-1}$. Prefixes representing distinct group elements are distinguishable by appending a word taking just one of them to $s_0^{-1}$. Infinitely many such prefixes rule out a finite automaton.

Degree seven preserves this support up to relabeling. Degree five gives the full four-shift. The distinction concerns the language of the support, while the time group $\mathbb Z$ remains sofic.
