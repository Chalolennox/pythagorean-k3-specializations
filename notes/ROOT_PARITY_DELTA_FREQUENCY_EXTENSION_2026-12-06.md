# Frequency extension of integral relative norm splitting (2026-12-06)

Status: local Python/SymPy arithmetic executed; mathematical interpretation AI-authored, independent review pending. Follows ROOT_PARITY_DELTA8_V3_COMPLETE_2026-12-06.md. The invariant delta here denotes dim(C_A[2]/N(C_B[2])), not the unrelated root-sign notation in canonical F.38.

## Sampling

The 18 prior rows (both branches n=1..9) all have delta=0, but 16 have trivial target 2-primary class group. The two genuinely nontrivial target cases were 7P+T and 8P+T, both resolved. From main:data/factorizations.json the additional completely factored rows are 10P+T, 11P+T, 12P. The three rows 10P, 11P, 12P+T lack complete factorizations and are not counted. No random sampling or asymptotic inference.

## Method and new results

Recompute exact orbit coordinates and factor products. Reuse the independent K S-unit and local Hilbert-symbol calculation to obtain r2A=tauK+aK-1-uK, then independently construct the genus-character basis from S-principal prime generators and localization to confirm that dimension. For each good ramified K-prime evaluate the character Frobenius at the ramified A-prime via the unit residue formula. Let kA be the rank of all such rows and ksplit the rank at primes split in M. All three new cases have kA=r2A, so C_A is elementary abelian. The split-prime classes in B have order dividing 2 and norm equal to the corresponding A-prime class. Thus dim N(C_B[2])>=ksplit and 0<=delta<=r2A-ksplit. Since the target is elementary, delta=0 here certifies a split integral norm sequence. No M or B class-group computation is needed. The bound at 11P+T is not a determination; weak ambiguous classes may give another independent norm lift.

| Member | tauK | aK | uK | r2A | kA | ksplit | delta |
|---|---:|---:|---:|---:|---:|---:|---|
|10P+T|5|7|10|1|1|1|0|
|11P+T|6|7|10|2|2|1|0 or 1 (conditional on primality of largest factor)|
|12P|6|4|8|1|1|1|0|

10P+T: split-prime nontrivial row 3 at 3580555487435623 suffices, as does the largest factor. 12P: split prime 83 has nontrivial row 3. 11P+T: row 3 at split prime 37157059 is the sole nonzero split-row direction, whereas row 5 occurs at inert primes 181611589 and the largest factor. The unique remaining nonzero character in the annihilator of split rows is the next useful quartic-lifting test. The ranks in this row are conditional on the largest 88-digit factor being prime; exact product and SymPy probable-prime test passed.

## Primality status and provenance

All factors below 2^64 are tested deterministically by SymPy. The two larger 10P+T factors are now rigorously proved prime by the executed Pocklington replay code/verify/pocklington_delta_frequency.py (certificates with base 2 and proven prime parts exceeding square root). The largest 12P factor is the same 119-digit factor previously certified prime by the owner's Magma V2.30-1 transcript; this run relies on that earlier certificate rather than a new proof. No fresh rigorous proof of the largest 11P+T factor; limited Pocklington factorization attempts did not succeed. No claim of composite status.

Executed local source /mnt/data/delta_frequency/extend_frequency.py SHA256 1027ef1fbfcae6c2b5a464e00fd0d66fb301b17e4efe7742dde089dccb8aeca7; stdout SHA256 5ff6b1bf385952a8637ea3f3f4410c7a930cfc36526ad856bf233e5ea289bc53. Archived source reconstructed from prior repository source plus executed tail; not independently rerun after reconstruction. Pocklington replay local SHA256 f188670b87b1f7a6776cf42d63797e91f91996b3e6bbe72a8762af46300b4ec2; stdout SHA256 d3aa51771d63c1fc3731e83f31172a20a985b6f52365a57397b8c3a30bd9457a. Selected result lines and complete Pocklington replay output archived together.

## Frequency and scope

Of 21 sampled members, 20 have delta=0 (95.24% confirmed), one unresolved, none confirmed positive. 16 are automatic trivial-target cases. Among 5 nontrivial targets (including the conditional 11P+T row), 4 split, one unresolved: 80% confirmed, 100% of decided cases. No claim that delta=0 is universal, common in an unbiased population, or has an asymptotic density. 11P+T is the next priority, not a counterexample. No new varying degree-24 class-group arithmetic. Main, canonical paper and PR83 unchanged.
