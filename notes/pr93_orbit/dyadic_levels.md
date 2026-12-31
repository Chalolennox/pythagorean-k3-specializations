# Dyadic levels of sextic primes on the odd orbit

**Proof given, independent human review pending.** AI-assisted with ChatGPT (GPT-6). The level theorem holds for every prime $p\ge5$. The census and isolated three-position progression are finite certificates through 10,000. Conclusions about eventual negativity are conditional.

Use [the odd branch](README.md) of $J:y^2=x^3-2x^2+2x$ with $P=(1,1)$, $t_n=1-x(nP)$, $F(t)=t^6-30t^4-24t^2-1$ and $F_n$ its primitive homogenization. Throughout, $n$ is odd.

## Local classification

Write $r_p=\operatorname{ord}(P\bmod p)=2^{s_p}u_p$ with $u_p$ odd. Let $H_p$ be the residues $a\bmod r_p$ represented by odd indices with $p\mid F_a$. For odd $r_p$ use both parities of representatives. On $H_p$ put $\epsilon_p(a)=1$ for an eligible prime and 0 otherwise. Eligibility is the test $(2t_a(1-t_a^2)/p)=1$ at a finite reduced point. At infinity monicity excludes a hit.

For $e=v_p(F_n)>0$ the arithmetic correction $C_n=W_n\widetilde W_n$ has local factor

$$
C_{p,n}=(-1)^{\epsilon_p(n)+\mathbf1_{p\equiv3\bmod4}\, e}.
$$

Off $H_p$ the factor is 1. This gives a pointwise decomposition

$$
C_n=\prod_{s\ge0}\ \prod_{s_p=s} C_{p,n}.
$$

Only divisors of the nonzero integer $F_n$ contribute at any fixed $n$. No interchange of infinite products and averages is used.

| Prime type | Eligible hit | Ineligible hit |
|---|---|---|
| $p\equiv1\bmod4$ | always $-1$ | always $+1$ |
| $p\equiv3\bmod4$ | $-1$ at positive even depth | $-1$ at odd depth |

In the second row all other cases give $+1$. Testing $p^j\mid F_n$ needs at most the index modulo $r_p p^{j-1}$. Indeed $[r_p]P$ is in the kernel of reduction and each multiplication by $p$ increases the formal depth by at least one. Thus higher valuations require only additional odd moduli. This bound allows exceptional lifts.

On odd indices levels 0 and 1 require only odd moduli. Level 2 may also use $n\bmod4$. For $s\ge3$ fix one class $n=4m\pm1$. The [dyadic permutation theorem](dyadic_corrections.md) says that the low $s-2$ bits of $D(n)/64$, with $D(n)=z(2nP)/2-n/5$, determine $n\bmod2^s$ bijectively on that class. Therefore the newest possible normalized bit at level $s$ has weight $2^{s-3}$. The odd part $u_p$ and any required odd valuation digits still matter.

## Half-period exclusion for every prime

**Theorem.** If $4\mid r_p$ then $H_p$ and $H_p+r_p/2$ are disjoint. In fact no two points of the reduced cyclic orbit differing by a nonzero point of order two can both be sextic hits.

**Proof.** Write $h(x)=x(x^2-2x+2)$ and $f(x)=F(1-x)$. The possible nonzero 2-torsion points have the form $(a,0)$ for $a=0,1\pm i$ whenever rational over the residue field. Since $\operatorname{Res}(f,h)=-2^7 3^3$, no hit at $p\ge5$ is such a point. Translation by $(a,0)$ changes the abscissa to

$$
x'=a+\frac{h'(a)}{x-a}.
$$

Let $F(U,V)=V^6 F(U/V)$ in this paragraph, $g_a(x)=F((1-a)(x-a)-h'(a),x-a)$, and $R(a)=\operatorname{Res}_x(f,g_a)$. A simultaneous hit forces $R(a)=0\bmod p$. The exact resultants satisfy

$$
\begin{aligned}
R(0)&=2^{17}\cdot7\cdot103\cdot519521^2,\\
R(1+i)R(1-i)&=2^{52}\cdot41^2\cdot97^2\cdot257\cdot96001\cdot280937621^2.
\end{aligned}
$$

The [verifier](../../code/verify/pr93_orbit/verify_dyadic_levels.py) computes the gcd of $f$ and $g_a$ over each of these eight candidate fields for the relevant $a$. Each gcd has degree at most two. Every rational common root fails at least one of the necessary square tests for $x$ and $h(x)$. The second is the curve equation. For the first, $x(nP)$ is a rational square by the 2-torsion square-class homomorphism and $x(P)=1$. Its reduction at any finite unit abscissa remains a square. This exhausts the exceptions. Translation by $[r_p/2]P$ proves the claim. $\square$

**Sharpness.** At a hit, the shift $r_p/2=2^{s_p-1}u_p$ toggles the highest index bit while preserving all lower bits and the residue modulo $u_p$. Multiplying the shift by any odd integer preserves this exclusion. For any prescribed finite odd modulus, one may therefore preserve that modulus as well. If the local correction ever equals $-1$, such a shift changes it to $+1$. This proves sharpness of the dyadic precision **for the individual nonconstant local factor** even if more odd digits are available. For $s_p\ge3$ it toggles exactly the newest normalized bit among those used, by the difference valuation law. It does not assert that multiplying different local signs preserves that dependence.

## Exhaustive census through 10,000

The [CSV](../data/pr93_dyadic_levels.csv) lists all hit residues for the 97 primes found by walking the entire cyclic orbit at each of the 1,227 primes from 5 through 10,000. A prime is counted once per column if at least one qualifying residue exists.

| $s$ | Sextic hit | Eligible hit | Nonconstant $C_{p,n}$ |
|---:|---:|---:|---:|
| 0 | 58 | 32 | 54 |
| 1 | 19 | 13 | 18 |
| 2 | 11 | 7 | 7 |
| 3 | 5 | 2 | 3 |
| 4 | 1 | 1 | 1 |
| 5 | 2 | 2 | 2 |
| 6 | 1 | 0 | 1 |
| Total | 97 | 57 | 86 |

For each inert hit in this finite census the verifier checks $F(t_{a+r_p})\ne F(t_a)\bmod p^2$. On the residue class $a+r_p k$ the parameter of $[r_p]P$ has formal depth one and the derivative of $F(1-x)$ along the curve is a unit there, as otherwise that difference would vanish. More explicitly, expansion in the formal parameter of $[k r_p]P$ gives a linear term with coefficient divisible by $p$ exactly once and higher terms divisible by $p^2$. Changing $k$ by $p^j$ changes the value to depth exactly $j+1$, since formal multiplication by $p$ raises depth exactly one at $p\ge5$ and the derivative stays a unit. Thus one of each $p$ lifts raises the depth. Conditional on a hit, depth $e\ge1$ has frequency $(p-1)/p^e$. Restricting to odd indices preserves this distribution by CRT. Both parities occur. This lifting conclusion is used only for the checked primes.

The nonconstant local corrections above level 2 are exactly

| Level | Eligible split factors | Inert factors, ineligible hits only |
|---:|---|---|
| 3 | 1229, 9749 | 1151 |
| 4 | 4021 | none |
| 5 | 7349, 7517 | none |
| 6 | none | 1823 |

## Two different top levels for finite products

Let $L$ be the lcm of $u_p$ over the 97 hit primes. Its exact value is printed in the [transcript](../data/pr93_orbit_replay.txt). Write $W^{\le}$ for the eligible sign and $C^{\le}$ for the correction restricted to the primes in the census.

* Under the shift $16L$ only 7349 and 7517 can change $W^{\le}$. Their change sets project to disjoint residues $\{5,11\}$ and $\{7,9\}$ modulo 16. Each has four change residues modulo its period. Thus the exact frequency of sign changes over odd indices is $8/3616+8/3808=58/13447$. This witnesses the fifth level in the product.
* For $C^{\le}$ use shifts $h_j=32L(\prod_{p\text{ in census}}p)^j$. At every level below 6 the factor is unchanged unless the initial valuation exceeds $j$, a set of density tending to zero by the finite lifting checks. At 1823 the two hit residues are 161 and 287 modulo 448, both ineligible. Translation by $h_j$ exchanges hit and non-hit on four residues among 224 odd residues. The hit endpoint has odd depth with conditional probability $1823/1824$. The limiting change frequency is therefore $(4/224)(1823/1824)=1823/102144$. The densities for each fixed shift exist by periodic approximation with the same vanishing depth error. This witnesses the sixth level in the correction.

The extra level is contributed by an ineligible inert prime. Its effect cancels against the corresponding inert factor in the control when recovering the original sign.

## Three successive bits on one fixed progression

Take $n=7438520765+4Lk$, $k\ge0$, and $d=D(n)/64\bmod8$. The odd residue information for every hit prime is fixed. The verifier checks all sixteen classes of $k\bmod16$ because the maximum dyadic modulus is 64. On the three positions $n,n+2,n+4$ the only possible sextic prime divisors in the entire census are respectively 1229, 4021 and 7349, at eligible residues 137, 1507 and 2421 modulo their respective periods. They are split primes, so valuation lifts are irrelevant. Their incidence bits are

$$
\boxed{\left(\mathbf1_{d\equiv0\bmod2},\quad
\mathbf1_{d\equiv0\bmod4},\quad\mathbf1_{d=4}\right).}
$$

To see the choice of progression, the three target index residues require $n\equiv60,86,44$ modulo $77,129,113$ respectively, and require $n\equiv1\bmod8$, $1\bmod16$, $17\bmod32$ for the three successive hits. The start also avoids all unwanted hits as checked in the replay. The normalized permutation law sends $1\bmod32$ to 0 and $17\bmod32$ to 4, giving the displayed tests.

| $d$ | Both $W^{\le}$ and $C^{\le}$ on the triple | Frequency among starts | Required remaining eligible sign if eventually negative |
|---|:---:|---:|:---:|
| 1, 3, 5, 7 | +++ | 1/2 | −−− |
| 2, 6 | −++ | 1/4 | +−− |
| 0 | −−+ | 1/8 | ++− |
| 4 | −−− | 1/8 | +++ |

These frequencies hold on every fixed nonempty open real phase interval by irrational rotation on each progression. For example, phases $(0.24,0.25)$ give $\widetilde W=+1$ at all three positions, using $0.294<\omega<0.297$ and the [negative arc radius below 0.103](../odd_negative_returns.md). There the same last column would be required of the remaining correction. This imposes four exact requirements on the primes above 10,000. The finite construction does not prove that the remaining signs violate any of them infinitely often.

## The exact ruler word and a single-position test

Index the starts by $n_k=7438520765+4Lk$ with $k\ge0$. Put $m_k=(n_k-1)/4$. The [ruler valuation law](dyadic_corrections.md) gives $v_2(D(n_k)/64)=v_2(m_k)$. Here $m_k=1859630191+Lk$ and both coefficients are $7\bmod8$. Consequently

$$
m_k\equiv-(k+1)\pmod8,\qquad
\min(3,v_2(m_k))=\min(3,v_2(k+1)).
$$

The cap is essential. The two unbounded valuations need not agree. Write $r=v_2(k+1)$ and let $B_k$ be the triple of known eligible signs through 10,000 at $n_k,n_k+2,n_k+4$. Its three minus indicators are exactly

$$
\boxed{(\mathbf1_{r\ge1},\ \mathbf1_{r\ge2},\ \mathbf1_{r=2}).}
$$

In particular 7349 enters at ruler height **exactly two** and leaves at height three or higher. The table in progression order is

| $k\bmod8$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Capped height | 0 | 1 | 0 | 2 | 0 | 1 | 0 | 3 |
| $B_k$ | +++ | −++ | +++ | −−− | +++ | −++ | +++ | −−+ |
| Required remaining eligible signs under eventual negativity | −−− | +−− | −−− | +++ | −−− | +−− | −−− | ++− |

The signs at each fixed column have least periods 2, 4 and 8 in $k$. The third column detects the difference between heights two and three, so this finite word has least period eight. The unbounded ruler sequence is aperiodic. Restricting the starts to a real arc preserves the relative frequencies, but may skip entries of the displayed cycle.

**Horizontal consequence.** Let $T_k$ denote the triple of eligible signs above 10,000. For every positive odd $M$, shifting $k$ by $4M$ preserves the first two signs of $B_k$ and flips the third exactly at $k\equiv3\bmod4$. At such starts, writing $i=n_k+4$, one obtains the unconditional identity

$$
W_i W_{i+16LM}=-T_{k,3}T_{k+4M,3},
$$

where column numbers start at one. Thus equality of the two remaining signs forces exactly one positive original root number. Eventual negativity requires the two remaining signs to differ on every sufficiently late such pair. As a further necessary block test, over eight successive starts the three column products of $T_k$ must be $(+,+,-)$, since the known columns have 4, 2 and 1 negative entries. The product test alone is weaker than the pointwise prescription.

Any prescribed finite set of additional primes with $s_p\le4$ can be removed from this pair test by taking $M$ divisible by their odd parts $u_p$. Then $r_p\mid16LM$ at each of them and its eligible sign agrees at the two indices. This applies to the eligible sign, which depends only on reduction. It does not simultaneously remove infinitely many primes or force the remaining signs to agree.
