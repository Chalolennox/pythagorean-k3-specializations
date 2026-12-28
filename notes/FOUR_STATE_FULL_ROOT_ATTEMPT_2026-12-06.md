# Full root-number attempt on fixed four-state trajectory (2026-12-06)

Owner requests actual global signs, not merely prime-cutoff signs. Same exact coefficients and initial parameters as FOUR_STATE_NEAR_ORIGINAL_QRT_2026-12-06.md. Six rational iterates computed with exact Python Fraction arithmetic. All satisfy t=1 mod144 and primitive hypotenuse c=1 mod8, hence f=+1 from canonical local rules. For every row |F|=54*N and 23 does not divide N. Exhaustive trial division through 10^6, followed by GMP Pollard p-1 (base 2, B=200000) on residuals of rows 1,3,4. An extra prime 4155743 was extracted from row 3, exact divisibility and eligibility checked. All products of listed factors and residuals verified exactly. Reconstructed replay below is not separately executed; actual local arithmetic executed.

n | N digits | known factors (all exponent one) | eligible known factors | residual digits | known sign
---|---:|---|---|---:|---:
1|437|7,181,1151|7,1151|430|+
2|439|149|149|437|-
3|1318|83,9859,75347,4155743|83,4155743|1301|+
4|3073|7,83,149,1601|7,83,149|3064|-
5|5700|7|7|5699|-
6|9204|149,171469|149,171469|9196|+

All listed small factors certified by deterministic small-integer primality testing. GMP probable prime test with parameter 32 returns 1 for row 2, 0 (composite) for all other remaining cofactors, including row 3 after extra factor. SymPy BPSW probable prime also passed for row 2; no rigorous proof of its primality yet. Partial factoring of C-1 and C+1 through limit 100000 did not yield adequate proven factors for a short Pocklington certificate.

## Candidate full positive root number at step 2

U=-24034083732462353363220316937087394437007500546623246590009548203349981279
V=5407668839803948255893365669495808032416443920696557058205840000000000001
C=13902876169114973803318692875893809769988137883107952450952043991023095094564504844318062727558882910165971841503906702402894804971592211436346354453522903064199241802432182696425168307143135972799326697735799500534123121595001314081160348776501945252208679776867453222015684509090025553446131679176609701247642954080880226087893857209018470994752240471827687823362869913608982806196487662095557843819156850263678684778045381205705077789
Exact F(U,V)=-54*149*C. JacobiSymbol(2UV(V²-U²),149)=+1 and JacobiSymbol(2UV(V²-U²),C)=+1. IF C is prime, its eligibility follows and the full W(E_t)=+1 because precisely 149,C are eligible. code/magma/four_state_certify_step2.m is a complete standalone requested owner certificate using IsPrime(C : Proof := true); NOT run here. If passed, it refutes an all-index negative sign claim on this particular modified curve, not eventual negativity and not Problem H on original J. No full root number certified yet. No main or PR83 changes.
