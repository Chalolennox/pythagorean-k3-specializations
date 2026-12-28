# Norm-one parity without listing primes and a restriction on rational formulas

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. These are pointwise results. They do not establish a fast rank algorithm or solve Problem H.

## Two different inputs

Use [both norm ranks](both_norm_ranks.md). Write $Q=nP$ or $nP+T$ on the driver $J$, $t=1-x(Q)=u/v$ reduced, $F=t^6-30t^4-24t^2-1$, and $N$ the part of $|v^6F|$ prime to 6. Set $K=\mathbb Q(\theta)$, $F(\theta)=0$, $\gamma(t)=2t(1-t^2)$ and $L=K(\sqrt{\gamma(\theta)})$. Write $\mathcal U(Q)$ for the norm-one units localized above the primes of $K$ dividing $u-v\theta$, $\mathcal U_*$ for the ordinary norm-one units, and $r=\operatorname{rank}\mathcal U(Q)$. Put $s=r-3$.

**If the group is given.** The quotient $\Lambda_Q=\mathcal U(Q)/\mathcal U_*$ is free abelian of rank s. Indeed, mapping a unit to its valuations at the allowed finite primes has kernel exactly $\mathcal U_*$ and image a subgroup of a free abelian group. Thus
$$
\#(\Lambda_Q/3\Lambda_Q)=3^s,\qquad
\det(-I\mid\Lambda_Q/3\Lambda_Q)=(-1)^s\in\mathbb F_3.
$$
The minus map is induced by the nontrivial automorphism of $L/K$, which acts by inversion on norm-one elements. Equivalently, if given an abelian presentation of the full group with m generators and relation matrix A, use $s=m-\operatorname{rank}_{\mathbb F_3}A-3$. The field has a real embedding, so no nontrivial cube roots of unity occur. This needs a presentation of the actual group. A selection of known units need not suffice. [Magma's S-unit documentation](https://docs.magma-maths.org/v2.30-1/GlobalFields/NumberFieldsAndOrders/ideal.html) describes the input in terms of prime ideals or the support of an ideal.

**If only Q is given.** There is a single congruence over the whole modulus:
$$
D=2uv(v^2-u^2),\qquad
C(Q)=\#\{z\bmod N:z^3-Dz\equiv0\pmod N\}.
$$
Then
$$
\boxed{C(Q)=3^{r-3}=\#(\Lambda_Q/3\Lambda_Q),\qquad
W(E_t)=f(Q)(-1)^{(C(Q)-1)/2}.}
$$
Here $f(nP)=1$ and $f(nP+T)=(-1)^{n+[n\equiv\pm2\bmod9]}$. The count equality needs no choice of generators or canonical identification between the two sets.

**Proof.** At each $p\mid N$, D is a unit since the homogeneous sextic is a unit at $v=0,u=0$ and has value $-54v^6$ at $u=\pm v$ (all statements modulo p for primitive coordinates). Also $D=v^4\gamma(t)$. Zero is a simple root of the cubic modulo p. There are two more precisely when $(D/p)=1$. Both are simple since the derivative there is $2D$. Hensel lifting gives exactly the same count at every positive exponent. CRT therefore gives $3^{\#\mathcal A}$ where $\mathcal A$ is the set of distinct eligible primes. The rank formula in the linked note proves the equality. The empty modulus case uses $C=1$. Finally $3^s\equiv(-1)^s\bmod4$, proving the sign formula. For the first branch the older $K(\sqrt{-6\theta})$ gives the same rank too.

The proof uses local decomposition. The following evaluation does not. Since N is odd, the nonzero solutions pair under negation, with one representative in $[1,(N-1)/2]$. Count hits there modulo two, maintaining the cubic and its first and second forward differences modulo N. Start at $(0,1-D,6)$, update the first by the second, the second by the third and the third by 6, in that order. No roots need to be stored. This costs $\lfloor N/2\rfloor$ iterations and a constant number of residues, exponential in the bit length.

[Direct C++17 check](../../code/verify/pr93_orbit/count_norm_cubic.cpp) compiled with g++ -std=c++17 -O3 -Wall -Wextra. It uses only the six rational parameters below, with signed 64-bit arithmetic sized for those inputs. It reads no factor table.

| Q | t | N | C | r | W |
|---|---:|---:|---:|---:|---:|
| P | 0 | 1 | 1 | 3 | + |
| P+T | −1 | 1 | 1 | 3 | − |
| 2P | 3/4 | 97543 | 3 | 4 | − |
| 2P+T | −7 | 823 | 3 | 4 | + |
| 3P | −40/9 | 2377273841 | 3 | 4 | − |
| 3P+T | 31/49 | 3933969841 | 1 | 3 | − |

The six counts passed in about 4.3 seconds on the test host. Signs use the local prefactor above. At 4P the direct scan would already take 320862181411886319 iterations. No larger scan was run.

## A restriction on constructing the units

**Theorem.** If $g\in L(J)^\times$ is nonconstant, only finitely many distinct $Q\in J(\mathbb Q)$ with finite $t=1-x(Q)$ have $g(Q)\in\mathcal U(Q)$. The same holds with the original $L_6=K(\sqrt{-6\theta})$ in place of L. This concerns a fixed rational formula for elements of the unit group, not an arbitrary algorithm for the sign.

**The fiber.** At $t=\theta$ the driver has $y^2=c=(1-\theta)(1+\theta^2)$. This is a single closed point over L. Indeed
$$
N_{K/\mathbb Q}(c)=-3456,\quad
N_{K/\mathbb Q}(\gamma(\theta))=-186624,\quad
N_{K/\mathbb Q}(-6\theta)=-46656.
$$
These follow by evaluating the monic F at $1,-1,0,i,-i$. The first norm is negative, and the two ratios are $1/54$ and $2/27$, neither a rational square. Therefore neither c nor c divided by the relevant radicand is a square in K. This establishes c stays nonsquare in each quadratic extension. In particular the closed point above $\theta$ is fixed by the involution $\sigma$ over K.

**Valuation argument.** Infinitely many such specializations would imply $g\sigma(g)=1$ identically because Q is rational and a nonzero rational function on a curve has finitely many zeros. At the fixed closed point the two orders agree and sum to zero, hence both vanish. In the affine ring $L[t,y]/(y^2-(1-t)(1+t^2))$, represent g as $A/B$ with A and B nonzero modulo $t-\theta$ by localizing at this point. Outside finitely many primes of L, A and B have integral coefficients and both remain units on that fiber: invert them in the finite field extension $L[y]/(y^2-c)$ and clear the finitely many denominators in the inverse identities.

At any allowed prime outside this fixed exceptional set, $v$ is a unit since $u,v$ are coprime and $\theta$ is integral. Thus $t\equiv\theta$ there, y is integral by the curve equation, and both A and B evaluate to units. Hence $g(Q)$ has valuation zero even at those allowed primes. At all other nonexceptional finite primes it is a unit by hypothesis. All the values in question are therefore S-units for **one fixed finite S**, enlarged by the archimedean places.

By Siegel's theorem for a nonconstant function on a genus-one curve over the number field L, only finitely many such Q can exist. See Silverman, [The Arithmetic of Elliptic Curves](https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf), second edition, Corollary IX.3.2.2. This establishes the theorem.

In particular no fixed finite list of nonconstant rational formulas produces even one admissible unit per index on an infinite subsequence. Constants have fixed support and cannot see new primes. The argument does not exclude varying formulas, a larger covering curve, or a direct shortcut for $C(Q)\bmod4$.
