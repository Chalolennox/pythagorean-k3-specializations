# Mixed norm-one torus and exact local eligibility character (2026-12-06)

AI-authored elementary deduction, independent mathematical review pending. Continues COMPOSED_REVERSE_NORM_FIELDS and COMPOSED_NORM_CONSTANT_RADICAL_OBSTRUCTION. No hypothesis about H, no sign-distribution conclusion. 

Let t=1-z on J, D=t^6-30t^4-24t²-1, a=3(z-2), b=6(z-1), so b-a=3z, with z=r² on the original nP orbit. Work at regular points (a,b,z nonzero). In the mixed quadratic algebra with sqrt(ab), define
 U=(a+b+2sqrt(ab))/(3z).
Then U*bar U=1, and U is the square of the previously normalized radical eta=(sqrt(b)+sqrt(a))/sqrt(3z). Its trace is U+U^(-1)=6-8/z, hence z=8/(6-U-U^(-1)), t=(U+U^(-1)+2)/(U+U^(-1)-6).
Two further exact norms are
 N(U+1)=2+Tr(U)=4b/(3z),
 N(U-1)=2-Tr(U)=-4a/(3z).
In particular on the orbit N((r/2)(U+1))=b/3=-2t and N((r/2)(U-1))=-a/3=1+t. This is a pair of relative norms in the SAME mixed field; their sum is z. The constant 3 has factored out of both radicands, not out of the original discriminant norm.

## Exact local torus character

For any prime p>=5 dividing the primitive sextic F_n, all of a,b,z,3 and the primitive denominator are units, and a is a square modulo p by the first reverse norm (this includes 23). Write chi=(b/p) and c=(3/p). The mixed quadratic residue algebra A_p=F_p[s]/(s²-ab) is split if chi=+1 and a field if chi=-1. Its norm-one group T_p is cyclic of order p-chi (in the split case identify it with F_p^* using one coordinate). Define its quadratic character k_p(U)=U^((p-chi)/2), interpreted as scalar +/-1 in A_p. This gives an exact identity
 k_p(U)=chi*c.
Proof: choose alpha=sqrt(a) in F_p^*, beta=sqrt(b) in F_(p²), and rho=sqrt(3z) in F_(p²). Set eta=(beta+alpha)/rho, eta^2=U, eta^(-1)=(beta-alpha)/rho. Since z is a rational square unit, rho^p=c*rho. If chi=+1, eta^p=c*eta, so U^((p-1)/2)=c. If chi=-1, eta^p=(-beta+alpha)/(c*rho)=-c*eta^(-1), so U^((p+1)/2)=-c. In the split case the other choice of s inverts U and gives the same sign. All computations are valid for any positive valuation of the sextic. Thus the original local root factor is
 w_p=-chi=-(3/p)*k_p(U).
The norm-one element is a square within T_p iff chi=c; being a square in the ambient field is not the same as being a square in T_p. In particular norm one does not force the torus character to be trivial.

Independent exact replay with Python/SymPy, using multiplication in F_p[s]/(s²-ab) (so no square-root selection needed):
 n,p,chi,c,k_p(U)
 2,4241,+1,-1,-1
 5,2851,-1,-1,+1
 2,23,-1,+1,-1.
At 23 the local factor -chi=+1 as expected. No new factorization/primality certificate needed for these previously certified small primes.

## Discriminant re-expression and limit

Put H=U+1/U. Then D(t)=[(H+2)^6-30(H+2)^4(H-6)^2-24(H+2)^2(H-6)^4-(H-6)^6]/(H-6)^6. Thus discriminant hits are exactly zeros of an explicit polynomial in the torus trace at good primes; the substitution does not discard odd valuation by squaring. The numerator after clearing U denominators is reciprocal of degree 12. SymPy expansion/factorization over Q gave -2 times the irreducible polynomial with descending coefficients [27,-324,1350,-4532,6645,-264,104788,-264,6645,-4532,1350,-324,27]. The sign of H-6 versus 6-H is irrelevant in the sixth power. This is a rational re-expression, not a full norm from the mixed quadratic field (previous divisor obstruction still applies).

The new local identity rewrites eligibility as quadratic divisibility in a norm-one torus. It does not make the torus sign constant nor prove cancellation of the product over sextic prime support. Both torus signs occur at actual hits, even with the same value of (3/p), as 4241 and 2851 show. The remaining question is whether the orbit imposes a global relation on these torus quadratic characters at all distinct primes dividing the trace polynomial; ordinary norm membership alone gives no such relation. Main and PR83 unchanged. No Magma run or independent review claimed.
