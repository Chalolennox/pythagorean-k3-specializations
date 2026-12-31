# Relative Hasse–Weil quotient of the cubic and rank-bearing companions

2026-12-17. PR93. Proof given, AI-derived, human review pending. Uses two_congruent_cubic_companion.md, four_curve_common_kummer_descent.md, individual_selmer_2p_absolute_signs.md and elliptic_circle_zeta_transform.md, checked at head 131a1dc22fb24fa97c05d754d83d403216e7a64a. No new root-number density or zero-distribution theorem. Main and PR83 untouched.

## 1. Distinct quotients

The geometric transform sum U_n/n^s is identical for curves parameterized by the same orbit and observable, so its quotient is 1 (as a meromorphic identity wherever the quotient is defined). The specialized cubic etale algebra of E,K,M,L is likewise identical, so its Dedekind zeta function, when a field, is exactly the same. Neither quotient evaluates Selmer conditions.

For any pair C,D of these elliptic fibres define R(s)=L(C,s)/L(D,s) using Hasse–Weil L-functions (not the orbit transform). For a common good prime let P_C(T)=1-a_p(C)T+pT². Then the local factor is P_D(p^-s)/P_C(p^-s). The common 2-torsion representation implies a_p(C)=a_p(D) mod2, hence the formal power-series quotient P_D/P_C is 1 mod2 in F2[[T]]. This is not equality over Q. The logarithmic derivative is the difference of prime-power trace coefficients, with the sign convention -R'/R=-L(C)'/L(C)+L(D)'/L(D). The quotient is meromorphic by modularity, not asserted to have an Euler product converging at s=1. At every p>=5 dividing F the original E and cubic K have potentially multiplicative and potentially good reduction respectively; twists M and L preserve those distinctions. Thus for any such specialization the pairs are not geometrically isogenous and their L-functions cannot agree at all but finitely many good primes (Faltings). This does not locate or count zeros of the quotient.

## 2. Exact old-discriminant cancellation for M/L

Use M=E^(d_E), L=K^(-6ab), d_E=-8uvF/(a³b), and the primitive parameter notation of the four-curve note. At p>=5 with e=v_p(F)>0 the other supports a,b,uv are units. For odd e, M is additive potentially multiplicative (a ramified twist of multiplicative reduction), and L has tame type III or III*. Consequently L_p(M,s)=L_p(L,s)=1 and both conductor exponents equal 2. Their local root numbers are respectively (-1/p),(-2/p), so their ratio is (2/p), not necessarily 1. Thus the old odd-valuation population disappears entirely from BOTH the Euler factors and the conductor quotient. Its relative epsilon contribution is the Jacobi symbol (2/|F_0|), where F_0 is the signed F stripped of its 2,3 powers and the denominator in the Jacobi symbol is positive. This equality follows from parity of valuations; no factorization is required to evaluate the symbol.

For positive even e, M is multiplicative, with split character eps_M=(-b*(F/p^e)/p). If e=2 mod4 then L is type I0*, L_p(L)=1 and the relative local L-factor is (1-eps_M p^-s)^(-1). If e=0 mod4 then L is good and the relative factor is (1-a_p(L)p^-s+p^(1-2s))/(1-eps_M p^-s). These are exact at every p>=5, not an approximation based on a prime cutoff. Coordinate primes and good-prime trace differences remain, as do 2,3. In particular there is no claim that the full relative Euler product only uses even discriminant valuations.

## 3. Completed quotient and specialization

For elliptic curves over Q let Lambda(C,s)=N_C^(s/2)(2pi)^(-s) Gamma(s)L(C,s). The completed ratio Q(s)=Lambda(M,s)/Lambda(L,s)=(N_M/N_L)^(s/2) R(s) satisfies Q(s)=W(M)W(L) Q(2-s), by modularity. The order at s=1 is analytic_rank(M)-analytic_rank(L); hence its parity is the sign ratio. At 2P the archived individual Selmer calculation gives W(M)=-1,W(L)=+1, subject to its proof and review status. Thus Q(1+z)=-Q(1-z) and ord_1 Q is odd; there must be a central zero or pole, but no direction or exact analytic rank follows from this parity. No BSD assumption used for the functional equation.

Observed exact point counts at t=3/4 (columns p,E,K,M,L) using the short models and direct enumeration of all x modulo p:
11 3 5 -3 -5
13 1 -3 1 -3
17 6 2 -6 2
19 2 -2 2 2
29 5 -3 5 -3
31 1 -5 1 -5
37 -3 9 3 -9
43 -4 -4 -4 -4
All good reduction and same trace parity assertions passed. In particular M/L at p=13 has factor (1+3T+13T²)/(1-T+13T²), different from 1; at 43 the factor cancels exactly. This is a finite trace example, not a statistical conclusion. Verification script and output embedded here for compactness:
```python
from fractions import Fraction as Q
u,v=3,4
a=v*v-u*u;b=u*u+v*v;F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
E=(Q(4*a,b),Q(-16*u*v,b));K=(Q(12*a*F),Q(-16*F*F))
dM=Q(-8*u*v*F,a**3*b);dL=Q(-6*a*b)
def twist(C,d):return C[0]*d*d,C[1]*d*d*d
M=twist(E,dM);L=twist(K,dL)
def trace(p,C):
    A,B=[q.numerator*pow(q.denominator,-1,p)%p for q in C]
    assert (4*A**3+27*B**2)%p!=0
    squares={j*j%p for j in range(1,p)}
    N=1+sum(1 if (z:=(x**3+A*x+B)%p)==0 else 2 if z in squares else 0 for x in range(p))
    return p+1-N
for p in [11,13,17,19,29,31,37,43]:
    row=[trace(p,C) for C in (E,K,M,L)]
    assert len({x%2 for x in row})==1
    print(p,*row)
```

## 4. Orbit sign transform: coefficientwise, not ordinary division

If Z_M(s)=sum W(M_n)n^-s and Z_L(s)=sum W(L_n)n^-s, ordinary division does not give sum W(M_n)W(L_n)n^-s; Dirichlet-series multiplication uses Dirichlet convolution. Start at n>=2 if a fibre is undefined at n=1. The relative sign observable is instead R_n=W(M_n)W(L_n) and its Dirichlet transform is sum R_n/n^s, equivalently coefficientwise multiplication because the signs are +/-1. The exact indicator of opposite signs is (1-R_n)/2. For Re(s)>1 the transform of that indicator is (sum_(n>=2)n^-s - sum R_n/n^s)/2. If the Abel-Dirichlet mean lim_(s->1+) (s-1)sum R_n/n^s exists and is <1, this proves infinitely many opposite-sign pairs, because eventual equality would give mean 1. It need not identify which family is positive infinitely often. Absolute positive signs of E require its own comparison or mean. No claim that this limit exists or is bounded away from 1 on the actual orbit, or that zero statistics for the individual Hasse–Weil quotients establish such a bound.

No full CI or independent review.