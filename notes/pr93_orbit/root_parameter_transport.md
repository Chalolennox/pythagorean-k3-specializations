# Using a cubic sum to change the rational circle parameter

PR #93. AI-assisted with ChatGPT. Proof and [exact verifier](../../code/verify/pr93_orbit/verify_root_parameter_transport.py) supplied, independent review pending. This is a construction on the rational circle. It uses an additional choice of rational lift.

## Transport on a prescribed support

For a primitive pair $w=(u,v)$ with $v>0$, set $t=u/v$ and use the [original cubic space](circle_readings.md)
$$
N=|u^6-30u^4v^2-24u^2v^4-v^6|_{6'},\qquad
D=2uv(v^2-u^2),\qquad X(t)=\{z\bmod N:z^3=Dz\}.
$$
The subscript removes the 2 and 3 parts. For a root $z$ let
$$
M(z)=N/\gcd(N,z).
$$
Every root modulo a prime power dividing $N$ is zero or a unit because $D$ is a unit there. Thus $M(z)$ is the product of precisely the prime powers supporting $z$. In particular a ternary sum of two roots on disjoint axes records their union.

Choose a new primitive pair $w'=(u',v')$ with $v'>0$ satisfying
$$
v u'-u v'\equiv0\bmod M(z).
$$
There are infinitely many such choices, for instance $(u+jM(z)v,v)$ for integral $j$. At each $p\mid M(z)$ the new denominator is a unit by primitivity, $t'\equiv t\bmod p$ and
$$
F_{\rm hom}(w')\equiv(v'/v)^6 F_{\rm hom}(w),\qquad
D'\equiv(v'/v)^4 D\pmod p
$$
for the signed homogeneous sextic above. Therefore each such prime remains eligible. To transport a vector supported there, multiply its reduction at each of these primes by $(v'/v)^2$, lift uniquely to the new prime powers and put zero at every other prime. These choices give a ternary isomorphism of the selected subspaces. Indeed the two nonzero roots at each prime are opposite generators and the scaling preserves negation. The maps compose on the prescribed axes since the scale factors telescope. Any field action on that subspace transfers by conjugation.

When the selected axes fill the source, the image fills the target exactly if no new eligible prime occurs. More generally the transferred rotation extends to a whole-space action exactly if the number of extra eligible axes is even, by taking the quotient for necessity and pairing a complement for sufficiency.

## Two verified steps and a failure

At $t_0=-7/6$ the modulus is $4046183=19\cdot23\cdot47\cdot197$ and $D=1092$. In the previous notation the labels $1,i$ stand for $1490699,431319$ supported respectively at 19 and 197. Their sum is the label $1+i$ with residue $1922018$. This gives
$$
M=4046183/\gcd(4046183,1922018)=3743=19\cdot197.
$$
First choose a primitive solution of $6u'+7v'=3743$, then take the next pair by the recurrence below. These choices were selected by a finite search and are not forced by the field addition.
$$
w_0=(-7,6),\quad w_1=(240,329),\quad
w_2=84w_1-w_0=(20167,27630).
$$
The consecutive determinants $v_j u_{j+1}-u_j v_{j+1}$ are both 3743. More generally replacing 84 by any integer preserves the determinant, with primitivity and denominator sign to be checked. The first new circle point is $(50641/165841,157920/165841)$.

| Parameter | Eligible original primes | Additional companion primes | Original roots | Companion roots |
|---|---|---|---:|---:|
| $-7/6$ | 19, 197 | 3, 7151 | 9 | 81 |
| $240/329$ | 19, 197 | 3, 985015723 | 9 | 81 |
| $20167/27630$ | 19, 197 | 439, 827, 1759, 124565025041746085391493653484519 | 9 | 729 |
| $408/185$ | 7, 19, 197 | 3, 223 | 27 | 243 |

For the last row take $w_1-24w_0$. It satisfies the very same first equation $6u'+7v'=3743$. The two old axes survive, but one additional axis precludes a whole-space rotation. For the three successes both spaces admit actions compatible with the [split companion model](circle_joint_rotation.md). The transfer between parameters canonically concerns the specified original axes. Pairings of the additional companion axes are choices at each target.

The [original local formula](../../code/root_number_formula.py) has prefactor $+1$ throughout. At 3 the parameters have numerator or denominator divisible by 3. At 2 the two even-numerator cases have $t=0\bmod8$ and the two reciprocal cases have $1/t=2,6\bmod8$ in some order. The [relative local formula](../full_circle_nodal_transfer.md) gives $R=+1$ in all four cases since the twist is positive and the exceptional class is avoided. Hence the first three rows have signs $(+,+)$ and the last $(-,-)$.

**Orbit obstruction.** This entire congruence construction with $M=3743$ has $t'\equiv2\bmod19$. Then $(1-t')(1+t'^2)\equiv-5\bmod19$ is a nonsquare. No parameter in the class can lie on the rational driver. This also gives a local test for choosing other starting supports. A finite sequence of successes does not establish indefinite continuation with whole actions.

Run `python code/verify/pr93_orbit/verify_root_parameter_transport.py` with assertions enabled. The script certifies the factorizations recursively by the Lucas primality criterion, verifies the local chart inputs, tests all nine transported roots and 81 additions at each target, and checks composition through the first new parameter.
