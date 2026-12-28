# Multiplication by i on the original orbit values

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. Uses the [marked order elements](order_pair_rotation.md). This note computes the action inside individual cubic root spaces. No transition law between successive indices or infinitude of positive signs is inferred.

## Computing three vectors

At $t=1-x(nP)=u/v$, $v>0$, use $a^2=v-u$, $b^2=v$, $c^2=u^2+v^2$ with positive roots. Set $D=2uv(v^2-u^2)$ and $N=|u^6-30u^4v^2-24u^2v^4-v^6|$. In the notation $s_1^2=2u$, $s_2^2=-6u(v+u)$ the cubic readings of
$$
c+b s_1,\qquad ab+s_2,\qquad v+s_2
$$
give vectors $A,B,C$ respectively. The third element was selected after testing several small coefficients. All readings use the projective residue group and the same unique lifting rule as in the linked note. These local constructions work even outside $t<-1$. The simultaneous imaginary quadratic order interpretation is only asserted on that arc.

The third norm $v^2+6u(v+u)$ is always a unit modulo N. The resultant of $F(t)=t^6-30t^4-24t^2-1$ and $1+6t(t+1)$ is $71\cdot38231$. The common roots at the two primes are respectively 16 and 12577, both with $1-t$ nonsquare. This contradicts $1-t=a^2/b^2$ at a sextic prime.

## Arithmetic coordinates

Order the eligible primes increasingly. At each prime choose as local basis the first nonzero entry among A, B, C. Such an entry exists for each eligible prime in the table. For 10 only the known prime factors are included. The coordinates use ternary addition. A zero in a single coordinate means a vanishing reading, whereas an empty vector has no eligible prime.

| n | A | B | C | Dimension of X | Whole-space action |
|---:|:---|:---|:---|---:|:---|
|1|()|()|()|0|trivial|
|2|(1)|(0)|(0)|1|impossible|
|3|(1)|(1)|(-1)|1|impossible|
|4|(1)|(0)|(-1)|1|impossible|
|5|(1)|(0)|(0)|1|impossible|
|6|(1,1)|(1,0)|(1,1)|2|yes|
|7|(1,1)|(-1,1)|(-1,-1)|2|yes|
|8|(1)|(1)|(0)|1|impossible|
|9|()|()|()|0|trivial|
|10, partial|(0,0)|(1,1)|(1,0)|at least 2|unknown|
|11|unknown|unknown|unknown|unknown|unknown|
|12|(1,1,1)|(0,1,1)|(0,-1,0)|3|impossible|

At $6P$ the two projective types are not closed under the four-type substitution of the earlier note. The simpler rotation on the span of A and B works since those vectors already form a basis. At $7P$ both constructions agree.

## From the field to integer residues

Use $\mathbb F_9=\mathbb F_3[i]$ with $i^2=-1$. The field element $r+si$ labels the root $rA\oplus sB$ when A and B are independent. For integer representatives the operation is
$$
w\oplus z=(w+z)(1-3wz/(2D))\pmod N.
$$
In the ordered basis $(A,B)$, multiplication by i sends $(r,s)$ to $(-s,r)$. In the **prime coordinates** above it sends $(x,y)$ to $(-x-y,-x+y)$ at $6P$ and to $(-y,x)$ at $7P$. Thus it mixes distinct prime coordinates. The zero root is fixed. The other roots form two cycles:
$$
A\to B\to -A\to -B\to A,
$$
$$
A\oplus B\to -A\oplus B\to -A\oplus(-B)\to A\oplus(-B)\to A\oplus B.
$$
For reference, the actual basis residues in $[0,N)$ are:

| n | A | B |
|---:|---:|---:|
|6|564267388834941884605891381869326266145|11123763929578868149450422536020163613042|
|7|7058304017724211013801488651993294539519265635813831910|5957483070074282465755117018840643075734606514080101791|

At $10P$ the readings of B and C are independent already on the two eligible factors 547 and 12323894684537. Hence the full vectors span a plane even though the remaining coordinates have not been computed. The verifier prints its projection modulo the product of the three known primes. At $12P$ the readings of A and B span the plane with equal last two coordinates. C distinguishes the two repeated directions and spans a complementary ternary line. Thus the 27 roots decompose as an $\mathbb F_9$ plane plus a ternary line as additive spaces. The odd total dimension precludes a whole-space rotation.

## A direction missed by the first two elements

At $p=823$, $n\equiv215\bmod426$, the previous pair vanishes at the eligible root $t=816$. With $z=(ab/3)s_2/v^2$ the new element divided by v is $1+3(b/a)z$. Substituting both possible signs of $a/b=\sqrt{1-t}$ gives normalized readings $C/v^2=154$ or $669=-154\bmod823$. Hence C is nonzero there independently of this sign. On the earlier progression $n\equiv4467089039\bmod4526107716$, the four-dimensional subspace from A and B is zero at this coordinate. More explicitly, restrict the four type indicators in the [odd-function space U](order_pair_rotation.md) to the witnesses at $83,197,307,1319$. With the matching order and orientations they form a signed permutation matrix. All four indicators vanish at the fifth witness 823 since odd functions vanish at $(0,0)$. Appending C gives a block triangular matrix with nonzero fifth diagonal entry for either square-root choice. Thus $\dim X\ge5$ on that progression. It does not determine the parity of the full space.

## Verification

The [verifier](../../code/verify/pr93_orbit/verify_f9_orbit_values.py) uses the [archived prime lists](../../data/factorizations.json), checking products, coprimality of the remaining cofactor and SymPy primality screens. It does not certify large primes independently. It prints the integer cycles and checks the cubic equation, linearity and $J^2=-I$ on all nine roots of each indicated plane, at 6, 7, 10 and 12. At 10 the modulus is exactly $547\cdot2557\cdot12323894684537$. The first and third factors supply the two displayed coordinates, and 2557 contributes only zero. The nine tested residues there use B and C. No coordinate at a divisor of the remaining cofactor and no row at 11 enters that check. All checks passed using the linked archive.
