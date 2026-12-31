# An obstruction to a squareclass upper bound from the norm equation alone

2026-12-18. AI-derived; independent review pending. Continues translated_octic_squareclass_signature_bound.md. This is a deliberately enlarged integer system, NOT an infinite family of solutions on the original elliptic progression.

The genuine orbit satisfies H+CF+UK^2=0, v2(H)=1,v3(H)=3,H/2=1 mod4, disjoint tame F,H supports, and W=-mu(E_rad). Can these conditions, even with mu(E_rad)=1, force bounded squareclass rank? The following exact counterfamily proves they cannot without the geometric H,K constraints.

Choose primitive t=607/625. It belongs to the same 2^7 and 3^3 t-cylinder (49*607-31*625=10368=3*3456). It also has v=625=25^2 and v-u=18=2*3^2, but u^2+v^2=2*379537 is not twice a square: it is not a claimed orbit point. Its fixed sextic data are
    q=54625212937230769 (prime; SymPy isprime passed; if a certified prime is required, obtain proof separately)
    F=-54q=-2949761498610461526,
    C=179791, U=1232, A=-CF=530340569596673488221066.
The eligibility symbol of 2uv(v^2-u^2) at q is -1, so the tame eligible radical is 1. gcd(q,U C)=1. A has v2=1, v3=3, A/2=1 mod4; 8 divides U, 3 does not divide U.

For n>=1 let a be an integer satisfying 9|a and q does not divide a. Define
    F_n'=F q^(2n), K_n'=a, H_n'=A q^(2n)-U a^2.
Then H_n'+C F_n'+U (K_n')^2=0 exactly. Its tame sextic prime set is still {q}, ineligible for the frozen character, so mu(E_rad')=1 (formal W=-1). Also v2(H_n')=1, H_n'/2=1 mod4, v3(H_n')=3, gcd(H_n',F_n') has no tame prime (q is a unit of neither F'_n but H'_n is nonzero mod q). Thus sigma(H_n')=-sign(H_n') by the same elementary mod-four calculation as on the orbit. Importantly F'_n is no longer the actual homogeneous sextic evaluated at the fixed primitive pair, and H'_n is not constrained to N(u,v), nor is K'_n constrained to the orbit formula. This is a relaxation testing the norm mechanism, not a counterexample to an orbit property.

The squareclass of H'_n is that of the rational quadratic g(x)=A-U x^2, at x=a/q^n. Choose an open interval I within g>0 or g<0, respectively. There are infinitely many primes ell dividing some integer value g(j) (Schur's theorem; g is nonconstant), and all but finitely many are simple-root primes since A U !=0. Given ANY finite set S of previously used squareclass prime supports, choose such ell outside S and the primes dividing 6 U A q. Choose x0 mod ell^2 with g(x0) divisible by ell exactly once: among ell lifts of a simple root mod ell only one is a root mod ell^2. Now impose
    a = q^n x0 mod ell^2, a=0 mod 9, a=1 mod q.
CRT gives a residue class modulo 9*q*ell^2 for each n. For n sufficiently large the interval q^n I has length greater than that modulus, so an admissible integer a exists. Then sign(H'_n) is the desired sign and v_ell(H'_n)=1, since ell !=q and H'_n=q^(2n)g(a/q^n).

Iterating outside the union of previous squareclass prime supports gives a linearly independent sequence of octic squareclasses in EACH compensation state, all satisfying the norm equality, the frozen even sextic eligibility, the exact low-place octic parity, and tame F,H disjointness. The construction uses no heuristic on random primes. Even q's primality can be certified separately; SymPy's test for q<2^64 is deterministic. This proves that a finite-rank upper bound cannot be deduced solely from these ingredients on a system allowing arbitrary K and independent H.

For the negative-H state even the magnitude F can be frozen exactly: set n=0, choose arbitrarily large integer a satisfying the same congruences and avoid old squareclass support via ell. For positive-H state scaling F by q^(2n) keeps its squareclass and complete distinct eligible prime population fixed while enabling rational x. This identifies exactly why a uniform squareclass upper bound must use the genuine identities H=v^8N(t), F=v^6D(t), K=54rs(8u^2+uv-8v^2) and the orbit, rather than treat the mutual norm as a free integer equation.

No global upper bound on actual orbit squareclasses is proved. The earlier 229-dimensional lower bound is not contradicted. Integer constants, valuations, primality test and eligibility character verified locally using SymPy.
