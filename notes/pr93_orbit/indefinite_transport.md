# Indefinite continuation with whole actions on the rational circle

PR #93. AI-assisted with ChatGPT. Proof and [finite verifier](../../code/verify/pr93_orbit/verify_indefinite_transport.py) supplied, independent review pending.

## Scope

Continue the [three previous points](root_parameter_transport.md)
$$
-7/6,\quad 240/329,\quad 20167/27630
$$
by $13029/38026$ and an infinite, recursively searchable sequence of distinct rational parameters tending to zero. At **every** step the original and companion have positive sign and their entire cubic spaces admit compatible field actions. From the new point onward the dimensions of the original and of the extra companion component can each be made to increase by at least one over $\mathbb F_9$ per step.

The construction allows reflection and a growing determinant. The absolute numerator-denominator pairs satisfy an integral second-order recurrence with a variable coefficient on the older pair. On an infinite subsequence there is no further reflection switch, and all earlier eligible axes and companion transfer axes of that subsequence persist at their actual primes. We do not prove indefinite separate actions with determinant fixed at 3743. A different result for that determinant is given below.

Write $F(u,v)=u^6-30u^4v^2-24u^2v^4-v^6$, $D(u,v)=2uv(v^2-u^2)$. Use the [joint count](joint_square_counts.md) with $X$ the original cubic space and $Z=X\oplus B_T$, where $T$ consists of the primes $q\equiv3\bmod4$ at which the twist multiplier $d$ has odd valuation. Use $a=\dim_{\mathbb F_3}X$ and $h=|T|$. We stay in charts where $W=(-1)^a$ and $V=(-1)^{a+h}$. All coordinate assertions concern these auxiliary spaces.

## The next point

Let $a_2=(20167,27630)$ and $a_3=(13029,38026)$, using subscripts for the parameter pairs. They have ordinary column determinant $406879072=108704\cdot3743$. The new point was found by finite search. The verifier certifies the factorization
$$
|F(a_3)|=19\cdot23\cdot197\cdot275159\cdot539798498779742369.
$$
The eligible primes are all except 23. The old 19 and 197 axes transfer by the previous scaling rule. The additional two give one more field line. The new transfer primes are
$$
3,7,467,3571,10211,69239,277547,781999.
$$
Thus $X\simeq\mathbb F_9^2$ and $Z\simeq\mathbb F_9^6$. The previous four transfer axes can be identified with any four of these eight, transporting the old action and extending it on the remaining four. This first transfer-axis identification uses choices.

## An induction with no terminal step

Let $a_j=(u_j,v_j)$ denote a **positive magnitude** pair and write $s_j=u_j/v_j$. The actual parameter is $\sigma_j s_j$, with $\sigma_j\in\{1,-1\}$ selected below. Start at $\sigma_3=1$. At each step impose finitely many congruences on the next magnitude pair.

**Base conditions.** Retain $a_3$ modulo $144$ and modulo $P=767397887$. At either orientation $3\mid u$, $3\nmid v$, $u$ is odd and $v\equiv2\bmod4$. Thus $F$ is prime to 6 and $F\equiv1\bmod8$. The projective dyadic class $v/(\pm u)$ is 2 or 6 modulo 8. Both orientations avoid the exceptional class at $P$ since $F(a_3)\equiv505032122\bmod P$. For $0<s<1/2$ the twist is positive at both signs, so the same local calculation as the second chart in [joint square counts](joint_square_counts.md) gives original prefactor $+1$ and $R=WV=+1$ at both orientations. Also $(-1)^h=+1$ by the signed odd unit of $d$ modulo 4. The local calculation only needs these stated conditions.

**Preserve the past.** Choose an integer modulus $L_j$ and impose $a_{j+1}\equiv a_j\bmod L_j$. Include the base moduli, the entire preceding stage's congruence modulus, $p^2$ for every $p\mid F(a_j)$, and
$$
2\det(a_i,a_j)\quad(2\le i<j).
$$
At each transfer prime for either sign of $s_j$, include a high enough power to fix the valuation of $d$ at that orientation. This is effective by taking an exponent larger than the valuations of the nonzero homogeneous numerator and denominator at the current pair. No prime square is forced in $F$ by these requirements, since $F(a_j)$ is squarefree. Previously imposed congruences remain consistent.

**Guarantee new directions.** There are infinitely many primes $p\equiv3\bmod4$ admitting simple roots of $F(T,1)$. Given any finite excluded list including $2,3,23,P$, take a large positive integer $b$ divisible by all of them. Then $-F(1,b)>0$ is 3 modulo 4 and coprime to all listed primes. A divisor $p\equiv3\bmod4$ yields the root $1/b\bmod p$. It is simple since the discriminant has prime support $2,3,23$. Neither $0$ nor $\pm1$ is such a root. Its negative has the opposite eligibility because $D$ changes sign and $-1$ is a nonsquare. At a fresh prime prescribe $v=1\bmod p^2$ and a lift of the desired root $u\bmod p$ avoiding the unique lift of depth at least two.

Use only fresh primes outside $L_j$ and all preceding choices. Prescribe at least $a+2$ such primes eligible on the positive orientation and another $a+2$ eligible on the negative orientation, where $a$ is the actual preceding dimension. To grow the transfer space take $h+2$ other fresh primes $q>3$, $q\equiv3\bmod4$, prescribing $(u,v)=(1+q,1)\bmod q^2$. The sextic is a unit there as $F(1,1)=-54$. At both orientations $A$ has valuation one, $B$ is a unit and $144-6B/A$ has valuation $-1$. Thus $d$ has valuation $-3$ and these axes occur at both signs. Additional reserve primes for the transport below may also be imposed before the sieve.

**Choose the next magnitude and orientation.** The Chinese remainder theorem combines all requirements. At primes in the combined modulus they have been checked for absence of a fixed square. At every other prime the class can be further restricted to $(1,0)$ modulo that prime. The sextic is separable of degree six. Apply [Greaves's sieve in the congruence and region form, Lemma 6.2](https://arxiv.org/pdf/1810.04018#page=13) in a disk of slopes $s_j/4<s<s_j/2$. There are arbitrarily large squarefree hits with $v>v_j$. Squarefreeness implies primitivity. The modulus is fixed before each application, so no uniform estimate for growing moduli is needed. For a deterministic search one can choose fresh primes in increasing order, the least permitted lifts, and then enumerate pairs by increasing denominator until the conditions hold.

At this magnitude $F<0$, so $N=|F|\equiv7\bmod8$. Each prime $1\bmod4$ gives equal eligibility at the two orientations and each prime $3\bmod4$ gives opposite eligibility. Since $N$ is squarefree, the latter primes are odd in number. Hence exactly one orientation has even dimension. Take it. Then $a$ and $h$ are both even and the two signs are positive. The prescribed growth holds whichever orientation succeeds. This completes the induction. The search can be extremely large.

## What happens to the old vectors?

An orientation change can destroy a specific local axis. For example $s_3$ gives the eligible root 2 at 19, while $-s_3$ makes that prime ineligible. One can keep coherent ternary coordinates at every step as follows.

* For an eligible prime $1\bmod4$, keep the same prime. Orient the two signs using a fixed square root of $-1$ modulo that prime to identify the two local root lines. Use the inverse identification on switching back. At a fixed orientation use the usual denominator-square scaling.
* For each newly used prime $p\equiv3\bmod4$ not already assigned to a pair, prescribe a fresh reserve prime $q\equiv3\bmod4$ eligible on the other orientation at the next sieve step. Keep the two root conditions at every subsequent magnitude. Exactly one member of the pair is eligible at each sign. Identify the two ternary lines using chosen nonzero local roots, normalized by the square of the denominator, and reverse the identification when switching back. No prime is assigned twice. At $a_3$ one may already use 19 paired with 23, and reserve 47 at the next step for 275159 by prescribing $(38,1)\bmod47^2$. Indeed 38 gives a depth-one ineligible root, and 47 is absent from the initial required moduli. A fresh prime works equally well.
* For the companion keep coincident transfer coordinates and inject any others into unused new transfer coordinates in prime order. The growth bound ensures sufficient space.

Thus there are split injections on the original and the transfer part separately, compatible with the companion inclusion and projection. On each image transport the preceding action and on each even-dimensional complement rotate pairs. Their composites are field-linear. This is a choice of horizontal maps, not a canonical map of elliptic curves.

There is also a stronger same-prime statement on an infinite subsequence. At least one orientation occurs infinitely often. On that subsequence all prior sextic and transfer coordinates from the same orientation persist at their own primes. One may use direct same-prime injections there, and choose whole field actions recursively along that subsequence. These choices need not agree with all intervening maps. This argument does not specify which orientation recurs infinitely often.

## Integral recurrence and the determinant

For $j\ge3$, put $\Delta_j=\det(a_{j-1},a_j)>0$. The congruence modulo $2\Delta_j$ gives
$$
a_{j+1}=k_j a_j-\ell_j a_{j-1},\qquad
k_j=\frac{\det(a_{j-1},a_{j+1})}{\Delta_j},\qquad
\ell_j=\frac{\Delta_{j+1}}{\Delta_j}.
$$
Here $k_j$ is a positive odd integer and $\ell_j$ a positive even integer. For signed numerator-denominator columns one additionally reflects the first coordinate when needed. Because the congruences retain every earlier pair determinant, the same integral recurrence with recomputed coefficients holds along any subsequence of the magnitudes, including the infinite fixed-orientation subsequence. Indeed each later magnitude is congruent to $a_j$ modulo $2\det(a_i,a_j)$ for $i<j$. The proof chooses the coefficients by search. It does not set $\ell_j=1$.

## A fixed-determinant continuation and its exact limit

Separately, continue $b_1=(240,329), b_2=(20167,27630)$ by $b_{j+1}=48b_j-b_{j-1}$, $j\ge2$. Then $v_j u_{j+1}-u_j v_{j+1}=3743$ always. The sequences $u_j,v_j,3v_j-4u_j$ are positive and strictly increasing by induction. Thus the slopes are distinct and lie in $(0,3/4)$.

For every linear form $l$ the value $x^2+y^2-48xy$, with $x=l(b_j)$ and $y=l(b_{j+1})$, is constant. The verifier checks the following nonsquare residues of that constant.

| $l$ | prime | residue |
|:---|---:|---:|
| $v$ | 19 | 2 |
| $v$ | 197 | 3 |
| $u-719407763v$ | 767397887 | 453097337 |

None of these forms can vanish at its corresponding prime. Any common divisor of a pair divides 3743, so all pairs are primitive. The determinant forces the two original eligible residues to persist, with unique lifting if depths increase. The third test avoids the exceptional chart. Modulo 24 the columns repeat up to negation after two steps. Thus the first type has $t=0\bmod8$, the second $1/t=2$ or $6\bmod8$, and one coordinate is divisible by 3. The twist is positive throughout, since $0<t<3/4$ gives $144-6B/A>123$. The [local table](../full_circle_nodal_transfer.md) gives $R=+1$ and the original prefactor is $+1$. The odd unit of $d$ is $1\bmod4$ in both types, hence $h$ is even. The original nine-element subspace and a rotation on the [combined space](circle_joint_rotation.md) persist indefinitely.

At $b_3=(967776,1325911)$ the original has six eligible primes. At $b_4=(46433081,63616098)$ it has exactly three, namely 19, 197 and 257. Thus both individual actions fail at $b_4$ despite the joint rotation. This refutes this particular constant coefficient as a way of guaranteeing separate actions. Variable coefficients with fixed determinant remain open.

Both continuations stay outside the rational driver. The fixed-determinant one has $t=2\bmod19$ as in the previous note. In the reflected construction $v_2(t)=-1$ forces $v_2((1-t)(1+t^2))=-3$.

Run `python code/verify/pr93_orbit/verify_indefinite_transport.py` with assertions enabled. The finite checks cover the new starting point, its nine transported roots, example reserve coordinates, the invariant residues and the two fixed-recurrence examples. Infinitude follows from the proof, not the computation.
