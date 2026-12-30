# Odd moments at larger scales

Keep the 19 weights in the [original example](README.md) fixed.

$$
W=\{1,\ldots,9\}\cup\{10,20,\ldots,100\}.
$$

At scale $t\ge 1$, the multisets $X,Y$ have lengths $4t,9t$ and each sums to $112t$. A **symbol** is the difference $c=x-y$ of their multiplicity vectors. Different pairs can give the same symbol. Write $A_t$ for the set of symbols and put

$$
D_j(c)=\sum_{v\in W} c(v)v^j,\qquad M_d(c)=(D_1,D_3,\ldots,D_d)
$$

for odd $d$. Throughout, $D_0=-5t$ and $D_1=0$. We may also restrict to $321\mid D_3$, as in the [level-3853 calculation](README.md#the-eisenstein-ideal-at-level-3853). The results below hold with or without that restriction.

**Theorem.** The map $M_7$ is injective on $A_t$ exactly for $t=1,2$. The least odd degree sufficient at every scale is **35**. Both failures of injectivity proved below persist if we also record the bit $b(c)=(c(2)+c(4))\bmod 2$.

The first assertion uses two small exhaustive searches at scale two. The proof of the uniform cutoff is independent of those searches.

## A collision at scale three

Consider the following signed vector on weights 1 through 10, extended by zero elsewhere.

$$
z=(4,-10,6,0,6,-9,-1,8,-5,1).
$$

Write $U,V$ for the multisets given by the positive and negative parts of $z$. Each has length 25 and sum 126. Direct substitution gives

$$
(D_0,D_1,D_3,D_5,D_7,D_9)(z)=(0,0,0,0,0,17\,418\,240).
$$

The length 25 is too large for the left side at scale three. To realize $z$ as a **difference of two symbols**, take

$$
\begin{aligned}
P&=(1,1,5,5,5,5,70,70,70,100), & Q&=(100,100,10,4),\\
A&=(1,3), & B&=(2,2).
\end{aligned}
$$

Use addition and subtraction of multiplicities. The deletions are possible since $A\subseteq U$ and $B\subseteq V$. Compare

$$
(X_1,Y_1)=(P+A,\ Q+V-B),\qquad
(X_2,Y_2)=(P+B,\ Q+U-A).
$$

Each pair has lengths 12 and 27, with sum 336 on each side. Subtracting their symbols cancels $P,Q,A,B$ and leaves $c_1-c_2=z$.

| Quantity | Common value |
| --- | ---: |
| $D_1$ | 0 |
| $D_3$ | $22{,}470=70\cdot321$ |
| $D_5$ | $-4{,}958{,}370{,}570$ |
| $D_7$ | $-75{,}293{,}746{,}960{,}530$ |
| $b$ | 1 |

Thus $D_9$ separates these two symbols. This calculation alone says nothing about injectivity of $M_9$ on the entire scale-three family.

**Padding.** The scale-one pair

$$
((6,8,8,90),\ (1,1,1,1,1,5,5,7,90))
$$

has $D_3=642=2\cdot321$. Add $t-3$ copies to both candidate pairs, left to left and right to right. Their difference stays $z$, so the collision persists at every $t\ge3$.

## Why the first failure is at three

For $t=1$ the [original enumeration](odd_moments.py) establishes the claim. For $t=2$, suppose two pairs agree under $M_7$. Cross-add to obtain $X+Y'$ and $X'+Y$, each of length 26 and sum 448. Let $d$ be the difference of their multiplicities. We must prove $d=0$.

### Cancel the weights above 10

For $j=1,3,5,7$ put

$$
H_j=\sum_{i=1}^{10} d(10i)i^j=-\sum_{v=1}^9 d(v)(v/10)^j.
$$

The second expression is a difference of two sums with at most 26 terms each in $[0,1]$, so $|H_j|\le26$. Now use

$$
\begin{aligned}
f_5(u)&=u(u^2-1)(u^2-4)=u^5-5u^3+4u,\\
f_7(u)&=f_5(u)(u^2-9)=u^7-14u^5+49u^3-36u.
\end{aligned}
$$

At integral arguments these are products of five and seven consecutive integers, hence multiples of $120$ and $5040$. On $[0,1]$ each has constant sign and absolute value at most 4 and 36 respectively. The low-weight expression for $H_j$ therefore gives

$$
\begin{aligned}
|H_5-5H_3+4H_1| &\le 104 < 120,\\
|H_7-14H_5+49H_3-36H_1| &\le 936 < 5040.
\end{aligned}
$$

Both combinations vanish. Thus $H_7-H_1=21(H_3-H_1)$. Since $6\mid i^3-i$ for each integer $i$, the left side is divisible by 126. Its absolute value is at most 52, so **all four $H_j$ are equal**.

Divide the weights above 10 by ten. On each side the resulting multiset $T$ has entries in $\{2,\ldots,10\}$ and sum at most $\lfloor448/10\rfloor=44$. The two multisets have matching triples

$$
\left(\sum_{i\in T}(i^j-i)\right)_{j=3,5,7}
$$

because $H_j-H_1=0$ and the omitted part $i=1$ contributes zero. The first search in [the verifier](verify_extensions.py) enumerates these multisets in sorted order, including the empty one. **All 29,292 triples are distinct.** The weights above 10 must therefore cancel.

### Finish on weights 1 through 10

Cancel identical entries on the two sides. If 26 entries remained on each, their sums could be at most 260, contradicting 448. Each sign of $d$ thus has mass at most 25. The second search gives precisely

$$
\{d\in\mathbb Z^{10}:D_0=D_1=D_3=D_5=D_7=0,\quad
\|d^+\|_1,\|d^-\|_1\le25\}=\{0,z,-z\}.
$$

For either nonzero choice, each remaining side has 25 entries of sum 126. The one canceled entry would need weight $448-126=322$, which is unavailable. Hence $d=0$.

**How the search is certified.** The search uses the following rows, with the first formula for $1\le k\le4$.

$$
B_k(v)=\binom{v+k-1}{2k-1},\qquad
B_5=1-B_1+B_2-2B_3+5B_4.
$$

The first four polynomials are odd with successive degrees $1,3,5,7$. The last adds the constant row. On weights 1 through 10, all five rows are nonnegative and row $k$ has its first nonzero entry at $v=k$. The verifier checks these properties. Assign $d(i)$ for $i=10,9,\ldots,1$, trying every integer allowed by the two remaining budgets. For row $\min(i,5)$ let $m$ be its maximum on the unassigned prefix, or zero if empty. With budgets $p,q$ left after the choice, that prefix can contribute only in $[-qm,pm]$. Prune if this interval cannot cancel the assigned sum. At $i\le5$ the prefix on the chosen row vanishes, forcing exact equality. All five rows are checked at each leaf.

**Variant at scale two.** Allowing every number with a single nonzero decimal digit up to 224 would also admit 200. Adding the part 20 to the first search yields 30,501 distinct triples from 30,501 multisets. The required weight 322 is still missing. The results below concern the fixed set $W$.

## Why 35 is sharp

Form the $19\times19$ matrix $F=(v^j)$ on columns $v\in W$ and rows $j=0,1,3,\ldots,35$. A nonzero linear combination of its rows corresponds to a polynomial with at most 19 terms. By Descartes' rule of signs it has at most 18 distinct positive roots. It cannot vanish on all of $W$, so $F$ is invertible. At a given scale $D_0$ is known. Appending it to $M_{35}$ recovers $c$.

For necessity, remove the final row of $F$. The remaining matrix has rank 18. Use rational elimination, clear denominators and divide by the common factor to obtain a primitive nonzero integer vector $w$ in its kernel. Then

$$
D_0(w)=D_1(w)=D_3(w)=\cdots=D_{33}(w)=0,\qquad D_{35}(w)\ne0.
$$

We must still realize the perturbation by actual pairs. Here is a strictly positive pair of multiplicity vectors $x_*,y_*$ at scale six. Put **one of each weight** on each side, then append the following entries.

| Side | Extra entries | Extra sum | Final length |
| --- | --- | ---: | ---: |
| Left | $1,7,9,30,30$ | 77 | 24 |
| Right | 28 copies of 1 and 7 copies of 7 | 77 | 54 |

The weights sum to 595, so both totals are $672=112\cdot6$. Their cubic difference is $52{,}644=164\cdot321$.

Let $N=2\max_v |w(v)|$. At scale $6N$ compare the two pairs of **multiplicity vectors**

$$
(Nx_*,Ny_*),\qquad (Nx_*+2w,Ny_*).
$$

All coordinates are nonnegative. The constant and linear rows preserve the lengths and sums. The cubic restriction holds and the even perturbation preserves the bit $b$. These symbols agree through degree 33 and differ at 35. Padding as above works at every larger scale.

This proves sharpness across scales without claiming that $6N$ is the first failure of degree 33. The verifier constructs both pairs with exact integers, keeping multiplicities compressed.

## Counting distinct images

Write $B_{d,t}=M_d(A_t)$ and $r=\min(17,(d-1)/2)$. For each fixed odd $d\ge1$,

$$
|A_t|=\Theta(t^{17}),\qquad |B_{d,t}|=\Theta(t^r),\qquad
\max_{a\in B_{d,t}} |A_t\cap M_d^{-1}(a)|=O(t^{17-r}).
$$

**Projection theorem.** The nonnegative real triples $(t,x,y)$ subject to the four length and sum equations form a fixed rational polyhedral cone. Map its integer points by either

$$
(t,x,y)\longmapsto(t,x-y),\qquad
(t,x,y)\longmapsto(t,M_d(x-y)).
$$

For the cubic restriction, adjoin an integral coordinate $q$ with $D_3=321q$. Add a sufficiently large integer multiple of $t$ to each target coordinate other than $t$ to put both real images in the nonnegative orthant. For example $9t$ suffices for each signed count and $9\cdot100^j t$ for $D_j$. These translations are reversible at fixed $t$.

Theorem 1.1 of [Danny Nguyen and Igor Pak, *Enumerating projections of integer points in unbounded polyhedra*](https://arxiv.org/abs/1612.08030) gives a short rational generating function for each set of **distinct** images. Keeping $t$ separates scales. Counting preimages instead would weight a symbol by every pair realizing it.

The two counts are eventually quasipolynomial in $t$. Indeed, the integer points of a rational polyhedral cone form a finitely generated monoid by Gordan's lemma, and so does each image. Only the zero element has degree $t=0$. The graded monoid algebra has one basis element per distinct image, so its Hilbert series has denominator a product of factors $1-s^k$ with $k>0$. Its coefficients are eventually polynomial on each residue class modulo a common period.

**Upper bounds.** The two constraints on $c$ leave 17 free coordinates. On the common kernel of the constant and linear rows the rank of $M_d$ is $r$, by the independence just proved. Each fiber lies in an affine space of dimension $17-r$. On a $k$-dimensional affine space, some $k$ coordinate projections jointly determine every point. Each coordinate is an integer of size $O(t)$, proving all upper bounds.

**Lower bounds.** Write $t=6a+s$ with $0\le s<6$. Combine $a$ copies of the positive pair with $s$ copies of the padding pair. Every coordinate is at least $a$. Write $e_v$ for the unit vector at weight $v$. For $v\in W\setminus\{1,2\}$ set

$$
u_v=e_v+(v-2)e_1-(v-1)e_2.
$$

These 17 independent integer directions preserve length and sum. Perturb the left vector by $\sum_v n_v(321u_v)$, with each integer $|n_v|\le\epsilon t$. A sufficiently small fixed $\epsilon>0$ keeps every coordinate nonnegative for all large $t$. The factor 321 preserves the cubic restriction. The resulting symbols are distinct, giving $\Omega(t^{17})$ choices. Restricting to $r$ directions with independent moment images gives $\Omega(t^r)$ images. This proves the estimates for all large scales.

See [Entropy of odd-moment observations](ENTROPY.md) for the two entropy consequences. Run `python3 verify_extensions.py` from the repository root for the finite checks.
