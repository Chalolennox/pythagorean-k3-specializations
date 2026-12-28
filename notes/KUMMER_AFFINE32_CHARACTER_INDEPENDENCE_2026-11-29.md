# Level-32 character-independent Smith distribution
Owner Magma V2.30-1, wall 8.7s, CPU 8.359s, internal 8.270s, memory 32.09MB, seed 1779244067. Proof given, human review pending.
Level16 closure and Smith replay PASS. 64 distinct character constraints; coefficient, augmented and independent matrix ranks all 6. Four masks 40,104,168,232. Generator values [1,1,1,17,9,17,5,3], [1,1,1,17,9,17,21,3], [1,1,1,17,9,17,5,19], [1,1,1,17,9,17,21,19]. All independent character verifications PASS. 178 unresolved parents, 11392 explicit lifts. All four tables identical:
```
0 163840 16384 12288 3072 1024
0 32768 24576 0 0 0
0 0 2048 3840 960 320
0 0 0 704 216 72
0 0 0 0 22 9
0 0 0 0 0 1
```
Known contribution 5z/8+3z^2/16+9z^3/64+5z^4/256+15z^5/1024+13z^6/2048+27z^7/32768+11z^8/131072. Known mass 130359/131072; unresolved 713/131072. Exact coefficients through r=4. All checks PASS. Next enumerate compatible determinant lifts to mod64 for each of four candidate groups, discard nonextendible candidates, compare Smith tables. Only 1426 unresolved parents per candidate require explicit lifts. Actual character need not be identified if all surviving tables coincide. No arithmetic tail conclusion. Original full script and verbatim transcript not archived by this note.
