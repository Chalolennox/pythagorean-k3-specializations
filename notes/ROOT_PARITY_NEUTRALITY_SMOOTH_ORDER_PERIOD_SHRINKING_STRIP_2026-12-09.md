# Smooth-order saturation bypasses quadratic denominator height

AI-authored; independent review pending. Continues 7242ac6 and b432eaf. Strong neutrality (complete eligible support), original weights p^-2. No new neutral original index or proof of infinitude. Actual container Python/SymPy and Fraction arithmetic using prior neutral_active_100k.json (642 active primes; not regenerated). Main and PR83 unchanged.

## 1. Primitive denominator issue

For each fixed translated sextic point Q-Q0, denominator ideals of x([e](Q-Q0)) are elliptic divisibility sequences. At good primes the minimal positive index of divisibility is the reduction order of Q-Q0, and indices of divisibility are precisely its multiples. Removing repeated powers and retaining exact-order prime ideals gives a support contained in the original denominator radical. The unconditional upper bound log rad(C_e)<=log C_e=O(e²) remains. In particular at prime e the only smaller divisor is1, so primitive extraction by divisibility alone does not furnish a power saving. Existing primitive-divisor results concern existence, not a subquadratic radical upper bound (e.g. Some effectivity results for primitive divisors of elliptic divisibility sequences, https://research-explorer.ista.ac.at/record/12313). No general impossibility of a power saving for the particular sequence is asserted. The new result bypasses the need for one.

## 2. Prime-power-saturated period

Let H(Y)=ceil(Y+1+2sqrt(Y)), and take integer B>=5. Define
 M*_B=product over primes ell<=H(B) of ell^floor(log H(B²)/log ell).
For every p<=B of good reduction, d_p=ord(P mod p)<=H(B), so d_p divides M*_B. Fix a genuinely neutral index n0 (e.g.9 on nP branch, or n0=0 with orbit origin assigned empty support). Examine n=n0+M*_B k, 1<=k<=K. Every low prime p<=B is avoided. For B<p<=B², d_p<=H(B²), hence every ell-primary component for ell<=H(B) divides M*_B. Thus e_p=d_p/gcd(M*_B,d_p) is either1 or has all prime factors >H(B)>B. If e_p=1 then every n in the progression is congruent to n0 mod d_p and no hit is possible by exact neutrality of seed. Every compatible prime in (B,B²] therefore has e_p>B. No translated-torsion certificate, denominator height or independence assumption is needed. Same proof on translated branch with known neutral seed.

Cost: log M*_B<=pi(H(B))*log H(B²)=(2+o(1))B by PNT, since H(B)=B+O(sqrt B), H(B²)=B²+O(B). This is an upper bound, not an asymptotic equality.

## 3. Improved average and shrinking strip

Let a_n=sum eligible p at n p^-2. Compatible hits modulo e_p on the progression lie in at most12 residue classes, so mean incidence <=12(1/e_p+1/K). For p>B² simply bound incidence by1. Therefore
 (1/K)sum_(k<=K) a_(n0+M*_B k)
 <=12(1/B+1/K)sum_(p>B)p^-2 + sum_(p>B²)p^-2
 = O(1/(B² log B)+1/(K B log B)).
For K>=B this is O(B^-2/log B), an improvement on B^-4/3/log B in 7242ac6. Markov shows at least half the indices have at most twice that bound. Uniform local zero law from 5397d0d yields two zeros per such index with height O(1/(B sqrt(log B))), including exact neutral double roots. For integer X and fixed 0<eps<1 choose B=floor(eps log X/4), large enough for Hasse/PNT estimates. Then M*_B<=X^eps and K=floor((X-n0)/M*_B)>>X^(1-eps)>=B for large X. Disjoint local disks lie in the horizontal interval [1/2,X+1/2]. Enlarge constant for open strip. Thus
 N(X,C_eps/(log X sqrt(log log X))) >>_eps X^(1-eps).
This is for SAME original p^-2 function. By exact finite-window formula in b432eaf, U_X'(y)>>X^(1-eps) at a nonzero-height-free boundary y within a fixed factor of this strip. No lower bound at exp(-C X²) or new real zeros.

General p^-sigma, sigma>1: choose Y=B^A with fixed A>=sigma/(sigma-1) and replace H(B²) with H(Y) in period. Cost <=(A+o(1))B. Weighted average <=12(1/B+1/K) O(B^(1-sigma)/log B)+O(Y^(1-sigma)/log Y)=O(B^-sigma/log B) for K>=B. Thus strip height O((log X)^(-sigma/2)/sqrt(log log X)). Reweighting also changes arithmetic separation and does not establish neutrality. This generalization is not used to claim stronger result for original weights.

## 4. Exact numerical check

Actual Python/SymPy primerange, integer exponent multiplication, gcd, exact Fraction sums with /tmp/neutral_active_100k.json. Implementation used slightly more generous integer bound H0(Y)=Y+2+floor(2sqrt(Y)), so H0>=H and same asymptotics. For B in {83,149,307,1000,10000}, constructed M*, checked old active lcm divides it, every low-prime order divides M*, and for both n0=0,9 every e=1 case p<=B² has zero compatible residues; every other e in this range has least prime factor >H0(B). Exact table relative to prior list only (no completeness claim beyond100000). Conditional mean is sum over B<p<=100000 of c_p/(e_p p²), with c_p=# r congruent n0 mod gcd(M,d_p).
B, log10 old M, log10 enlarged M, n0=9 old mean, n0=9 new mean, min compatible residual order within B<p<=min(B²,100000):
83,1.591064607,87.131224853,8.550475937527019e-7,2.638974296960122e-7,163
149,3.038222638,144.746512526,1.3891536654182032e-6,3.185777331059537e-9,283
307,6.612138079,289.373766023,9.127549856181103e-9,2.836720479340884e-9,467
1000,12.757178708,927.233339359,8.766681461514497e-9,6.789968494459084e-10,1151
10000,124.801336658,8955.522783887,1.2334426764659832e-10,2.7817427526924864e-12,10247.
New mean smaller in these rows but no assertion of monotonic conditional means for general nested periods. The large cost in actual period length is important: fixed B comparisons do not guarantee advantage at moderate fixed X. Asymptotic theorem uses worst-case PNT bound, and old actual periods are much smaller than its worst-case estimate. No new exact neutral point.

Replay:
H=lambda x:x+2+math.isqrt(4*x)
M=1
for q in sympy.primerange(2,H(B)+1):
    q=int(q); z=q
    while z*q<=H(B*B): z*=q
    M*=z
for p,d,rs in table:
    g=math.gcd(M,d);e=d//g
    c=sum((r-n0)%g==0 for r in rs)
    if p<=B: assert e==1 and c==0
    elif p<=B*B:
        if e==1: assert c==0
        else: assert min(sympy.factorint(e))>H(B)
    if p>B: mu+=Fraction(c,e*p*p)
All checks passed. Original target infinitely many exact neutral indices remains open. The argument removes low residual orders, not the possibility of an isolated eligible prime of arbitrarily large order.