# All-depth dyadic transitivity via two Frobenius witnesses

AI-authored; independent review pending. Continues 6bff1a8 and c173600. Strong neutrality, eligible-point field L of degree24. No new exact neutral index, no actual orbit exposure asymptotic. Main and PR83 unchanged. Actual local Python/SymPy search and verification. A first search for pure translations modulo8 with linear part identity modulo8 timed out without witnesses; this stronger condition is unnecessary. Standalone certificate code/verify/neutrality_dyadic_all_depth.py commit ce4af9b41a45cec0e0450a5492c824958781bf56 was run locally and all16 tests passed.

## 1. Lifting a one-step Frobenius witness

Let R=Q-kP, nontorsion, choose compatible division points U_j with [2^j]U_j=R, [2]U_(j+1)=U_j. A Galois element g acts affinely on this tree, represented by (A,b) in GL2(Z_2) semidirect Z_2² after choosing a basis of the Tate module and the origins U_j. Assume A=I mod4, b=0 mod4. Write b=4v. For every j>=0, the translation component of g^(2^j) satisfies
 b_j=(I+A+...+A^(2^j-1))b = 2^j b mod 2^(j+3).
Proof by induction using b_(j+1)=(I+A^(2^j))b_j and A^(2^j)=I mod4: the correction term is divisible by 2^(j+4). In particular at level r=j+3, g^(2^j) fixes U_(r-1), and its displacement of U_r is the 2-torsion element represented by v mod2, under the canonical identification J[2] with 2^(r-1) times the Tate module modulo 2^r. This element is the same as g(U_3)-U_3. If it lies outside ker(phi), then the dual-isogeny preimage W_r=phi(U_r) is moved while U_(r-1) is fixed. If it is the nonzero element of ker(phi), then W_r is fixed while U_r is moved. This propagates the two distinct relative quadratic-extension witnesses. It does not assert that g is a pure translation on the entire affine module.

For all integer k, witnesses at k mod8 suffice: when k changes by 8l, replace U_3 by U_3-lP, which keeps the same displacement since P rational. Extend this choice to a compatible tower; the mod4 linear condition does not depend on the chosen origin. For any r>=3 one may use independent origins for the two witnesses. If the lower torsor is transitive, a stabilizer element moving one point in a quadratic fiber makes the intermediate dual-isogeny torsor transitive. Then a stabilizer element moving a point in the next quadratic fiber makes the full r-level torsor transitive. This is the ordinary transitive-base and transitive-fiber group action criterion, applied twice. Start at level4, established in 6bff1a8. No higher polynomial factorizations needed.

## 2. Exact witness for the first step at p83

At degree-one place of L with t=18, Q=(66,77) modulo83, D(t) simple and Y,gamma nonzero squares (checked). #J(F83)=78, trace6. Frobenius characteristic polynomial T²-6T+83 divides T^4-1 over Z/4Z (monic division checked by recurrence); hence its fourth power has linear part I mod4 by Cayley-Hamilton.

For k=0..7, respective Rbar coordinates:
(66,77),(46,30),(47,56),(13,15),(82,59),(72,56),(19,45),(8,20).
Each degree16 polynomial for x([4]V)=x(Rbar) squarefree, with irreducible quartic factors (monic coefficient arrays, descending):
[1,34,13,16,39]
[1,35,35,8,50]
[1,29,63,64,54]
[1,22,64,4,55]
[1,13,77,37,45]
[1,35,13,18,24]
[1,25,71,79,80]
[1,10,68,29,19].
Every homogeneous pullback via x(psi(W))=(w²+4w-4)/(4w) is irreducible degree8 over F83. Thus fourth power of Frobenius fixes a selected V in [4]^-1 R but moves W in psi^-1 V. Select U_3 in phi^-1 W. Then g=Frob83^4 fixes [2]U_3 and its displacement of U_3 lies in J[2] outside ker(phi). Good reduction finite etale prime-to-p torsion/division torsors identify these finite-field Frobenius actions with actions at the corresponding characteristic-zero place; x coordinates determine points within fibers with non-2-torsion target. All assumptions of section1 satisfied.

## 3. Exact witness for the second step at p7

At degree-one place of L with t=3,Q=(5,6), #J(F7)=12, trace -4. Frobenius characteristic polynomial T²+4T+7 divides T^8-1 modulo4. For k=0..7, Rbar:
(5,6),(3,1),(6,3),(6,4),(3,6),(5,1),(5,6),(3,1).
The degree32 polynomial for x([4]psi(W))=x(Rbar) squarefree, with irreducible degree8 factor from following list:
h0=[1,2,0,3,6,2,0,6,5]
h1=[1,1,0,1,3,1,5,4,3]
h2=[1,1,3,4,3,2,3,2,5].
For k=0..7 use h0,h1,h2,h2,h1,h0,h0,h1 respectively. Homogeneous pullback through x(phi(U))=(u²-2u+2)/u irreducible degree16 in every case. Therefore g=Frob7^8 fixes selected W_3 but moves U_3, displacement exactly nonzero element of ker(phi). Again g has A=I mod4 and b=0 mod4. Section1 applies at all r>=3.

## 4. Conclusion and remaining limitation

Combining the two propagated relative steps proves transitivity for every 2^r torsor over L for every integer k, r>=0. Hence kappa_(2^r)=1/2 at all depths. Together with the earlier odd towers and coprime degree lemma, kappa_m=1/2 for every m supported on {2,3,5,7}, with no bound on exponents. This resolves dyadic contribution to finite stabilization exponent, not other auxiliary primes, not the interchange of division level and prime-cutoff limits. The proof relies on previously established level4 transitivity and field degree24; no assumption of GRH or Koblitz. No actual orbit exposure asymptotic, finitude or infinitude theorem.

Replay output:
linear Frobenius certificate 83 78 6 4
PASS first k0..7 (all degrees4,8)
linear Frobenius certificate 7 12 -4 8
PASS last k0..7 (all degrees8,16)
ALL DYADIC FROBENIUS CERTIFICATES PASS

Next target: all remaining odd primes. Prior finite stabilization theorem means only finitely many exceptional prime powers can matter, but an explicit global bound or uniform odd-prime argument remains to be supplied. The dyadic witness strategy uses affine powers near the identity rather than requiring a full Kummer image.
