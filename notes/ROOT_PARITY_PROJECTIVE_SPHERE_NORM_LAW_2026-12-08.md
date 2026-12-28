# Reverse generalization: projective constant-field norm law on the positive sphere (2026-12-08)

AI-authored elementary theorem, independent review pending. Continues ROOT_PARITY_ACTUAL_NORM_MAGNITUDES, ROOT_PARITY_CONSTANT_CONTROL_NORM_TRANSLATION, ROOT_PARITY_MULTINORM_SQUAREFREE_RATIO_FINITENESS. Original and translated branch; no sign-reversal assumption. User asks to start with the norm that works on the orbit and generalize it to the sphere. Here sphere means the archived normalized three eligible norm magnitudes, not the original circle embedded as an equator. Both interpretations distinguished below.

## 1. Exact projective law

Let L=Q(sqrt(-3)), G=N_{L/Q}(L*) subset positive Q*. By the quadratic norm criterion (or Euclidean Eisenstein integers), a positive rational x is in G iff v_p(x) is even at every p=2 mod3 (including 2). Necessity is the inert norm valuation formula, and sufficiency follows from factoring numerator and denominator, representing split prime factors by Eisenstein norms, 3 by N(sqrt(-3)), and even inert powers by norms of rational scalars. For any positive rational ray [x1:x2:x3] let (m1,m2,m3) be its unique positive primitive integer representative (gcd of the three is 1). Then
 x1/x3, x2/x3 in G iff all m_i in G.
Indeed at each inert prime the two ratio conditions mean the three valuations agree modulo 2, and their minimum is 0 by primitivity. Conversely divide norms. No pairwise coprimality or squarefree restriction needed for this projective statement.

For actual norm triple N1,N2,N3 the coordinates are pairwise coprime and squarefree, and M=N1*N2*N3. Thus M in G iff each N_i in G, equivalently both ratios in G. This is the exact original common-field norm-only translation, since the constant negative control norm G_n is itself in G. The norm equation at arbitrary positive rational direction s on the sphere is therefore
 s1/s3=a²+3b², s2/s3=c²+3d², a,b,c,d in Q.
The law depends on direction, not chosen representative. Explicit parametrization of ALL such directions is normalize(a²+3b²,c²+3d²,1) with both forms positive. This does not define new t_n or allocate the ineligible sextic prime powers. For arbitrary primitive triples with noncoprime entries, product norm alone can cancel inert parity and is NOT equivalent to the projective law; the product equivalence on the orbit uses pairwise coprimality. The canonical correction to full-sextic multinorm applies only with the hypotheses previously established.

## 2. Actual replay and explicit norm representations

Retrieved main:data/factorizations.json and notes/data/root_parity_norm_values.csv from PR92; independently executed JS BigInt product of the archived prime factors selected by M, verified each coordinate pair has gcd1, compared all inert-prime parity obstructions in both ratios with the product criterion, and verified squared length mod8 for all 19 rows. Eight pass: nP 3,6,9; nP+T 2,3,4,5,8. Eleven fail. No new primality certificates. For all eight successes executed modular square roots of -3 by Tonelli-Shanks, Cornacchia representations p=a²+3b² and multiplication (a,b)*(c,d)=(ac-3bd,ad+bc). Directly verified each resulting integer form equals its corresponding coordinate. Data:
orbit,n,(a1,b1),(a2,b2),(a3,b3)
nP,3,(1,0),(1,0),(8,9)
nP,6,(80,13),(6530453443547,266902666154),(1,0)
nP,9,(1,0),(1,0),(1,0)
nP+T,2,(1,0),(1,0),(26,7)
nP+T,3,(1,0),(1,0),(1,0)
nP+T,4,(5411,44546),(1,0),(1,0)
nP+T,5,(1,0),(3127963880,1974342253),(3094,2739)
nP+T,8,(1,0),(5776387,52989298),(1,0)
These are witnesses for the eligible norms, not new full integer equation witnesses or new orbit indices. For the two projective ratios divide corresponding Eisenstein norm elements; e.g. 3P ratios 1/307 both equal (8/307)²+3(9/307)².

## 3. Density and the rational-sphere subtlety

On all positive real directions the projective norm set is dense: positive rational squares alone are dense in positive real numbers, so normalize(a²,c²,1) approximates any direction. Its complement among rational rays is also dense: normalize(5a²,c²,1) fails the first ratio since 5 is inert and its valuation is odd. More strongly both successes and failures are dense among the same class of admissible squarefree pairwise coprime odd integer triples used by the orbit. For any positive target direction (x1,x2,x3) and epsilon>0, take sufficiently large T and distinct primes p_i in ((1-eps)Tx_i,(1+eps)Tx_i), choosing p_i=1 mod3 for success, or p1=2 mod3 and p2,p3=1 mod3 for failure. The prime number theorem in arithmetic progressions for fixed modulus3 ensures arbitrarily many choices in each fixed relative-width interval as T grows; can exclude 2,3,23 and repeats. Normalize and let epsilon tend to zero. This is a statement about the larger abstract sphere of admissible triples, NOT about which triples are realized by F(t) or by the canonical sextic types. In particular a continuous real-valued test cannot be strictly positive on all successful and strictly negative on all failed admissible directions. No open region of the sphere forces the arithmetic law.

Actual N_i are odd since only good primes enter. Thus N1²+N2²+N3²=3 mod8 is never a square, and normalized coordinates are not rational numbers. More exactly they lie in the common real quadratic field Q(sqrt(N1²+N2²+N3²)). The natural rational object is the projective ray in P²(Q), not a rational point on the literal Euclidean unit sphere S²(Q). This is compatible with the archived raw sphere construction and includes the center (1,1,1)/sqrt3. The ratio law avoids the irrational scaling.

## 4. Alternative interpretation: geometric sphere extending the unit circle

If the user means the literal sphere x²+y²+z²=1 containing the original circle, use stereographic coordinates t=y/(1+x), s=z/(1+x). Its function field Q(t,s) is a purely transcendental extension of Q(t), and at s=0 recovers the original unit-circle parametrization. The full-circle forbidden test uses d=-3gamma=-6t(1-t²), not 2u outside the orbit. At the simple sextic divisor of Q(t), both -3 and d are nonsquares in the residue field: the archived p83,t=33 witness has (-3/p)=-1, gamma square, so d nonsquare. The divisor stays inert in both fields after adjoining the independent s, since a nonsquare constant stays nonsquare in a purely transcendental extension of its residue field. Thus no generic rational-function identity cD(t)=N_{-3}(A+B sqrt(-3))*N_d(C+E sqrt(d)) arises solely by adding the stereographic coordinate (fixed nonzero rational c). A nontrivial cover or specialization-sensitive allocation is required. Likewise this extension of the geometric domain does not automatically produce new original-orbit successes. This alternative interpretation is distinct from the projective sphere of three eligible norm magnitudes.

## 5. Remaining target

The successful arithmetic law is now defined intrinsically on the whole positive sphere of rational directions, and it exactly accepts our eight successful archived norm triples. It does not prove that the image of the original orbit meets that set infinitely often. The density result explains why a real rotation/equidistribution law by itself is insufficient: arithmetic control of inert prime supports is still necessary. No proof of full recurrence, finitude, or root-number distribution. Main and PR83 unchanged.
