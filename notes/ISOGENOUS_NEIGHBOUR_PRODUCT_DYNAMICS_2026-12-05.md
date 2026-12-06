# Isogenous orbit dynamics and neighbouring-product polynomial (2026-12-05)

AI-authored (ChatGPT), no human review. Proof given = deduction subject to review; Observed = finite execution. Original nP branch only. No new Problem H, SEM, EC or parity-distribution theorem.

## Novelty check

Compared with canonical paper (especially Appendix E, F.19, F.25–26, F.55–57) and PR92 notes RECURRENCE_COMPATIBILITY_CHECKS_2026-12-04.md, REVERSED_RECURRENCE_ORDER_EXCLUSION_2026-12-04.md, KUMMER_ODD_ISOGENY_INVARIANCE_2026-12-02.md. The rational 2-isogeny, square x(nP), original two-coordinate correspondence, disjointness of the gap-two eligible supports, translated-divisor disjointness at every nonzero gap and original period-six Jacobi law are already established inputs; not claimed new. The explicit reciprocal pullback, alternating coordinate square-class formulation, degree-12 neighbour-product resultant and exact primitive-integer formula below, combined replay and residual parity table were not found in those checked sections/notes. This is a limited repository novelty check, not a literature priority claim. The degree-12 identity follows directly from the known correspondence.

## 1. Isogenous representation

J:y²=x³−2x²+2x, P=(1,1), J':Y²=X³+4X²−4X, R=(2,4), t_n=1−x(nP), z_n=X(nR)/2. The dual isogeny
(x,y)=(Y²/(4X²),Y(X²+4)/(8X²))
maps R to P and respects addition, so t_n=(1−z_n²)/(2z_n) for positive finite indices. For J', the standard square-class descent gives [X(nR)]=[2]^n. Therefore [z_n]=1 for odd n and [2] for even n; write z_(2k+1)=a_k², z_(2k)=2b_k². Nonzero nR is neither O nor rational 2-torsion. Translation by T'=(0,0) sends z to −1/z and leaves t unchanged.

With D(t)=t⁶−30t⁴−24t²−1, direct expansion gives
H(z)=(2z)^6 D((1−z²)/(2z))
=z^12−126z^10+111z^8−36z^6+111z^4−126z²+1.
H is even and reciprocal. Exact SymPy factorization found H, H(a²), H(2b²) irreducible (degrees 12,24,24). Thus no new rational factorization from these substitutions.

The addition law on J' gives z_(n−1) z_(n+1)=((z_n+1)/(z_n−1))² and z_(n−1)+z_(n+1)=2(z_n²+4z_n−1)/(z_n−1)², for n>=2. For example, these follow from the standard addition biquadratic for y²=x³+A x²+B x with x(R)=2, A=4,B=−4. Coupled square-root equations (signs depend on root choices):
a_k a_(k−1)=±(2b_k²+1)/(2b_k²−1),
2b_(k+1)b_k=±(a_k²+1)/(a_k²−1).
The second regular formula uses n=2k+1>=3. These are identities on the same orbit, not independent samples of signs.

At p>=5 dividing the primitive sextic F_n, p∤v_n and the known F.2 identity [1−t⁴]=[−3] plus 1+t_n² square imply chi_p=(−6t_n/p). In z-coordinates this is (−3(1−z_n²)/p)*(z_n/p). Here z_n and 1−z_n² are units modulo p: a pole/zero of z gives a pole of t at odd p, and t=0 cannot be a sextic root. Thus the eligibility character is (−3(1−z_n²)/p) at odd n and (−6(1−z_n²)/p) at even n.

## 2. Exact neighbouring-product identity (proof given)

Use the existing F.57 correspondence
Psi(t,w)=t²w²+(4−2t)w+4t−3.
Define G(t)=Res_w(Psi(t,w),D(w)). Exact computation:
G=t^12−192t^11+10416t^10−109600t^9+486396t^8−990792t^7+852678t^6+214992t^5−1285884t^4+1576240t³−1164540t²+510744t−97543.
For n>=2, t=t_n≠0, the two finite neighbouring parameters are the roots of Psi(t,w) by F.57, so G(t_n)=t_n^12 D(t_(n−1))D(t_(n+1)) by the resultant product formula.

Write t_n=u/v in lowest terms, v>0, F_n=Phi(u,v)=v^6 D(t_n) (signed). The integer polynomial
L_n(w)=u²w²+(4v²−2uv)w+4uv−3v²
is primitive: any common prime divisor of its coefficients must divide u, hence must divide 4v² and 3v², impossible since gcd(u,v)=1. The neighbours are distinct since x((n−1)P)=x((n+1)P) would imply 2P=O or 2nP=O. By Gauss's lemma, L_n=(v_(n−1) w−u_(n−1))(v_(n+1) w−u_(n+1)); leading coefficients positive and both sides primitive. Therefore v_(n−1)v_(n+1)=u² exactly, and
F_(n−1) F_(n+1)=v^12 G(u/v).
No approximate or squarefree assumption is needed. This excludes the singular centre n=1, not needed for eventual statements.

Let K(z)=(2z)^12 G((1−z²)/(2z)). Combining the identities gives
H(z_(n−1))H(z_(n+1))=2^12 K(z_n)/(z_n−1)^24.
SymPy exact factorization: G irreducible degree 12, K irreducible degree 24; gcd(G,G')=gcd(G,D)=gcd(G,(1−t)(1+t²))=1 over Q. The degree doubles rather than decreases.

## 3. Eventual W=-1 restrictions

Put c_n=# {p|F_n: chi_p=+1 and v_p(F_n) even}, eps_n=+1 for n=0,1,5 mod6 and −1 otherwise. F.53/F.56 give W_n=eps_n lambda(|F_n|)(−1)^c_n for n>=2. Then with G_n=v_n^12 G(t_n):
W_(n−1)W_(n+1)=eps_(n−1)eps_(n+1) lambda(|G_n|)(−1)^(c_(n−1)+c_(n+1)).
For sufficiently late centres under H^- this product is +1. Since eps_(n−1)eps_(n+1)=+1 iff 3|n, the corrected Liouville sign of |G_n| must have period 3, + at multiples of 3 and − elsewhere. The correction is essential; not an assertion of squarefreeness or of the uncorrected Liouville law. The existing gap-two eligible disjointness implies the eligible count of the union is even under H^-; again a restatement, not independent evidence.

For partial factorization N=|F_n|=A_n C_n with A_n fully resolved and gcd(A_n,C_n)=1, H^- requires the parity of distinct eligible primes in C_n to be 1−#S(A_n) mod2. The Jacobi symbol of g=2u v(v²−u²) against C_n is computable exactly without factoring C_n, and is eps_n divided by the known symbol against A_n. These simultaneous residual requirements do not determine the unknown parity. PRP factors are subject to primality qualification. No conclusion about any unresolved global sign.

## 4. Repeated neighbour operation and structural barrier

In Q^*/Q^{*2}, define B on a two-sided sequence by (B f)_n=f_(n−1)f_(n+1) (written multiplicatively). Because the exponent group is F2, B^(2^j) f at n equals f_(n−2^j) f_(n+2^j): square the shift operator S+S^(-1) in characteristic 2. For general iterations k, surviving shifted factors correspond to odd binomial coefficients of (S+S^(-1))^k. This is elementary bookkeeping, not a root-number identity (root numbers count distinct eligible factors, not valuations). The previous chat's G_(n−1)G_(n+1)=F_(n−2)F_n²F_(n+2) is the k=2 case, valid away from the excluded low indices. F.57(g) proves all distinct translates of the reduced sextic zero divisor are disjoint in characteristic zero. Each nonempty finite product of distinct translates thus has a simple zero somewhere, and even pole orders do not cancel it. No nontrivial constant-times-square relation in the function field can result merely from these shift products. This argument uses prior F.57(g); it does not exclude arithmetic coincidences at orbit points. Under the isogeny (étale in characteristic zero) the same disjoint simple-zero argument applies. The pullback itself gives identical signs, not independent restrictions. New algebraic representation, no demonstrated bridge to H.

## 5. Executed replay

code/verify/pr92_isogenous_orbit_dynamics.py, Python 3 + SymPy:
python code/verify/pr92_isogenous_orbit_dynamics.py --n 40 --trial-bound 10000
Original script rerun locally on archive turn: 5.184 s wall time, identical stdout to previous output; repository version only changes docstring header. 40 exact independent orbit/isogeny/square-class checks, 38 exact neighbour identities, all PASS. Largest |F_n| has 1803 decimal digits. Factor hints reused from F.31/F.38 and archived rational-witness output, checked by exact divisibility and SymPy isprime; >64-bit isprime positives labelled PRP. n=1..9 have fully resolved or PRP signs, n=10..40 unresolved. The H^- requirement at any early n is hypothetical, not an assertion that the unknown starting index lies there. All output in notes/data/pr92_isogenous_orbit_dynamics_output.txt. No separate CI result or independent human review claimed.

Canonical paper and PR83 untouched. No new rank, compression, or sign theorem.
