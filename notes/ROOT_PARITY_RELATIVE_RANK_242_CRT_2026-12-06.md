# Relative class rank at least 242 on an infinite progression (2026-12-06)

AI-authored deduction and arithmetic certificate, independent mathematical review pending. Original nP branch. Continues ROOT_PARITY_GENUS_RANK_UNBOUNDED_STABILIZATION_2026-12-06.md. Uses prior genus identities, original-branch Delta_a>=0 (ROOT_PARITY_SPECIALIZED_GENUS_RANK_2026-12-06.md section 3), and forced-unit bound u_M<=14 (ROOT_PARITY_UNIT_RANK_DYNAMICS_2026-12-06.md). No claim of unbounded relative rank or parity variation.

## Finite exact certificate

Greedy generalized CRT starting from n=0 mod18, considering eligible hit classes in increasing prime order from archived 30m TSV files, testing lifts h+k*r for k=0,1,2 with exact sextic valuation one mod p^2. Skip p already dividing current CRT modulus. Stop at 256 distinct primes. First p=83, last p=230387; no new prime scan. The standalone code/verify/relative_rank_256_crt.py embeds the complete 256 triples (p,r,h), zlib-compressed packed little-endian unsigned integers, with decoded SHA256 dbd54a0ab0cc9a162ab3fd4b534870ce3e24c0911d50051922999649468c9c77. These data alone suffice for replay. Here r need only annihilate P mod p.

At P=(1,1) on J: y^2=x^3-2*x^2+2*x, division-polynomial initial values psi_0..4=(0,1,2,3,-20). Standard recursions divide by psi_2(P)=2, a unit at every selected prime. Then t_h=psi_(h-1)(P)*psi_(h+1)(P)/psi_h(P)^2. The local Python replay checked p prime by trial division, rP=O mod p via affine group law, hP affine with nonzero y, t modulo p^2, D(t)=0 mod p but not mod p^2, and Legendre(2t(1-t^2),p)=+1. It checked the CRT with all 256 rows. All passed. The repository script is an equivalent standalone reconstruction embedding the exact triples, with a raw-data hash assertion, not a separately executed copy. Local witness JSON SHA256 fc2cf32f6114f5f25a8d05c28e788321c6369cc62d8d6eec7547715b5b4358b9.

Because p>23 is a good reduction prime, the kernel J(Z/p^2)->J(F_p) is killed by p. Thus prP=O mod p^2. For n=h mod pr we have nP=hP mod p^2, t integral with unit denominator, and exact v_p(F_n)=1. The CRT congruences n=h mod pr for all 256 rows and n=0 mod18 yield n=a mod L, with L 2238 decimal digits (7432 bits), a 2237 digits, 0<a<L. Every positive index in this infinite progression has the 256 fixed eligible odd primes. No factoring of huge orbit values needed.

## Consequence

By the genus formula rho=rB-rA=(tauM-tauK)+Delta_a+uK-uM. On the original branch Delta_a>=0 and uM<=14, uK>=0, hence rho>=256-14=242 throughout the progression. Both varying extensions are genuinely quadratic because of the selected odd good valuations. Equivalently, the mod-two S-class norm kernel has dimension at least 242. Density 1/L is positive but extremely small. No claim that 242 is the maximum, no control of rho parity or of W.

## Remaining obstruction

Unboundedness within any given progression would follow if every refined progression contains a new eligible odd prime outside any fixed finite list. F.18 only forces an unspecified new odd prime. The all-level fibre balance is fixed-level Chebotarev, not actual subgroup membership, and cannot by itself yield this accessibility statement. Conversely, if eligible odd support count is bounded in a progression, take a maximizing seed and preserve its entire eligible odd support via local persistence. No further eligible odd prime can occur in the refined progression, since that would exceed the maximum. Thus boundedness on a progression would force a subprogression with a finite union of eligible odd supports. This is a precise local-to-global obstruction, not its exclusion, and does not imply finite even-valuation support. The certificate proves a large finite lower bound, not unboundedness. Main and PR83 unchanged.

Local replay stdout:
PASS: primality, finite-field multiples, division polynomials modulo p^2, eligibility, CRT
Distinct certified valuation-one eligible primes: 256
First/last prime: 83 230387
Modulus decimal digits: 2238
Modulus bit length: 7432
Residue decimal digits: 2237
Relative rank >= 256 - 14 = 242 using original branch Delta_a>=0 and u_K>=0
PASS
