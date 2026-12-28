# Exact affine level 16
Owner Magma V2.30-1 run, 29 November 2026, wall28.5s, CPU27.62s (internal27.510), memory32.09MB, seed1779243936. Proof given, human review pending.

L2=4,L4=32,L8=256; torsion basis, full eighth torsor, identity embedding, primitive zeta16 PASS. Eight generators in convention (g11,g12,g21,g22,a1,a2), with cyclotomic character mod16 and compatible lift:
```
[1,0,0,1,4,0] 1 [1,0,0,1,4,0]
[1,0,0,1,4,4] 1 [1,0,0,1,4,4]
[1,4,0,1,4,4] 1 [1,4,0,1,4,4]
[5,4,0,5,6,4] 1 [13,4,0,5,6,4]
[1,4,4,1,6,2] 9 [9,4,4,1,6,2]
[3,6,0,3,6,2] 1 [11,6,0,3,6,2]
[7,6,6,7,3,0] 5 [15,6,6,7,3,0]
[7,7,2,7,4,6] 3 [7,7,2,7,4,6]
```
28 tower square-root tests; successive subgroup orders 2,4,8,16,32,64,128,256. All 65536 character products PASS; eight unit counts each32. Exact Gamma16 is the preimage of Gamma8 satisfying det mod16 = character of reduction. Each coset has32 elements, total8192; independent closure PASS. Level8 Smith replay PASS. Level16 counts (rows and columns 0..4, 4 truncated):
```
0 5120 512 384 128
0 1024 768 0 0
0 0 64 120 40
0 0 0 22 9
0 0 0 0 1
```
128 independent quotient checks PASS; reduction consistency PASS. p0=0,p1=5/8,p2=3/16,p3=9/64 exactly. Known polynomial 5z/8+3z²/16+9z³/64+z⁴/128+15z⁵/1024+11z⁶/4096. Known mass4007/4096, unresolved89/4096. Full GF still open. Trace-zero Lambda4 implies zeta32 in L16 by Weil pairing and fixed-field criterion; similarly Lambda5 implies zeta64 in L32. Their characters, not containment, remain to be determined. No arithmetic tail or parity conclusion.
