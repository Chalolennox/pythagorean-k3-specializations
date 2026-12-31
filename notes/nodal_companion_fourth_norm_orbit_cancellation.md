# Actual orbit values and cancellation of fourth-norm forcing terms

2026-12-16. Continues a45be74, nodal_companion_fourth_norm_resultant_lift.md. Owner requests inclusion of calculated orbit values. Executed Python Fraction group addition, SymPy factorization, gcd and resultant calculations in local container (no repository access from container). Data: notes/data/pr93_fourth_norm_orbit_cancellation.csv. Original nP branch only, n=1..12. No claim of infinitely many neutral states. Independent review pending.

## 1. Actual arithmetic states
U=u+v, H=v^8 N(u/v), A=mu(U), B=mu(H), M=A*B, where mu retains odd valuations at p=3 mod4 and * is squarefree symmetric difference. At a fixed index gcd(U,H)=1. All 12 U factorizations are complete (all factors <2^64, SymPy isprime); H resolved for indices1..5. Trial division through100000 on H, then factorint limit100000 on H4 and H5 residuals. For H5 the 30-digit residual 101674687460667016557122363749 need not be claimed proven prime: executed exact Gaussian norm certificate 279364694791718^2+153720703760415^2 equals that integer. Hence it makes no inert contribution whether or not prime. CSV H_unresolved=1 means the norm contribution is resolved, not necessarily full primality certification of every factor. H6..12 residuals not factored; B_known and M_known are certified divisors, NOT full values. The residual is coprime to known factors, and M=M_known*mu(H_unresolved) (ordinary product). No additional neutrality occurs at indices2..12, by M_known>1. Exact first five M: 1,1763719251,93,483,208227. In particular 9P has A=1, B divisible19, so not fourth-neutral despite the original triple centre.

## 2. Exact overlap without factoring the full terms
Let W_n=|U_n H_n|. To find gcd(M_i,M_j), factor only gcd(W_i,W_j), retain inert p for which both valuations in the ORIGINAL W values are odd. All these gcds at gaps1,2,4 through n=12 were fully factored and checked using SymPy isprime (small factors). This gives exact cancellations even for unresolved H. For gap2, starting n=1..10:
    gcd(M_n,M_(n+2)) = 1,21,93,69,6717,3,1,27466831,1,607519559.
For gap1, n=1..11:
    1,3,3,3,3,3,3,1,1,1,3.
For gap4, n=1..8:
    1,3,3,21,1,1,3,3.
All U/H cross gcds at these three lags are1 in this finite sample. All H/H gcds have support in {3,5,17}; only3 is inert. Gap2 cancellation at n=8 is 27466831, exactly A8 (all of A8 is inherited by A10). At n=6 raw U gcd=39889=113*353, both split, so no U inert cancellation.

Define C_n=mu((t_n+7)R(t_n))=M_(n-1)*M_(n+1), n=2..11. Raw representatives W_(n-1) W_(n+1) give the exact C squarefree-group values irrespective of incomplete factorization. Executed gcd calculations show gcd(C_n,C_(n+1))=1,1,1,1,1,1,3,3,3 for n=2..10. Thus consecutive forcing terms are coprime in six of nine observed comparisons, and otherwise share only3. This is a finite observation, not a distribution theorem.

Consecutive forcing terms of the SAME parity are different: they share the intermediate M_(n+1) formally. For three endpoint norms L=M_(n-1), B=M_(n+1), R=M_(n+3), exact formula
    gcd(C_n,C_(n+2)) = B/gcd(B,lcm(L,R)) * gcd(L,R)/gcd(B,gcd(L,R)).
Indeed a prime appears in both symmetric differences iff it is in B but neither L nor R, or in both L,R but not B. The lost and extra factors can be obtained from small pairwise gcds, without factoring B. Executed checks for n=2..9:
    n    lost from B          extra
    2    3*31                 1
    3    3*7*23               1
    4    3*31*2239            1
    5    3*23                 7
    6    3*2239               1
    7    3*7*1831*2143        1
    8    1                    3
    9    7*79*1831*2143*2351*3271   3
Here 'lost' and 'extra' are factors in the exact common-support formula, NOT estimates. Telescoping C_n*C_(n+2)=M_(n-1)*M_(n+3) is forced by construction and not independent evidence of a recurrence of neutral states.

## 3. Global separation of U and H at fixed gaps 1 and 2
This finite pattern has a new exact proof at these two gaps. Put x=x(Q), w=x(Q +/- kP), z=x(kP), a=-2,b=2. The biquadratic addition relation is
    (x-z)^2 w² -2[(x+z)(xz+2)-4xz]w +(xz-2)^2=0.
Homogenize in both coordinates, clearing denominators. It follows from the chord formula for the sum and product of the two neighboring x values and extends over O by the homogeneous identity. For p odd, if p divides U_n then x(nP)=2 modp. If p divides H_(n+k) then the homogeneous degree-eight N(1-w) vanishes at the other point, including its projective infinity. Thus the resultant in w of the specialization x=2 and N(1-w) must vanish modp. Use the full degrees 2,8 in the Sylvester determinant, so common roots at infinity also imply resultant divisibility. Translation by -kP obeys the identical relation, so the result holds for the reverse cross pair.

Actually executed SymPy resultants with z=1,1/4 (k=1,2), respectively, clearing denominators of the entire biquadratic before setting x=2:
    k=1: abs resultant=2²*3^6*5²*184185193.
    k=2: abs resultant=2²*3^6*24697*266511874313.
All three nontrivial listed factors are prime by executed SymPy isprime (<2^64). Every prime factor other than2,3 is 1 mod4. And 3 never divides U on the original orbit. Consequently for ALL n (with positive defined indices)
    gcd(A_n,B_(n+k))=gcd(B_n,A_(n+k))=1 for k=1,2.
There is no cross-component inert-prime cancellation at these shifts, even outside the calculated window. This result is not a statement that the whole raw U/H gcd is1. At gap4 the same calculation yields 2²*3^7*24697*41254680410073668694070741304991884593368905087728829; last factor not resolved/proven prime, so no analogous conclusion asserted here.

At gap1 A/A are also disjoint globally: U zeros on the good odd reduction of J are the two rational points +/- (P+T), so simultaneous zeros at consecutive indices would require P=O or P=+/-2P in the reduction, hence P=O or 3P=O. P is finite at all good odd primes and 3P has x=49/9, so only3 could occur, but U is a 3-unit. Consequently gcd(M_n,M_(n+1))=gcd(B_n,B_(n+1)) globally. At gap2 cancellation decomposes exactly into gcd(A_n,A_(n+2))*gcd(B_n,B_(n+2)). This clean split is an actual structural advance, not just enlarging the cutoff.

## 4. Reproducibility
Used exact affine addition on J, U=u+v, H=sum c_i u^(8-i)v^i for coefficients (46647,11663,-92304,-11634,-54,-11640,92376,11665,-46665). All CSV entries obtained from executed arithmetic. To replay overlap, use gcd on W then compute parity by repeated division of W by each prime of its gcd, not parity of the gcd itself. The H5 Gaussian witness removes any need to rely on probable primality of the large remaining factor. See archived CSV for full unresolved cofactors. No independent root-number computation, full CI, or human review. Main and PR83 unchanged. Future target: H/H common support for fixed lags via translated divisors and resultants; control genuinely new inert primes, rather than treating the formal same-parity telescoping as new cancellation.
