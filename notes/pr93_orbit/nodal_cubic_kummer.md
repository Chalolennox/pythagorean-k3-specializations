# Nodal cubic Kummer extension

AI-assisted exact computational proof; independent review pending. Set K=Q(r), f=r^6+9r^4−16, M=K(sqrt(2(1+r)),sqrt(3r),ζ3). Let λ=(z+d)/(z−d) with z²=2(1+r), d²=3r. If μ³=λ in M, h=μ+μ⁻¹ satisfies (2−r)(h³−3h)−2(2+5r)=0. The resultant in r is 192 times a degree-18 polynomial irreducible over Q, verified by exact SymPy factorization:
```python
import sympy as s
r,h=s.symbols('r h')
f=r**6+9*r**4-16
R=s.Poly(s.resultant(f,(2-r)*(h**3-3*h)-2*(2+5*r),r),h)
assert R.degree()==18 and R.is_irreducible
```
The factorization returned one degree-18 factor. Thus any such h has degree 18, impossible in M whose degree over Q divides 48 (K degree six and three quadratic adjunctions). Consequently λ is not a cube in M and M(cuberoot(λ))/M is cyclic of degree three. Chebotarev gives relative density 2/3 noncube residue classes among prime ideals of M, away from bad primes. This is not an orbit-selected density, and does not by itself prove an odd divisor of the order at all nodal primes. No full CI or global parity claim.
