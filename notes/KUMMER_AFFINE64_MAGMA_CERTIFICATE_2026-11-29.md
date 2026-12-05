# Independent Magma level-64 certificate
Proof given, human review pending. Conditional on previously certified affine group orders, trace-zero layers and full principal affine stabilization at 64. Independent agreement with Addendum 35 (960ef539a4b7a5023b09d6b1a3096e512b8524f1).
Owner run 1: Magma V2.30-1, seed 2499011112, timeout 299.5s. Parent 40 eliminated (3857 constraints, ranks 11/12); parent 104 fully verified (2016 constraints, ranks 11/11), masks 1070,1134,1198,1262, identical Smith tables. Parent 168 interrupted during redundant character verification.
Owner completion: Magma V2.30-1, seed 2499010704, wall 83.6s, CPU 82.769s, internal 82.630s, memory 178.81MB. Parent replay 65536 edges, ranks 6/6, masks 40,104,168,232. Parent 168: 3407872 edges, 2026 constraints, ranks 11/11, masks 1086,1150,1214,1278; all relations PASS. 1426 unresolved parents, 91264 explicit lifts, all four tables match parent104. Parent232: 3407872 edges, 3854 constraints, ranks 11/12, eliminated. Two surviving parents, eight candidates, one table:
```
0 5242880 524288 393216 98304 24576 8192
0 1048576 786432 0 0 0 0
0 0 65536 122880 30720 7680 2560
0 0 0 22528 6912 1728 576
0 0 0 0 704 216 72
0 0 0 0 0 22 9
0 0 0 0 0 0 1
```
Numerator over z^2-12z+32:
20z-3z^2/2+23z^3/8-7z^4/8+15z^5/32+9z^6/256-3z^7/512+17z^8/8192-3z^9/16384+17z^10/262144-3z^11/524288+z^12/524288.
Independent repository numerator PASS; mean index 5; exact tail p_r=(177/4)/4^r-5376/8^r for r>=11, checked through 24. ALL CHECKS PASSED.
The fast completion checks every distinct Cayley-edge relation, avoiding redundant traversal for each character. It combines the completed parent104 and eliminated parent40 from run1 with the remaining parents from run2. This note summarizes owner output; full scripts and verbatim transcripts not archived here. No claim of arithmetic tail control or Problem H resolution.
