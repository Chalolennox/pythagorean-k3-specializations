# Primitive Mordell equation and cubic-order index for the sextic correction

2026-12-19. AI-derived proof; independent review pending. On the existing
translated middle progression m=864k+3, t=u/v=31/49 mod128 and mod27,
gcd(u,v)=1, v=q^2, v-u=2r^2, u^2+v^2=2h^2. Here v,u,h are odd
3-units and v_2(F)=1,v_3(F)=3, signed N0=F/54=7 mod8, as in
translated_middle_constant_eligibility_jacobi.md.

## 1. Primitive square-plus-cube identity

Put X=(v^2-u^2)/6 and Y=uvh. Since u,v are odd and u/v=1 mod9,
X is an integer divisible by 3. Direct polynomial expansion gives
    F=-(v^2-u^2)^3-27u^2 v^2(u^2+v^2)
      =-54(4X^3+Y^2).
Moreover gcd(X,Y)=1: at p>=5 dividing X, primitivity ensures
u,v are units and u^2=v^2 mod p; then h^2=v^2 mod p, so Y is a
unit. At 2,3 the given odd unit conditions on u,v,h exclude
divisibility of Y. This is exact, not a height reduction claim for
the underlying orbit.

Write signed N0=d b^2, d signed squarefree, b>0. Here d,b are
coprime to 6 and d=7 mod8, because N0=7 mod8 and b is odd. Then
    Y^2+4X^3+d b^2=0.
Retain the coordinate constraints (and orbit membership):
    v=q^2, u=q^2-2r^2,
    h^2=q^4-2q^2r^2+2r^4, 6X=v^2-u^2, Y=uvh.
A solution of this larger integer system need not lie on the
designated elliptic progression. d is not fixed or bounded.
For fixed d the earlier genus-7 double-cover finiteness argument
applies, but does not bound the union over d.

## 2. Exact cubic order and its maximal discriminant

Define f(z)=z^3+3X z+Y. It is the integral scaled 2-division
polynomial of E_t: in x^3+4A x-8B use z=-h x/2 and multiply by
(-h/2)^3, using A=(v^2-u^2)/(2h^2), B=uv/h^2. Its discriminant
is -27(4X^3+Y^2)=F/2=27 d b^2.
Let L=Q[z]/(f), a cubic etale algebra (a product is allowed),
R=Z[z]/(f), O its maximal integral order, I=[O:R].
The usual discriminant-index identity is Disc(R)=Disc(O) I^2,
which follows by determinant change of integral basis.

For p>=5 dividing Disc(R), f mod p has exactly a double root
and a distinct simple root. Indeed a triple root would have to
be zero (the z^2 coefficient is zero and 3 is a unit), forcing
p|X,Y, impossible. Hensel splits off the simple linear factor
over Z_p, leaving a quadratic etale factor over Q_p. Its maximal
local discriminant has valuation 0 or 1 because p is odd
(a ramified quadratic field is tame, and the split/unramified
cases have unit discriminant). Consequently for p>=5,
    v_p(Disc(O))=v_p(F) mod2,  v_p(I)=floor(v_p(F)/2).
There is no 2-part of I or Disc(O) since F/2 is odd.

At 3 there is an exact further simplification. Since u=v mod9,
h^2=v^2 mod9, hence h=+/-v mod9 (3-adic unit). Then
Y=+/-v^3=+/-1 mod9 (v is a square unit), while 3X=0 mod9.
Choose a=+1 or -1 with a^3+Y=0 mod9. Then f(a)=0 mod9.
Let z denote its class in L, w=z-a; w has characteristic
polynomial w^3+3a w^2+3(a^2+X)w+f(a).
The element w^2/3 is integral: with s_i the elementary symmetric
functions of the three conjugate w values, the elementary
symmetric functions of w_i^2/3 are
    (s1^2-2s2)/3,
    (s2^2-2s1*s3)/9,
    s3^2/27.
All are integers since s1=-3a,s2=3(a^2+X),s3=-f(a) in 9Z.
Yet w^2/3 is not in R (basis coefficient of z^2 is 1/3)
and 3 times it is in R. Thus 3|I. As v3(Disc(R))=3, necessarily
v3(I)=1, v3(Disc(O))=1.
Putting all places and the sign together gives the exact identities
    I=3b,    Disc(O)=3d.
In particular the maximal cubic algebra discriminant is signed
squarefree and =1 mod4 (d=7 mod8). The sextic square part is
precisely the tame nonmaximal-order index. This is not a
claim of irreducibility of every f, or of boundedness of its index.

## 3. Sign constraints

Let U=rad(b)/gcd(rad(b),|d|), the squarefree product of precisely
the tame primes of positive EVEN valuation in F. Equivalently
these are the primes dividing the tame cubic-order index b
but not the maximal discriminant 3d. Thus the reflected
correction is T=(-1/U): T=-1 iff U=3 mod4, and T=+1 iff
U=1 mod4. This is an exact arithmetic constraint when U is
determined as above; replacing rad(b) by b loses primes of
valuation 4,8,... and is not exact.

For the original sign, write gamma=2t(1-t^2) of squareclass
u(u+v). On the middle cylinder the earlier constant Jacobi law
gives W=lambda(|N0|)(-1)^b_e, where b_e counts eligible primes
of positive even valuation. Since lambda(|N0|)=mu(|d|) and
(-1)^b_e=mu(U)*(gamma/U), we obtain
    W=mu(|d| U)*(u(u+v)/U).
Here |d|U=rad(|N0|) is squarefree, the second factor is a
Jacobi symbol and gcd(u(u+v),U)=1. Under eventual W=-1 the
right-hand side must be -1 eventually. The full correction
C=W sign(F) multiplies this by sign(d). This is distinct
from the simpler reflected T condition. The cubic-index
equation alone does not determine the absolute original sign
or settle the unbounded squareclass supply. Fixed-height solvers
can use this equation and the radical/index requirements; no
fixed-size parity-free Diophantine elimination is asserted.

## 4. Checks

Anchor (u,v,h)=(31,49,41): X=240,Y=62279,
N0=-3933969841, f=z^3+720z+62279, Disc(R)=-106217185707.
SymPy round_two gives Disc(O)=-11801909523=3N0 and I=3, in
agreement with b=1. Independently checked primitive local examples
(not orbit samples) f=z^3+3z+11 (v5 of polynomial discriminant
3, max disc -135, v5 max disc 1) and f=z^3+3z+61
(v5 poly disc 2, max disc -4023, v5 max disc 0).
Both have index 5; only the second p=5 has positive even
valuation. These distinguish index primes from even-valuation
index primes. No new large orbit factorizations or solver
finiteness/CI claim. Main and PR83 unchanged.
