# Joint bridge: finite reciprocity and norm-preserving principal-ideal obstruction (2026-12-05)

AI-authored proof given, independent human review pending. Follow-up to JOINT_BRIDGE_RESEARCH_TRAJECTORY_2026-12-05.md and JOINT_BRIDGE_DIHEDRAL_TWIST_2026-12-05.md. This is a limitation theorem for a larger class of ideals, not an orbit-level impossibility theorem or a result on H/H^-. No computational run needed for the class-field argument.

## 1. Notation and precise scope

K=Q(theta), D(theta)=0, D=t^6-30t^4-24t^2-1, k=Q(s), s=theta^2, beta=theta(-theta^3+30theta+2), gamma=2theta(1-theta^2). Let L=K(sqrt(69),sqrt(beta)), the biquadratic stabilizer field from the preceding notes. For a good prime ideal p of K write x,y in F2 for its two character bits. On integral ideals coprime to a fixed finite exceptional set, define the multiplicative signs

    I(a)=prod_{p|a} (-1)^{1_{Frob_p(L/K)=1} v_p(a)}
    Q(a)=prod_{p|a} (-1)^{x(p)y(p)v_p(a)}.

For alpha_n=u_n-v_n theta, at good rational primes dividing its norm the residue degree is one and exactly one prime ideal above the rational prime divides alpha_n. Thus these signs are respectively the original identity-population parity and the original mixed-bit parity on such ideals. This uses the local monogenicity and uniqueness proved in the cubic norm note.

A finite local rule here means a rule determined by congruences to fixed finite precision, exact valuations at a fixed finite set of primes, and archimedean signs. It may also use products of Frobenius class functions normalized to +1 at the identity in any fixed finite list of extensions. This does NOT mean a rule allowed to inspect the complete list of Frobenius classes of actual prime factors: that list trivially determines both targets. Nor does it include rules explicitly using the index n or the exact two-dimensional pencil coordinates.

## 2. Identity obstruction by ray classes

Fix an arbitrary integral modulus m of K containing the desired finite local places to sufficient depth, with all real embeddings in its infinite part. Let H_m/K be its ray class field. Enlarge the finite compositum L H_m by any desired finite list of Galois extensions over K. Take a rational prime p totally split in a normal closure over Q of that compositum, outside a specified finite set (Chebotarev). A prime ideal q of K above p then has degree one, has identity Frobenius in all the extensions, and belongs to the trivial ray class. Consequently q=(pi) for an integral generator pi congruent to 1 modulo the finite part of m and positive at every real embedding.

For any fixed nonzero integral alpha, choose p not dividing its norm. The perturbation alpha -> alpha*pi preserves the prescribed local data, the sign at every real embedding, and every product of the additional normalized Frobenius class functions. It adds exactly one new prime ideal, of degree one, and its rational norm is p. Therefore I((alpha*pi))=-I((alpha)). If alpha has only degree-one prime support and at most one prime over each rational prime, so does alpha*pi.

This disproves a universal finite-local rule for I on principal ideals even with these degree-one/unique-prime conditions. It does not prove the same statement on the orbit or even on the pencil u-v theta, which multiplication need not preserve. Choosing the modulus can preserve arbitrary prescribed finite local unit characters as well as valuations; normalized units at fixed valuations are preserved by choosing the precision large enough.

## 3. Mixed-bit obstruction, and general criterion

Let H_m/K be as above. Choose lifts g,h in Gal(L H_m/K) whose images in Gal(L/K)=F2^2 are (1,0),(0,1). Choose three distinct good degree-one prime ideals q1,q2,q3 whose Frobenius classes in the compositum are those of g,h,(gh)^(-1), respectively. Chebotarev gives infinitely many choices for each; prime ideals of residue degree >=2 over Q contribute O_K(sqrt(X)) up to norm X, hence do not exhaust a positive-density Chebotarev set. Choose distinct rational primes below them. The Artin symbols in the abelian field H_m multiply to one, so q1 q2 q3=(a) with integral a congruent to 1 modulo m and totally positive. Its original mixed bit is odd: the three L images are (1,0),(0,1),(1,1). Hence Q((a))=-1 whereas Q((1))=+1.

The same argument applies to the mixed bit of the twisted D4 quotient if that extension exists. A central-square Frobenius invariant is not a global ordinary reciprocity law for the principal ideal.

More generally let F/K be any finite Galois extension and f:Gal(F/K)->{+1,-1} a conjugacy-invariant function, extended multiplicatively to prime-to-S ideals by Frobenius. Then its ideal sign is a function of some ray class for all such ideals if and only if f is a group character. Necessity: enlarge the ray modulus to include S and ramified primes. A single completely split principal ray prime gives f(1)=1; a pair with lifts g and g^(-1) gives f(g)f(g^(-1))=1; a triple with lifts g,h,(gh)^(-1) gives f(gh)=f(g)f(h), by the same construction in the compositum. Sufficiency: a character factors through an abelian subextension and is an Artin character of its conductor ray group. If a finite local law is asserted only on principal ideals, it must be trivial on the principal ray subgroup (compare with the unit ideal), so the same necessity proof applies. All counterexamples can be chosen with squarefree ideal norms and degree-one support. No density or parity statement about our orbit follows.

## 4. Strengthening: simultaneous norm conditions can be preserved

The preceding identity obstruction survives any fixed finite family of field-norm membership restrictions. Let M/K be finite Galois containing L, K(sqrt(gamma)), all desired auxiliary fields, and the extensions whose norms to K are imposed. To preserve conditions on norms down to k, also include their defining extensions over k in M (or their compositum with K). Choose a rational prime p splitting completely in the normal closure over Q of the ray class field of M with finite modulus m O_M and all real embeddings. Take a prime Q above p, principal with integral generator rho congruent to 1 modulo m O_M and totally positive. Put pi=N_{M/K}(rho). By ideal norm functoriality,

    (pi)=N_{M/K}(Q)=q,

a single degree-one prime of K over p. Norm congruence gives pi=1 mod m (locally multiplication by rho is the identity modulo the modulus); positivity at real embeddings follows from positivity at real extensions and positive conjugate-pair products. For every intermediate field E, pi=N_{E/K}(N_{M/E}rho). Similarly N_{K/k}pi=N_{M/k}rho is a norm from any intermediate extension over k contained in M, by transitivity. Thus multiplication by pi preserves the stated norm memberships, even though their witnesses can change.

The actual orbit has the following simultaneous restrictions. The descent square condition gives x(nP)=a^2/b^2 with coprime integers a,b and v_n=b^2, u_n=b^2-a^2. Because y^2=x(1+t^2) and x is a nonzero square, u_n^2+v_n^2=c^2 for an integer c. For alpha=u_n-v_n theta,

    -alpha = a^2-(1-theta)b^2 = N_{K(sqrt(1-theta))/K}(a+b sqrt(1-theta)),
    N_{K/k}alpha = u_n^2-v_n^2 s = c^2-v_n^2(1+s)
                = N_{k(sqrt(1+s))/k}(c+v_n sqrt(1+s)).

The displayed quadratic norm formulas are for the nontrivial quadratic extensions; if a defining squareclass is trivial, the corresponding membership restriction is vacuous. These restrictions are already reflected in the candidate radical conditions; the new result is their simultaneous preservation under the perturbation. It does NOT preserve the shared witnesses a,b,c or the exact coefficient and elliptic-orbit identities.

Take alpha=alpha_n and include these fields in M. Then alpha*pi satisfies the same norm memberships, exact valuations at all fixed local primes, the same real signs, the same two reciprocity character products C and S, and the same eligibility Jacobi sign on its prime ideal support. In fact the new q splits completely in K(sqrt(gamma)), so its eligibility character is +1 and its valuation is one. The ideal analogue of W (distinct eligible rational prime factors, unique degree-one support at good primes) flips, while the even-positive-valuation correction is unchanged. Any exceptional factors of alpha can be left unchanged. Accordingly the joint bridge flips too. This shows that even the principal ideal, degree-one support, local reciprocity data, eligibility norm conditions and even-valuation correction taken together cannot force the complete bridge on this enlarged domain.

## 5. Consequence for the next investigation

The preceding obstruction is not a claim that finite Galois techniques are useless: they do give the proved local mechanisms, quadratic reciprocity products, and algebraic constraints. It rules out an ordinary finite-local evaluation of either residual non-character sign on all such ideals. One must use the actual pencil u-v theta and/or the elliptic orbit, not merely replace the biquadratic extension by larger finite fields or add independent field-norm membership conditions. A viable next target is the shared-witness relation in the two norm representations (v=b^2, u=b^2-a^2, c^2=u^2+v^2) together with the addition law of J. The perturbation above does not stay in that thin set; no orbit-specific obstruction or parity theorem has yet been proved.

Standard inputs: ray class field reciprocity (Romyar Sharifi, Algebraic Number Theory, chapter 7, https://www.math.ucla.edu/~sharifi/notes/algnum-ch07.html) and Chebotarev density (identity and general conjugacy classes). All other deductions given above. No new numerical scan, no CI/human certification, no change to the canonical paper or PR83.
