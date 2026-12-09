# Galois large sieve and stronger selective-saturation zero counts

AI-authored; independent review pending. Continues 7dfc1fc. Original p^-2 function, strong neutrality. No new exact neutral index, no infinitude proof, no effective numerical threshold claimed. Main and PR83 unchanged. This turn inspected actual PDF pp.13–14 (Theorem 3.3 and Remark 3.4) of David Zywina, The large sieve and Galois representations, https://pi.math.cornell.edu/~zywina/papers/LargeSieve.pdf . Arithmetic application below is a new derivation, not a quotation of the fixed-cofactor Koblitz theorem. Actual local Python/SymPy exact Fraction test of finite sieve denominators.

## 1. Uniform growing-cofactor sieve

Let G_q=GL2(F_q) for q outside the fixed exceptional set S_J supplied by Serre's open image theorem for our non-CM J. Use this one fixed independent family of mod-q representations in Zywina Theorem 3.3. They are unramified outside the fixed bad primes and q, and |G_q|<q^4, so r=4. For given B large, L>=1, x=LB<=2B³, define C_q=G_q when q<=2L, and C_q={g: det(I-g)!=0} when q>2L. These are conjugation-invariant nonempty allowed sets; their dependence on B,L is permitted because the theorem's constants depend only on the fixed representation family and r/error parameters, not C_q (see also Remark 3.4(ii)). The sieve sum ranges over squarefree d<=Q supported on q outside S_J and q>2L. For any prime p<=x with some prime ell>B dividing #J(F_p), Hasse implies #J(F_p)=m ell with integer m<=2L. If Q<B, such p satisfies the above sieve conditions for q<=Q (ramified p=q is permitted by the theorem). Thus the rough-order population is contained in Zywina's sifted set. The auxiliary q never equals the large factor ell.

For full GL2 the eigenvalue-one density is delta_q=(q²-2)/((q-1)²(q+1)). The sieve denominator is
 L_sieve(Q)=sum_{d<=Q, squarefree, q|d => q>2L, q notin S_J} prod_{q|d} delta_q/(1-delta_q).
Since delta_q/(1-delta_q)>=1/q, lower bound by the restricted squarefree harmonic sum. Let P_0 be the finite product of primes <=2L and S_J. Decompose each squarefree d uniquely into a*b with a|P_0 and gcd(b,P_0)=1. Then
 sum_{d<=Q} mu(d)^2/d <= prod_{q|P_0}(1+1/q) * sum_{b<=Q,gcd(b,P_0)=1} mu(b)^2/b.
The left side is asymptotic (6/pi²)log Q, and the product is O_J(log(2L)) by Mertens. Therefore
 L_sieve(Q) >>_J log Q / log(2L).
This elementary argument ensures uniformity for growing L; no need to invoke a fixed-cofactor Koblitz asymptotic. If 2L>=Q the bound remains valid (or use trivial prime upper bound).

Unconditionally Theorem3.3(i) with r=4 and error parameter 1 gives Q(x)=c(log x/(log log x)^2)^(1/24), sufficiently small fixed c, and sifted count <=(Li(x)+O(x/log² x))/L_sieve(Q). For B<=x<=2B³, Q(x)<B and log Q(x) asymptotic to (log log B)/24 uniformly. Hence
 A(B,L):=#{p<=LB good: exists ell>B prime, ell|#J(F_p)} <<_J LB/log(LB) * min(1,log(2L)/W),
 W=log log B.
This improves W=log log log B in 7dfc1fc. No GRH or exceptional-zero exclusion needed beyond unconditional theorem as published.

Conditional on GRH for the relevant division-field Dedekind zeta functions, Theorem3.3(ii) and Remark3.4(iv) with r=s=4 bound the numerator by Li(x)+O(Q^13*x^(1/2)*log x). Take Q(x)=x^(1/30), so error=o(x/log x). Then Q(x)<B on x<=2B³ and log Q(x)~log B up to uniform constant factors. Same A(B,L) bound with W=log B. This uses GRH, not ordinary RH for Riemann zeta, and no Artin holomorphy assumption. Both statements for large B and L>=1 with LB<=2B³. Constants uniform in L.

## 2. Transfer to selective saturation and strip theorem

For either admissible W, take L=W/log W, Y=BL. Initial M0 saturates all ell<=H(B) with prime powers up to H(B³). Cost log M0=O(B). Set M=lcm(M0, d_p for good active p<=Y). If d_p does not divide M0 for p<=Y, then some prime ell>B divides #J(F_p). A(B,L)=O(B/log B) by L log(2L)/W=O(1), so adding all these orders costs O(B) in log M. Thus log M=O(B), Y/B tends to infinity.

On progression n=9+Mk, all p<=Y absent (using known exact neutral seed). For Y<p<=B³, residual order e=d_p/gcd(M,d_p) is1 or all its prime factors exceed B. If e=1 seed neutrality prevents hit. Otherwise e>B and p counted by A(B,p/B). Averaged incidence <=12(1/B+1/K). Sum p^-2 over these rough-order primes via dyadic blocks T=2^j Y up to B³; A(B,2T/B) gives <=O(log(2L)/(W Y log B)) because sum (j+log(2L))/2^j=O(log(2L)). For p>B³ use trivial weighted tail O(B^-3/log B). The 1/K contribution can be bounded by all-prime tail O(1/(K Y log Y)). For K>=B²,
 average a_n << log(2L)/(B W Y log B)+1/(K Y log Y)+1/(B³ log B)
 << (log W)^2/(B² log B W²).
Last comparison valid for both W=log log B and W=log B. Markov gives at least half K centers at <=twice this bound. Uniform local zero law gives two zeros per such center, with |Im|<<log W/(B sqrt(log B) W). Choose B a sufficiently small constant times eps log X using log M=O(B). Then K=floor((X-9)/M)>>X^(1-eps)>=B². With N(X,delta) as previous notes, unconditional
 N(X,C_eps log^(4) X/(log X sqrt(log log X) log^(3) X)) >>_eps X^(1-eps).
Here log^(j) means j-fold iterated natural log. Under GRH,
 N(X,C_eps log^(3) X/(log X (log log X)^(3/2))) >>_eps X^(1-eps).
All X sufficiently large positive integers; constants enlarged for open strips. Compared to 7dfc1fc this replaces log^(4) X/log^(5) X saving by log^(3) X/log^(4) X unconditionally. GRH strengthens saving to log^(2) X/log^(3) X. Finite-window exact Jessen derivative theorem yields corresponding derivative lower bounds at a slightly larger zero-free boundary height. No result at e^(-C X²); lower count includes complex pairs.

## 3. Exact finite denominator test

Actual local Python SymPy factorint, mobius, primerange and Fraction arithmetic: with S_J empty for illustrative full-GL2 model (not claiming actual surjectivity at every q), computed three quantities L_sieve, restricted squarefree harmonic sum, full squarefree harmonic sum divided by prod_(q<=w)(1+1/q). Tested exact inequalities L_sieve>=restricted>=quotient for Q=100,300,1000 and w=3,10,30, all pass. Decimal outputs:
Q,w,L_sieve,restricted,quotient
100,3,2.40374462,2.07788878,1.91778357
100,10,1.69058168,1.62662672,1.39838385
100,30,1.28059309,1.26937843,0.98934216
300,3,2.80008418,2.40833303,2.25524371
300,10,1.94783461,1.86966074,1.64444854
300,30,1.49331497,1.47941664,1.16343039
1000,3,3.24725522,2.77403591,2.62119656
1000,10,2.23308016,2.13583331,1.91128916
1000,30,1.67926989,1.66464136,1.35221737.
Replay by exact summation over squarefree d<=Q with all prime factors>w, multiplying (q²-2)/((q-1)²(q+1)-(q²-2)) for each q|d. This checks elementary inequality, not Chebotarev error bounds or full orbit prime support. No new finite-field screen, no new exact neutral point.

## 4. Limitation

This improvement exploits a general upper-bound sieve theorem in place of a single compositum. The large-sieve numerator is controlled uniformly for growing cofactor cutoffs. It does not establish any lower bound on exact neutrality. The remaining isolated eligible primes can exceed the saturation range by exponential height scales. Even GRH for division fields in this argument is insufficient to bridge the shrinking-scale gap; this does not assert that all possible approaches under GRH must fail.