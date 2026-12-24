# Nodal companion: inherited norm triple, fourth twist norm and exact nonneutral positive example

2026-12-16. Proof given, independent review pending. Owner asks whether eventual negative original signs would force indefinite visits of the companion norm triple to (1,1,1). Read PR92 ROOT_PARITY_ACTUAL_NORM_MAGNITUDES_2026-12-08, ROOT_PARITY_NORM_SPHERE_CENTRE_2026-12-08, archived root_parity_norm_values.csv, PR93 section75 and full_circle_nodal_transfer.md. Use actual positive integer ideal norms, not signs or dimensions. Main and PR83 unchanged.

For original t=t_n=u/v, F=v^6 D(t), the archived triple N_i is the radical product of eligible discriminant primes in the three canonical splitting classes (1,2),(3,2),(3,6). Eligibility means negative multiplicative local sign, chi(2t(1-t²))=+1. Use the same archived convention for 23 and the fixed small places. On the original branch the canonical formula is W(E)=(-1)^omega(N1 N2 N3) (with the established fixed-place conventions). The triple centre is equivalent to absence of eligible primes, not even parity.

Let V=E_t^(d), d=f_t(144-6B/A), q=767397887. For every good discriminant prime p>=5 other than the single possible exceptional common-root disc at q, d is a square unit by section75. Thus E and V are Q_p-isomorphic, with the same multiplicative reduction, local sign and splitting character. The same statement holds at q outside its exceptional disc. Keep the splitting labels from the original discriminant target field, since the twist leaves t and D unchanged. Hence the inherited multiplicative-discriminant norm triple of V equals the original triple componentwise:
    (N1^V,N2^V,N3^V)=(N1^E,N2^E,N3^E)
at every index outside the exceptional classes +/-12930364 mod47965488. This includes ALL odd indices. One may equivalently use reflected model E_-t^(-d), transporting the splitting labels via t->-t; using the untwisted reflected eligibility rule instead would describe a different family. At exceptional indices only the local contribution at q can differ, with its treatment dependent on the valuation and normalized unit of d as in section75. Do not assert equality there.

In particular if W(E) is eventually negative then, outside those exceptional classes, neither inherited triple can ever revisit the centre after that onset. The opposite-sign theorem supplies infinitely many odd indices of positive W(V) under that assumption (the certified progression n=1 mod13814060544 has infinitely many parameters in the negative-d real arc). All those companion positive signs must have NONNEUTRAL inherited triples. This directly reverses the proposed inference that positive W(V) would force repeated centre visits. There is no assertion about visits at the exceptional classes under the eventual-negative hypothesis.

## Additional twist norm

Outside the exceptional classes define the fourth component M as the product of distinct rational primes p>=3 of odd valuation in d and p=3 mod4, not in the inherited discriminant support. More precisely p=3 is included if v3(d) is odd (E has good reduction there), and for p>=5 the factors are those outside the discriminant with v_p(d) odd and p=3 mod4. All odd p=3 mod4 are good or multiplicative for the original circle; on this branch d is square at the multiplicative places outside the exceptional disc, so no such prime divides the inherited discriminant. Hypotenuse primes are 1 mod4 and give no extra negative factor. At 2 the twist preserves w2(E)=-1 by section75; at infinity both signs -1. At good odd places a ramified quadratic twist has local root sign (-1/p). Hence
    W(V)=(-1)^omega(N1 N2 N3 M).
This is a positive squarefree product, also an ideal norm, e.g. the norm of its principal ideal in Z; no claim of a single shared fixed number field having degree-one lifts at all added primes. An actual field-norm interpretation respecting the inert Gaussian primes would require care; M is NOT an element norm from Q(i). The augmented four-component all-one condition implies both families positive and is stronger than inherited centre. The parity of omega(M) equals the relative sign via Hilbert reciprocity:
    (-1)^omega(M)=(-1)^(n+1) sign(d)
off the exceptional classes. Thus under eventual negativity, on the infinite opposite-sign subsequence, both omega(N1N2N3) and omega(M) are odd. Neither product can equal 1. At every such index V is positive by cancellation, not by absence of negative local factors. At 23 the nodal twist square-unit proof applies directly (23 is not q); the example below also checks the 23 local eligibility explicitly.

## Executed finite counterexample: 2P

t=3/4, F=-97543=-23*4241, inherited triple from archived CSV (4241,1,1). Exact Python Fraction calculation:
    d=16125433152/8575
     =2^6*3*19*1259*3511/(5^2*7^3).
SymPy factorint was executed; primalities of 3,7,19,1259,3511,23,4241 independently checked by complete trial division. At 23 the eligibility Legendre symbol is -1; at 4241 it is +1; d is square unit at both. At 2 v2(d)=6, odd unit 3 mod8, as section75 prescribes for n=2; w2 unchanged. The additional negative twist factors are precisely 3,7,19,1259,3511, so
    M=1763719251, omega(M)=5.
The inherited negative factor count is 1. Thus W(E)=-1 and W(V)=(-1)^(1+5)=+1, agreeing with the universal relative law at this even n and positive d. The exact companion inherited sphere point is (4241,1,1)/sqrt(4241²+2), not the centre. This is an explicit counterexample on the actual orbit, not just a hypothetical assignment of signs.

## Scope

We retain the exact relative sign theorem, not a new absolute sign distribution. The companion triple is inherited identically outside the exceptional classes and the additional twist norm encodes the sign difference. A new construction aimed at all-one recurrence must change the arithmetic object, not simply exploit the reversible auxiliary isogeny. The conclusion does not exclude infinitely many centres for the original or companion independently of the eventual-negative assumption. It excludes deducing such visits from the companion's forced positive signs on the certified opposite-sign subsequence. No independent Magma/PARI root engine or full CI; the sign calculation uses the archived local theorem and exact finite factorization.
