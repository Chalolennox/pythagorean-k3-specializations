# Exceptional primitive order parity: geometric restriction, exact scan and a harmonic-tail criterion

2026-12-17. Proof given (AI-derived), independent review pending. Continues split_ordinary_primitive_harmonic_obstruction.md and relative_selmer_division_clock_zeta.md on PR93. No full-tail, relative-sign or Problem H claim.

## 1. Exact support and further primary exclusion

For J:y^2=x^3-2x^2+2x, P=(1,1), T=(0,0), write r_p=ord(P mod p), s_p=v_p(w_(r_p)), w_m=psi_m(P). The exceptional bit epsilon(r) counts modulo two primes p>=5 with p=3 mod4, r_p=r, and s_p positive even. Thus these primes are a subset of elliptic Wieferich primes (s_p>=2). Equivalently for such good primes [r_p]P reduces to O modulo p^2, not just modulo p; the formal parameter valuation equals the EDS valuation. The even-depth condition is stronger than Wieferich.

If p=3 mod8, T is the unique nonzero rational 2-torsion point over F_p (the other roots are 1+-i). The standard 2-isogeny descent homomorphism J(F_p)->F_p*/F_p*^2 sends P to 1 and T to 2. The latter is a nonsquare for p=3 mod8. If r_p were even, [r_p/2]P=T, contradicting that the image of every multiple of P is trivial. Therefore r_p is odd. In particular the even-order epsilon bits can only arise from p=7 mod8.

On the comparison cylinders A=163 mod510 and B=463 mod510 the common residue mod5 is 3, so the primary exclusion works for q=5 as well as q=17. Every epsilon clock of order divisible by 5 or 17 is inactive. If 3 divides its order it can only occur at n-1, since n=1 mod3. For gcd(r,85)=1, put g=gcd(r,510), which divides 6. The exact conditional incidence of r|n-1 or r|n+1 on either cylinder is (g/r)*(1+1_{3 does not divide r}) (r>2); the residues cannot overlap. This gives a slightly sharper harmonic weighting if needed. The original finite-model argument uses only 17-primary exclusion and remains valid.

## 2. Executed exact scans

New code code/verify/pr93_epsilon_wieferich_scan.cpp (commit b147b3cbd31dd6eb6a5d85f7c8c6efed48d6a310). Executed local C++17 versions with and without independent Jacobian check:
 g++ -O3 -std=c++17 code/verify/pr93_epsilon_wieferich_scan.cpp -o /tmp/eps
 /tmp/eps 1000000
 observed output from both:
 checked=39321 mod8=3: 19652 mod8=7: 19669 exceptional=0
Sieve visits all primes p>=7, p=3 mod4, through 1e6. Finite-field BSGS finds r; independent scalar tests rP=O and (r/q)P!=O for every prime q|r certify exact order. EDS is evaluated modulo p^2 via the standard odd/even recurrences. A second method transforms to X=9x-6,Y=27y, Y^2=X^3+54X+540, P'=(3,27); Jacobian binary multiplication modulo p^2 tests Z=0 and asserts X,Y are units and Z=0 mod p. Since reduction is nonsingular and primitive coordinates at O have X,Y units, vanishing of Z mod p^2 is exactly the depth>=2 test. The two depth tests agreed for every prime. Also every p=3 mod8 had odd r, as proved above. No Wieferich prime of the required class was found, hence all prime-truncated epsilon bits through this cutoff vanish. This does not assert all bits vanish for orders <=1e6.

Separately executed exact factorization through r=18: 44 distinct good primes, every prime factor independently checked by trial division through its integer square root, and products checked. All p=3 mod4 had first valuation 1, so epsilon(r)=0 for r<=18 with NO prime cutoff. Positive control p=29, r=12, s=2, w_12 mod29^3=21025=25*29^2; excluded because p=1 mod4. Thus unrestricted Wieferich primes exist on this very curve; the relevant class exclusion is not a general squarefreeness theorem. Replay using Python+SymPy:
```python
from sympy import factorint
from math import isqrt,prod
w=[0,1,2,3,-20]
for n in range(5,19):
    m=n//2
    w.append(w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2)
seen={}
for r in range(1,19):
    f=factorint(abs(w[r]))
    assert prod(p**e for p,e in f.items())==abs(w[r])
    assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in f)
    for p,e in f.items():
        if p>=5: seen.setdefault(int(p),(r,e))
assert len(seen)==44 and all(e==1 for p,(r,e) in seen.items() if p%4==3)
assert seen[29]==(12,2) and w[12]%(29**3)==21025
```

## 3. A sufficient counting theorem for the exceptional harmonic tail

Let W(X) count primes p<=X with p>=5, p=3 mod4, gcd(r_p,85)=1, and s_p positive even. One may enlarge W to all Wieferich primes in this class for an upper bound. From log|w_r|<=C r^2 (standard canonical height and denominator estimate for fixed integral P), p^2|w_r implies r>=sqrt(2 log(p)/C). Hence
 sum_(r: gcd(r,85)=1) epsilon(r)/r <= sum_(p counted by W) 1/r_p <= sqrt(C/2) sum_(p counted by W) (log p)^(-1/2).
In particular the sufficient hypothesis W(X)<< (log X)^(1/2-delta), delta>0, implies convergence. Partial summation gives for Y>=7
 sum_(p>Y counted by W) 1/r_p << (log Y)^(-delta).
Indeed the boundary W(X)/sqrt(log X) tends to zero and the integral is bounded by int_Y^infinity dt/[t(log t)^(1+delta)]. Under the stronger heuristic W(X)<<log log X, the analogous bound is << log log Y/sqrt(log Y). Neither counting hypothesis is proved or implied by the finite zero scan; the latter reflects a heuristic probability 1/p, not an independence result. The bound supplies true integer-index control: omitted epsilon signs require r_p|n-1 or n+1 and so have global upper mismatch density at most 2 sum_(p>Y counted by W)1/r_p, with no +1 per prime. Parity aggregation can only improve the bound. The index-valuation digit I was already controlled in the preceding note, independently.

For context, conditional lower bounds on non-Wieferich primes (Silverman; Kuehn and Mueller, A height inequality for rational points on elliptic curves implied by the abc-conjecture, https://www.math.uni-hamburg.de/home/js.mueller/abc-elliptic.pdf) are not upper bounds of the required magnitude on W. No GRH consequence for W or full harmonic convergence is asserted. The exact outstanding step is the weighted exceptional population or its parity cancellation. beta and gamma are unaffected by this scan; no global root-number conclusion. No full CI or human review; main and PR83 untouched.
