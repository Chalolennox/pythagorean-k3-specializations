# Genuine common-twist transfer square for the matched sextic controls

2026-12-21. Continues matched_sextic_square_conductor_controls.md. Exact identities; independent review pending.

B=y^2+y=x^3-x^2-7x+10, conductor 121, W(B)=-1. For any rational nonzero b with v11(b)=0, W(B^(b))=-sign(b) via the coprime fundamental-discriminant twist formula. Set a_n=(-1)^(n+1)F_n, M_n=B^(a_n); W(M_n)=g_n=(-1)^n sign(F_n). Let ordinary companion be E_n^(d_n), R_n=W(E_n)W(E_n^(d_n))=(-1)^(n+1)sign(d_n) C_{p*,n}. Define e_n=(-1)^(n+1) C_{p*,n} and q_n=e_n*d_n.

## 11-adic unit certificate (original nP branch)
J has good reduction at 11, order(P mod11)=5. Its subgroup has coordinates O,(1,1),(3,9),(3,2),(1,10). Thus t=1-z only takes residues infinity,0,9. For d=64H(t)/((t^2-1)^3(1+t^2)), the evaluations, with homogeneous leading terms at infinity, are:

t      D(t)  H(t)  (t^2-1)^3(1+t^2)
inf    1     7     1
0      10    8     10
9      4     10    3

All entries mod 11 are nonzero, so v11(F_n)=v11(d_n)=v11(q_n)=0. This sharpens the earlier control construction: no 11-adic stripping of the companion twist is needed on this branch. All computations are finite and direct; D,H as defined in previous transfer notes.

## Genuine algebraic twist identity
N_n=M_n^(q_n)=B^(F_n*d_n*C_{p*,n}) (since a_n*q_n=F_n*d_n*C_{p*,n}). Its root number is -sign(F_n*d_n)*C_{p*,n}=g_n R_n. Thus
    E_n --twist d_n--> E_n^(d_n)
    M_n --twist q_n--> N_n
gives exact root-sign transfers W(E_n)W(M_n)=W(E_n^(d_n))W(N_n)=C_n,
and W(M_n)W(N_n)=W(E_n)W(E_n^(d_n))=R_n.
This is a genuine twist relation inside the auxiliary isomorphism-class family, not an isomorphism or isogeny between E_n and M_n.

## Identical twist on a recurring progression
On odd n with C_{p*,n}=1, e_n=1, q_n=d_n. This occurs on a nonempty AP through n=1: choose an even step divisible by the finite order of P mod p*, so the exceptional residue is avoided throughout. Then
    W(E_n) W(M_n) = W(E_n^(d_n)) W(M_n^(d_n)) = C_n.
Also over K_n=Q(sqrt(d_n)), for nonsquare d_n, base-change factorization gives
    W(E_n/K_n)=W(M_n/K_n)=sign(d_n).
For square d_n the twist comparisons still hold, but do not interpret the product as quadratic-field base change.

Globally the identical-twist rectangle (instead of adjusting by e_n) reads
    W(E_n^(d_n)) W(M_n^(d_n)) = e_n*C_n,
    W(E_n) W(E_n^(d_n)) W(M_n) W(M_n^(d_n)) = e_n.
The difference from a perfect same-twist square is purely the known parity/exceptional factor; no moving sextic contribution.

One can take any fixed lag s on an AP where e_n=e_{n+s}=1 and multiply the cross-control comparisons at the two indices. Both curves' horizontal correction is exactly C_n*C_{n+s}. This is an algebraic realization of the common correction, not an independent restriction on its parity. Common-twist and quadratic base-change products erase C_n, so do not by themselves resolve eventual negativity. The original and the comparison control are not asserted to have matching j-invariants, eligibility, or local norm indices individually.