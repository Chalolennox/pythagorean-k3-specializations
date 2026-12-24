# Nodal cubic versus driver affine mod-3 field

Proof given (AI-assisted), independent review pending. Let M=Q(r,z,d,ζ3), f(r)=r^6+9r^4−16, z²=2(1+r), d²=3r, λ=(z+d)/(z−d). At p=307 choose r=230,z=48,d=136, and either primitive cube root of unity in F307. These define a degree-one prime of M: f is separable at p (disc(f)=2^22*3^6*23^2), and all quadratic adjunctions split locally at the indicated root. λ=277 mod307 and λ^102=289≠1. Thus the cubic Kummer extension has Frobenius order 3, and this also independently certifies nontriviality.

For J:y²=x³−2x²+2x, direct point count gives trace −18 at 307. Its mod-3 Frobenius A has determinant 1 and trace 0, hence A²=−I and A has order 4. Any affine lift (v,A) has fourth power identity since I+A+A²+A³=0. Thus Frobenius in the field of J[3] and all thirds of P has order 4, including after base change to the degree-one prime of M. All extensions unramified here. A quotient cannot have Frobenius order 3. Consequently M(cuberoot(λ)) intersects the base-changed affine mod-3 field exactly in M, without assuming any full-image theorem.

Reproduce with standard Python:
```python
p=307
r,z,d=230,48,136
assert (r**6+9*r**4-16)%p==0
assert (z*z-2*(1+r))%p==0 and (d*d-3*r)%p==0
l=(z+d)*pow((z-d)%p,-1,p)%p
assert l==277 and pow(l,102,p)==289
def chi(a):
    return 0 if a%p==0 else (1 if pow(a%p,153,p)==1 else -1)
assert -sum(chi(x**3-2*x*x+2*x) for x in range(p))==-18
```
Executed exact checks locally. Scope: affine level 3 only; higher 3-power tower, actual orbit selection and global root-number parity are not resolved. No full CI run.
