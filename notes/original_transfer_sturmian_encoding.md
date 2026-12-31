# Exact Sturmian Boolean encoding of the original transfer

2026-12-18. PR93. Proof given, conditional only on the preceding transfer theorem and its real arc classification (notes/full_circle_nodal_transfer.md, notes/original_orbit_nodal_transfer_density.md). AI-derived; independent review and full CI pending. No assertion of absolute sign infinitude. Main and PR83 unchanged.

## 1. Coordinates and three arcs

Write h=q(P), where on the positive y sheet
q(z)= integral_sqrt(z)^infty g(u) du / (2I), g(u)=2/sqrt(u^4-2u^2+2), I=integral_0^infty g(u)du. On the opposite sheet use -q modulo 1. This is the normalized real elliptic group coordinate (orientation chosen with q(P)>0). Let alpha,beta be the two real roots of the numerator of d as classified in the full-circle note. Then the six endpoints in ascending order are

a=q(1-alpha), b=q(2), c=q(1-beta), 1-c,1-b,1-a.

Fill the omitted torsion point q=1/2 inside the central arc for coding purposes; no nP has q=1/2. Likewise no nP hits any endpoint: the poles are excluded on this orbit and d has no rational zero. Use half-open arcs A=[a,b) union [c,1-c) union [1-b,1-a). With x_n={nh}, g_n=1_A(x_n) and G_n=(-1)^g_n. As z(P)=1, z(P+T)=2 and q(T)=1/2, we have b=1/2-h. Since q is strictly decreasing on the positive sheet, b<h, hence 1/4<h<1/2. The two outer lengths are less than b<1/4. The central length is integral_0^sqrt(1-beta) g(u)du / I < 1/4: the numerator is <=2sqrt(0.042)<0.42, and I >= sqrt(2)+2/sqrt(10)>2 by integration over [0,1] and [1,2]. Thus all three interval lengths are strictly less than h and 2h<1. Non-torsion gives irrational h.

Numerical approximations (not interval certificates): h=.2956798735253436711; endpoints .201763360243093564, .204320126474656329, .464129365066949569, .535870634933050431, .795679873525343671, .798236639756906436. Arc mass .076854802329226391.

## 2. Six Sturmian streams and a combinational Boolean circuit

For any real phase a define the bilateral mechanical word

S_a(n)=floor((n+1)h+1-h-a)-floor(nh+1-h-a).

It is binary, Sturmian (irrational slope h), and equals 1 exactly on the circular interval [a,a+h) modulo 1 at x_n. For any arc [l,u) of length <h, since 2h<1, the intersection of the circular intervals [l,l+h) and [u-h,u) is exactly [l,u). Therefore

g_n = OR_{[l,u) in A} (S_l(n) AND S_{u-h}(n)).

This is exact for all n, including n=0 with the infinity convention. No stochastic approximation, prime cutoff or recurrent tail. Let e_n=1_{C_p(n)=-1}, p=767397887 as in original_orbit_nodal_transfer_density.md. The full Boolean opposition indicator is

B_n=1_{R_n=-1}= (1 XOR (n mod 2)) XOR g_n XOR e_n.

The bit e_n is zero off the two exceptional even cosets n=+/-12930364 modulo r=47965488. On those cosets its exact valuation and unit-character evaluation is given in full_circle_nodal_transfer.md. In particular the odd branch has no exceptional correction and B_n=g_n.

One phase can be reused with three-step delay: since 1-b=(b-h)+3h, S_{1-b}(n)=S_{b-h}(n-3). Six combinational streams or five with a delay are sufficient; minimality not claimed. A direct evaluator with n as input needs no persistent history, but exact floor evaluations require access to the irrational rotation with sufficient precision (or exact rational elliptic scalar multiplication and signs). The six streams are not six autonomous finite-state machines.

## 3. One flip-flop driven by Sturmian inputs

For every endpoint c_j in the six-element set above let H_j(n)=floor((n+1)h-c_j)-floor(nh-c_j), another Sturmian word of slope h. Because floor(nh-l)-floor(nh-u)=1_[l,u)({nh}), the real indicator has exact update

g_{n+1}=g_n XOR H_1(n) XOR ... XOR H_6(n),   g_0=0.

This is a one-bit state update, assuming the six synchronized input signals are supplied. It is not a standalone one-bit generator; exact phase information remains external. The parity bit can toggle independently, and the exceptional bit is a separate local computation.

## 4. Not one Sturmian word, even on the clean odd branch

An ordinary Sturmian word is balanced: same-length factors differ in their number of ones by at most one. For B_{2m+1}=g_{2m+1}, exact rational elliptic addition and homogeneous numerator sign give
m=0..24: 0010000000000000000100001.
The factors at m=3..8 (n=7,9,...,17) and m=19..24 (n=39,41,...,49) are respectively 000000 and 100001. These violate balance. Each returns infinitely often by irrational equidistribution: the finite tested orbit phases miss all boundaries, so an open phase interval realizes the same word. Thus no tail of the odd transfer is Sturmian. The full word also contains both 00 (n=21,22) and 11 (n=4,5); these blocks recur with positive density by fixing their start modulo r (parity and no exceptional cosets at these starts), and real equidistribution. The full transfer is not eventually Sturmian either. Exact rational recurrence for verification is included below.

## 5. Linear complexity on the odd branch and full zero entropy

For a binary sequence let p(L) be the number of distinct contiguous words of length L. On odd n the phase step is theta=2h. Each word is constant between the points c_j-k theta, 0<=k<L, modulo 1. The two pole boundaries b and 1-b differ by theta (1-2b=2h). Their two sets therefore contribute at most L+1 points, and the four remaining boundaries contribute at most 4L. No orbit hits the boundary, so

p_odd(L)<=5L+1.

This is an unconditional-on-tails language restriction, not the Sturmian equality L+1. If W(E_tn) were eventually negative then W(V_tn) on the odd branch would have to have the same eventual language up to bit complement, hence at most 5L+1+M words for a fixed M accounting for the finite initial exceptions. An independent superlinear complexity lower bound for the companion on odd n, or an unbounded excess over 5L+1, would contradict eventual negativity. This lower bound is NOT established.

For completeness, the full word has p_full(L)=O(L^2). For K>=0 minimal with r p^K>=L, fixing the start modulo r p^K fixes parity and the truncated exceptional information. On each exceptional coset n=+/-ell+r k, the simple zero of d and exact depth-one formal step give one residue k modulo p^K where v_p(d)>=K+1 (the formal coordinate map is an isometry after dividing d by p). Else d modulo p^(K+1) fixes valuation and normalized unit modulo p, hence e_n. For each of these two unresolved residues modulo r p^K, a length-L block contains at most one position; allow both bits freely. Hence the joint parity/exceptional block has at most 4r p^K possibilities. The real blocks have at most 6L possibilities. Their product is <=24L r p^K=O(L^2), with fixed r,p; entropy lim log(p_full(L))/L=0. This is an upper bound, not an asymptotic formula. It gives another necessary property of an eventually complementary absolute sign sequence, not a proof that the companion lacks it.

## Verification

Exact rational verification of the imbalance and full blocks (Python standard library):

```python
from fractions import Fraction as F
P=(F(1),F(1))
def add(Q,R):
    if Q is None: return R
    if R is None: return Q
    x,y=Q; u,v=R
    if x==u and y==-v: return None
    m=(v-y)/(u-x) if x!=u else (3*x*x-4*x+2)/(2*y)
    z=m*m+2-x-u
    return z,m*(x-z)-y
Q=None
odd=[]; full=[]
for n in range(1,50):
    Q=add(Q,P)
    t=1-Q[0]
    A=(1-t*t)/(1+t*t); B=2*t/(1+t*t)
    s=144-6*B/A
    g=int(s**3+4*A*s-8*B<0)
    full.append((1-n%2)^g) # no exceptional cosets n<=49
    if n%2: odd.append(g)
assert odd[3:9]==[0]*6 and odd[19:25]==[1,0,0,0,0,1]
assert full[20:22]==[0,0] and full[3:5]==[1,1]
print('Exact rational imbalance PASS')
```

Executed the exact rational sign checks and an independent homogeneous numerator check, both passed; also evaluated the combinational and flip-flop encodings for 100000 sample phases with approximate endpoints, including the three-step delay equality (PASS, floating-point diagnostic only). The inequalities justifying arc intersection and the block-complexity proofs do not depend on this numerical check.

Classical reference for mechanical words and balance: Dominique Perrin, Sturmian words, Lecture 2, https://www-igm.univ-mlv.fr/~perrin/Enseignement/Master2011/Slides/Lecture2/slides2.pdf . The elementary balance implication also follows by telescoping the floor differences over L steps.
