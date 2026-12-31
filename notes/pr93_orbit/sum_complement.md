# Counting the remaining directions on the 6k, 7k, 13k progression

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. See the [finite check](../../code/verify/pr93_orbit/verify_sum_complement.cpp). Compile with g++ -O2 -std=c++17 and assertions enabled.

Use the [four transported directions](sum_transport.md) and put
$$
n=13k,\qquad k=153958425441043+9516928653032482500j,\qquad j\ge0.
$$
Projection onto the four witness primes $S=\{1483,2393,3541,5851\}$ restricts to an isomorphism on the transported image. Its kernel is therefore a direct complement even when the image vectors have additional nonzero coordinates. Its dimension is
$$
r(j)=\#\{p\mid N_n:p\notin S,\ (D_n/p)=1\}.
$$
Here p ranges over distinct primes. Write $r_Y(j)$ for the same count restricted to $p\le Y$.

**Observed in the two finite enumerations.** At the first index $n=2001459530733559$, $r_{20000000}(0)=0$. The scan through 7000 supplies the residues below.

**Proof given from those residues.** On the entire progression the range of $r_{7000}(j)$ is exactly $0,1,\ldots,21$, each on an infinite arithmetic progression. In particular $r(j)\ge21$ infinitely often, so $|X_n|\ge 3^{25}=847288609443$ there. No upper bound of 21 on the unrestricted count follows.

## Proof of recurrence

For each prime from 5 through 7000 enumerate the multiples of P on J until the identity. If d is the order, write $n=n_0+Lj$. The test for eligibility is periodic in j with period $d/\gcd(d,L)$. For each finite point use $t=1-x$ and test
$$
t^6-30t^4-24t^2-1=0,\qquad (2t(1-t^2)/p)=1
$$
in residue and Legendre notation respectively. A pole contributes nothing since the homogeneous sextic is a unit when $p\mid v$. The primes 2 and 3 never divide the modulus.

The verifier enumerates all residues in these periods. Exactly the four primes in S are always present. There are 22 further possible primes. Among their periods only two pairs have nontrivial gcd.

* For 197 the condition is $j=9\bmod23$. For 3347 it is $j=860,1533\bmod1679$. Since $1679=23\cdot73$, the four choices $0,9,1533,860\bmod1679$ realize neither, only 197, only 3347 and both, respectively.
* For 4519 the residues are $510,1140\bmod1151$. For 6907 they are $165,334\bmod1151$. These are disjoint, and 0 omits both.
* Each of the other 18 primes can be included or omitted by choosing a hit or 0 in its own period.

These 20 groups have pairwise coprime periods. The Chinese remainder theorem realizes all $2^{18}\cdot4\cdot3$ support patterns, each infinitely often. The maximum is $18+2+1=21$. Every intermediate size occurs. Each resulting progression has nonzero k-step, so the [common interval argument](sum_transport.md) gives a positive relative frequency of simultaneous $t_{6k},t_{7k},t_{13k}<-1$.

## First index

The second check enumerates all primes through 20 million. For efficient evaluation of the same orbit it uses the elementary identities on J
$$
x(2Q)=\frac{(x(Q)^2-2)^2}{4x(Q)(x(Q)^2-2x(Q)+2)},\qquad
x(Q+R)x(Q-R)=\frac{(x(Q)x(R)-2)^2}{(x(Q)-x(R))^2}.
$$
They follow by substituting the chord and tangent slopes. Consecutive multiples have difference P with $x(P)=1$. The code uses homogeneous coordinates, checks that no intermediate pair is $(0,0)$ and cross-checks against the addition enumeration through 7000. The eligible primes through 20 million at $j=0$ are precisely S.

The original sign remains $(-1)^{r_Y(j)}(-1)^{r(j)-r_Y(j)}$. Both parities of the first exponent recur for $Y=7000$. The second exponent is uncontrolled.
