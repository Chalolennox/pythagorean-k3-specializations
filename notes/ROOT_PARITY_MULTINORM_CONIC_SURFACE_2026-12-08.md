# Moving norm multipliers: quadric bundle and a fitted conic surface (2026-12-08)

AI-authored, independent review pending. Original nP branch; no root sign requirement. Continues ROOT_PARITY_MULTINORM_ALL_CURVE_OBSTRUCTION and ROOT_PARITY_EVEN_MULTIPLE_MULTINORM. The previous theorem excludes fixed elliptic curves carrying rational-function witnesses for the full-sextic product norm, not all relations between reduced eligible norm values. No proof of infinitude.

## 1. Exact dimensional reduction

For a positive rational input X (e.g. corrected |D| at even n), the product norm equation X=N_(-3)(a+b sqrt(-3))*N_d(c+e sqrt(d)), d=2t, is equivalent to the projective quadric
 C²-d E²=X(A²+3B²).
Take the first witness inverted to go from the product to the quadric; conversely divide the second norm by the first. Since -3 is negative and X nonzero, A=B=0 implies C=E=0 unless d is a rational square. In the split d case product solvability is automatic and there are also projective solutions with A²+3B² nonzero. For nonsquare d every projective point gives the desired witnesses. This is a quadric surface fiber over J, a three-dimensional total space. A rationally prescribed H(t)=A(t)²+3B(t)² nonzero gives a two-dimensional conic bundle
 H(t)(C²-2t E²)=-D(t) Z²
over J, with Z nonzero at nonsquare d. Its rational points above the orbit give full-sextic multinorm solutions with c=-1. The norm condition on the radical is stronger unless all forbidden valuations are odd when positive, e.g. F squarefree. No claim of equivalence of a single prescribed surface with the original unrestricted quadric bundle.

## 2. A fixed scalar cannot reproduce the known successes

At p631, exact BigInt Euler checks for n=3,6,9 give (2t_n/631)=-1 at all three points, with F mod631 respectively -271,0,-592 (signed residues). Archived squarefree F6 has v631(F6)=1. Thus if X=-D(t_n), the condition X/H constant scalar in N_d requires v631(H) respectively even, odd, even. The same result holds with any correction factor supported on 2,3,23, because these are 631-units and v_n^6 squares. No single scalar, even an arbitrary rational one, works at both 3P and 6P, or at both 6P and 9P.

## 3. Construct a fixed conic surface through 3P,6P,9P

Exact local Hilbert-symbol tests executed in container Python/SymPy. Use d'=2u (same squareclass as 2t because v square), X=|F|. Factor d' completely and reuse archived F prime lists (no new large primality certificates). Define H0 as product of F-primes inert in d'; all split in -3 at the three successes. Test (d',X/H0)_p at every place in {2,3,infty,primes dividing d'F}; all other symbols automatically +1. Add a prime q splitting in both fields to correct symbols at the ramified places, searching in ascending order through primes <=200000. Results:
 n | d' absolute factorization | H0 | bad places before correction | q | A | B
 3 | 2^4*5 | 1 | none | 1 | 1 | 0
 6 | 2*11*17*47*233 | 631 | 47,233 | 67 | 155 | 78
 9 | 2^5*5*11*13*17*23*31*53*49081 | 475932034985514695432249397926119141 | 2,11,13,23 | 1471 | 19414181619745779908 | 10379235288132057157

H=A²+3B²=H0*q, constructed by Cornacchia and multiplication in Q(sqrt(-3)), verified by exact integer equality. At all three rows (d',X/H)_p=+1 at all places, including q, so the Hasse principle for the conic gives rational witnesses for X/H. No explicit second-norm rational coordinates claimed. H values respectively 1,42277,700096023463692116980838864349321256411. Each F negative; divide by the square v^6 to get the conic with -D(t). The successful 3,6,9 complete rows have squarefree F, so these give actual norm-only successes, not merely the weaker odd-support condition.

Define t0=0,t3=-40/9,t6=-2047837/2965284,t9=360706316862320/1115133122044881. Let L_i(t)=product_{j!=i}(t-t_j)/(t_i-t_j) for i,j in {0,3,6,9}. Set
 A(t)=L0+L3+155 L6+19414181619745779908 L9,
 B(t)=78 L6+10379235288132057157 L9,
 H=A²+3B².
This is an explicit fixed surface, not a different choice for each n. Exact SymPy interpolation verifies degree A=B=3, H=6, gcd(A,B)=gcd(H,H')=gcd(H,D)=1, H(0)=1. H positive on the real axis since A,B have no common roots. Construction intentionally fits three known successes; no independent new n predicted. The extra normalization at t=0 avoids introducing a nonsquare H(0) into the conic degeneration there. The generic conic is nonsplit by the earlier p83 divisor obstruction, so no rational section on J or any affine multiplication cover. Geometrically ruled over J (Tsen), not a geometrically rational surface.

## 4. Crucial obstruction to any fixed rational-function multiplier H(t)

The surface construction is stronger than norm-only recurrence, and cannot automatically solve it. For any H(t) in N_{Q(sqrt(-3))(t)/Q(t)} of the form A²+3B² with A,B rational functions, D is irreducible over Q(sqrt(-3)) because K=Q(theta) has no rational quadratic subfield (archived reverse norm proof). At the divisor D=0 of Q(t), the constant quadratic extension is unramified inert, so v_D(H)=2k even. Write H=D^{2k} U/V, U,V in Q[t] coprime to D. Choose finite S_H containing 2,3,23, coefficient denominators, leading coefficient issues, and primes dividing the nonzero integer resultants of D with cleared U,V (include any scalar numerator/denominator). For any primitive t=u/v and p outside S_H dividing F, t is p-integral and U(t),V(t) are p-units by the resultant identities. Hence v_p(H(t))=2k v_p(D(t)) is even. If (2t/p)=-1 and v_p(F) odd, -D/H cannot be a local d-norm at p. Thus a fixed surface forces d to split at EVERY odd-valuation good sextic prime outside a fixed finite exceptional set, whereas the two-field norm criterion allows d-inert primes provided they split in -3. This proves that a fixed multiplier can only absorb such odd inert primes at a finite fixed set of rational primes. It does not assert that infinitely many norm-successful specializations have such primes outside the set; that would be an additional arithmetic result. A finite family of surfaces has the same limitation by union of exceptional sets. This is why a fitted surface cannot replace the unrestricted 3-dimensional quadric bundle without further work. For a useful infinite construction, allow the multiplier itself to vary as an additional parameter, or prove the stronger conic-surface recurrence with its extra local constraints.

## 5. Literature connection and scope

Checked Berg and Nakahara, Rational points on conic bundles over elliptic curves, arXiv:1906.09646, HTML introduction and Theorem 1.2; the general issue of rational-point images is studied there, but their special constant-radicand Chatelet setup and torsion conditions are not established for J and our variable radicand. Bhakta, Loughran, Rydin Myerson, Nakahara, The elliptic sieve and Brauer groups, arXiv:2109.03746, abstract and publication metadata, uses elliptic divisibility sequences/sieves for upper estimates of conic-soluble specializations and norm equations, not an established lower bound for our surface. Wiley full text was inaccessible; no detailed theorem applied. No new literature-based infinitude claim.

Observed on 28 December 2026. After repairing the missing parenthesis in the odd-prime Hilbert symbol, the [combined verifier](../code/verify/multinorm_conic_surface.py) reproduced all three rows and the interpolation checks in one run. See the [transcript](data/pr92_multinorm_conic_surface.txt). The archived prime lists remain inputs. No changes to main or PR83. Exact full radical recurrence remains open.
