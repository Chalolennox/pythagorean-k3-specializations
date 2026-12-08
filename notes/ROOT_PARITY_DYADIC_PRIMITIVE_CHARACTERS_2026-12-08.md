# Primitive denominator characters: new factor and composite-ring lift

AI-authored, independent review pending. Continues 52833f1 and ee41e4b. Partial result, not an all-depth or depth-three proof.

## New factor

SymPy ECM (B1=11000,B2=110000,max_curve=40,seed=500) found p=2989159435007 dividing C0. Exhaustive odd trial division through sqrt(p) certifies primality. It is inert (p mod 3=2). Unique modular common root of h and G0 is u=1339963632224, U=(u,1194646497123). gamma=735895511752 and Y(u)=112421972036 mod p; all of gamma,u,Y have Euler character +1. Exact Hasse-interval BSGS followed by factor stripping gives ord(3P)=ord(U)=r=249096618524=4*13*2633*1819339. Scalar checks [r]S=[r]U=O and [r/q]S,[r/q]U != O for each prime q|r certify orders. W=U+6P=(1611342208489,2173507456730); [2]W=(0,0), [4]W=O. This is a genuine primitive order-four difference, but not an odd-order target and not exact seed depth three. Hasse interval contains only one multiple of r, namely #J=12r=2989159422288 (distance 12720 from p+1). Since p mod 4=3, J(F_p) has unique nonzero 2-torsion point, so its Sylow 2-subgroup is cyclic of order 16. U belongs to [4]J(F_p) but not [8]J(F_p). Thus the basic eligibility characters and even fourfold divisibility do not suffice on primitive denominator support.

New C0 residual=124491133501611220880010262110421646049946731759468767352683648725559434639347732138686299355147075057223406570938872208610579520219271067849 (141 digits). ECM on six residuals with B1=30000,B2=300000,max_curve=12,seed=987+i found no additional factors. This is not a proof of absence of smaller factors.

## Composite-ring calculation

All six residual moduli (replace C0 by new residual) have a unique simultaneous common root u of h and associated G_i or lifted G_i: modular Euclidean algorithm with invertible leading coefficients ends in a monic linear polynomial. Direct substitution confirms common root. This avoids treating composite rings as fields. For a point with x-coordinate v define Y(v)=v(v^2-2v+2), f(v)=(v^2-2)^2/(4Y(v)), lambda(v)=-1+(3v^2-4v+2)(v-f(v))/(2Y(v)). Then y(2Q)=lambda(v)y(Q). Compute successive v=f(v) and product of lambda over two doublings for second endpoint, three for first. Every denominator and lambda product is a unit modulo the corresponding residual; terminal x agrees with x(24P). Therefore y=y(24P)/product(lambda) is an explicit root of Y(u) modulo the entire composite. All six square identities checked, so every prime divisor has a rational ordinate. No primality claim necessary.

With this chosen y, [2^d]U=24P, d=2 or 3; V=U-6P for second endpoint, U-3P for first. Exact group arithmetic modulo each residual gives [2^(d-1)]V a nonzero 2-torsion point, [2^d]V=O. For C0,C3 terminal torsion is (0,0); for C1,C2,C4,C5 it is (1+i,0) for a root i^2=-1 in the composite ring (i may represent different signs at different divisors). In particular all prime divisors of the last four moduli are 1 mod 4, and inert ones are 5 mod 12. For C0,C3 terminal (0,0) has a rational half at every divisor, implying 2 is a square there. These restrictions follow from the torsion-difference calculation, not from a statistical sample.

Residual Jacobi symbols (columns -3, gamma, u, -3gamma, -3gamma*u):
C0: +,+,-,+,-
C1: -,+,-,-,+
C2: +,-,+,-,-
C3: -,+,-,-,+
C4: +,-,+,-,-
C5: -,-,-,+,-
Consequently a single modular square certificate for -3gamma is impossible for C1,C2,C3,C4. A single modular square certificate for -3gamma*u is impossible for C0,C2,C4,C5. A positive Jacobi symbol does not imply a square, and a negative Jacobi symbol over a composite does not exclude every prime divisor. Before removing the new p, -3gamma had negative Jacobi symbol for C0..C4. No residual has been fully excluded. On the new prime itself all required elementary characters hold, proving that no identity using only those characters can exclude every primitive divisor. Exact odd-order accessibility is essential.

## Scope

The all-depth primitive support question still requires control of the odd-order projection. A uniform proof via only the elementary square classes cannot work; additional characters or higher division constraints may still help. The prior depth-two certificate is not re-proved here. The modular and group checks were executed in local Python scripts; consolidated replay source code/dyadic_primitive_character_check.py archives the same tests but has not separately been run as a repository checkout. Main and PR83 unchanged.
