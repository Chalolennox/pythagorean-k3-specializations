# Untwisted orbit variation in 256 positions

This extends horizontal_twist_code.md with q=1 fixed throughout. No twist is chosen to fit a target. Independent review pending.

Let i=0,1 denote nP and nP+T, respectively. Use the stripped sextic support S and K = eligible distinct primes symmetric-differenced with the primes congruent to 3 mod 4 of odd valuation. Put C_i(n)=(-1)^|K_i(n)|, the actual support parity. Any extra 2,3 signs in a branch normalization are separate. Let C_i^B retain just primes up to B. A block comprises slots (i,j), both branches and j=0,...,127 at indices n+j.

## Results

1. There is a set of 256 primes, one per slot, such that every choice of their 256 membership bits occurs on an infinite arithmetic progression of starting indices. Each selected prime is absent from all other slots there. These are bits of the actual untwisted K sets. In particular there are infinitely many windows where the full 256 prime-incidence vectors are linearly independent, by an identity minor.
2. For EVERY fixed finite cutoff B>=1835027 every block of 256 signs of C^B occurs on an infinite arithmetic progression, hence with positive lower density. The same holds retaining any finite set containing the selected primes. Moreover for any prescribed modulus M there is ONE residue class modulo M inside which all the blocks occur, each on a further progression. This includes M much larger than B.
3. If the full pair C is eventually periodic of any period M, then the entire tail pair C/C^B must itself realize every 256-bit block for every such B, even inside the class from (2). More generally, writing p_X for the number of distinct infinitely recurring 128-step two-branch blocks of X gives p_C times p_(C/C^B) >= 2^256. Indeed each recurring truncated block is a product of a recurring pair of full and tail blocks by finite pigeonhole. The one-branch versions hold with 128 bits. These are constraints on compensation, not a proof of full-word aperiodicity.

## Certificate

Run python scripts/verify_untwisted_256.py with cypari2. The default verifies notes/untwisted_256.csv. The --search option regenerates the table. No assertion depends on observed randomness. Each row (i,j,p,m,t) certifies:

* p=3 mod 8, #J(F_p)=2m, and P has prime order m>128. All p and m are distinct primes across the 256 rows.
* Among roots of D(t)=t^6-30t^4-24t^2-1 with (1-t)(1+t^2) a nonzero square mod p, there is exactly one t. It is simple, with two lifts Q,-Q. There are no zero-y lifts since D(1)=-54 and D at t^2=-1 is -8. Infinity does not hit. Both lifts are in the coset iT+<P>, checked by multiplication by m.
* For 1<=h<128, x(hP) differs from x(2Q). Thus no second hit at another slot is possible once the selected slot hits. The other branch is disjoint since its coset is disjoint.
* (m-1)P differs from -P modulo p^2. The checker uses affine formulas whose denominators are units at all the intermediate steps. This proves mP has exact formal depth one.

## Proof of (1)

Choose n mod m for each row to hit Q at its own slot, possible by coset membership. These constraints are simultaneous by CRT. Within that class write n=n0+mk. At the selected point t is a local parameter since y is nonzero, and D has simple root. Incrementing k by p^(a-1) translates by a point of exact formal depth a, for each a>=1. Indeed the formal parameter -x/y has odd multiplication series [p](z)=p z+O(z^3) over Z_p, which raises positive depth by one. Translation and the simple root identify each next digit by an invertible affine map. Exactly one of the p next digits lifts the hit at each step. Thus every exact valuation a>=1 is selectable, with all higher digits then free. At p=3 mod 4 membership in K is the fixed eligibility bit XOR valuation parity. Choosing depth 1 or 2 realizes either bit. The moduli m p^2 for the selected progressions are pairwise coprime. The k digit choices impose independent conditions on n modulo p^2 because m is a unit there.

## Proof of (2) with arbitrarily large extra finite sets

This step handles other primes whose orders involve the selected primes, so imposing only depths 1 and 2 would not suffice. Work in the profinite integers, or equivalently use independent compatible residue digits at each prime. Fix the m-classes above. Complete the digit at each selected p to the unique infinite lift of its selected hit. Such a center is only a device to specify neighborhoods. It need not be an actual integer.

At any other retained prime l, the orbit map from the profinite integers to J(Q_l) is continuous by taking compatible finite reductions. Hold the selected p-adic digits fixed. The unwanted exact sextic zeros at l in each slot can be avoided by choosing the remaining digits. Indeed on any open cylinder of the free coordinates, one can vary the l-adic digit while fixing the residue modulo ord(P mod l) and all the prescribed finite conditions. Steps by multiples of this order in that l-adic direction give infinitely many distinct points in the formal subgroup, since P is nontorsion and the formal subgroup at l>=5 is torsion free. Only finitely many points are sextic zeros. Thus each zero condition is closed with empty interior in the free coordinates. Avoid the finitely many such conditions simultaneously.

At that center, all other retained membership bits are locally constant. At infinity in the projective parameter chart the homogeneous sextic is a unit, so poles cause no issue. Take a finite cylinder freezing these bits and including congruence modulo M. Now vary the selected p-adic digits at sufficiently deep levels within this cylinder, taking either parity of exact finite valuation at each target slot. The resulting smaller open cylinders contain infinite ordinary arithmetic progressions. Every prescribed sign pattern follows because all other retained bits remained fixed.

## Limitation

The order of quantifiers is: for every finite B and every word there is a progression that may depend on B and the word. There is no interchange with the pointwise limit B to infinity. Even abstract sequences of finite words can lose all complexity locally in such a limit: a periodic repetition of a long all-plus prefix followed by a listing of every target block realizes every block infinitely often but tends pointwise to the all-plus sequence as the prefix grows. The identity minor controls labeled prime membership even in the full K sets. Their scalar parity projection may discard this information.
