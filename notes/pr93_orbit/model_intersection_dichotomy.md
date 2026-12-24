# Reconstructed model: infinite-intersection dichotomy

Status: proof given (AI-assisted, independent human review pending); arithmetic residual estimate and Problem H remain open. Companion statements are restricted to indices where the exact relative transfer is defined, with the exceptional local factor included as in boundary_reciprocity.md.

Let x_n=x(nP) on J: y²=x³−2x²+2x, P=(1,1) of infinite order, t_n=1−x_n, F(t)=t⁶−30t⁴−24t²−1. The reconstructed original model from nine_flow.md is H_n=sgn((2x_n−1)(x_n−2)F(t_n)). Write W_n for the actual original root number and E_n=W_n H_n. No identification of E_n with a controlled local symbol is assumed.

## Exact geometric density

The cubic g(s)=s³−30s²−24s−1 has exactly one positive root by Descartes' rule and continuity. Let a be its positive square root; a>1. Set b=1+a. For x>0 the sign of F(1−x) is negative below b and positive above b. Hence H is positive on (1/2,2) and (b,infinity), negative on the other two intervals. Boundary points have zero Haar measure; any finite boundary hits can be omitted.

The real elliptic group is connected (the cubic has one real root). Translation by the infinite-order P is an irrational rotation and is equidistributed for Haar measure, also along every fixed nonzero-step progression. The pushforward to x has density proportional to dx/sqrt(x³−2x²+2x), since the two sheets have equal measure. Define I(c)=2 integral from 0 to 1/sqrt(c) of dz/sqrt(1−2z²+2z⁴), and D=I(0) interpreted as the integral to infinity. Substitution z=1/sqrt(x) proves that I(c)/D is the measure of x>c.

Thus the exact positive model density is p=(I(1/2)−I(2)+I(b))/D. Independent 40-digit mpmath quadrature gives b=6.54804138598127640584777595311660292888, p=0.5257924403159887765247882306904668273991, 1−p=0.4742075596840112234752117693095331726009. These are numerical evaluations, not certified interval bounds.

Reproduce with Python/mpmath:
```python
import mpmath as m
m.mp.dps=40
a=m.sqrt(m.findroot(lambda s:s**3-30*s*s-24*s-1,31))
f=lambda z:2/m.sqrt(1-2*z*z+2*z**4)
I=lambda c:m.quad(f,[0,1/m.sqrt(c)])
D=m.quad(f,[0,1,m.inf])
p=(I(m.mpf('.5'))-I(2)+I(1+a))/D
print(1+a,p,1-p,1-2*p)
```

## Dichotomy and sufficient residual bound

If E_n=+1 only finitely often, then W_n=−H_n eventually. Therefore actual positive signs have asymptotic density exactly 1−p>0. Otherwise the model and original agree infinitely often. This is an unconditional disjunction, not a proof of either alternative individually. Where the companion model uses the exact relative transfer (including exceptional factors), its residual equals E_n identically.

If W_n is eventually negative, then E_n=−H_n eventually and its Cesaro mean converges to 1−2p = −0.05158488063197755304957646138093365479815 (numerical evaluation). Consequently limsup of the residual mean strictly greater than the exact threshold 1−2p suffices for infinitely many actual positive signs. Mean zero would suffice if p>1/2 (as suggested by the quadrature; a certified numerical bound would establish this strict inequality). More generally any failure of convergence to 1−2p excludes eventual negativity. Infinite agreement restricted to either positive model interval also suffices.

The unrestricted infinite agreement alternative alone does not imply positive signs: agreement might occur exclusively on negative model intervals. Nor does equidistribution of x_n prove any independence of E_n from H_n. The reversed Jacobi law in boundary_reciprocity.md has support disjoint from the sextic support; its exactness does not resolve the correlation. The open target is a bound on the actual residual mean or positive-arc intersection, not another fit. No full CI or human review claimed.
