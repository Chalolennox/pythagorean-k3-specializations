# Explicit independence for the active-order height argument

Proof given, human review pending. Uses the previously attested signed Galois action (order 1536, x-action order 24, kernel all 64 independent sign flips), as recorded in KUMMER_ODD_SATURATION.md and KUMMER_EXACT_SIMULTANEOUS_INDEX_2026-11-28.md. This is not a new proof of that Galois certificate.

Let K be the splitting field of all twelve points above h(x)=x^6-6x^5-15x^4+100x^3-189x^2+162x-54 on J:y²=x³-2x²+2x. Choose one U_i from each opposite pair. At p=2621 and 93491, h has six distinct roots and each cubic value is a nonzero square. These good primes avoid the polynomial discriminant and the y-resultant primes 2,3,23; the splitting field is unramified there and Frobenius fixes every point, hence they split completely in K. Alternatively Hensel lifts all twelve points into Q_p. Independent Python enumeration in this turn gave:
p=2621, #J=2680, roots 65,271,1072,1551,2352,2558.
p=93491, #J=94022, roots 6819,14743,42222,51271,78750,86674.
gcd(2680,94022)=2. Prime-to-p torsion injects at good reduction; the p-primary part is excluded by the other prime's group order (neither prime divides the other's group order). Thus J(K)_tors has order dividing 2, and (0,0) gives equality. Every U_i has nonzero y (and x), hence is non-torsion. P=(1,1) is likewise non-torsion.

If aP+sum b_i U_i is torsion, apply the sign flip of U_j alone and subtract. Then 2b_j U_j is torsion, so b_j=0. For every j this holds; finally aP torsion forces a=0. Thus P,U_1,...,U_6 are independent modulo torsion. Every subset of distinct opposite-pair representatives is independent; opposite points themselves must not be counted twice. In particular the rank-two height hypothesis is discharged subject to the archived signed Galois certificate and human review. The rank-r bounds apply whenever r-1 distinct candidate x coordinates are accessible.

## Standalone finite replay (Magma; not executed here)
```magma
for p in [2621,93491] do
 F:=GF(p); R<x>:=PolynomialRing(F);
 h:=x^6-6*x^5-15*x^4+100*x^3-189*x^2+162*x-54;
 roots:=Roots(h); assert #roots eq 6;
 for rt in roots do
  assert rt[2] eq 1;
  a:=rt[1]; b:=a^3-2*a^2+2*a;
  assert b ne 0 and IsSquare(b);
 end for;
 E:=EllipticCurve([F!0,F!(-2),F!0,F!2,F!0]);
 N:=#E; assert N eq (p eq 2621 select 2680 else 94022);
 printf "p=%o roots=%o #J=%o PASS\n",p,roots,N;
end for;
assert GCD(2680,94022) eq 2;
assert 94022 mod 2621 ne 0;
assert 2680 mod 93491 ne 0;
print "TORSION AND NON-TORSION INPUTS PASS";
```

No conclusion on global parity, odd window, or arithmetic diagonal summability.
