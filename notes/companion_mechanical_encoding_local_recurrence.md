# Exact companion mechanical encoding and a local recurrence target

2026-12-18. PR93. Extends original_transfer_sturmian_encoding.md and companion_long_gap_crt_cutoff_10000.md. Structural reduction, not a full-sign recurrence or large-prime-tail proof.

## 1. Full odd companion as countably many mechanical streams

Write n=2m+1, x_m={(2m+1)h}, g_m=1_A(x_m), and u_m,v_m for the positive bits of original and companion full root numbers. The archived exact transfer gives v=u XOR g. The inherited original eligible-prime product on this branch has W=(-1)^s, counting each eligible prime once; see nodal_companion_million_index_cutoff_model.md for the clock definition. For each eligible prime let r_p be its odd-clock period and H_p the set of distinct odd-index hit residues (empty sets can be dropped).

The rational-slope mechanical stream
 C_(p,a)(m)=floor((m-a)/r_p)-floor((m-a-1)/r_p)
 is precisely the indicator of m=a mod r_p. Thus the full companion is exactly
 v_m=1 XOR g_m XOR XOR_p XOR_(a in H_p) C_(p,a)(m).
 The full XOR is finite pointwise because every rational orbit discriminant numerator is nonzero and has finitely many prime divisors. This is a mathematical encoding, not a proof of a finite-state or finite-stream generator. The finite-cutoff version is a finite Boolean combination of the already established irrational mechanical streams and rational mechanical streams.

Equivalently the phase and all residue variables evolve by one translation on T x Zhat:
 (x,z) -> (x+2h,z+1), starting at (h,0).
 The orbit is dense and every nonempty open cylinder (arc I, congruence m=a mod R) has natural visiting density |I|/R, by irrational equidistribution on every congruence class. For a finite-cutoff word, this guarantees recurrence of every block observed away from real cuts. For the full word the pointwise finite XOR is well-defined on the integer orbit; there is no established convergence at general profinite points or local constancy on any whole neighborhood of an observed block. Do not infer that arbitrarily many finite clocks permit passing their recurrences to the limit. The actual transfer already supplies an arithmetic counterexample in original_transfer_arithmetic_limit_and_gap_spectrum.md.

## 2. An encoding criterion requiring only one exact witness

Consider any exact encoding of the full companion on this orbit by a binary observable F on T x Zhat (or a compact rotation orbit closure with any collection of auxiliary rotation coordinates). Suppose F is locally constant relative to the orbit at the two phases for a known adjacent-positive pair. Then simultaneous recurrence of the two phases follows from compact rotation recurrence. Explicitly on T x Zhat take the intersection of the first open neighborhood and the inverse translate of the second. It contains the start of the observed pair and hence a nonempty open cylinder. Irrational equidistribution on its congruence class gives infinitely many simultaneous positives, indeed a positive lower density. This contradicts eventual original negativity because g never has adjacent ones. Combined with the exact transfer, each such pair contains at least one original positive.

The archived original sign replay (notes/data/pr93_horizontal_original_sign_replay_stdlib.txt, archived primalities assumed) gives full companion positives at n=5,7,9. Thus the observed adjacent pair at n=7,9 (m=3,4) is sufficient for the criterion; no new primality certificates obtained here. Even simpler, these two individual examples have g=0 and v=1. Local stability of just one of these individual full signs in the joint orbit topology is enough, since the corresponding g bit is locally constant at that phase and the transfer implies an original positive at all returns to a sufficiently small cylinder.

In particular a finite real/finite-CRT sign formula
 v_m=f(m mod R,x_m)
 with each phase function a finite union of half-open intervals (common orientation) would imply original positive infinitude. Indeed if eventual original negativity held, equality f(s,x)=1_A(x) on all sufficiently late orbit phases in each residue s would imply equality everywhere by right continuity and density (not just almost everywhere). This would contradict the archived witnesses. The same conclusion for a sign formula in finitely many rational functions of the real elliptic point and finitely many local characters follows provided there is no real zero/pole or local discontinuity at at least one mismatch witness, so the sign is locally constant there. Merely allowing isolated exceptional sign values at those witnesses voids this deduction. No such full-sign finite formula has been found; this criterion identifies what the norm program needs to achieve.

A purely profinite variant is also useful: if one can establish that v is constant on even one complete arithmetic progression beyond finitely many exceptions, then eventual original negativity is impossible, since g assumes both values with positive relative density on every fixed progression. More abstractly, let continuous binary periodic approximants to the direct *arithmetic-only* companion sign on Zhat converge pointwise on the integer orbit. If the domain of convergence in Zhat is nonmeagre, it is a countable union of the closed sets on which all approximants from some index onwards coincide with that index's approximant. Some such set has nonempty interior, on which the limit is locally constant. An open subcoset then gives the forbidden eventual-constant progression. This is an independent sufficient regularity condition, not a claim about the actual convergence domain; it does not apply automatically to joint real/profinite approximants.

## 3. The exact difficulty

At an observed rational point every finite set of local factors can be frozen on a sufficiently small congruence class. Freezing all these finite factors does not freeze the whole companion sign: new eligible primes can occur at the returning orbit points. The necessary local stability can be phrased as a factorization-free norm identity proving even aggregate omitted parity on one such cylinder (or any independent argument that at least one mismatch recurs). The 46-negative finite-cutoff witness alone cannot provide this.

Thus the mathematical encoding has been extended exactly, and the full-companion problem reduces to recurrence/regularity of the full observable at one observed mismatch, without estimating its maximum positive gap. This is a conditional criterion; no proof of the required local stability, convergence-domain regularity, or absolute sign infinitude is asserted. No new computation beyond reading the archived sign replay. Main and PR83 untouched.
