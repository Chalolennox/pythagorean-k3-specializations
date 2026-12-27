# Summing the correction by degree and the contribution from V

PR #93. AI-assisted with ChatGPT. Proof supplied, independent review pending. The extensions beyond the quadratic fit are specified choices. This note proves a growth theorem for an actual prime population of the boundary V. The parity of the original correction remains open.

## Conventions and first stages

Work on positive odd indices. Write $t=u/v=1-x(nP)$, $v>0$, $U=v-2u$, $V=-v-u$, and use the [sextic and original correction](README.md) $W=GC$, $G=-\operatorname{sgn}F$. For a cumulative sign A let $q_\pm(A)$ be its negative frequencies on the [canonical intervals](quadratic_model_interval_calibration.md), $S=q_++q_-$ and $D=q_+-q_-$. Use empirical frequencies at a common prefix N when necessary. Here the entire A is tested, with empty controlled prefix. In particular the positive fraction of $GA$ on the union of the equal-length intervals is $(1-D)/2+o(1)$.

Take $A_0=1$, $A_1=L=(-1)^{[3\mid n]}$ and $A_2=\widehat C=-\operatorname{sgn}(UV)$ from [boundary reciprocity](boundary_reciprocity.md). L is the exact forward linear character. The quadratic fit models the whole correction, so the multiplier from stage one to stage two is $L\widehat C$. For the overlap fraction $\rho=0.50076666547\ldots$ from the canonical calculation,
$$
(S_0,D_0)=(0,0),\quad (S_1,D_1)=(2/3,0),\quad
(S_2,D_2)=(1+\rho,\rho-1).
$$
These formulas alone do not specify a cubic in $r=(x-1)/(x+1)$. In particular preserving even polynomial symmetry in r excludes an odd cubic coefficient.

## A cubic reverse symbol

One possible extension adjoins the remaining simple zero $u=0$ of the original eligibility numerator after ignoring square factors and the already represented $v+u$. It introduces a new boundary at $x=1$. For $n>1$ set
$$
A_3=\left(\frac{F_n}{|\operatorname{odd}(uUV)|}\right)
=A_2\left(\frac{-1}{|\operatorname{odd}(u)|}\right).
$$
Here odd removes powers of two while retaining the sign. The equality uses $F_n\equiv-v^6\bmod u$ and coprimality. Define $A_3(1)=1$. This is cubic in the denominator forms. It is a model choice without an asserted improvement of the finite fit.

In fact $q_+(A_3)=q_-(A_3)=1/2$ on any fixed real intervals of positive length. Write $\epsilon=\pm1$ with $n\equiv\epsilon\bmod4$ and $j=v_2(n-\epsilon)\ge2$. In the formal parameter $z=z((n-\epsilon)P)$, $v_2(z)=j$ by the [dyadic coordinate law](dyadic_coordinates.md). Translation gives
$$
x(\epsilon P+Q)=1+2\epsilon z(Q)+z(Q)^2+O(z(Q)^3)
$$
with integral coefficients, by expansion of the addition law. Thus $v_2(t)=j+1$. Shifting n by $2^{j+1}$ preserves the stratum and changes z by a quantity of valuation $j+1$ by the formal law. The resulting change of t has valuation $j+2$ since the linear term dominates all higher differences. The signed odd unit of u mod 4 therefore toggles, since v is an odd square. A shift by $2^{j+2}$ preserves this unit. Each fixed stratum has equal frequencies of the two units even conditional on a real interval, by equidistribution on each residue class. The remaining strata have vanishing total density as j grows. Taking the absolute odd part inserts the real factor $\operatorname{sgn}u$, which can be held fixed along with $A_2$ by subdividing the real intervals. This proves $(S_3,D_3)=(1,0)$.

## A prime count that grows in density

Let $M_V(n)$ count the odd primes dividing V to odd valuation with $(-6/p)=-1$. These are precisely the negative factors of the reversed V symbol. For every fixed $\eta>0$,
$$
\Pr_{n\le N,\ n\ {\rm odd}}\left(M_V(n)\ge (1/2-\eta)\log\log N\right)\longrightarrow1.
$$
This also holds conditional on any fixed positive-measure real interval or any fixed odd progression, by restriction of a density-zero exception set.

**Prime-index witnesses.** For primes $l\ge5$ write $x(lP)=a/b$ in lowest terms, $Z_l=a^2-2b^2$. Both a and b are odd squares. At 3 the point reduces to $\pm P$ since the reduction order is three. Thus $Z_l\equiv-1\bmod24$. Whenever $x(lP)>\sqrt2$ the positive integer $Z_l$ has $(-6/Z_l)=-1$ by quadratic reciprocity. Choose one odd-valuation prime $p_l\mid Z_l$ with $(-6/p_l)=-1$.

Duplication gives
$$
x(2lP)=\frac{Z_l^2}{4ab(a^2-2ab+2b^2)}.
$$
At $p_l$ the denominator is a unit. Indeed $x^2=2$ and $x^2-2x+2=0$ together would give $x=2$ in odd characteristic, impossible. Hence $2lP$ reduces to $T=(0,0)$ and the reduction order of P is $4l$ or 4. Order 4 is impossible because $x(2P)=1/4$. Consequently the witnesses are distinct for different l and $p_l\ge l$ by Hasse (in fact $p_l>l$).

The prime indices in question have relative density $1/2$ among primes. In the normalized rotation coordinate the threshold $\sqrt2$ has phase distance $1/4$ because duplication there gives T, and x decreases on the positive sheet. Apply Vinogradov's equidistribution theorem for irrational multiples of primes to $\omega$. For a reference see Aled Walker, [The primes are not metric Poissonian](https://api.repository.cam.ac.uk/server/api/core/bitstreams/e1beec13-25bd-4130-81af-3c339a4d2508/content), introduction. Partial summation with the prime number theorem gives reciprocal sum $(1/2+o(1))\log\log X$ for these prime indices up to X.

**Propagation to V.** Write $n=2m\pm1$ with m odd, using the unique choice on each class modulo four. If $l\mid m$ and $p_l\nmid m$, then $p_l$ contributes to $M_V(n)$. To see this, $Q=2lP-T$ lies in the formal group at $p_l$ and has depth $v_{p_l}(Z_l)$. This follows from $x(R+T)=2/x(R)$ and the pole order two at infinity. Multiplication by the odd $m/l$, a $p_l$-unit, preserves the depth of Q and preserves T. Translation to $T\pm P$ gives abscissa 2 at the center and unit derivative since the ordinate there is $\pm2$. Therefore $v_{p_l}(V_n)=v_{p_l}(Z_l)$, an odd number.

**Counting.** On odd $m\le X$ count the selected $l\le X^{1/3}$ dividing m. The mean is the reciprocal sum plus $O(X^{-2/3})$. The variance is at most the reciprocal sum plus $O(X^{-1/3})$ since each pairwise divisibility probability differs from $1/(ll')$ by $O(1/X)$ for distinct odd primes. Chebyshev gives the desired lower bound up to $o(\log\log X)$ in probability. Exclusions $lp_l\mid m$ have bounded expected count by $\sum_l1/(lp_l)+O(X^{-2/3})=O(1)$. Markov's inequality completes the proof on both classes. This counts actual negative factors, without giving the parity of their number.

## Exact sum at each index

Choose a starting degree $d=2$ or 3. For each n let $M_d$ count the negative prime factors of $C_n A_d(n)$, after combining local signs at each prime. These factors come from the symmetric difference defining C on F, the reversed U and V symbols, and for $d=3$ the reversed u symbol. Their supports on F,U,V are disjoint, and u is coprime to V. Thus $M_d\ge M_V$ away from the initial exception. Set $M_d(1)=0$, consistent with $A_d(1)=C_1=1$. The following is a symmetric expansion by number of local factors in a product, with no ordering by size. Higher degrees here count interactions, not powers of the real coordinate r.

Define the polynomial
$$
P_n(z)=1+\sum_{j=1}^d (A_j-A_{j-1})z^j+
 A_d z^d\big[(1-2z)^{M_d}-1\big].
$$
For every n its full sum is exactly $P_n(1)=A_d(-1)^{M_d}=C_n$. At degree $d+k$, $k\ge1$, the new coefficient is $A_d(-2)^k\binom{M_d}{k}$. The coefficients themselves are not signs. Taking the sign after summing through degree $d+k$ at one gives
$$
A_{d+k}^{[d]}=A_d\,(-1)^{\min(k,M_d)}.
$$
Indeed $H_k(m)=\sum_{j\le k}(-2)^j\binom mj$ equals $(-1)^m$ when $m\le k$. For $m>k$ it has sign $(-1)^k$ by induction using $H_k(m)=H_k(m-1)-2H_{k-1}(m-1)$ and $H_0=1$.

Since $M_d$ grows in density, every fixed k agrees with $(-1)^k A_d$ on density one. This even holds for $k=k(N)\le(1/2-\eta)\log\log N$ with fixed $0<\eta<1/2$. Therefore the fixed-degree limiting statistics are

* Starting from the quadratic alone, $(S_{2+k},D_{2+k})=(1+(-1)^k\rho,(-1)^k(\rho-1))$.
* Starting from the cubic reverse symbol, $(S_{3+k},D_{3+k})=(1,0)$ for all $k\ge0$.

The cubic reverse symbol and the third-degree truncation from the quadratic are different choices. The two expansions have the same exact pointwise sum. Their fixed-degree signs differ on density one between consecutive stages after the chosen starting degree, so neither sequence of signs converges in density. Grouping the full reversed V symbol as a single factor would change the degree calculation.

## Consequence for infinite summation

The Cesàro and Abel averages over degree of either list of fixed-degree statistics give $(1,0)$. For example for $0<z<1$ the normalized geometric average of the post-start signs at an individual index is
$$
(1-z)\sum_{k\ge0}z^k A_{d+k}^{[d]}
=A_d\frac{1-z+2z(-z)^{M_d}}{1+z}.
$$
At fixed n it tends to C as $z\uparrow1$. Averaging over either real interval first at fixed z removes the $(-z)^{M_d}$ term by growth in density. The remaining average tends to zero as $z\uparrow1$. Hence the averaged-first procedure yields half negative frequency on each interval. Identifying this with the true arithmetic answer requires a separate limit-interchange argument. No such identification is claimed. The exact correction can be recovered at every finite index before averaging, while the high-degree behavior with the index growing remains essential.

[Exact finite checks](../../code/verify/pr93_orbit/verify_reciprocity_degree_sum.py) ran with Python 3. The checks cover 16 prime indices, witnesses 191 and 11777, 37 dyadic switches, the complete n=3 factor example and binomial and Abel identities through count 100. No full CI or independent review.