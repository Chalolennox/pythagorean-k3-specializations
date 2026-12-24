# Owner factorization of gap-two overlap composite: 82-digit residual

2026-12-16. Owner supplied factorization in chat. Continues notes/nodal_companion_B_gap2_resultant.md at c0782f7. Independently executed exact Python integer multiplication, SymPy primality checks, Fermat witness and modular polynomial Euclidean algorithm in container. No repository access from container. Main and PR83 unchanged.

The exact factorization is C = P1 * C82, where
P1 = 18388247496629
C82 = 1018284306614634622133730399140024865138746911483235798508163704011134140430009963.
The product equals the previous 95-digit integer. SymPy isprime(P1) returns True (within deterministic 64-bit range). P1 = 1 mod4, so this factor cannot contribute to B or its overlap; no orbit-accessibility test at this split prime is required. C82 is 3 mod4 and is composite, with exact Fermat witness
2^(C82-1) mod C82 = 774319433642367610774074133256349131169878155883973698907667576540700675191756596 != 1.
SymPy factorint(C82,limit=100000) returned the unsplit composite; not a prime certificate. Thus the updated unconditional overlap bound is gcd(B_n,B_(n+2)) | 3*rad_inert(C82) | 3*C82. The exact 11/27 ternary overlap density is unchanged.

Additional factorization-free restriction: for G(x)=N(1-x) and R(x)=Res_w(q(x,w),G(w)) from the preceding note, compute their polynomial gcd over Z/C82Z using ordinary Euclidean remainders with explicit inverses of leading coefficients. All nonzero leading coefficients encountered were units. The final monic quadratic is x² + b*x + a with
a = 623429583622964895490812676329158309250478922462738493693028138800929571159942414
b = 578685713862978373368717279756600237922839033428940976610849462396235930780518071.
For delta=b²-4a, executed gcd(delta,C82)=1 and Jacobi(delta,C82)=-1; Jacobi(a,C82)=+1. Because the Euclidean steps have unit pivots, reduction modulo each prime divisor p of C82 gives the same monic gcd. Any common projective root at such p must be finite: G's leading coefficient 46647 is coprime to C82 (also follows from prior complete small-factor coprimality). Consequently every p|C82 with (delta/p)=-1 is inaccessible for the overlap, even before the original cyclic-orbit constraint. Jacobi -1 proves at least one such prime (with odd multiplicity), but neither identifies it nor proves it is inert in Q(i). It does not exclude all prime divisors of C82. Full factorization or further structural argument remains necessary for the proposed gcd in {1,3} theorem. No new density assertion, full CI or independent human review.
