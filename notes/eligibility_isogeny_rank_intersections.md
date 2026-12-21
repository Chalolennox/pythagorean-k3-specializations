# Eligibility descends to a common isogeny and admits rank intersections

2026-12-21. Unconditional. Independent review pending. This concerns the eligibility part of the correction (and the two torsion-translated orbit branches), not the ordinary companion twist at the same parameter.

## 1. Exact common square class
On J: y^2=x(x^2-2x+2), t=1-x, write gamma=2t(1-t^2)=2x(x-1)(x-2). The nontrivial 2-torsion translate has x'=2/x and t'=(t+1)/(t-1). Direct substitution gives gamma(t')/gamma(t)=4/x^4. Thus the two branches have exactly the same eligibility quadratic character, at any prime where the relevant normalized symbols are defined. At p>=5 dividing the sextic of either branch its gamma value is a p-adic unit because D(0)=-1,D(+-1)=-54.

The 2-isogeny phi:J->L has X=x-2+2/x, Y=y(1-2/x^2), L:Y^2=X^3+4X^2-4X. The identity gamma=2x^2(X-1) gives the common square class [gamma]=[2(X-1)]. phi(P)=R=(1,-1) is nontorsion; both P and P+T map to R.

## 2. Rank intersection for the actual eligibility class
For fixed nonzero signed squarefree d, [gamma]=d means X=1+2d u^2 for nonzero rational u. Therefore Y^2=1+14d u^2+28d^2 u^4+8d^3 u^6. This is a smooth genus-2 hyperelliptic curve (the cubic on L is squarefree and has nonzero value at X=1). Its two elliptic quotients are L and
    L_d: V^2=Z^3+8d Z^2-16d^2 Z = L^(2d),
with Z=u^-2+2d, V=Y/u^3. Their intersection relation is
    (X-1)(Z-2d)=2d.
The omitted zeros/infinities are finite; the genus-2 curve is recovered generically by u=2dY/((X-1)V). Faltings (or Mordell-Lang on the product of their finite-rank groups) gives finitely many rational solutions per fixed d. Thus every fixed eligibility quadratic field occurs at finitely many orbit indices, unconditionally, on either branch.

There are two explicit rank-zero exclusions. For d=+-1, L_d has a=+-8,b=-16. In the standard 2-isogeny descent, the squareclass image alpha on L_d is contained in {1,-1,2,-2} and contains {1,-1}. The class 2 would require primitive M,e and integer N satisfying N^2=2M^4 +-8M^2e^2-8e^4. If M is odd this is 2 mod8; if M even then e odd and it is 8 mod16. Both impossible. Hence |alpha|=2. Its 2-isogenous curve has a'=-16d,b'=128; the quadratic factor is everywhere positive on R (discriminant -256), so x>=0 for real points and alpha' is exactly {1,2} (2 from the order-2 point). Therefore 2^(rank+2)=|alpha||alpha'|=4: rank zero for d=+-1. Direct point counts on L_d at good primes 7,11 are (12,14) for d=1 and (4,10) for d=-1; torsion is exactly Z/2. The nonzero torsion point is Z=0,V=0; this would require u^-2=-2d, which is impossible rationally for both d. The identity lies outside the affine intersection. Thus the nonzero eligibility class is neither +1 nor -1 anywhere on J(Q) (indeed for eligible X on L(Q)). This is a rank-based exclusion, not a parity estimate.

Horizontal refinement: on L, X-1 has odd valuation exactly at R and -R. For fixed s!=0, the rational function (X(Q)-1)(X(Q+sR)-1) has odd divisor at the symmetric difference of {R,-R} and {R-sR,-R-sR}. The size is 2 if s=+-2 and 4 otherwise. Its fixed squareclass locus is a double cover of L of genus 2 or 3, respectively. Consequently for every fixed s!=0 and d, [gamma_(n+s) gamma_n]=d only finitely often. In particular the eligibility field sequence is not eventually periodic, even on fixed arithmetic progressions. This alone does not show that its evaluations at the moving primes of the sextic cannot synchronize.

## 3. Disjoint sextic supports of the two branches
D(t)=t^6-30t^4-24t^2-1. Direct substitution:
    (1-t)^6 D((t+1)/(t-1))=-2 B(t),
    B(t)=27t^6-27t^4-32t^3-27t^2+27.
Exact resultant Res(D,-2B)=2^17*7*103*519521^2; the homogeneous leading terms introduce no common root at infinity for p>=5. At the only candidate primes p>=5 the following gcd polynomials and orbit orders were computed by finite-field addition:
    p       gcd(D,B) mod p           ord(P mod p)   hit indices
    7       t+3                      6              none
    103     t+37                     54             none
    519521  t^2-97448t+97449          698            none
For reproducibility, loop Q=P,2P,... until Q=O; at each nonidentity affine point evaluate gcd at t=1-x mod p. Last polynomial roots are -37491,134939. At t=infinity or t=1, homogeneous evaluation excludes common vanishing for p>=5. Therefore the p>=5 prime supports of the two branch sextics are completely disjoint at every n. Their corresponding eligibility-dependent correction sets K are consequently disjoint too (irrespective of local factors at 2,3). This is a simultaneous same-n statement, not a global disjointness of the set of all primes ever occurring.

Moreover their product descends to the common isogeny coordinate:
    D(1-x)*D(1-2/x) =
      -2*(27 X^6-999 X^4+2030 X^3-1365 X^2+312 X-32).
At p>=5 a numerator prime of this polynomial comes from precisely one branch at that n, with the same valuation. To see that rational denominators cause no spurious prime overlap, if x has nonzero p-valuation then X has a pole; the two D-values have either a pole of order divisible by six or unit reduction D(1)=-54. Thus the combined correction is exactly the correction for this single sextic numerator and the common eligibility [2(X-1)], with disjoint union of the two branch supports. Equality of signs can nevertheless hold despite disjoint supports.

Limit: square-class intersections give a structural control of the eligibility function. They do not identify the correction sign with a fixed square class of a rational function: the eligible primes and their valuations still vary. None of the results above assumes eventual negativity.
