# Exact first return to the negative numerator interval and bounded neutral runs

2026-12-16. Proof and executed rational interval certificate. Independent review pending. Owner selects the real interval I=(alpha,beta) where the fixed k=12 nodal numerator N is negative and asks to restrict the recurrence to this space. Continues nodal_companion_fourth_norm_gaussian_split.md, original_fourth_norm_and_constant_x_seed.md. No H conclusion. In particular bounded runs are not finiteness of isolated neutral visits.

## 1. Elliptic real coordinate

Let f(z)=1/sqrt(z(z²-2z+2)), Omega=int_0^infty f(z) dz. Choose circle coordinate q on J(R) with q(O)=0 and for y>0, q(z,y)=int_z^infty f(w) dw/(2 Omega); on y<0 use 1-q(z,-y). The sign of the invariant differential is chosen accordingly, so group addition adds q modulo one. Put h=q(P), a=q(1-alpha,positive y), b=q(1-beta,positive y). Then q(nP)=nh mod1 and I corresponds to A=(a,b) union B=(1-b,1-a). The orientation (or original two-step state) is needed, not t alone. Since P has infinite order and J(R) is connected, h is irrational. The orbit never repeats and every fixed congruence progression is dense.

Values (numerical quadrature, NOT the exact certificate):
    a=.20176336024309356396
    b=.46412936506694956945
    h=.29567987352534367109
    mu(I)=2(b-a)=.52473200964771201099.

## 2. Exact first-return map

The following six open pieces give the actual first return R(q)=q+kh mod1. On the orbit the endpoints are avoided: the boundary t=alpha,beta is irrational (N irreducible, previously checked), and every cut is a translate of one of those boundaries. For arbitrary real starts at cuts, define the first return with the original open-set membership convention.

    q interval                    k
    (a,1-a-2h)                   2
    (1-a-2h,1-b-h)               4
    (1-b-h,b)                    1
    (1-b,1+b-3h)                 3
    (1+b-3h,1+a-2h)              4
    (1+a-2h,1-a)                 2

All actual orbit return times lie in {1,2,3,4}. The six interval images and disjointness from A union B at each earlier step were verified by exact rational endpoint inequalities (section5). Conditional natural frequencies of the return times, by equidistribution, equal lengths of pieces with that k divided by 2(b-a):
    k=1 .426767568095546
    k=2 .367704953157258
    k=3 .078552687467154
    k=4 .126974791280042.
The frequencies shown are numerical approximations to exact affine length ratios. The original selected interval is not intrinsically a small set in Haar measure: its mass is about52.47%, not the narrow even-neutral arc. No periodic points of the induced map since any cycle would give a positive integer K with Kh=0 mod1.

## 3. Neutral compatible states and a uniform bound on consecutive neutral RETURNS

Use parity p=n mod2. The two coprime Gaussian norm conditions from the previous note require, for actual M_n=1,
    p=0: alpha<t<-1,
    p=1: -1<t<beta.
Set c=q(z=2,y>0)=1/2-h exactly. Proof: T has circle coordinate 1/2, x(P+T)=2 and y(P+T)=-2, so the positive-y partner is -(P+T). Thus the necessary compatible set S1 in (q,p) is the union of:
    (a,c),0; (1-c,1-a),0; (c,b),1; (1-b,1-c),1.
The first-return dynamics on this space is (q,p)->(q+kh mod1,p+k mod2) with k from section2.

Let S_j be the possible CURRENT states after j consecutive compatible visits, including the starting visit. Then S_(j+1)=R(S_j) intersect S1, where R also updates parity. Exact affine interval propagation gives:
    S2:
      (2h-a,3h-b),1
      (b+h,a+2h),1
      (1/2-h,3h-1/2),1
    S3:
      (b+3h-1,a+4h-1),1
      (2h-a,3h-b),1
    S4: empty.
All inequalities (including exact coincident endpoints) verified symbolically as affine expressions using the identity c=1/2-h, not by floating point tolerance. In particular every block of FOUR successive visits to I contains at least one with M_n !=1. Thus no invariant nonempty orbit of the induced first-return map lies entirely in the neutral set, even after arbitrary compatible starting point in the parity-lifted state. A jump map which skips nonneutral visits would be a DIFFERENT return map; its existence infinitely often has not been shown.

The exact S2/S3 are necessary real candidates only, not a certificate that any actual pair/triple of consecutive induced visits is Gaussian-neutral. This bound permits infinitely many separated visits to M=1; it does not exclude them.

## 4. Relative density within I

The odd and even necessary real arcs partition I (up to -1). Their compatible parity lift has half the Haar mass of I. The prior exact ternary condition even v3(H) has density1/3, independent of parity and real arc in the sense established in the previous note by CRT, finite 3-adic truncation and irrational rotation. Therefore among visits to I, the necessary joint real/parity/ternary event has exact limiting frequency1/6. Consequently
    limsup #{n<=X : M_n=1}/#{n<=X : t_n in I} <= 1/6.
All neutral points are in I, so this is also the previous absolute upper density mu(I)/6, now interpreted as a rigorous constraint on the first-return system. Neither this nor the bounded runs proves zero density or finitude.

## 5. Executed rational certificate

Executed Python/SymPy Sturm root counts: exactly two real roots, one each in (-1041933/10^6,-1041932/10^6) and (958646/10^6,958647/10^6). For rational integration bounds use z=w² and inversion w->1/w. Then
    Omega=int_0^1 g0(w) dw + int_0^1 g1(w) dw,
    g0=2/sqrt(w^4-2w²+2),
    g1=2/sqrt(1-2w²+2w^4).
Both functions on [0,1] have derivative absolute value <=12 (the second denominator polynomial >=1/2, derivative abs<=4). Midpoint quadrature on [0,L] with m=20000 equal intervals has error <=3L²/m by the Lipschitz bound. For each midpoint evaluate g by flooring 10^12*g using integer square roots, then allow additional L/10^12 error. Bound the variable rational integral endpoints with floor/ceil square roots at scale10^12. Use
    a=int_0^(1/sqrt(1-alpha)) g1/(2 Omega),
    b=(Omega-int_0^sqrt(1-beta) g0)/(2 Omega),
    h=int_0^1 g1/(2 Omega).
Exact rational bounds obtained (decimal display outward rounded here):
    4.03616165<Omega<4.03676166
    .20173921<a<.20178747
    .46405652<b<.46420182
    .29563932<h<.29572044.
The exact rational bounds underlying these displays were used for all comparisons. For section2, at each of eight corners of the a,b,h box, assert strict ordering of each piece's endpoints, and for j<k check translated interval [l+jh,r+jh] does not meet interiors of either target interval plus integer translates 0,1,2,3, and for j=k check it lies inside one translate. These comparisons are affine with the same interval relations throughout the box. For section3 represent each endpoint by its rational coefficients in (1,a,b,h) and compare differences at all corners: max<0 or min>=0, otherwise raise an error. Every comparison passed after substituting c=1/2-h (without that exact identity an interval-only comparison was undecided). All S2/S3 intervals nonempty and S4 empty. This is an exact certificate; no assumption about numerical quadrature accuracy beyond the stated rigorous error.

Executed Fraction affine elliptic additions for n=1..25 and membership using the rational root brackets. Visit indices:
    1,2,6,8,9,11,12,15,16,18,19,21,25.
Return gaps:
    1,4,2,1,2,1,3,1,2,1,2,4.
These reproduce the finite return-time alphabet; not a proof of arithmetic neutrality at those points. No full CI, human review or full factorization. Main and PR83 unchanged.
