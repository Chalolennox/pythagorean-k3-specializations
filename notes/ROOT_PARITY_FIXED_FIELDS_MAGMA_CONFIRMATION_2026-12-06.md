# Independent Magma fixed-field class group confirmation (2026-12-06)

Owner-supplied execution transcript, Magma V2.30-1, seed 2498447659, 73.799s CPU. Rigorous mode (fresh session default Minkowski bounds); both fixed-field class-group proof phases completed. This is an independent software confirmation of the fixed obstruction result, not a successful specialized genus verification.

| Field | Degree | Discriminant | Ordinary class group invariants | S-class invariants | Unit squareclass dimension |
|---|---:|---:|---|---|---:|
| K | 6 | 24681024 | [2] | [] | 11 |
| M | 12 | -22455814189863665664 | [2,2] | [] | 16 |

S consists of primes above 2,3,23; 7 in K and 9 in M. Class group proof for K checked norm bound 124, for M 851877. The latter unconditional proof took 68.350 seconds. This confirms that both localized class groups are trivial, strengthening the previous conclusion that the localized class number of M is odd. No varying field rank was returned: first row (branch 1,n=1,t=0) failed at coercion of b into Domain(mp), type ModTupFld, in CharacterClassRank. Therefore no PASS of the full verification. The reported local map direction is opposite to the assumption in the prior script; correction uses inverse image and checks the returned local squareclass by a square test, with preflight before the expensive class-group proof. Corrected script not executed by assistant.

Selected verbatim output:
```
Fixed field degree, discriminant, #S: 6 24681024 7
Class group proof time: 0.030
  ordinary class group invariants: [ 2 ]
  S-class group invariants: []
  fixed unit squareclasses: 11 CPU: 0.550
Fixed field degree, discriminant, #S: 12 -22455814189863665664 9
Class group proof time: 68.350
  ordinary class group invariants: [ 2, 2 ]
  S-class group invariants: []
  fixed unit squareclasses: 16 CPU: 72.920
=== START branch,n,t: 1 1 0  ===
  full factor product and rigorous primality: PASS
  odd good valuations in K,M: 0 0
  --- independent K class rank ---
  character space dimension before restrictions: 11
>>         vb := mp(Domain(mp)!b);
                              ^
Runtime error in '!': Illegal coercion
LHS: ModTupFld
RHS: FldNumElt
```

Independent mathematical review remains pending; main, canonical paper and PR83 unchanged.
