# Neutral support on the full rational unit circle

AI-authored, independent review pending. Here neutral means no prime p>=5 dividing F=4a^3+27b^2c with (ab/p)=+1, the full eligible support, not merely the primes inert in Q(sqrt(-3)). This distinction matters for the norm-translation problem. A separate archived norm-triple source was not recovered in this run; use the stated full-support definition.

Write t=u/v, v>0, gcd(u,v)=1, A=(v^2-u^2)/(v^2+u^2), B=2uv/(v^2+u^2). Set G=v^6+24v^4u^2+30v^2u^4-u^6, gamma=2uv(v^2-u^2). At p>=5 the primitive Pythagorean normalization only changes F by a unit factor and ab by a square factor. Thus full neutrality iff no p>=5 divides G with gamma a nonzero square mod p. Exclude axial points. H=max(abs(u),v).

Executed local Python/SymPy:
```python
import sympy as s, math
for H in [10,20,40,80,120]:
    n=k=0
    for v in range(1,H+1):
        for u in range(-H,H+1):
            if math.gcd(u,v)!=1 or u==0 or abs(u)==v: continue
            F=abs(v**6+24*v**4*u*u+30*v*v*u**4-u**6)
            g=2*u*v*(v*v-u*u)
            ps=[p for p in s.factorint(F) if p>=5]
            e=[p for p in ps if pow(g%p,(p-1)//2,p)==1]
            n+=1; k+=not e
    print(H,n,k)
```
Results (H,total,neutral): (10,124,43), (20,508,166), (40,1956,514), (80,7860,1983), (120,17540,4233). Values of G in range below 2^64; factors returned by SymPy factorint. No extrapolation is a theorem.

## Zero density theorem
Let r_p be the number of t mod p with G(t,1)=0 and gamma(t,1) a nonzero square. For fixed finite prime set S, primitive pairs in the height box are equidistributed on the product of P^1(F_p), p in S, by CRT and Möbius inversion; each direction probability 1/(p+1). Thus the limiting fraction avoiding these local exclusions is product_{p in S}(1-r_p/(p+1)). Full neutrality has upper density at most this product. Choose a root alpha of G(t,1) and take the finite Galois closure of Q(alpha,sqrt(2alpha(1-alpha^2))). The radicand is nonzero because G(0,1)=1 and G(+-1,1)=54. Outside finitely many primes, completely split primes supply a root with nonzero square gamma, so r_p>=1 on a positive-density prime set by Chebotarev. Its reciprocal-prime sum diverges; the finite products tend to zero. Therefore full neutrality has height density zero, i.e. neutral count=o(H^2). This gives no lower bound and does not settle infinitude even on the full circle.

## Relaxed norm-translation support
If only eligible primes inert in -3 must be absent, there is an explicit infinite rational-circle construction. On E:y^2=x^3-36x take (12,36); its double is (25/4,-35/8), so it is nontorsion by Nagell-Lutz. For t=x/6, gamma(t,1)=2t(1-t^2)=-3(y/18)^2. Hence at p>=5 inert in -3 gamma is nonsquare or zero whenever t is p-integral; at nonintegral t, G(u,v) is a unit. No eligible inert prime remains. Multiples of the nontorsion point give infinitely many distinct t and rational circle points. This is not full neutrality (split-in--3 primes can remain) and does not prove an infinite intersection with the original orbit. Main and PR83 untouched.
