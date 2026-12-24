# Explicit integer-solver system for parity-signed norm equation

2026-12-18. AI-derived, independent review pending. Continues translated_parity_signed_norm_equation.md. Exact finite-height constraint formulation; does not solve the unbounded parity problem.

For primitive integers u,v with v>0 write F=u^6-30u^4v^2-24u^2v^4-v^6, H=v^8 N(u/v), U=u+v, C=9u^2+uv-9v^2 and B0=8u^2+uv-8v^2. Required translated orbit constraints are v=w^2, v-u=2r^2, u^2+v^2=2s^2; K=54rsB0; H+CF+UK^2=0. Primitivity can be encoded as ux+vy=1. Restrict u/v to actual translated progression m=864k+3 (or use these necessary constraints to enlarge the search, then check orbit membership separately). The local cylinder includes 49u-31v=3456 l and gcd(v,6)=1; by itself it is not the entire orbit.

An exact low-degree integer encoding of each eligible prime indicator requires NO Mobius function or factorization of the unknown F. For any fixed p>=5 precompute
    T_p={a in F_p: D(a)=0 and gamma(a)=2a(1-a^2) is a nonzero square mod p}.
    G_p(u,v)=product_{a in T_p} (u-a v)
as a homogeneous polynomial (empty product 1). In primitive coordinates, p=eligible divisor of F iff G_p=0 mod p; if v=0 mod p, u is a unit and no eligible root is at infinity because D is monic. For each candidate p introduce integers e_p,a_p,b_p,c_p and impose
    e_p(e_p-1)=0,
    e_p G_p = p a_p,
    G_p b_p + e_p - 1 = p c_p.
If e_p=1 the first divisibility requires G_p=0 mod p; conversely if G_p=0 mod p the second divisibility forces e_p=1 (since p>=5). If e_p=0 the second congruence requires a modular inverse of G_p, which exists iff G_p!=0 mod p. Thus e_p is exactly the eligible-prime indicator, including even-valuation divisors.

For any finite cutoff X, impose sum_{5<=p<=X} e_p=2j to demand negative TRUNCATED W_X. To enforce the true W=-1 with no tail, restrict |u|,v<=M and take X=56 M^6 >= |F|. This impractically large bound is merely a completeness certificate; an exact factorization of a solver candidate or another certified remaining-support bound is much cheaper. One can omit primes with empty T_p or proved absent on the given progression. At smaller X no claim of full W is justified.

The full octic parity on the actual middle progression is already given by sigma(H)=-sign(H), so introduce eps=+/-1 and positive integer D_o via H+54 eps D_o=0. This is equivalent to sigma(H)=eps using the established local valuations (v2(H)=1,v3(H)=3). Then the integer system encodes both negativity of W and the selected compensation state eps exactly at bounded height. If explicit octic squareclasses are desired, impose D_o=A_o B_o Q^2, where A_o and B_o are coprime squarefree products of p>=5 respectively 1 and 3 mod4, with Q coprime to 6; B_o=4b+eps expresses its Mobius sign because all its primes are 3 mod4. On fixing A_o,B_o,eps, the equation H=-54 eps A_o B_o Q^2 gives a degree-eight hyperelliptic genus-three rational-point problem y^2=(-6 eps A_o B_o) N(t), y=(-18 eps A_o B_o)Q/v^4. The fixed squareclass curve is finite by Faltings, not necessarily effectively solvable; infinitely many squareclasses are not controlled by this fixed-curve observation. The necessary orbit restrictions above do not on their own establish membership in the progression. Finiteness for any larger system containing the orbit would suffice for the corresponding class, but has not been proved.

The finite system is polynomial over the integers (bounds and nonzero tests can be supplied as solver constraints). Its size grows with the certified prime bound. A general unbounded parity condition has not thereby been turned into a practical single fixed-size polynomial. For conventional solving use modular constraints directly rather than expanding products or a sum of squared equations.

Checks: SymPy verified the exact identity H+C F=729(u^2-v^2)(u^2+v^2) B0^2. For p=83, T_p=[18,33,51]. At (u,v)=(31,49) the indicator e=0 with b=52; at (18,1) e=1 with b=0. Both divisibility equations were independently checked in Python. The latter pair is a modular indicator test, not a claimed translated-orbit member. No large-height solver run or independent review.
