# Fixed square-class norm construction: axial-only intersection

AI-authored, independent review pending. Continues 44866c1. This is a proof about the sufficient fixed-square-class condition, not about all neutral points.

Original orbit coordinates satisfy y^2=(1-t)(1+t^2). The explicit rational-circle construction imposes 2t(1-t^2)=-3w^2. Set z=3w, so z^2=-6t(1-t^2). For t != 1, r=yz/(1-t) gives r^2=-6t(1+t)(1+t^2). For t != 0, X=-6(1/t+1), Y=6r/t^2 yields E: Y^2=X^3+12X^2+72X, the -6 quadratic twist of J.

## Rank-zero certificate by rational 2-isogeny descent

E has rational 2-torsion (0,0); its 2-isogenous E' has coefficients a'=-24, b'=-144. For a curve y^2=x^3+ax^2+bx, standard 2-isogeny descent uses the square class of x, with alpha(O)=1, alpha((0,0))=b. Each class has a squarefree representative d dividing b and requires N^2=d U^4+a U^2 V^2+(b/d)V^4 for coprime integers U,V. The rank formula is 2^rank=|alpha(E)| |alpha(E')|/4.

On E, x>=0, so possible classes are 1,2,3,6. Class 2 occurs via (0,0), while d=3 gives N^2=3(U^4+4U^2V^2+8V^4). The parenthesis never vanishes modulo 3 for a primitive pair: values 1,2,1 for U-only,V-only,both units. Hence valuation at 3 is exactly 1, impossible. The image is a group, so d=6 is also excluded. Image {1,2}.

On E', possible classes are +/-1,+/-2,+/-3,+/-6, and -1 occurs via (0,0). For d=3, N^2=3(U^4-8U^2V^2-16V^4) has the same mod-3 obstruction. For d=2 or 6, if U is odd then N^2=2 or 6 modulo 8, impossible. If U is even then V is odd and the three quartic terms have sum 8 mod 16 (the last term has valuation 3 and others >=5), also impossible. Thus image {1,-1}, rank zero.

Exact enumeration yields #E(F_5)=8, #E(F_7)=12, #E(F_11)=10 (all good primes); prime-to-p torsion injection at these primes bounds rational torsion by 2, so E(Q)={O,(0,0)}.

For finite t !=0,1, the map to E has finite X,Y, forcing X=0 and t=-1. The omitted t=0,1 and t=infinity are all axial, as is t=-1. In the original J, they come from P,T,O,P+T respectively (up to sign). Thus there is no nonaxial intersection even with all J(Q), not just the cyclic orbit. The statement includes the limiting axial point t=infinity in the projective circle, not in the affine square identity.

Actual local Python/SymPy checks: rational function identity verified exactly by cancel; exhaustive primitive residue pairs for (a,b,d,modulus)=(12,72,3,9),(-24,-144,3,9),(-24,-144,2,16),(-24,-144,6,16) yielded zero allowed pairs each; direct point counting at 5,7,11 yielded 8,12,10. The descent proof above is independent of numerical search.

## General obstruction to finite fixed square-class approaches

For any fixed nonzero rational d, the simultaneous conditions y^2=(1-t)(1+t^2), z^2=2t(1-t^2)/d define the biquadratic cover of P^1 with branch sets {1,i,-i,infinity} and {0,1,-1,infinity}. The union has six distinct geometric points, inertia index 2 at each (including common branch points), and the square classes are independent over Qbar(t) because of differing branch loci. Riemann-Hurwitz gives 2g-2=4*(-2)+6*2=4, hence genus 3 for the smooth projective normalization. By Faltings, each fixed class has finitely many common rational parameters. The same holds for any finite union of fixed classes. This is non-effective generally; the -3 case above is effective and complete. An infinite orbit-compatible construction based on gamma=2t(1-t^2) therefore needs infinitely many square classes, or a weaker norm condition than a fixed square class.

This does not prove finiteness of points without eligible inert primes, nor of all-one norm triples: the square-class condition is sufficient but not necessary. No new global rank or root-number conclusion. Main and PR83 unchanged.
