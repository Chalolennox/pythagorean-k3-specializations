# Exact periodic and nonperiodic root-number controls on the original orbit

AI-authored research note, 2026-12-06. Human review pending. This is a control-family construction, not a proof of Problem H.

Let J: v^2=z^3-2z^2+2z, P=(1,1) of infinite order, z_n=z(nP), t_n=1-z_n. Consider C=35.a1 (Cremona 35a2), y^2+y=x^3+x^2-131x-650, conductor 35 and analytic rank 0, hence W(C)=+1 (https://www.lmfdb.org/EllipticCurve/Q/35/a/1).

For a rational twist parameter d whose square class has even valuation at 5 and 7, its fundamental discriminant D is coprime to 35. The coprime twist formula gives W(C^(d))=sign(d)*(D/5)*(D/7). Here D can be replaced in the local Legendre symbols by the normalized unit of d (removing even powers of the prime). Reference: Kellock and Dokchitser, Root numbers and parity phenomena, Theorem 2.15, https://doi.org/10.1112/blms.12931.

## Period-six control, without an isogeny

Set h(z)=z^6+4z^2+5z+6. For real J, z>=0, so h>0. At 5, h(z)=1 mod 5 for any integral z, by z^6=z^2 mod 5. If z is nonintegral at p=5 or 7, h/z^6 is a unit congruent to 1 mod p, so the local square class is trivial. At 7 the reduction of P has order 6, with successive points O,(1,1),(2,2),(0,0),(2,5),(1,6). The values of h at z=0,1,2 mod 7 are 6,2,5 respectively; their quadratic characters are -,+,-. Therefore W(C^(h(z_n)))=(+,+,-,-,-,+) by n mod 6. At n=0 interpret the twist at O by the normalized local value 1 after removing the even pole; for positive n no pole occurs. The same family is a polynomial twist in the original rational parameter t via h(1-t).

An alternative on J': Y^2=X^3+4X^2-4X, R=(2,4), uses the fixed conductor-27 rank-zero curve 27.a1 and twist X^2-X+2. Modulo 3 the successive reductions of R have x coordinates infinity,2,1,0,1,2. The polynomial is positive, has residues 1,2,2 at 2,1,0 and a square local class at infinity. This gives the same word. The direct conductor-35 construction avoids the isogenous lift.

## Provably nonperiodic control on the same orbit

Let g(z)=((z^5-z)(z^7-z))^2-34. At each of 5 and 7, integral z gives g=1 mod p, and nonintegral z gives g/z^24=1 mod p. Hence the local square classes at both conductor primes are trivial and W(C^(g(z_n)))=sign(g(z_n)). There are no rational zeros, since 34 is not a rational square. The real sign is negative at z=1 and positive for sufficiently large z. The real group J(R) is connected (the cubic has one real root), and P is nontorsion. Each arithmetic progression of n gives a dense real orbit; therefore each progression contains infinitely many signs of either kind. In particular this root-number sequence is not eventually periodic.

## Single combined elliptic family

Set H(z)=h(z)g(z). The twist formula gives W(C^(H(z_n)))=epsilon_n sign(g(z_n)). Thus a single elliptic curve family over Q(t), obtained by twisting C by H(1-t), exactly combines the original period-six word with a nonperiodic geometric sign. For every fixed residue class modulo any integer, this combined sequence takes both signs infinitely often (refine by modulus 6).

This is a constructive comparison, not an identification with the original family E_t. The controls have constant j and only a finite set of conductor-prime local characters plus real sign. Their nonperiodicity comes from real irrational rotation; it does not prove random-like prime-parity behavior or synchronization/desynchronization of the original bridge. The original family has varying j and moving multiplicative primes, so the reduction of its residual sign to a comparable algebraic mechanism remains open.

Verification: finite group reductions computed exactly by modular addition, coefficients checked by congruences; no Magma root-number execution claimed.
