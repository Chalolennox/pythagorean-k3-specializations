# Strip faces, isolated frustrations, and odd-run improvement

Continuation of horizontal_consecutive_rung_ladder_cycles.md. Use gap1/gap2 original nonzero graph or reciprocal normalized graph separately. Stronger sign-independent lower bound on the SUM of the minority actual compatibility proportions, taking advantage of overlapping face constraints. No absolute root-number hypothesis or designated-gap claim.

## All adjacent usable rungs, irrespective of parity

Put gap1 edges as rungs and gap2 edges as rails of the zigzag strip (two parity rows). Use ALL consecutive usable rung starts n and n+d, not just those of the same parity. The bad rung residues are {1,8} mod10 and {1,1027} mod1029. Each of these prime-specific sets hits at most one of any three consecutive integer starts (their circular separation is at least three). Hence d∈{1,2,3}. Select a face iff the d rail starts n,n+1,...,n+d−1 are all usable in the chosen mode. There are d+2 cycle edges. A triangle, rectangle, pentagon corresponds to d=1,2,3. These selected faces are the strip intervals between consecutive usable rungs for which rails are intact. Each rail edge belongs to at most ONE selected face; each rung to at most TWO neighboring faces. Crucially, any edge incident to two selected faces connects consecutive faces in the full strip ordering; no edge connects nonadjacent faces. Missing rail edges cause omitted faces, not extra incidence.

For arbitrary preferred constant compatibility signs c1,c2∈{±1}, let an edge be a mismatch if its actual compatibility S_h differs from c_h. A selected face is frustrated if its product of mismatch signs is −1. Its character product is R_d(n); actual compatibility products equal R_d by cancellation of the node signs W. The frustration sign is therefore c1² c2^d R_d(n)=c2^d R_d(n), independent of c1 and all W. A frustrated face needs at least one mismatched edge. If a run of k selected frustrated faces is consecutive in the full strip, at least ceil(k/2) distinct mismatch edges are incident to that run (each serves at most two). An edge cannot serve two distinct runs. Thus in addition to the basic one-half total frustration count, every maximal odd run gives an extra one-half. We count the exact frustration density and the subset of odd runs of lengths 1,3,5 bracketed by selected unfrustrated neighbors. These are disjoint maximal runs; other odd runs may only strengthen the bound. Omitted faces and prefix boundary effects do not invalidate it. In a prefix of N indices, boundary error is O(1) because rung spacing ≤3 and the explicitly counted runs have bounded length.

## Formulas for single faces and consecutive runs

From earlier real-factor identities, R_d(n)=B_d(n) product_{j=0}^{d−1} H(q+jα), where H− arc is (β−2α,−β) mod1. For finite B_d use K1(n)K1(n+d) and all K2(n+j), j=0,...,d−1. At p=23,4241 group the signed EDS factors:
d=1: a_(p,1)(n+1)a_(p,2)(n+1);
d=2: a_(p,1)(n)a_(p,1)(n+3);
d=3: a_(p,3)(n+2).
There is a single global finite sign (-1)^d from the two K1 dyadic factors. Here a_(p,h)(m)=Legendre(x(hP)−x(mP)), at identity use Legendre(−1); x(hP)=1,1/4,49/9 for h=1,2,3. For d=3 the two ψ_(n+2) factors square out, and the unit condition of the endpoint rungs ensures they are nonzero mod p (n+2≠0 mod r). All pair formulas follow the previously verified division-polynomial identity. At p=307,7743563 multiply b_p(n+j+1), j=0,...,d−1, as before. Thus finite face signs are periodic modulo constituent point orders, and require no growing discriminant factorization.

For a proposed run with sequence of d's, all its faces are consecutive and required selected. A length k bracketed odd run is detected by k+2 consecutive selected faces with frustration bit pattern 0, then k ones, then 0. Their real sign vector is found exactly by sorting affine endpoints of H(q+jα) for all j in the sequence, comparing endpoints throughout the prior certified α,β enclosures. The resulting sector lengths are affine in α,β. Finite sign masks and the (-1)^d·c2^d terms give exact probabilities without assuming independent arithmetic signs or independence of adjacent angular sectors.

## Exact CRT computation

First enumerate n mod lcm(10,1029)=10290 to form all consecutive-rung sequences of length 1,3,5,7 faces. Both p=23,4241 determine rung usability; their rail masks differ by mode (original excludes r−2; normalized has no small-prime rail obstruction). Group small-prime counts by d tuple, common residue mod15, and signed bitmask. For p=307 (order163) and p=7743563 (order3872025), enumerate b_p(n+1) for gap2 edges on one finite orbit (zero at 1,r−3). Prefix parity and zero counters give the signs and admissibility of all contiguous rail intervals. Bin by mask and common mod15 (g=1 for p307). Their local rail masks and signs do not depend on mode. Combine with small group using exact CRT: only common intersection modulus15 is needed, and p307 is coprime to the other orders. Each compatible tuple represents one residue mod L=432962091450. Joint finite sign masks combine by XOR convolution, evaluated with integer Walsh-Hadamard transform and exact division by 2^length. All counts nonnegative integers and former single-face counts reproduced in both modes.

Exact single-face counts (positive,negative finite sign before real factor), d order 1,2,3:
original: (127796116544,127796143904), (21096286169,21096341155), (40522575,40531815);
normalized: (127796116544,127796143904), (42233630426,42233710834), (162108780,162108780).
Usable densities 0.6879723376 and 0.7861746467, respectively. All selected-face relative real sectors independent of finite residue classes by irrational equidistribution.

## Certified bounds

The exact frustration density D and bracketed odd-run densities I1,I3,I5 depend on the preference c2. Display approximations from the midpoint of certified real enclosures:
mode,c2,D,I1,I3,I5:
original,+,0.3439861580,0.0595544477,0.0087475634,0.0007159699
original,−,0.3439861564,0.0595541194,0.0087475402,0.0007160020
normalized,+,0.3930873135,0.0952842876,0.0233806340,0.0057492383
normalized,−,0.3930872993,0.0952840562,0.0233803792,0.0057491733.
Note that a frustrated face depends on the preference, not just its negative character (odd faces change frustration sign when c2 changes).

For X_c(N) the count of mismatched usable edges up to N with these preferences, by above incidence/run counting:
liminf X_c(N)/N ≥ (D+I1+I3+I5)/2.
Single isolated-face improvement (omit I3,I5) already yields strict lower bounds 0.20177013784 original and 0.24418567759 normalized, uniform in c1,c2. Including all three odd-run lengths yields certified lower bounds for c2=+ and c2=− respectively:
original: 0.20650206937614324, 0.20650190880784897;
normalized: 0.2587507363562958, 0.25875045358050675.
These are lower endpoint evaluations over the previous exact α,β rectangle; exact affine coefficients in verifier output. No random-parity estimate. In particular the uniform strict bounds 0.206501908 and 0.258750453 are established.

For actual compatible/incompatible counts C1,I1count,C2,I2count, the minimum of X over the two preferences equals min(C1,I1count)+min(C2,I2count). There are only four preference choices and the finite-prefix inequality holds for all. Thus its lower density exceeds 20.6501908% original, 25.8750453% normalized. At least one fixed gap therefore has along a common subsequence of cutoffs both actual compatibility statuses at proportions exceeding 10.3250954% original, 12.9375226% normalized. If one gap has minority status upper density zero, the other has each status with lower density at least the combined bound. No guarantee of a named gap without additional actual-sign information. The argument is unchanged by vertical switching. This is a sign-independent bound on actual compatibility, not just on the character frequencies.

Verification: C++ big-orbit scanner (order verified by first return, zero masks checked) and Python exact CRT/FWHT, affine angular interval and run aggregation executed successfully. Reproduce:
g++ -O3 -std=c++17 scripts/verify_horizontal_face_odd_run_counts.cpp -o face_counts
python scripts/verify_horizontal_odd_face_runs.py --shapes > face_shapes.txt
./face_counts face_shapes.txt > face_counts.txt
python scripts/verify_horizontal_odd_face_runs.py face_counts.txt
The shape file includes required length5 and length7 tuples, length1 and3 automatically scanned. Each bound rigorously asserted. No actual large root-number evaluations or heuristic extrapolation, no new discriminant factorization. Independent review and full CI pending.
