# Triple eligible-support separation and one fixed sextic-field norm

2026-12-18. Proof given using the orbit squareclass and local multiplicative formula of the canonical paper, plus exact resultants. AI-derived, independent review pending. Continues translated_companion_triple_gap_dichotomy.md. No absolute sign infinitude asserted.

## 1. Separation theorem

Let Q_j=jP+S, S=O or T, t_j=1-x(Q_j), D(t)=t^6-30t^4-24t²-1, F_j=v_j^6 D(t_j) for a primitive pair t_j=u_j/v_j. Put gamma(t)=2t(1-t²) and let E_j be the product of distinct p>=5 dividing F_j for which (gamma(t_j)/p)=+1 (the variable negative multiplicative local factors). At infinity use the homogeneous sextic, which is a unit at every p. The statements below hold at all defined indices.

* On either branch gcd(E_j,E_(j+1))=1.
* On the original branch gcd(E_(m-1),E_(m+1))=1.
* On the translated branch gcd(E_(m-1),E_(m+1))=18637 if m=4684 mod9368, and 1 otherwise.

In particular ALL three eligible radicals in every certified translated triple-agreement block n=2 mod864 are pairwise coprime, because the middle index is odd.

### Proof: lag one

Write the symmetric consecutive-coordinate relation from F.57 as Psi(t,u)=(tu-1)^2+4(t+u-1). The model J has good reduction at every p>=5, and the relation extends to P^1 after bihomogenization. A discriminant root is always finite nonzero at such p, since the homogeneous sextic is monic at infinity and D(0)=-1. Define R(t)=Res_u(D(u),Psi(t,u)). The exact factorization is

    Res_t(D(t),R(t))=2^18*3^30*7*103*113^3*13085561^2.

The finite linear gcd roots (t-coordinates of a hypothetical overlap) are

    p          t                  (z/p)  (2z/p)  (gamma/p), z=1-t
    7          3                   -       -       +
    103        37                  -       -       +
    113        88                  +       +       -
    13085561   2782054,5812945     +       +       -

These exhaust rational roots, not just roots sampled from the orbit. The squareclass homomorphism on J gives x(jP) square and x(jP+T) twice a square for affine nonzero x. Thus the first two primes cannot hit these coordinates on either orbit branch; the last two are ineligible at the central root regardless of the other endpoint. This proves lag-one separation.

### Proof: lag two, distinct neighbor coordinates

Let t=t_m. If t=infinity mod p then Q_m reduces to O and its neighbors reduce to +/-P, t=0, so neither is a discriminant root. If t=0, Q_m=+/-P and one neighbor reduces to O. Hence neither situation can give two discriminant hits. Otherwise the quadratic Psi(t,u) has leading coefficient t² nonzero. If its two roots are distinct and both hit D, the degree-one subresultant A(t)u+B(t) must vanish identically in u. Such a t is a common root of R,A,B. Exact factorization gives

    |Res_t(R,A)|=2^12*3^24*47²*947²*36997²*2325076196570957².

The rational common-root certificate is:

    p                    t              obstruction
    47                   2              z and 2z both nonsquares
    947                  415            z(z²-2z+2) nonsquare
    36997                9034           neighbor roots 20874,31040 have gamma characters -,+
    2325076196570957      224979237911289 z(z²-2z+2) nonsquare

The prime 36997 may have a shared discriminant, but at most one neighbor is eligible. Thus no distinct-root case gives shared eligible support.

### Proof: lag two, coincident neighbor coordinates

It is essential not to omit the repeated-root case: a degree-one gcd can still cause two equal neighbor coordinates to hit D. The quadratic discriminant of Psi is -16(t-1)(t²+1). At t=1 its repeated root is u=-1, with D=-54, impossible at p>=5. For t²=-1 the repeated root is u=2-t. Reduction of D(2-t) modulo t²+1 is 772t+20 and the resultant has absolute value 2^5*18637. At p=18637 the sole possibility is t=3766,u=14873. The z class is nonsquare, 2z is square, and gamma(u) is square. Thus original-branch occurrence is impossible; the translated branch requires a separate orbit calculation.

Exact modular additions give ord(P mod18637)=9368=8*1171, and [4684]P+T=(1-3766,0) mod18637. The two neighbors of this point both have t=14873 and are eligible. Since the order is certified by [9368]P=O and the nonidentity multiples [9368/q]P for q=2,1171, this is the only translated middle residue. This proves the exact exception, including its occurrence (not merely a necessary resultant bound).

Primalities of all resultant factors are checked by SymPy's definitive <2^64 test, and the complete modular gcd lists by polynomial factorization over the finite fields. The pair-separation statement concerns ELIGIBLE primes, not all discriminant primes.

## 2. A single cubic generator of one fixed-field principal ideal

Let K=Q(theta), D(theta)=0 (irreducible of degree six). Define, for the central primitive t_m=a/b,

    g_m = (a-b theta)*[(a theta-b)^2+4 b (a+b theta-b)],
    I_m=(g_m) in O_K.

This is an integral element cubic in theta. The degree-18 homogeneous norm is

    N_K/Q(g_m) = D_h(a,b) R_h(a,b),
    R_h(a,b)=b^12 R(a/b),
    R(t)=Res_theta(D(theta),Psi(t,theta)).

It uses only the middle rational coordinate rather than three separately computed growing sextic values. The fixed field remains degree six. Algebraically, this norm is the product of the two resultant norms; when a !=0, Psi(t,u)=t²(u-t_(m-1))(u-t_(m+1)). At a=0 use the homogeneous expression.

Let L=K(sqrt(gamma(theta))). This is a genuine quadratic extension: p=113, theta=88 mod p is an unramified degree-one prime where gamma is a nonsquare. Let omega_split(I) count DISTINCT prime ideals of O_K dividing I with norm a rational prime p>=5, p!=23, which split in L. This is not the valuation-weighted norm character.

For p>=5, p!=23, the polynomial discriminant of D is prime to p (disc D=2^6*3^18*23²). Hence the degree-one primes of K at p biject with the distinct roots of D modulo p. At a finite middle t modulo p the generator vanishes at theta exactly when theta=t or Psi(t,theta)=0. These are the three orbit coordinate reductions, except that if t=0 one neighbor is infinity and the quadratic reduces to the linear factor 4theta-3. If t=infinity, the generator is a nonzero constant times theta² and no prime in the support can divide it. At finite nonzero t both neighbor roots are rational in F_p (they come from elliptic additions), possibly repeated. Gamma(theta) is a unit at all these primes because D(0)=-1,D(+/-1)=-54; its quadratic residue character exactly decides splitting in L. This proves the claimed eligible-prime interpretation without any assumption on valuations or factorizations of the specialized integers.

At p=23, exact reduction has P of order ten and [5]P=T. The only D-root visited on either branch is t=-5, ineligible; so deleting p=23 costs no eligible factor. At p=2,3 the signs are already in the wild local factor.

Thus every selected translated triple-agreement block, with m=n+1 odd, satisfies the exact identity

    omega_split(I_m)=omega(E_n)+omega(E_(n+1))+omega(E_(n+2)).

The separation theorem ensures that a repeated eligible prime cannot be counted only once on the left but twice on the right. This is a single fixed-field norm/prime-ideal parity target. No claim that omega_split itself can be evaluated by a Jacobi symbol of the integer norm.

## 3. What this does and does not establish about the negative triple

On the certified R=+++ blocks, W=V. The original local factors f(t)=-w2(E)w3(E) are (-,-,+), from the stable wild table of translated_companion_triple_gap_dichotomy.md; all hypotenuse primes have even valuation (hypotenuse is twice a square) and local sign +1. Therefore

    V_n V_(n+1) V_(n+2) = (-1)^omega_split(I_(n+1)).

All three companion signs are negative iff the three separate eligible counts have parity (0,0,1). In particular, there need not be an odd eligible count in every member; the first two can even have empty eligible support. An argument based solely on shared-prime cancellation cannot prohibit the pattern, because eligible supports are disjoint here. Pairwise coprimality does not restrict the separate count parities.

The weaker sufficient target is to prove infinitely many selected starts n for which omega_split(I_(n+1)) is EVEN. This forces at least one original positive sign in the block. The eventual-negativity hypothesis would instead make this single fixed-field cubic-generator ideal have odd split-prime parity at every sufficiently late selected start. This is an exact reduction, not a resolution of the remaining ideal parity problem. A norm identity or valuation-weighted quadratic reciprocity alone does not determine a distinct-prime count.

Finite example (anchor 2P+T,3P+T,4P+T; not a selected real triple-agreement block): central t=31/49, the norm is 12621189876568995978203548082364072, and the only eligible primes of the cubic-generator ideal are 823 and 5982317269. Their parity is even, agreeing with the separate archived eligible counts (1,0,1). This is a factorization of a small norm using actual exact data, not an infinite recurrence certificate.

## 4. Replay

    python code/verify/pr93_triple_eligible_norm.py

Executed exact output:
```text
R t**12 - 192*t**11 + 10416*t**10 - 109600*t**9 + 486396*t**8 - 990792*t**7 + 852678*t**6 + 214992*t**5 - 1285884*t**4 + 1576240*t**3 - 1164540*t**2 + 510744*t - 97543
lag1 resultant {2: 18, 3: 30, 7: 1, 103: 1, 113: 3, 13085561: 2}
lag1 7 roots [3] [(-1, -1, 1)]
lag1 103 roots [37] [(-1, -1, 1)]
lag1 113 roots [88] [(1, 1, -1)]
lag1 13085561 roots [2782054, 5812945] [(1, 1, -1), (1, 1, -1)]
lag2 distinct resultant {2: 12, 3: 24, 47: 2, 947: 2, 36997: 2, 2325076196570957: 2}
lag2 distinct 47 2 curve 1 classes -1 -1 neighbor roots [9, 38] chars [1, -1]
lag2 distinct 947 415 curve -1 classes -1 1 neighbor roots [] chars []
lag2 distinct 36997 9034 curve 1 classes -1 1 neighbor roots [20874, 31040] chars [-1, 1]
lag2 distinct 2325076196570957 224979237911289 curve -1 classes -1 1 neighbor roots [] chars []
repeated-root actual exception 18637 center index 4684 mod 9368
center 3P+T norm 12621189876568995978203548082364072 factors {2: 3, 3: 10, 23: 1, 83: 1, 823: 1, 1379423: 1, 2060749: 1, 5982317269: 1} eligible [823, 5982317269]
PASS
```
No new large orbit factorization, no CAS independent review, no full CI. Local root-number formula and squareclass are inherited from the canonical orbit results, not re-proved here. This proof includes the easily missed coincident-neighbor exception.
