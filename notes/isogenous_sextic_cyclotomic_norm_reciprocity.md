# Isogenous cyclotomic norm and sextic: all-prime reciprocity and remaining Liouville obstruction

2026-12-17. Proof given, AI-derived, independent review pending. Checked head f989c51d3403cb8f6ce2a1607ec02d416aa51d0d and ordinary_primitive_isogeny_liouville_reduction.md, nodal_companion_first_split_pair_zeta_identity.md, canonical data/factorizations.json. Original odd branch n>=3. No new factorization of F, no sign-infinitude theorem. Main and PR83 untouched.

## 1. Two disjoint norm pencils

With coprime positive odd c,d from X(nR)=2(c/d)^2, put u=(d^4-c^4)/2, v=c²d², H=(d^4+c^4)/2=sqrt(u²+v²). Then the signed ordinary polynomial P=cd*u*H=cd(d^8-c^8)/4 has factorization 4P=cd(d-c)(d+c)(d²+c²)(d⁴+c⁴). The quadratic and quartic factors are cyclotomic norms from Q(i) and Q(zeta8), since the primitive fourth/eighth roots have these minimal polynomials. This concerns actual integer norms, not an equality of ideal generators in the sextic field. At every odd prime of H, the ratio c/d has order 8, so p=1 mod8.

The discriminant pullback G(c,d)=64F is the homogeneous degree24 polynomial
    c^24-126c^20d^4+111c^16d^8-36c^12d^12+111c^8d^16-126c^4d^20+d^24.
Exact SymPy factorization of G(x,1) over Q, Q(i), Q(sqrt2), Q(sqrt(-3)) returned one factor in each case. Exact resultants Res(g,G(x,1)) for g=x,x-1,x+1,x²+1,x⁴+1 were 1,-64,-64,4096,68719476736 (2^36). The leading coefficient of G is1. Alternatively directly reduce F at the coordinate supports as in section2. No odd prime divides both P and F for any coprime odd c,d. In particular ordinary cancellation of a common factor cannot account for the original split-cubic multiplicity product.

## 2. Exact simultaneous quadratic reciprocity

For the original odd orbit n>=3 the canonical local law gives F odd, prime to3, F=-1 mod8, and p23 does not divide F. Set N=|F|, U=|u|_(6-free), V=(cd)_(6-free), H0=H_(6-free), P0=UVH0. All are positive odd coprime pairwise coordinate factors, and coprime to N. For any odd positive integer D coprime to F, quadratic reciprocity with signed F=-1 mod4 gives
    (D/N) = (-1/D)*(F/D).
Proof: if F>0 then N=3 mod4 and the reciprocity sign is (-1/D); if F<0 then N=1 mod4 and converting (N/D) to (F/D) contributes (-1/D). No prime exponent is discarded.

At p|u, F=-v^6 mod p so (F/p)=(-1/p). At p|v, F=u^6 mod p so (F/p)=1. At p|H, u²=-v² mod p and F=-8v^6 mod p; p=1 mod8 hence (F/p)=1. It follows that
    (U/N)=1,  (V/N)=(-1/V),  (H0/N)=1,
    (P0/N)=(-1/V).
In fact the first and third relations hold for any positive odd divisor of U or H0, and the middle one for any divisor of V. Thus each of the individual cyclotomic pieces (after taking its positive 6-free part) has a known reciprocal character against the full sextic value. For odd n the signed EDS law w_n=n mod8 and v3(w_n)=v3(n), established in the preceding primitive note, gives V=|w_n|_(6-free) and hence (-1/V) without factorization via the signed residue. All identities include arbitrary valuations. The preceding formula is an equality of weighted quadratic characters, not of distinct prime products or Liouville values.

## 3. Fit into the two split components

For p|N define xi_p=(P0/p), and for the three cubic splitting populations P1,P2,P3 put
    X_i(n)=prod_(p in P_i,p|N) xi_p^v_p(N).
The exact law is X_1 X_2 X_3=(-1/V). Compare the existing original multiplicity signs
    Lambda_i=(-1)^sum_(p in P_i) v_p(N).
The new product identity is a third character measurement in the sense that it uses xi, rather than the cubic discriminant character or the second split character. It does NOT provide a new equation in the three Lambda_i alone. Explicitly let L_i^+ and L_i^- be multiplicity parity signs restricted to xi_p=+1 or -1. Then Lambda_i=L_i^+ L_i^- and X_i=L_i^-. The only new forced product is L_1^- L_2^- L_3^-=(-1/V). It leaves the desired product Lambda_2 Lambda_3 undetermined.

Exact BigInt replay of all four archived completely factored odd nP values (3,5,7,9) verifies the identity, reconstructing F from the signed EDS, computing U,V,H0 by integer square roots and stripping 2,3, and classifying the archived prime factors by the established two cubic characters. All archived factorizations are squarefree, so no repeated-prime bookkeeping is needed for this replay. No new primality proofs.
    n       X1 X2 X3    (P0/N)   Lambda2 Lambda3
    3       +  -  -       +          -       -
    5       -  +  +       -          +       -
    7       -  -  -       -          +       -
    9       -  -  +       +          -       -
Local examples:
    n=3, p=7743563: P2, xi=-1;
    n=7, p=1504836637469463028067: P2, xi=+1;
    n=3, p=307: P3, xi=-1;
    n=5, p=12281: P3, xi=+1.
Thus both xi signs occur in EACH of the two split populations on actual factored orbit values. This refutes the simple proposal that xi is constant on either population. It does not rule out a more sophisticated joint relation involving other data. The new character is also not synonymous with eligibility: at n=3 both primes have xi=-1 but opposite eligibility characters.

## 4. Liouville bridge and precise remaining obstacle

The coordinate formula is Q_n=lambda(P0)*(-1/(UV))*(-1)^j_n, with the even-depth correction of the preceding note. Since (-1/V)=(P0/N), this becomes
    Q_n = lambda(P0)*(-1/U)*(P0/N)*(-1)^j_n.
On the other hand S_n=Lambda2 Lambda3=lambda(N)*Lambda1 and Lambda1=(69/N), so the exact relative identity is
    S_n Q_n = lambda(N P0)*(69/N)*(-1/U)*(P0/N)*(-1)^j_n.
No squarefree hypothesis, and all odd-index primes included. This follows from complete multiplicativity of lambda, the splitting character and the new reciprocity. The factors other than lambda(N P0) and the even-depth correction are quadratic characters, evaluable by Jacobi arithmetic without factoring the huge integers. In particular the proposed transfer can be reformulated as a single Liouville question on a product of the disjoint norm pencils, with an explicit character multiplier. It cannot be inferred from the displayed quadratic reciprocity identities. Even if all primitive depths were odd, the Liouville value of N P0 would remain. A product of quadratic characters only counts selected subsets of primes with multiplicity; it does not count all split primes. The previously established primary separation and compensation budget are unaffected in their conditional status.

Verification: exact SymPy polynomial factorization/resultants and JS BigInt replay from archived factorizations. No new prime scan, no independent root-number engine, no full CI. Human review pending. The next meaningful step is to study the Liouville product on the actual isogenous curve, or use further nonquadratic invariants of the norm pencils. No harmonic summability, parity distribution or original sign infinitude is claimed.