# How much of negative transfer is paired by reflection?

PR #93. AI-assisted with ChatGPT. Proof and interval computation supplied, independent review pending. We order reduced rationals $t=u/v$, $v>0$, by $H(t)=\max(|u|,v)$, omitting $t=\pm1$. These are height densities, not orbit frequencies. There is no claim of absolute sign equidistribution.

## The orientation question

Let W and V be the original and octic companion root numbers and $R=WV$. On $R=-1$ the orientations are $(+,-)$ and $(-,+)$. In the [joint counting charts](joint_square_counts.md) these are the original-square and companion-square cases respectively. The normalized counts $A/3^{26}$ and $A_c/3^{39}$ are then both squares in the first case and both three times squares in the second, whenever the divisions are integral. On the unrestricted circle use actual signs, including the small-place factors. Raw cubic counts alone need not represent those signs everywhere.

With $L(t)=W(t)W(-t)$ define
$$
\mathcal B=\{t:R(t)=R(-t)=-1,\ L(t)=-1\}.
$$
Reflection is a fixed-point-free height-preserving involution on this set and exchanges the orientations. Thus on this set **the two numbers agree at every height cutoff**. In particular, this applies to the negative-transfer squarefree family of the joint counting note when both orientations of each parameter are included. It also applies if one imposes any additional reflection-invariant filter, such as requiring the normalizations to be integral at both parameters.

On the full circle the density of $\mathcal B$ relative to $R=-1$ lies in
$$
\boxed{0.353918<\Pr(\mathcal B\mid R=-1)<0.353920.}
$$
Thus each orientation has relative lower density greater than 0.176959 there. This is the fraction accounted for by one explicit involution. The rest may also balance. For the finite counts $N_{+-}(H),N_{-+}(H)$ we have exactly
$$
N_{+-}(H)-N_{-+}(H)
=\frac12\sum_{H(t)\le H}(W(t)-V(t))
=\sum_{\substack{H(t)\le H,\ R(t)=-1\\t\notin\mathcal B}}W(t).
$$
Consequently equality of the limiting fractions is equivalent to this last sum being $o(H^2)$, since [negative transfer has positive density](../full_circle_nodal_transfer_density.md). The density of R alone does not determine this difference.

## A sharper result on the earlier counting chart

Take the two signs of $t=u/v$, $0<u/v<1/2$, $(u,v)\equiv(3,8)\bmod48$. Exclude the two exceptional residues $\pm719407763\bmod P$ where $P=767397887$. Allow **all** sextic multiplicities. As in [joint counts](joint_square_counts.md), $R(t)=R(-t)=-1$, both original prefactors are 1, and $N=|F(u,v)|\equiv7\bmod8$ with $3\nmid N$. Here
$$
F(u,v)=u^6-30u^4v^2-24u^2v^4-v^6.
$$
For each $p\equiv3\bmod4$, $p\ge7$, let $r_p$ count the roots of $F(t,1)$ modulo p. Define
$$
Z=\prod_{\substack{p\ge7,\ p\equiv3\bmod4\\p\ne P}}
\left(1-\frac{2r_p}{(p+1)^2}\right).
$$
On this chart $L=-T$, where T is minus one to the number of such primes of positive even valuation. The two excluded residues are all the roots at P. The mean of T is Z by the argument below. The fraction paired is $(1+Z)/2$, greater than 95.83 percent. Hence **each orientation has lower and upper limiting fractions bounded by**
$$
\boxed{0.4791<\liminf f(H)\le\limsup f(H)<0.5209.}
$$
This does not assume the individual limits exist. The same holds after requiring the two normalized counts to be integral, by the density-one argument below. For $t=\pm195/824$ the modulus is $7\cdot19^2\cdot709\cdot425936915557$. Both original signs are positive. Reflection does not exchange the orientations at this pair.

## Mean of the square-divisor correction

Use the [balanced reflection decomposition and its tail proof](../full_circle_balanced_reflection.md). At a primitive local pair each finite projective class has probability $1/(p+1)$. All rational roots at the relevant primes are simple: the discriminant is $2^6 3^{18}23^2$, and modulo 23 the only rational roots are the simple roots $\pm5$. For $j\ge1$ a specified root contributes
$$
\Pr(v_p(F)=j,\ \text{specified root})=\frac{1-1/p}{(p+1)p^{j-1}}.
$$
The sum over positive even j is $1/(p+1)^2$. At a fixed finite cutoff the local factors are independent by CRT and primitive lattice counting. To pass to Z use the large-prime square-divisor tail for binary sextics as in the linked proof, also [Helfgott, Proposition 4.31](https://arxiv.org/pdf/math/0309109#page=43). For primes between Y and the square root of the height the elementary bound is $O(H^2/Y+H^{3/2})$ by counting at most six residue classes modulo $p^2$ per denominator. The tail beyond $\sqrt H$ is $o(H^2)$. This controls the actual values, not just a formal Euler product.

## Full-circle calculation

Use triples of signs giving the local contributions to $(R(t),R(-t),L(t))$. Take the following independent rows with their indicated weights. The tables at 2 and 3 follow from [balanced reflection](../full_circle_balanced_reflection.md) and [the complete transfer tables](../full_circle_nodal_transfer_density.md).

| Place | Triple and weight |
|---|---|
| 2 | $++-:11/36,\ -- -:7/36,\ +-+:1/12,\ -++:1/12,\ --+:1/6,\ +++:1/6$ |
| 3 | $+++:2/3,\ +-+:1/12,\ -++:1/12,\ -- -:1/8,\ ++-:1/24$ |
| Real | $+++:h,\ ++-:1-h-2g,\ +- -:g,\ -+-:g$ |
| P | $+++:1-2e-2b_1,\ ++-:2(e-b_2),\ -++:b_1,\ +-+:b_1,\ -+-:b_2,\ +- -:b_2$ |

Here $g=(2+1/\alpha-\beta)/4$ is the height mass of $d(t)<0$, with $\alpha,\beta$ the real octic zeros in the transfer note. These arcs and their reflections are disjoint and have negative sextic. Also $h=1/(2r)$, where r is the positive sextic zero, is the height mass of positive sextic by the density $dt/(4\max(1,t^2))$. The third sign of the real triple is the signed sextic sign.

At P put $e=1/(P+1)^2$, $o=Pe$. There are exactly two simple sextic roots, the opposite exceptional residues. On the disc of one root just the first transfer can change, on the other just the second. The two relevant masses per disc are
$$
 b_1=\frac{P-1}{P(P+1)},\qquad b_2=o+e/2-b_1.
$$
To see this, on the exceptional side $C_P=-1$ has mass $o+e/2$ by the [exceptional local law](../full_circle_nodal_transfer.md), with masses relative to the whole projective chart. At odd sextic depth one, d has depth one and $C_P=-1$. This event has mass $b_1$. At odd sextic depth at least three, d has depth two with square unit and $C_P=+1$. Indeed, lift the root $719407763$ of $F(t,1)$ modulo $P^3$. At that lift $d/P^2\equiv389940442\bmod P$ is a nonzero square, as checked below. The derivative of d is a unit. This proves both depth assertions and leaves exactly $b_2$ of the negative correction in positive even sextic depth. These depths matter because the P factor of T is negative precisely at positive even **sextic** depth.

Multiply independently chosen triples coordinatewise, writing $(a,b,c)$ for the result before the other inert primes. Then
$$
\Pr(\mathcal B)=\mathbb E\left[{\bf1}_{a=b=-1}\frac{1-c Z}{2}\right],\qquad
\Pr(R=-1)=\mathbb E[{\bf1}_{a=-1}].
$$
Independence follows by first using finitely many bounded local precisions and then the square-divisor tail above. The ratio gives the stated conditional fraction. In particular the unconditional mass of $\mathcal B$ lies between 0.16595 and 0.16597.

## Why the fixed normalizations are available almost everywhere

For any fixed k, outside a set of height density zero there are at least k eligible primes of each type $1,3\bmod4$ and k transfer pole primes. Here eligibility refers only to $p\ge5$ and transfer poles exclude P. The same holds simultaneously for both reflections. This statement does not require a conjecture about the parity of the number of primes.

Take the negative real root $\theta$ of the sextic and $\gamma=2\theta(1-\theta^2)>0$. Use a finite Galois closure containing $\theta,\sqrt\gamma,i$. Both the identity and complex conjugation fix the first two generators. By [Chebotarev's theorem](https://live.ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec28.pdf), the two conjugacy classes each give a positive-density set of primes. At each such prime choose a place with the specified Frobenius representative. Reduction supplies a rational root with square eligibility value, after excluding finitely many bad primes. The identity gives split primes modulo 4 and conjugation gives inert primes. The primitive-pair probability of hitting one specified root is $1/(p+1)$. These probabilities have divergent sum on either prime set. For transfer primes take $q\equiv3\bmod4$ with $v_q(t-1)=1$, of probability $(q-1)/(q(q+1))$. The transfer seed has a pole of order three at both signs. The same divergence holds here.

In each case partition the prime set into k sets with divergent sums. In a finite truncation the misses in each set have probability the product of the complementary probabilities, tending to zero. Taking the height limit first and using a finite union bound proves the assertion. Thus requiring $a\ge26,\ \tau\ge13$ on the earlier chart changes no limiting fractions. It does not specify the same 39 primes at every point.

**A stronger consequence for the [reciprocity operator](reciprocity_rotation.md).** For every fixed k, a surjective pair of readings to a $2k$-dimensional quotient can be chosen at almost every rational parameter, using variable primes. First cover all but an arbitrarily small upper density by finite lists of eligible prime choices, k of each type. For each possible selection prescribe the $k$ rows of both symbol matrices to be the same invertible sign matrix over $\mathbb F_3$. For example take entries $+1$ on and above the diagonal and $-1$ below, of determinant $2^{k-1}$ by successive row subtraction. Each prescribed row amounts to nonempty residue conditions on $q\bmod4\prod p$ by CRT, including $q\equiv3\bmod4$. Dirichlet's theorem in arithmetic progressions gives a divergent sum of reciprocal primes for each row. Apply the pole argument to these finitely many lists, avoiding the primes used for the columns. This gives the two invertible minors with arbitrarily small exceptional upper density. The unmeasured kernel may still have either parity.

## Verification

The [interval verifier](../../code/verify/pr93_orbit/verify_reflection_orientation.py) uses the repository's joint local tables, checks real brackets and the P lift, and computes $r_p$ by a polynomial gcd for $p<100000$. At 23 it counts only rational roots. The product is rounded outward using integers. For the tail use $r_p\le6$, $p+1=4j$ and $\sum_{j>Y/4}12/(4j)^2\le3/Y$ at $Y=100000$. The density expressions are multi-affine in $g,h,Z$ before division, so the quotient with positive denominator is bounded by its corner values. The bounds and the non-flipping example passed under Python with SymPy and assertions. No full CI or independent global sign engine was run.
