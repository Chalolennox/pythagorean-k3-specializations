# Joint support: relation-content height sieve

Proof given, human review pending. Complements KUMMER_JOINT_SUPPORT_BOUNDED_COFACTOR_REDUCTION_2026-12-02.md and KUMMER_RELATION_LATTICE_BALANCE_2026-12-01.md. Uses characteristic-zero independence of P,U over fixed eligibility field, archived candidate independence certificate. No GRH or affine-image assumption for the new height estimate. No full support, S2 or Problem H. No numerical computation.

## 1. Short relation content

At a degree-one good prime p of the fixed field put D_p=|<Pbar,Ubar>|, R_p=N_p/D_p, and Lambda_p=kernel(Z^2 -> <Pbar,Ubar>). Its determinant is D_p, whether or not U is accessible. Fix Euclidean shortest nonzero v=(a,b) in Lambda_p (ties may be broken arbitrarily). Let g=gcd(|a|,|b|)>0 and w=v/g primitive. The order of the reduction of W=w_1 P+w_2 U equals g: it divides g, and any smaller positive order h would give a shorter nonzero relation hw, impossible. No assumption that g is prime.

For T>=2, S>=1 and 1<=L<=C sqrt T, count primes in (X,2X] with D_p<=T and a nonzero relation v of norm <=L and content >=S. Each nonzero v gives a characteristic-zero non-torsion point by independence; its logarithmic denominator ideal norm is O(1+||v||^2), hence O(L^2) for L>=1. Each prime above a rational p~X where it reduces to O contributes at least log X to this denominator norm; finite field degree and choice of prime cause no difficulty. The number of integer vectors of length <=L and gcd>=S is at most
sum_{ceil S<=g<=L} #{0!=w in Z^2: ||w||<=L/g}
<< L^2 sum_{g>=ceil S} g^-2 << L^2/S.
Here L/g>=1 so the lattice point bound is uniform; if S>L the set is empty. Counting nonprimitive w as well only enlarges the bound. Summing denominator log norms yields
#{p~X: D_p<=T, exists such v} << L^4/(S log X).
The D_p restriction is not needed for this bound when L fixed; it permits the choice L=C sqrt T by Minkowski for shortest vectors. Thus
#{p~X: D_p<=T, content(v_shortest)>=S} << T^2/(S log X).
This is a genuine sparse-vector saving over the rank-two T^2/log X bound, not an independence or equidistribution statement about the content distribution.

## 2. Consequence for the joint support upper boundary

If a prime q|R_p satisfies q>=Y, then D_p<=N_p/Y<<X/Y. For content(v_shortest)>=X^eta with fixed eta>0, the normalized prime count (divide by X/log X) is O(X^(1-eta)/Y^2). Thus density zero for q>=X^(1/2-eta/2+eps), fixed eps>0. More generally if content>=D_p^theta, fixed 0<theta<=1/2, dyadic subgroup-size bins T/2<D_p<=T give count O(T^(2-theta)/log X). Sum geometric bins up to O(X/Y), including bounded sizes separately, to obtain normalized O((X/Y)^(2-theta)/X). The upper support cutoff is therefore (1-theta)/(2-theta), strictly less than 1/2. For theta=1/4 it is 3/7; theta=1/3 gives 2/5; theta=1/2 gives 1/3. No claim that this content condition is typical or holds for isolated prime events R_p=cq.

## 3. Subgroup Smith invariant corollary

Write <Pbar,Ubar> = Z/s x Z/t, s|t. The Smith normal form of Lambda_p shows Lambda_p subset s Z^2: if its basis matrix is A, the gcd of all entries is s, invariant under unimodular row/column operations. Thus every relation vector has content at least s and in fact divisible by s. In particular the bounds in section 2 apply if s>=D_p^theta or s>=X^eta. The s here is the smaller invariant of the generated subgroup, NOT the smaller invariant of the quotient Q_p considered in the bounded-cofactor note. In the accessible case the subgroup is cyclic so s=1; this Smith corollary does not then apply, though the shortest-vector content can still be large.

## 4. Scope and remaining obstruction

The bound also combines with the existing skew-lattice sieve: for ||v||<=T^beta and content>=T^theta in a dyadic subgroup-size bin, the count is O(T^(4 beta-theta)/log X), by section 1. This is a direct sparse-vector extension, not a new arithmetic estimate for balanced primitive lattices. In particular the generic isolated R_p=cq event imposes no proved growing lower bound on relation content or subgroup Smith invariant. The argument does not move the general upper cutoff; it eliminates a further explicitly defined subclass and identifies primitive or small-content balanced relations as the remaining height obstruction. All statements extend by finite union over candidates and fixed eligibility fields. No numerical execution; no PR83 modification. Human review pending.
