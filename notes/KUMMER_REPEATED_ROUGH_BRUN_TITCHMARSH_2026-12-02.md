# Repeated rough primes: Brun–Titchmarsh logarithmic summability

Proof given, human review pending. Complements KUMMER_REPEATED_ROUGH_HASSE_CONGRUENCE_SIEVE_2026-12-02.md and KUMMER_SMITH_ROUGH_AND_SPARSE_SIEVE_2026-12-02.md. New unconditional partial summability result and conditional wider-cofactor corollary. No closure of the generic valuation (0,0), the full repeated-prime case, (L), (PG), (M), S2 or Problem H. No numerical computation claimed. No PR83 modification.

## 1. Two logarithms in the borderline counting estimates

Let N_p=#J(F_p), d=d_p, and N_p/d=cq^2 with q prime. Let X<p<=2X, Y<q<=2Y, where Y=X^1/4 times fixed powers of log X (upper and lower bounds). Count pairs (p,q) for either of the conditions q^3|N_p, or q^2|N_p and p=1 mod q. These contain respectively the valuation cases (v_q(d),v_q(p-1))=(1,0),(0,1); exact valuation restrictions are unnecessary.

Use the short-interval Brun–Titchmarsh inequality of Montgomery–Vaughan (The large sieve, Mathematika 20 (1973), 119–134): for coprime a,m and H>m, pi(z+H;m,a)-pi(z;m,a) << H/[phi(m) log(H/m)]. Modulus one is permitted. See also https://ford126.web.illinois.edu/sieve2023.pdf, section on Brun–Titchmarsh.

By Hasse, N_p lies in an interval of length O(X), and each possible group order n confines p to |p+1-n|<=2 sqrt(2X), an interval of length H=O(sqrt X), chosen with H comparable to sqrt X. In case q^3|N_p the number of possible n is O(X/q^3+1)=O(X/q^3), since q^3=X^(3/4+o(1)). For each n the number of primes in the Hasse interval is O(sqrt X/log X) by modulus-one Brun–Titchmarsh. In case q^2|N_p and p=1 mod q, the number of possible n is O(X/q^2), and the number of primes per interval is O(sqrt X/(q log X)), because q=X^(1/4+o(1)) and log(H/q) is comparable to log X. Thus both cases have O(X^(3/2)/(q^3 log X)) primes per q. There are O(Y/log Y) candidate primes q, with log Y comparable to log X. The resulting uniform bound in either case is
B(X,Y) << X^(3/2)/(Y^2 (log X)^2).
No distribution assumption on a_p, Kummer image, accessibility, or GRH is used. Counting overlaps only increases the upper bound.

## 2. Weighted summation without extra log-log loss

Fix A,B>=0, and restrict d to sqrt(X)/log^A X <= d <= sqrt(X) log^A X and c<=C=log^B X. More generally the upper bound on d can be any fixed polylogarithmic multiple of sqrt X. In a dyadic order band D<=d<2D, Hasse and N_p=cdq^2 give q^2 >= const X/(CD), and q^2<=const X/D. Partition the possible q into dyadic intervals Y<q<=2Y, starting at Y comparable to sqrt(X/(CD)) (adjust endpoint constants). All these Y are X^1/4 times bounded powers of log X. By the preceding estimate, summing the geometric series in Y^-2 costs no log-log factor:
#pairs in this D band << X^(3/2)/(log X)^2 * CD/X = C sqrt(X) D/(log X)^2.
Multiplication by D^-2 gives inverse-square mass << C sqrt(X)/(D (log X)^2). Sum over dyadic D starting at D0=sqrt(X)/log^A X; again the geometric series in D^-1 costs no log-log factor. Thus
sum_{p~X, eligible repeated-prime representation, u+v=1} d_p^-2 << (log X)^(A+B-2).
Here eligible repeated-prime representation means only the displayed d,c,q ranges and one of the stated valuation cases; no active-point condition is needed. Counting pairs instead of distinct primes is safe. Hence if A+B<1, the contribution summed over X=2^j converges by comparison with sum j^(-2+A+B).

Together with the previous unconditional Hasse congruence result for u+v>=2, this proves summability of all near-critical cq^2 configurations with v_q(d)+v_q(p-1)>=1 and A+B<1. In particular bounded c and any A<1, or bounded c with d comparable to sqrt p, suffice. No result for u=v=0 is claimed. At A+B=1 the derived harmonic majorant is insufficient, not a proof of divergence.

## 3. Conditional corollary with arbitrary fixed polylogarithmic cofactor bound

Retain the original fixed polylogarithmic bound c<=log^B X, with arbitrary fixed B, and assume the archived finite-index joint adelic affine image and Dedekind zeta GRH for the torsor orbit fields. Restrict to active primes so that for an accessible candidate U the joint quotient Q_p=J(F_p)/<P,U> has order R=N_p/d. Write its Smith invariants a|b, R=ab.

Let A<3/8. Choose positive constants L,M with 3L>2A, M>A, and A+L+M<1. Such choices exist because A+2A/3+A=8A/3<1. Apply the archived Smith sieve (same assumptions) to discard a>=log^L X: its dyadic mass is O(log^(-1-3L+2A+eps L) X + X^(-1/4+O(eps)) polylog X), summable for sufficiently small eps. For the remaining primes a<log^L X, so q does not divide a for large X. Since R=cq^2 and q is larger than every divisor of the original polylogarithmic c, the second Smith invariant is b=s q^2 with c=a s. In particular s is a positive integer dividing c.

If s>=log^M X, then s is an actual divisor of b in [log^M X, X^(1/4-delta)] for any fixed delta in (0,1/12), for sufficiently large X. The archived composite near-critical log-band sieve discards this case with summable mass (take its lower-modulus exponent M>A and eps sufficiently small). Its upper bound for the dyadic mass is O(log^(-1-2M+eps M+2A) X+X^(-c0)polylog X) with c0>0.

Outside these two already summable subclasses, c=a s < log^(L+M) X. Apply section 2 with B replaced by L+M, using A+L+M<1. It follows that under the archived assumptions all repeated-prime active configurations u+v>=1 are summable in the near-critical order band with A<3/8, for arbitrary fixed original B. The u+v>=2 cases also follow directly from the earlier unconditional Hasse congruence result regardless of A,B. The finite union over eligibility fields in the previous sieve arguments is harmless.

This uses the two distinct small-factor cutoffs L and M rather than the common cutoff of the original rough-index reduction. It is a conditional theorem only in the corollary; sections 1–2 are unconditional. It does not close the wider lower-order band for A>=3/8, nor the generic u=v=0 repeated-prime case even in the narrow band. No claim concerning cq or distinct cqr is made.

## Verification
Self-contained counting and weighted-summation proof modulo classical Brun–Titchmarsh and, for section 3 only, the two archived conditional sieve estimates. No executable numerical calculation is required or claimed. Human review pending.
