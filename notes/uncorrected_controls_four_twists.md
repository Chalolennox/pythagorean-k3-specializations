# The uncorrected controls under four twists

2026-12-23. Continues genuine_common_twist_transfer_square.md and combined_sextic_reciprocity.md. Independent review pending.

Let B be 121.b2, y^2+y=x^3-x^2-7x+10. All quadratic twists have j=-32768 and geometric CM by the full order of discriminant -11. The base curve has rank one. The ranks of its twists may vary. See https://www.lmfdb.org/EllipticCurve/Q/121/b/ for the base data, isogeny class, and Euler factors.

## Rational torsion vanishes for every twist

Over the quadratic field cutting out a twist (or Q for a square), its rational torsion maps into the torsion of B. At primes above 5 and 7 the residue degrees are at most two. The good reduction groups over F_25 and F_49 have orders 27 and 64 respectively, from a_5=-3, a_7=0 and (p+1)^2-a_p^2. Torsion of order prime to the residue characteristic injects into the corresponding reduction. The orders are coprime, 5 does not divide 64 and 7 does not divide 27. This excludes every prime order, even at ramified primes. Hence any nonidentity rational point on a control has infinite order.

## Sign for arbitrary nonzero rational twist parameter

Put chi(r)=sgn(r)(-1)^v_11(r). Then W(B^(r))=-chi(r).
For even valuation remove a rational square and apply the coprime twist formula of the preceding control note. For odd valuation use the isogeny B^(-11) ~ B. Indeed the short model coefficients for 121.b2 are (-9504,365904), and multiplying by ((-11)^2,(-11)^3) gives (-1149984,-487018224), the short model of 121.b1 in the same rational isogeny class. Twisting the isogeny gives the general reduction to even valuation.

In particular for all nonzero b,q,c,d the product of W(B^(bqr)) over r=1,c,d,cd is +1 with repetitions. This holds even when 11 divides c or d. For a branch E_i set L_i(r)=W(E_i^(r)) W(B^(br)). The proved four-twist identity for the designated c,d gives

    L_i(q)L_i(qc)L_i(qd)L_i(qcd) = J_i(n).

For the original branch b=(-1)^(n+1) F_n, L_0(1) is exactly C_n. For other arguments L_i is a same-twist comparison. The previously matched octic companion uses the adjusted control twist e_n times the ordinary companion parameter, so the same-twist comparison can differ by the known factor e_n. Rescaling b uniformly by e_n preserves the product.

Consequently for n=2,3,4 mod 6 on the original branch, precisely one or three of the four comparisons disagree. For any sequence of starting twists, at least one of the four positions has upper mismatch density at least 1/8, by summing the four counts up to X. This does not specify which position. The product across the two branches is negative exactly at n=2,7 mod 9.

## Finite check

For each of the 48 rows of period9_global_signs.csv (n=2 through 9), use b=(-1)^(n+1) times the signed homogeneous branch sextic before stripping 2,3. On T this is just a comparator choice. Use q and c,d exactly as in scripts/verify_period9_global.py. Multiply each of the four data signs by -chi(bqr). Counts for 0,1,2,3,4 negative comparisons respectively are 3,18,11,12,4. Thus all 30 rows with negative J have an odd number of mismatches. This is a check on the sign convention using the stored signs, not another independent computation of the root numbers.
