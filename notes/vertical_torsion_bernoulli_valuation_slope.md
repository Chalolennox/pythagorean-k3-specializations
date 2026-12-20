# Nodal torsion ranks from Bernoulli valuation slopes

2026-12-20. AI-derived, independent review pending. Continues vertical_transfer_nodal_torus_four_torsion.md. No proof of eventual sign failure.

## 1. Exact distinct-prime slope

For any odd N and real quadratic (possibly imprimitive) Dirichlet character chi with gcd(N,modulus)=1, put
    L_N(s,chi)=sum_{n>=1, gcd(n,N)=1} chi(n)n^(-s),
    P_chi(j)=product_{p|N}(1-chi(p)p^j).
By deleting Euler factors, P_chi(j)=L_N(-j,chi)/L(-j,chi) whenever the latter denominator is nonzero; more generally take the ratio of the leading Taylor coefficients at any trivial zero. For odd chi, j=2,4 are nontrivial special values (functional equation for the inducing primitive character and the nonzero missing Euler factors at negative integers). For each odd prime p, if chi(p)=+1, v2(1-p^4)-v2(1-p^2)=v2(1+p^2)=1. If chi(p)=-1 both factors have valuation one. Hence
    s_chi := v2(P_chi(4))-v2(P_chi(2)) = #{p|N:chi(p)=+1}.
More generally v2(P_chi(2^j))=v2(P_chi(2))+(j-1)s_chi for j>=1. This counts distinct primes, not multiplicity.

## 2. Apply to the transferred correction

On m=864k+3 write N=|F|/54 and D=4u(u+v), a nonzero integer discriminant, not necessarily fundamental. Its Kronecker character chi_D has the eligibility squareclass gamma on N, since gamma has squareclass u(u+v) by the translated squareclass identity. gcd(D,N)=1. Define chi4=(-4/.). Then r4=s_{chi4 chi_D}, eta=omega(N)-s_{chi4}, |A|=s_{chi_D}. At a sextic prime the tangent relation A=-3r^2/4, B=-r^3/4 implies chi_gamma=(3r/p)=(-3B/p)=(-3t/p), using 1+t^2 of squareclass 2. Thus the r4 criterion is exactly (3t/p)=+1.

On the actual real interval -1<t<0 we have D<0, g_F=g_H=-1 (from the certified sextic/octic real roots), and the vertical sign is +1. Here chi_D is odd, so s_chiD is exactly the valuation slope of two rational special values. Therefore
    W=V=-(-1)^[v2(P_chiD(4))-v2(P_chiD(2))],
    C_O=C_V=(-1)^[v2(P_chiD(4))-v2(P_chiD(2))].
Eventual W=-1 would force the slope even at every sufficiently late visit in this interval. Any odd slope gives original and normalized companion both positive (and both corrections negative). The interval is visited infinitely often by the fixed irrational rotation; odd slopes have not been proved to recur.

On D>0, chi_{-D}=chi4*chi_D is odd and its slope gives r4 itself (the Kronecker characters agree on the odd primes dividing N). Also (-1)^eta=sgn[P_1(1) P_chi4(2)]. Here P_1(1) is the deleted Riemann zeta value ratio at -1; P_chi4(2) is the deleted Dirichlet beta value ratio at -2. Thus
    W=-(-1)^[v2(P_chi_{-D}(4))-v2(P_chi_{-D}(2))] * sgn[P_1(1) P_chi4(2)].
This is an independent exact extraction of the two-rank parity comparison, no full group enumeration. No result about eventual parity equality is assumed.

## 3. Exact factorization-free evaluation via low-degree Bernoulli sums

Use the standard formula L(-j,chi)=-q^j/(j+1) sum_{a=1}^q chi(a) B_{j+1}(a/q), for any period q of chi, primitive or not; reference Szmidt, Urbanowicz, Zagier, Congruences among generalized Bernoulli numbers, Acta Arith. 71 (1995), 273 onward (https://people.mpim-bonn.mpg.de/zagier/files/acta/71-3/fulltext.pdf). For L_N use period M=qN with the identical character masked by gcd(a,N)=1. Let S_j(M) denote the resulting weighted sum with integer polynomial
    j=1: 6a^2-6Ma+M^2;
    j=2: 2a^3-3Ma^2+M^2 a;
    j=4: 6a^5-15Ma^4+10M^2 a^3-M^4 a.
For S_j(q) use the unmasked character. In all cases
    P_chi(j)=S_j(qN)/(N S_j(q)).
All summands are evaluated by gcd, Kronecker symbols and integer arithmetic. Factorization of N or of the discriminant D is unnecessary. The direct algorithm loops over qN residue classes; this is not claimed polynomial time in the bit size. It does not enumerate the nodal group or its torsion points.

Executed exact BigInt Bernoulli sums:
    N=1909, D=-155 (anchor partial modulus 23*83, character of -gamma)
      P(2)=3636864, P(4)=13280736268800, v2=7,9 -> r4=2.
    N=83 and 6889, D=-4: P(2)=6890, P(4)=47458322, v2=1,1 -> split count 0 (both moduli). P_1(1)=-82 -> eta odd.
    N=385,2695,4235, D=-8: P(2)=-156000, P(4)=-22013465280, v2=5,6 -> r4=1 in each case. P_1(1)=-240.
These match the exhaustive modular torus checks in the preceding note. The computations themselves use only Kronecker/gcd and sums, not factorizations. N=1909 is a partial anchor test, not a new complete large-orbit calculation.

## 4. A genuinely structural 2-adic order formulation

Because p^2 belongs to 1+8Z_2 for odd p, the finite product interpolates as a convergent 2-adic analytic function
    E_{chi,N}(z)=product_{p|N}[1-chi(p) exp(z log(p^2))], z in Z_2.
For chi(p)=+1 the local factor has a simple zero at z=0, since log(p^2) is nonzero (p>1, injectivity on 1+8Z_2); for chi(p)=-1 it has value 2. Thus ord_{z=0} E_{chi,N}=s_chi exactly. E(2^j)=P_chi(2^(j+1)). This is the elementary removed-Euler-factor part of a 2-adic L-function interpolation, not a claim that a suitable analytic family across the moving orbit N_k has been constructed. On the common-sign interval -1<t<0, eventual negativity is exactly eventual even order of these local-Euler-factor 2-adic zeros. The rank is now a vanishing multiplicity; the missing input is a theorem constraining the multiplicities across distinct k, not a more precise real spectral variance. No independence or uniform convergence across the moving prime support is assumed.

## 5. Fixed marked-point torsion does not supply such a constraint

At the algebraic node r=3B/A, r^6+9r^4=16. The degree-six field generated by r equals the t-root field (t=-r^3/(4-3r^2)), since the sextic D(t) is irreducible. For the marked x=2 point, nodal slope s satisfies s^2=2+2r, and its torus coordinate is (s+sqrt(3r))/(s-sqrt(3r)). At the positive real node 1<r<sqrt(2), take positive s and sqrt(3r): s^2-3r=2-r>0, so this ratio is real >1. All choices of sign give it or its inverse. Hence it is not a root of unity in the algebraic nodal field. Its finitely many algebraic conjugates also are not roots of unity. For any fixed integer m>0, the nonzero algebraic norm of numerator^m-denominator^m (cleared fixed denominators) confines primes where the marked point has order dividing m to a finite explicitly computable set. This excludes a uniform fixed torsion-order identity for the marked point as a source of rank restrictions. It does not exclude other relations in the finite norm-one groups or constrain their rank parity by itself.

No new factorization of a full orbit modulus or proof of sign infinitude. No edits to main or PR83.
