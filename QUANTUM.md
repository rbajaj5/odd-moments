# Quantum NLP and the entropy of two pairings

A quantum encoding of the [six-symbol odd-moments example](SPECTRUM.md) gives an exact entropy interval. It also gives a way to vary a measurable word probability and the entropy rate independently. The calculations below concern a synthetic, grammar-directed encoding. The parse is supplied. No language model was trained.

**Main results.** With the twelve-site input law and the entire degree-five label process fixed, the [entropy-loss interval](QUANTUM.md#a-sharp-interval) for two singlet pairings has upper endpoint approximately 0.338929433 bits per site. The probability of a [thirteen-site measurement event](QUANTUM.md#a-measured-word) and the entropy loss can jointly attain every pair in a specific rectangle. That rectangle gives a [perfect-set result after adding one Cohen real](QUANTUM.md#algebraic-independence-in-a-cohen-extension).

The statements are proposed deductions for this model. The [audit guide](QUANTUM.md#audit-guide) lists the proof steps and finite checks separately.

## Two ways to connect four legs

Imagine two rank-one global shtukas with two elementary modifications each. For this example a plus sign raises the degree by one and a minus sign lowers it by one. Each object must end at its original degree because the final bundle is a Frobenius twist in the base direction. Use this necessary condition as a local rule. With the **same ordered signs** $+,-,-,+$, pairing positions $(1,2),(3,4)$ gives two balanced pairs. Pairing $(1,4),(2,3)$ gives totals $+2,-2$ and fails. The sum over all four positions is zero in both cases. This example tests a supplied degree rule. The two quantum states below encode the two possible groupings, before any signs are read.

To encode the pairing itself, use $0$ for plus and $1$ for minus. Assign a singlet to each pair and retain the original wire order.

$$
|s\rangle=\frac{|01\rangle-|10\rangle}{\sqrt2},\qquad
|A\rangle=|s\rangle_{12}|s\rangle_{34},\qquad
|B\rangle=|s\rangle_{14}|s\rangle_{23}.
$$

A swap of wires 2 and 4 changes one state to the other up to global phase. The relative minus sign in a singlet is a modeling choice. The degree constraint alone does not prescribe a phase. Each pair has opposite signs when read in the computational basis.

| Measurement outcome | Probability under A | Probability under B |
| --- | ---: | ---: |
| 0110 or 1001 | 1/2 | 0 |
| 0011 or 1100 | 0 | 1/2 |
| 0101 or 1010 | 1/2 | 1/2 |

The two states have absolute inner product $r=1/2$. Their pure-state projectors do not commute. As a coherence check, the expected product of the first two Pauli $X$ outcomes is $-1$ for A and $0$ for B. Removing the off-diagonal entries in the computational basis gives zero for both. A computational-basis measurement alone cannot detect that loss of coherence.

This is inspired by compositional quantum NLP, where syntax determines how a tensor network is assembled. The four wires are a semantic representation of a specified grouping. The construction supplies neither an English parser nor a test of whether an LLM has learned the definition of a shtuka.

## The class of processes

Keep the [four visible degree-five labels](ENTROPY.md#the-six-symbols) independent and uniform at all times. Labels 0 and 1 have two possible underlying symbols, indexed by a bit. Call these positions exposed. Labels 2 and 3 have one symbol each. At an exposed site encode bit 0 by A and bit 1 by B. At other sites use a fixed pure state. Keep the label in a separate orthogonal register. For each classical string take the tensor product of the site states, then average over strings. In symbols, if $i(x)$ denotes the label of symbol $x$ and $L_x$ its leg state, the sitewise encoding is

$$
x\longmapsto |i(x)\rangle\langle i(x)|\otimes |L_x\rangle\langle L_x|.
$$

Here $L_x$ denotes a unit vector. The code is a second step applied to the classical symbols. For nonorthogonal codewords there is no claim that degree seven can be read perfectly from the quantum register.

Fix the classical input law of every twelve consecutive sites as follows. Read labels $0,1,2,3$ as the directions $u,u^{-1},v,v^{-1}$ of a walk on the free group with two generators. Use the departure vertex at each step. Give each distinct exposed vertex an independent fair bit and reuse its bit on every exposure there in this window. We allow **all stationary classical extensions** of this law with the specified full label process, followed by the fixed encoding. Hence the twelve-site density matrices coincide as well.

Let $\rho_n$ be the encoded block state and $S$ the base-two von Neumann entropy. Discard the four leg qubits per site and keep the label register. The entropy loss in bits per site is

$$
F=\lim_{n\to\infty}\frac{S(\rho_n)-2n}{n}.
$$

Stationarity and subadditivity give the limit. Orthogonality of the labels makes the numerator exactly the average entropy of the leg state conditional on the label string. It is nonnegative. For these pure product codewords this conditional quantity is also a Holevo information. It need not equal the information extracted by a chosen measurement. We allow entanglement within a site through the singlets. We do not optimize over arbitrary entangled extensions across sites.

## A sharp interval

Put $h_2(x)=-x\log_2 x-(1-x)\log_2(1-x)$ with the usual endpoint convention. For either the singlet pair above or any two fixed pure states of absolute overlap $0\le r\le 1$, the exact attainable interval is $[0,M(r)]$. Set $C=211469/524288$ and $p=2C$. The upper endpoint is

$$
M(r)=C\sum_{k=1}^{\infty}p(1-p)^{k-1}
h_2\left(\frac{1+r^k}{2}\right).
$$

Every value has a mixing realization. Orthogonal codewords recover $M(0)=C$. Identical codewords give $M(1)=0$. For the two singlet pairings the verifier encloses $M(1/2)$ between **0.33892943290817749602** and **0.33892943290817749603** bits per site.

### Why the exponent is the cluster size

On the two-sided walk, link consecutive exposures at a common vertex whenever their gap is at most 11 steps. These links are determined by the labels. A cluster is a connected component of these links on exposure times. The prescribed law forces a single bit throughout a cluster, even when it stretches across many windows.

Conditional on any label block, a cluster of size $k$ wholly inside it has a mixture of two pure tensor powers of overlap $r^k$. If one has probability $t$, the two eigenvalues of the weighted Gram matrix have sum 1 and product $t(1-t)(1-r^{2k})$. These are the eigenvalues of the mixture up to zero eigenvalues. Its entropy is largest at $t=1/2$. The maximum is $g(k)=h_2((1+r^k)/2)$. This bound needs no assumption about the bits given a long label block. Subadditivity bounds the joint entropy by the sum over clusters. At either boundary at most eleven links can cross the cut, so truncating clusters changes the sum by a bounded amount.

### Counting clusters

Conditional on an exposed departure, let $u_j$ be the probability of no further exposure at that vertex during the next $j$ steps. Write $R_i$ for the ordinary tree return probability at step $i$. Conditioning on initial exposure does not change a return probability, by symmetry. At a return the next direction is independently exposed with probability $1/2$. Decomposition by the last exposed visit through step $j$ gives

$$
u_0=1,\qquad u_j=1-\sum_{i=1}^j(R_i/2)u_{j-i}.
$$

Compute $R_i$ by a radial walk moving from zero to one with certainty and otherwise inward with probability $1/4$. Then $u_{11}=211469/262144=p$. Cluster ends have intensity $p/2=C$ because half of all sites are exposed. By stationarity the same holds for starts, or count starts and ends in a block and bound the boundary discrepancy.

At a start the outgoing direction is uniform on the two exposed choices. Its status as a start depends only on past labels and its exposure flag. At the next same-vertex exposure within 11 steps, the new direction is again conditionally uniform on the exposed choices. The walk restarts from there. Thus the chance of stopping after each member is $p$, giving size distribution $p(1-p)^{k-1}$. Infinite forward chains have probability zero, as do infinite backward chains by stationarity and the same finite-chain counts. More explicitly, the probability of having at least $j$ predecessors along these links equals that of having at least $j$ successors. Sum the probabilities of a chain of $j$ links over the possible displacements of its other endpoint and translate each event by that displacement.

Let $\mathcal C_n$ be the clusters formed using just the labels in an $n$-site block. Summing the full cluster rewards over starts in the block gives exactly $nC$ times the mean reward by stationarity. Only clusters crossing one of the two cuts can alter the sum, with at most eleven crossing links per cut and $0\le g\le 1$. Hence

$$
\mathbb E\sum_{D\in\mathcal C_n}g(|D|)=nC\sum_{k\ge1}p(1-p)^{k-1}g(k)+O(1).
$$

This proves the upper bound without requiring independence between the clusters.

### Why every intermediate value occurs

Use the [recurrent walk in the original proof](SPECTRUM.md#a-recurrent-walk-with-the-same-local-laws). To recall the construction, complete right translation by each generator on the radius-five tree ball to a permutation of its 485 words. Use these permutations paired with $+1$ in a direct product with the integers, and use their inverses for the negative steps. For a nonempty reduced word of length at most ten, split it into two parts of length at most five. Acting on the inverse of the first part takes it to the second part, a distinct point. Odd words cannot return in the integer coordinate. Hence the tests for equality at gaps at most eleven are exactly the tree tests. The level coordinate is a simple symmetric walk and each level has finitely many states, so the expected number of visited vertices in $n$ steps is $O(\sqrt n)$.

Conditional on the labels of a finite interval, at each vertex start the first exposed visit with an independent fair bit. At later exposed visits to that vertex copy the last bit for gaps at most 11, flip it with probability $a$ at gap 12 and with probability $b$ at larger gaps. All flip choices are independent and $0\le a,b\le 1/2$. Write $F(a,b)$ for the resulting rate at fixed $r$.

Each transition preserves the fair law. Restricting a time interval removes a prefix and suffix of each visited chain. Its remaining first bit is still fair, and recentering the walk preserves coincidences. This proves consistency and stationarity. Every twelve-site law is unchanged. Two distant cylinder events are conditionally independent when their blocks have no common exposed vertex. Their conditional marginal probabilities depend only on the respective local labels, which are independent. For fixed block lengths the covariance is therefore bounded by the probability of a shared vertex, which is $O(n^{-1/2})$ at separation $n$ by the integer projection. The classical process is mixing, and sitewise encoding preserves mixing of local observables.

At $(a,b)=(0,0)$ one bit per distinct exposed vertex suffices. The entropy is bounded above by the entropy of these classical choices, which is sublinear. At $(1/2,1/2)$ every cluster has its own independent fair bit, attaining the upper bound.

For continuity, work separately on each finite block. Couple two versions by using the same first bits and common uniform draws at each transition. Given the labels, let $D$ be the mask of sites at which their bits differ. Given also $D$, their block density matrices are unitarily conjugate. At the marked positions interchange the two pure states by a unitary, choosing phases so their inner product is real. For the singlets the swap of wires 2 and 4 does this directly.

The entropy of a mixture lies between its average component entropy and that average plus the mixing entropy. Applied to the two decompositions by $D$, this bounds the absolute difference in block entropy by the conditional entropy of the mask. The mask is determined by the transition disagreements. At gap 12 their probability is $|a-a'|$ and above 12 it is $|b-b'|$. Let $\lambda$ denote the probability that a site is exposed and its previous exposure at the same vertex occurred exactly 12 steps earlier. A cluster start in the block is either a first exposure there or a transition with gap at least 12. The expected number of first exposures is $O(\sqrt n)$. Thus the expected numbers of gap-12 and larger-gap transitions divided by $n$ tend to $\lambda$ and $C-\lambda$, respectively. Dividing the mask entropy bound by $n$ gives

$$
|F(a,b)-F(a',b')|
\le \lambda h_2(|a-a'|)+(C-\lambda)h_2(|b-b'|).
$$

Continuity on the diagonal from $(0,0)$ to $(1/2,1/2)$ completes the interval proof. No linear scaling law for the intermediate rates is assumed.

## A measured word

Use the singlet pairing code, so $r=1/2$. Read all labels and measure all leg qubits in the computational basis. For an exposed site report A or B only when the observed string uniquely identifies it in the table above. A conclusive answer has probability $1/2$ for either state.

Consider the event with thirteen labels $0^6 1^6 0$ and conclusive reports $A^{12}B$. The walk goes six levels out, then retraces its path. The integer coordinate distinguishes the seven levels. Seven first bits must be zero. The five interior repeats have gaps $2,4,6,8,10$ and the final gap is 12. Only the final return needs a flip. Thus the measured event has probability

$$
m=4^{-13}2^{-7}a\,2^{-13}=2^{-46}a.
$$

The probability is extremely small. For an experiment one can condition on the thirteen labels in the preparation and read only the endpoints. Given both endpoint reports are conclusive, the probability of a change is $a$. The latter is a different, much easier measurement.

### A rectangle of attainable pairs

A gap-12 transition requires exposure at both ends and return to the same integer level after twelve steps. Each direction has independent sign and exposure under the uniform four-label law. Therefore

$$
\lambda\le \frac14\binom{12}{6}2^{-12}=\frac{231}{4096}<\frac1{16}.
$$

For **every** $a\in[0,1/2]$, compare $F(a,0)$ with $F(0,0)$ and $F(a,1/2)$ with $F(1/2,1/2)$. In each comparison only the gap-12 parameter changes. Since $h_2\le1$, the continuity estimate gives

$$
F(a,0)\le \lambda,\qquad
F(a,1/2)\ge M(1/2)-\lambda>1/4.
$$

The last strict inequality needs no rounded calculation. Since $g(k)\ge h_2(1/4)>4/5$ by $3^5<2^8$, use $M(1/2)>4C/5$. For fixed $a$, varying $b$ continuously now gives every loss between $1/16$ and $1/4$. Hence the pair of measured probability and quantum entropy loss ranges over a set containing the entire rectangle

$$
[0,2^{-47}]\times[1/16,1/4].
$$

In particular the same thirteen-site event probability can accompany different entropy rates in this two-parameter family. The one-parameter inversion from the classical example does not follow for this enlarged family.

### Algebraic independence in a Cohen extension

For every countable field $K$ of real numbers there is a nonempty perfect set of attainable pairs in this rectangle whose coordinates are jointly algebraically independent over $K$. In an extension by one Cohen real over $V$, the same conclusion holds with $K=\mathbb R^V$. In detail, for every $k\ge 1$ and every ordered tuple of $k$ distinct selected pairs $(m_i,f_i)$, every nonzero polynomial over $K$ in the $2k$ coordinates has nonzero value at $(m_1,f_1,\ldots,m_k,f_k)$.

Here is the argument. Start with a closed rational subrectangle of positive area inside the displayed rectangle. Use this fixed box as root. A condition is a finite full binary tree of nondegenerate closed rational boxes with all leaves at a common depth. Every box at depth $n$ has diameter at most $2^{-n}$. Children have disjoint closures inside their parent. For a given nonzero polynomial and separation level $l$, require nonvanishing on every ordered product of leaf boxes with pairwise distinct ancestors at level $l$. Extend to at least that level first. Choose one point per current leaf. The forbidden choices form a finite union of nowhere dense polynomial zero sets in the product of the leaf interiors because the selected leaves are distinct. Shrink neighborhoods of the chosen points and put two children in each so the nonvanishing persists. This is a dense requirement preserved by end extension. Every tuple of distinct limit points separates at some finite level.

For countable $K$ schedule all such requirements. For the ground-model claim, the finite rational trees under end extension are Cohen forcing. Each tree has countably infinitely many one-level extensions, so the conditions code finite sequences of naturals. Writing each entry as a string of ones terminated by a zero identifies these with a dense subset of binary strings. A generic tree meets every ground-model requirement. On a specified product of closed boxes nonvanishing has a positive rational lower bound in absolute value by compactness. The bound holds on rational tuples unchanged in the extension, hence on new tuples by continuity. The perfect limit set therefore works for all polynomials over the old reals, each having a finite coefficient list in the old model.

The rectangle proof holds in the extension as well, so every selected point has a mixing realization there. This is an existence statement about pairs. It does not assert a continuous choice of processes, probabilistic independence, or independence from ZFC. The rectangle makes it unnecessary to assume analyticity of the entropy rate. The interval itself needs no forcing.

## Audit guide

The main proof obligations are the geometric law at cluster starts, the finite-block coupling by a mask of bit differences, and the rectangle bound uniform in $a$. For the forcing statement, check that the rational lower bound survives for tuples of new branches.

Run the following from the repository root with Python 3.10 or newer and assertions enabled. No external packages or quantum processor are needed.

~~~sh
python3 verify_extensions.py
python3 verify_spectrum.py
python3 verify_quantum.py
~~~

The [alphabet checks](verify_extensions.py) and [classical interval checks](verify_spectrum.py) verify the finite data used from the classical construction. The [quantum verifier](verify_quantum.py) constructs both four-qubit states, checks basis discrimination and the Pauli observable, and compares an exposed-return recurrence with enumeration of all 4,194,304 eleven-step histories. It checks the numerical bounds in the rectangle proof and enumerates the seven initial bits and the final flip on the thirteen-site test path. For an exact endpoint enclosure at $r=1/2$ it uses

$$
1-h_2((1+x)/2)=\frac1{\ln 2}\sum_{j\ge1}\frac{x^{2j}}{2j(2j-1)},\qquad
\mathbb E r^{2jK_*}=\frac{p\,r^{2j}}{1-(1-p)r^{2j}},
$$

where $K_*$ is the geometric cluster size. After $N$ terms the numerator series has remainder at most $r^{2N+2}/(1-r^2)$. The identity $\ln 2=2\sum_{j\ge0}3^{-2j-1}/(2j+1)$ gives a second rational enclosure by a geometric tail. The reported decimals are rounded outwards. The finite calculations support the proofs. They do not verify the limiting or set-theoretic arguments.

The result is specific to this encoding and source class. It establishes no advantage over classical computation and makes no empirical claim about natural text. A useful follow-up would compare models on held-out regroupings of exactly the same signs, with a bag-of-signs baseline and a dephased control.

## Sources

- [Yun and Zhang, Shtukas and the Taylor expansion of L-functions, §5](https://math.mit.edu/~zyun/Taylor_Expansion_published.pdf) for elementary modifications and Frobenius compatibility.
- [Piedeleu, Kartsaklis, Coecke and Sadrzadeh, Open System Categorical Quantum Semantics in Natural Language Processing](https://arxiv.org/abs/1502.00831) for density matrices in compositional semantics.
- [Lorenz et al., QNLP in Practice](https://arxiv.org/abs/2102.12846) for syntax-sensitive circuit models and baselines.
- [Watrous, The Theory of Quantum Information, chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) for quantum entropy, subadditivity and mixture bounds.
- [Mycielski, Independent sets in topological algebras](https://doi.org/10.4064/fm-55-2-139-147), [Cohen, The Independence of the Continuum Hypothesis](https://doi.org/10.1073/pnas.50.6.1143) and [Fatalini and Schindler, introduction](https://arxiv.org/abs/2412.00616) for the perfect-set and forcing background.

The pairing model and the deductions about its entropy and measured event are proposed applications in this note. No priority claim is made.
