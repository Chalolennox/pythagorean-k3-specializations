# Specialization-sensitive genus-rank comparison (2026-12-06)

AI-authored deduction, independent review pending. Continues ROOT_PARITY_ADDITION_NORM_SEPARATION_2026-12-06.md and ROOT_PARITY_NORM_CLASS_CERTIFICATE_2026-12-06.md, original nP branch only. Uses their established inputs subject to review. No root-number distribution or rank theorem. The new invariant concerns the odd-valuation part of the eligible support, with the even-valuation term retained exactly.

## 1. Varying quadratic fields

K=Q(theta), D(theta)=0, gamma=2theta(1-theta^2), M=K(sqrt(gamma)). Put b_n=theta-t_n=x(nP)-(1-theta)=-alpha_n/v_n. The denominator v_n is a rational square, so use the integral squareclass representative a=v_n theta-u_n. Set A_n=K(sqrt(b_n)), B_n=M(sqrt(b_n)). The positive real embedding theta>1 has b_n>0 (x_n>0), gamma<0; hence b_n is not in the squareclass of gamma. If b_n is a square in K there is no odd-valuation contribution, and W_n=(-1)^c_n^+; no quadratic genus formula is used in that case. Otherwise A_n/K and B_n/M are quadratic, B_n/A_n is also quadratic, and B_n/K is biquadratic. Let S consist of the seven primes above 2,3,23, S' their extensions in M, and in all other fields invert all primes above the same rational primes.

At a prime q of K outside S, the parity of v_q(b_n) equals that of v_q(alpha_n). The previously established unique degree-one support property of alpha_n and the denominator square imply that the odd valuations of b_n correspond exactly to good rational prime divisors of F_n with odd multiplicity. At such places A_n/K ramifies. Since M/K is unramified outside S, B_n/M ramifies at each prime above q, regardless of whether q splits or is inert in M. Conversely even valuations outside S are unramified, including the case of negative even valuations. Writing tau_F for the number of finite ramified places outside the inverted set in the corresponding varying quadratic extension of F, tau_M-tau_K is exactly the number of eligible primes of odd multiplicity.

## 2. Genus formula and actual relative class-group invariant

Use the S-version of Chevalley's ambiguous class number formula, e.g. Li and Zhang, The 3-class groups of Q(cuberoot(p)) and its normal closure, arXiv:2010.05138v2, section 2.1, equation (2.1) and Proposition 2.1. Let h_2(E) mean dim_F2 Cl_S(E)/2, not log2 of the whole 2-primary class number. For F=K or M let E=A_n or B_n respectively. Let a_F count nonsplit finite places in the inverted set of F together with the real places becoming complex; let u_F=log2[O_{F,S}^*:O_{F,S}^* intersect N_(E/F) E^*]. Chevalley gives
    |Cl_S(E)^Gal(E/F)| = |Cl_S(F)| 2^(tau_F+a_F-1-u_F).
Since Cl_S(F) is odd by the previous certificate, conjugation acts by inversion on the 2-primary part of Cl_S(E): c*sigma(c)=j(N c) is trivial there. Thus its invariant subgroup is exactly its 2-torsion, of size 2^h_2(E). Taking the 2-part gives
    h_2(E)=tau_F+a_F-1-u_F.
Consequently
    W_n=(-1)^(rho_n - Delta_a + Delta_u + c_n^+),
    rho_n=h_2(B_n)-h_2(A_n),
    Delta_a=a_M-a_K, Delta_u=u_M-u_K.
Here c_n^+ is the count of positive even eligible valuations; the prime 23 is ineligible when it divides F_n and is excluded from both good-support counts. All class groups are ordinary S-class groups, not narrow ones.

In fact rho_n is nonnegative and is the dimension of the kernel of the norm map Cl_S(B_n)/2 -> Cl_S(A_n)/2. At the positive real embedding of K, A_n is real and B_n/A_n becomes complex, whereas the ordinary S-Hilbert class field of A_n stays real there. The quadratic extension B_n/A_n is therefore disjoint from that class field. Chebotarev gives a prime outside S in every prescribed S-ideal class of A_n that splits in B_n; a prime above it has norm that prime. Hence the norm on S-class groups is surjective, also modulo 2. This is an independent class-group characterization of rho_n, not an estimate of its size.

## 3. Explicit exceptional-place correction, all indices

At a finite or real place v of K in the exceptional set, write its contribution to Delta_a as follows. If gamma is locally square, M has two places above v and the contribution is +1 when b_n is locally nonsquare, 0 otherwise. If gamma is locally nonsquare, M has one place above v; the contribution is -1 when [b_n]=[gamma] locally, 0 otherwise. Complex places contribute zero. This follows from the kernel of squareclass restriction to a quadratic extension, including C/R.

At primes above 2 and 3 gamma is nonsquare. The integral representative of b_n is A+V(theta-1) where A,V are coprime integer squares (square x-coordinate and denominator on the orbit, canonical F.53). It is a unit at 2,3 since F_n is prime to 6. For each prime above 2, test all primitive square residue pairs modulo 8 giving a unit, and for each above 3 test the corresponding pairs modulo 3. The exact local certificate below checks that none yields the gamma squareclass. Sufficiency of these moduli: at 2 the ramification index is two and unit congruence modulo q^5 determines squareclass by Hensel, while 8 is in q^6; at 3 unit residue mod q suffices. Hence Delta_a at 2 and 3 is identically zero. This is a finite exhaustive local certificate, not a periodicity inference from sampled indices.

At 23 the three primes of K are the simple roots theta=-5,+5 and the degree-two ramified prime with residue theta^2=-9. Gamma is nonsquare at -5 and square at the other two (checked exactly). Modulo 23 the orbit has order 10 and t residues for indices 1..10 are 0,18,16,22,1,22,16,18,0,pole. At poles b_n=x_n+theta-1 is a local square at all three primes (x_n is a square and the quotient by x_n is 1 modulo the prime). At finite t other than 18, the correction is
    1_(Legendre(5-t)=-1)+1_(Legendre(t^2+9)=-1)-1_(Legendre(-5-t)=-1),
where the degree-two residue test uses the finite-field norm. At t=18 the first two indicators both equal one. At the remaining prime, e=v_23(F_n)>=1 equals v_q(b_n). Since D'(-5)=9 mod23 and b_n=theta-t_n, the Legendre symbol of the normalized b_n unit is minus the symbol of F_n/23^e (denominators contribute squares). Thus b_n has gamma squareclass exactly when e is even and Legendre(F_n/23^e,23)=+1. The total correction is
    d23(n)=1 for n=+/-1 mod10;
    d23(n)=2-1_(e even and Legendre(F_n/23^e,23)=+1) for n=+/-2 mod10;
    d23(n)=0 otherwise.
At infinity theta>0 gives b_n>0 and gamma<0, so contributes zero. At theta<0 gamma>0 and b_n<0 iff F_n<0, giving contribution 1 in that case. Therefore
    Delta_a = d23(n)+1_(F_n<0).
The real sign is already given by the known elliptic rotation. This exact expression again sees the normalized 23-adic unit, but now as an exceptional-place term of genus theory.

## 4. Six genuinely relative unit-squareclass directions

The squareclass dimensions of the fixed S-unit groups are 11 for K (signature 2,2; seven inverted primes), and 16 for M (signature 2,5; nine inverted primes since two of seven split). The map of these spaces has kernel span(gamma), hence image of dimension 10. It follows that exactly six additional independent unit squareclasses must be considered over M. By the Hasse norm theorem u_F is the rank of the matrix of quadratic Hilbert symbols (unit,b_n)_v at all exceptional and ramified places; other entries are trivial. If s_n is the rank of the K matrix restricted to rows at places split in M, the restriction of the M matrix to the image of K-units has exactly rank s_n. Indeed at a nonsplit place restriction multiplies the Brauer invariant by the local degree two, killing a quadratic Hilbert symbol, whereas split places duplicate the original row. Thus u_M=s_n+d_n with 0<=d_n<=6, and Delta_u=d_n-(u_K-s_n). This is a fixed-dimensional unit obstruction, not a solved parity or a claim of constant rank. The new six directions are the quotient of the M-unit squareclass space by the image of K-units; a choice of lifts is not canonical.

## 5. Interpretation and next target

The specialized degree-12 field A_n can be represented by D(z^2+t_n) when b_n is nonsquare; its compositum B_n with M is degree 24. Genus theory converts eligible odd support into the relative mod-two norm kernel on their class groups, a genuine specialization-dependent invariant. The fixed class-group obstruction was eliminated earlier, but these class groups vary with n. Neither rho_n nor the two unit norm indices have been computed here; evaluating them by genus theory using ramification would simply recover prime-factor information. There is no claim of a factorization-free algorithm or of a parity law. The even-valuation term c_n^+ is not removed by the quadratic extension and cannot be dropped. A meaningful next investigation is to construct a certified fixed M S-unit squareclass basis (six new directions beyond the K image), and compute the class-group norm kernel independently for a few tractable specialized fields, then assess whether the orbit induces further arithmetic constraints. No new synchronization hypothesis.

## 6. Reproducibility

Executed Python 3/SymPy 1.14.0 code/verify/genus_local_correction.py 40. It computes the maximal order and exact ideal lattices, uses residue enumeration and the local square tests from the preceding class certificate, exhausts the square residue pairs at 2 and 3, verifies the finite-field 23 table, and compares the general formula against direct local squareclass tests for n=1..40. All PASS; no factorization of F_n, no class group or unit norm rank computation for the varying fields. Source SHA256 d23eac4ce6784d9d668aa6e8f83c4c50971f2f853f7abf66bcc55dd47f426889, stdout SHA256 5828f828e272761eb55bc9bc29883a470d924dc1fc20e28d5b1a0e5de812b848. Main, canonical paper and PR83 unchanged. No human review or CI.
