# PARI harmonic index experiment through 10^7

Owner run, 29 November 2026. Full supplied console output: [pari_harmonic_index_1e7_owner_output.txt](data/pari_harmonic_index_1e7_owner_output.txt). All five checkpoints completed; reported verification PASS. Runtime 3023.249 seconds. Original owner-supplied script: [harmonic_index.gp](../code/pari/harmonic_index.gp), archived at 264c367. Uses ellcard, ellorder and explicit baby-step giant-step (not elllog), brute-force accessibility replay through 1000, and Magma checkpoint replay through 10^6. Preserved without algorithmic changes; not independently rerun by the assistant.

| Y | S(Y) | S(Y)-0.5 log log Y |
|---:|---:|---:|
| 1000 | .238411106564528 | -.727911260393505 |
| 10000 | .348215958608301 | -.761947444575622 |
| 100000 | .470037418279372 | -.751697760561656 |
| 1000000 | .559159626385042 | -.753736330852964 |
| 10000000 | .635668155628983 | -.754303141522651 |

Final counts: 664576 primes examined, 131581 eligible primes, 43693 accessible primes, 165866 eligible coordinates, 51070 accessible coordinates. Latest decade slope .4963230089525206. Index 2 slope .2357224870630028, index 4 .0702669569770057, compared with prior Haar predictions approximately .235793248 and .070737975 (odd product evaluated with finite cutoff). Conditional predictions from the observed eligible population are distinct from Haar constants. All individual index rows and progress lines retained in raw output.

Numerical evidence for S(Y)=0.5 log log Y+C+o(1), C near -.754, not a proof. Arithmetic tail and global parity remain open. No per-prime dump was supplied; raw output means the complete supplied console transcript, not individual prime records.
