# Elliptic addition and the two quadratic norm mechanisms (2026-12-06)

AI-authored proof given, independent review pending. Follows ROOT_PARITY_NORM_CLASS_CERTIFICATE_2026-12-06.md. Original nP branch. Investigates whether the elliptic addition law yields a relation in the relative norm-squareclass mechanism. No assertion of global parity distribution, rank conclusion or Problem H. Novelty check against the preceding norm notes, GEOMETRIC_SIDON.md, ARITHMETIC_TRANSLATION_MONOID.md, ISOGENOUS_NEIGHBOUR_PRODUCT_DYNAMICS_2026-12-05.md. The preceding neighbour identities and support intersection bounds are not new results here. Limited repository check, no literature priority claim.

## 1. The chord norm and its exact orbit law

Let x0=1-theta in K=Q(theta), D(theta)=0. Put f(x)=x^3-2x^2+2x, delta=f(x0)=(1-theta)(1+theta^2), gamma=2theta(1-theta^2), L=K(sqrt(delta)), M=K(sqrt(gamma)). Both delta and gamma are nonsquares since both are negative at the positive real embedding theta>1.

Write x_n=x(nP), t_n=u_n/v_n=1-x_n and alpha_n=u_n-v_n theta. Put b_n=x_n-x0=-alpha_n/v_n. For n,m positive the nonvertical chord (tangent for n=m) y=ell(x) intersects at nP,mP,-(n+m)P, with multiplicities. Thus
    f(x)-ell(x)^2=(x-x_n)(x-x_m)(x-x_(n+m)).
Evaluate at x0:
    N_(L/K)(ell(x0)+sqrt(delta)) = b_n b_m b_(n+m)
                                 = -alpha_n alpha_m alpha_(n+m)/(v_n v_m v_(n+m)).
No denominator ambiguity, and each v_n is a square by rational elliptic curve coordinates. No zero b_n since theta has degree six. In the exponent-two quotient K^*/N_(L/K)(L^*), the class of b_(n+m) is the product of the classes of b_n,b_m. Since b_1=theta, [b_n]=[theta]^n. This is an exact period-dividing-two norm-class identity, not a claim that theta's class is nontrivial or that this is the Jacobi period-six law.

The finite-field witness p=47, t=38 has D(t)=0 and D'(t)=14 mod47, delta(t)=21=16^2 and gamma(t)=30 nonsquare (Euler power = -1). The simple root gives an unramified degree-one place of K (47 outside the discriminant support). This distinguishes L and M and proves gamma is not square in L: if it were, its K squareclass would be either 1 or delta. Neither is possible at this place.

At any good prime in the support of alpha_n, delta is a square because the orbit ordinate is rational and nonzero on reduction. The norm condition from L therefore imposes no new valuation restriction at those support primes. In contrast gamma can be either square or nonsquare there.

## 2. An obstruction on the actual orbit

The chord law does not transfer to the eligibility norm quotient. Take n=2,m=3,n+m=5 and p=2851, prime certified by trial division. The primitive sextic values at t_2=3/4,t_3=-40/9,t_5=34440/34969 have residues mod p^2 respectively 8030658,4289052,1465414 (last equals 514*p). The first two are nonzero mod p. The third has exactly valuation one. The root t_5=2083 mod p is ineligible, gamma=156 nonsquare, and delta square. By degree-one unique support, the prime ideal above p belonging to this root is inert in M and the product b_2 b_3 b_5 has valuation one there (all denominators are units at p). It is not an M-norm. In particular the map n->class of b_n modulo M-norms is not a homomorphism, already on these positive indices.

This counterexample concerns the proposed transfer of the chord norm identity, not all possible relations among norm-support dimensions.

## 3. Generic obstruction, not just a counterexample

Let E=J over K and let A be the closed point cut out by x-x0 on E. Its residue field is L; it has degree two because delta is nonsquare, and the zero is simple since delta is nonzero. The function b(Q)=x(Q)-x0 has divisor A-2(O). Let X=E x E over K, F=K(X), and maps pi_1, pi_2, mu=addition. The three divisors A_i=pi_i^{-1}(A), A_3=mu^{-1}(A) are distinct integral prime divisors. For projections they are copies of E_L, and addition is a projection after an automorphism (Q,R)->(Q,Q+R). Distinctness follows because neither coordinate projection nor addition is constant on a generic fibre of either of the other two. Their residue fields are L(E), a regular extension of L because E_L is geometrically integral. In particular gamma is still nonsquare there (L algebraically closed in L(E)). Each is an inert, unramified divisor of F(sqrt(gamma))/F; a field norm has even valuation at each. At A_i the valuation of b composed with its corresponding map is one, and the other two functions have valuation zero (their zero and pole divisors are distinct from A_i). Consequently for a,b,c in Z and k in K^*,
    k*(b o pi_1)^a*(b o pi_2)^b*(b o mu)^c
can be an F(sqrt(gamma))/F norm only if a,b,c all even. Conversely if all even and k=1 this is a norm, being a square. Thus the three norm classes are linearly independent in the generic eligibility norm quotient, even modulo constant classes. The constant extension F(sqrt(delta))/F has the opposite behaviour: the chord norm identity makes their product a norm.

More generally the same argument applies to any finite collection of pairwise nonproportional primitive integer linear forms (a,b) giving maps (Q,R)->[a]Q+[b]R; each can be completed to an SL2(Z) matrix so its A-preimage is integral with residue L(E). For distinct directions these divisors differ, because restriction of another linear form to a fibre is a nonzero multiplication map (hence nonconstant in characteristic zero). No nontrivial product with an odd exponent can be an eligibility norm generically. Directions are considered modulo sign, since x is invariant under negation. This does not concern arbitrary nonprimitive maps or specializations. There is no inference from generic non-norm to individual norm non-membership on every rational specialization.

## 4. Consequence for the search

The chord law is a genuine separate global arithmetic mechanism, but it belongs to the target-coordinate extension. The fixed class-group certificate shows that the eligibility norm-support space is free on split prime support, and the new generic result shows that the ordinary elliptic addition norm does not give relations among those valuation directions. The support of a generic target divisor is inert in the constant eligibility extension; eligible prime directions arise only upon arithmetic specialization. This explains why simple function-field norm identities in the chord operation are not directly useful for the reduced-support rank. It does not rule out a mechanism using specialization, new covers, or another operation than norms of orbit-divisor products.

Next useful target: determine whether relative norm-one generators supported on the split primes of alpha_n can be obtained by a specialization-sensitive construction (rather than a universal chord norm identity). The class group is not the remaining obstruction. No claim that theta is nontrivial in the target norm quotient, that no global root-number law exists, or that this resolves H.

## 5. Reproduction

Python 3 standard library only; actual executed certificate code/verify/norm_addition_certificate.py, output notes/data/norm_addition_certificate_output.txt. Checks both primes by trial division, the simple root and characters, exact rational orbit addition and chord coefficient identity, and the p^2 residuals. Original source SHA256 3d6ecc9d800332dd91775c45ba59e6e531ac13d6610a37721b76cdbbb3f4ce01; stdout 9755fe77bd23d8d91c430cf83ef5551995a3ef051a292cb19d649cb71f24f1fc. No human or CI review. No changes to main, canonical paper or PR83.
