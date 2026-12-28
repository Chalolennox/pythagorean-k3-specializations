# Review of recent torus notes and reproducibility replay (2026-12-07)

AI-authored review by ChatGPT, not independent human review. Scope: selected torus notes through c28243ec, and Claude PR92 comments 7467333858 and 7467803190. No change to main, PR83, canonical paper or Coq. No promotion to Certified or Proved under repository policy.

## Actual fresh executions

1. Reconstructed the fetched code/verify/torus_target_order_resultant.py in a local Python/SymPy process, with equivalent full trial division of the odd factors. Output:
CERTIFIED 2 1 {}
CERTIFIED 3 111316193 {19: 1, 797: 1, 7351: 1}
CERTIFIED 4 17788697297 {7: 1, 103: 1, 257: 1, 96001: 1}
CERTIFIED 5 18455271002874492954887 {1303: 1, 109386611: 1, 129482728939: 1}
CERTIFIED 6 10933326912211626864863516417 {19: 1, 797: 1, 4073: 1, 5273: 1, 7351: 1, 4573216980961: 1}
ORDER_9_DIAGNOSTIC 19 [(3, 307, 0, 18), (18, 56, 266, 18)]
ORDER_9_DIAGNOSTIC 229 [(53, 50433, 50838, 1), (178, 2010, 30228, 1)]
Elapsed 0.122 seconds (machine-dependent). The actual normalized f_4 in the repository is correct: 2x^6-8x^5+20x^4-40x²+32x-16, giving psi_4(P)=-20. The resultants and local diagnostics agree with the note. This verifies the finite arithmetic, not the entire asymptotic argument.

2. Reconstructed the fetched torus_exceptional_order_certificate.cpp exactly in a scratch file, compiled g++ -O3 -lgmpxx -lgmp, ran argument 450. Elapsed 23.32 seconds. All 36 GCD lines and completion line agree with the archived notes/data/torus_exceptional_order_certificate_450.txt (visually compared). Separately trial-divided the 36 emitted integers: 25 distinct primes, largest 9391, all prime. Thus the claimed squarefree gcd certificate through r=450 has been reproduced in this environment. The result relies on the ordinary good-reduction division-polynomial denominator law; no full factorization of primitive division polynomials is needed.

3. Claude's comment 7467333858 reports actual replay of first-block scan through 20000 and exceptional scan through 100000. These are separately reported AI executions, not new executions on this turn. I did not rerun the aligned r=599*d certificate, the 2-million prime scan, or the external literature proofs. The 30m archive is not checked here. No human review claimed.

## Mathematical review of selected subsequent deductions

* TORUS_INTEGER_SHIFT_FIRST_BLOCK_PARITY: fix h and L_h before taking N to infinity. The CRT freezes other factors with v_599(r)<=h after finite valuation truncation; primary-tail and actual-index cutoff estimates control the errors. No uniform moving-shift result follows. Proof given relying on cited local and height inputs.
* TORUS_PRIMARY_APPROXIMATION_RATE: conditional majority at the two 599 residue cells has exact error 2/(306*600*q), since geometric valuation increments have odd probability 1/600. Multiplying by the low-primary Haar product preserves the optimum; the high-primary support bound is O(1/(q log q)). The proof concerns diagonal product versus fixed periodic signs, not a uniform family of moving periods. No proof for the actual compensator.
* TORUS_BASIS_GCD_VOJTA_COMPRESSION and TORUS_LIFTED_LATTICE_GCD_COLLISION_REPULSION: basis invariance follows because formal-depth kernels are subgroups. The blowup height bound remains conditional; the exceptional-set removal uses Mordell-Lang, non-CM, and independence. The lifted lattice with integral alpha has index r*p^max(0,j-s); rigidity for pr>n²+1 follows from the determinant bound. The same-prime gap bound follows from nonzero fixed differences and height. No re-verification of the precise statement of Silverman's external theorem or its normalization in this turn.
* TORUS_GROWING_BLOCK_DISTINCT_PRIME_BURDEN: fixed-period approximation plus double counting/Markov gives almost-all growing blocks, not all blocks. Enlarging the cutoff to N log N/log log N costs o(N) indices by prime counting, since there are boundedly many rare hits per prime. The square-divisor lower burden is necessary only under eventual constant rare parity, not under full K constancy without a separate mask argument.
* TORUS_HIGHER_MULTIPLICITY_GAP_REPULSION: at p>6N opposite signed targets cannot both hit positive indices in [N,3N], since their quotient residues are negatives. At most six hits. The exact integer relation pigeonhole proof has O(H) bins of width B and (B+1)^(k-1) inputs, B sufficiently large times H^(1/(k-1)); therefore the exponent (k+2)/(k-1) follows by counting coefficient vectors and their heights. This uses archived F.2 independence, not reverified here. Single-hit primes are not bounded. No slip found in these selected deductions under their stated inputs.

## Reproducibility and outstanding review items

See README torus replay index for commands, dependencies, measured or externally reported runtimes, and limits. The draft PR remains open. Full CI, 30m archive provenance/wiring, exact external theorem hypotheses, and independent human review are not certified here. The earlier review requests about broad README/validate wiring and other branches of research are not all resolved by this targeted review. No merge requested or performed.
