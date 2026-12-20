# Factorization-free O(q+N) arithmetic evaluation of the vertical multiplicity flag

2026-12-20. AI-derived proof given, independent review pending. Continues vertical_torsion_bernoulli_valuation_slope.md and vertical_transfer_two_bit_squareclass_flag.md. Here N=|F| with 2,3 removed, q is a period of a nontrivial odd eligibility character (or q=1 for the trivial-character auxiliary sum), gcd(q,N)=1. This is an arithmetic-operation improvement, NOT a polynomial-bit-time algorithm or a proof of sign infinitude.

## 1. Replace the qN loop by two loops

For the homogeneous Bernoulli polynomial P(x)=P_{k,qN}(x) of degree d=k+1 with integer coefficients as in the earlier note, the masked numerator is
    S_k(qN)=sum_{0<=j<qN, gcd(j,N)=1} chi(j) P(j).
For k>=1 the Bernoulli endpoints coincide, so the range 0..qN-1 is equivalent to 1..qN. Write j=a+Nb, 0<=a<N,0<=b<q. Then gcd(j,N)=gcd(a,N). Put c=a*N^{-1} mod q (c=0 for q=1); chi(j)=chi(N) chi(b+c). Define cyclic moments
    M_l(c)=sum_{0<=b<q} chi(b+c) b^l.
At c=0 compute all moments directly in O(qd) operations, then the cyclic update is
    M_l(c+1)=sum_{i=0}^l binom(l,i)(-1)^(l-i) M_i(c)
             +chi(c)*((q-1)^l-(-1)^l).
This is exact by shifting b to b+1 and accounting for the wrap term. If P(x)=sum_j p_j x^j, define the degree-d polynomial
    H_c(a)=sum_{i=0}^d a^i sum_{j=i}^d p_j binom(j,i) N^(j-i) M_{j-i}(c).
Then
    S_k(qN)=chi(N) sum_{0<=a<N, gcd(a,N)=1} H_{a*N^{-1} mod q}(a).
Precompute q polynomials in O(q d^2) arithmetic operations after the character table; evaluate by Horner in O(Nd) operations plus N gcd tests. The original qN summation is replaced by O(q+N) operations for fixed d (ignoring the cost of producing the q character values, and with arbitrary-precision integer arithmetic rather than unit-cost bits). No prime decomposition or divisor list is used. Storage O(qd). B_chi(k)=S_k(qN)/(N S_k(q)), with S_k(q) evaluated by the same unmasked routine N=1.

## 2. First complete original-branch flag evaluated without factoring

Executed code/verify/pr93_vertical_flag_fast_bernoulli.py with Python/SymPy Kronecker symbols. Fast-vs-direct exact integer sum equality for test periods from D=1,-4,-8,-12,-28,-168 and N=1,5,7,11,25,35,49,77 where coprime, at k=1 for D=1 and k=2,4,8 for negative D. At 2P, N=97543, a=168, use odd character D=-168 (same quadratic character on primes dividing N as -a). Full exact evaluations, no integer factorization:
    B_psi(8)/B_psi(4)=90528637867458667204
    v2 of this ratio=2
    sgn(B_1(1) B_chi4(2))=-1, hence eta parity=1.
    original m_F parity=(2+1) mod2=1.
    X* = 2 B_psi(8)/B_psi(4) = 2 mod3.
Local recorded total 0.577 seconds for the full three ratios/sign computation (not process startup); accuracy not inferred from timing. This independently recovers W(2P)=-1 using only gcds, character evaluation, polynomial powers and exact sums, with no input factorization of N. The even-character surrogate X* preserves parity/squareclass, not necessarily the exact m_F or m_F modulo4.

## 3. Scope

A 91-digit N at 9P remains far beyond even the improved linear loop, so this does not establish practical direct modular evaluation at high n. The next mathematical target is an evaluation of the unit residue of the masked sum (or a recurrence for it on the elliptic orbit) that avoids the N-length coprimality scan, not simply increasing r in the flag. No changes to main or PR83.
