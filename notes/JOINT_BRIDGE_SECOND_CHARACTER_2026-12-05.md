# Second sextic reciprocity character: local coupling and linear obstruction (2026-12-05)

AI-authored proof, pending independent review. Original nP orbit only. Follows JOINT_BRIDGE_CUBIC_NORM_2026-12-05.md. No claim about H or H^-.

Put D=t^6-30t^4-24t^2-1, B=t(-t^3+30t+2), K=Q(theta), D(theta)=0, beta=B(theta). For primitive t=u/v on the orbit, F=v^6 D(t), e=v_23(F), F0=F/23^e, N'=|F0| (F is prime to 6, by the existing orbit lemma). Define
 C=(69/N'), R=(-1)^e C=(F/3)(F0/23),
 S=(u(-u^3+30uv^2+2v^3)/N').
Symbols with composite positive denominator are Jacobi. At good p|F the character of beta at the unique prime dividing alpha=u-v theta equals the numerator character in S (v^4 is square). Exact resultant Res(D,B)=452709=3^9*23, so beta is a unit outside 3,23. Orient roots a1 a2 a3=1. At theta=a1, beta=theta^2(a2+a3)^2. In the documented degree24 sextic splitting field, root stabilizer is C2^2, with characters chi69 and chi_beta. On chi69=+1, chi_beta=+1 iff all six roots rational; chi_beta=-1 iff only the fixed pair is rational. The identity chi_beta(t) chi_beta(-t)=chi69 at good roots follows from B(t)B(-t)=t^4(a2^2-a3^2)^2 and disc(g)=g'(t^2)^2(a2^2-a3^2)^2 at such a root.

## Exact local product

For H_l=product of quadratic Hilbert symbols (alpha,beta) over places of K above l, Hilbert reciprocity gives S=H_2 H_3 H_23 H_infty. At good primes this is exactly the multiplicity-weighted residue character, since alpha has residue-degree-one support and beta is a unit. At the real embeddings beta<0: g has two negative roots (signs at -1,-1/2,0) and one positive root, hence a2,a3 are distinct purely imaginary at either real embedding of theta. Thus H_infty=sgn(F).

At 3, F is prime to 3 and beta can have positive valuation only at theta=-1 mod3 (B mod3=-t(t+1)^3). The sum of residue-degree-weighted valuations there is 9, by the norm. Hence H_3=(u+v/3), with parentheses denoting the Legendre symbol of u+v. On the nP orbit x is a square (the usual rational 2-isogeny descent homomorphism x mod squares maps P to 1), so v=b^2 and u=b^2-a^2 for x=a^2/b^2. The order of P mod3 is 3; the nonzero residues have t=0 and the identity residue has 3|b, 3∤a. Consequently H_3=-(F/3).

At 2, beta and alpha are units. If b is odd then a must be odd: otherwise v_2(x) is positive even and the equation of J gives v_2(y^2)=v_2(x)+1, impossible. Therefore t=0 mod8 and alpha is locally square-equivalent to -theta, since v=b^2 and 1-t/theta lies in 1+8 O at all dyadic places, hence is square by Hensel. For alpha=-theta, Hilbert reciprocity gives H_2=+1: H_3=+1, H_23=(5/23)=-1, H_infty=-1, all other finite symbols trivial. If b is even, alpha=-a^2(1- (b/a)^2(1-theta)); the second factor belongs to 1+4 O and defines a trivial or unramified quadratic extension (use the integral polynomial X^2-X-c for 1+4c), so its Hilbert symbol with the unit beta is +1. The product for -1 equals (-1,Norm beta)_2 by the norm projection formula, which is +1 since Norm beta=452709=1 mod4. Thus H_2=+1 for all n.

At 23 the only prime dividing beta is the degree-one simple-root place theta=-5 mod23; the norm valuation is one. Indeed D mod23=(t-5)(t+5)(t^2+9)^2, and B is nonzero at the other roots. The lift theta=409 mod529 gives beta/23=7 mod23 (nonsquare) and D'(theta)=9 mod23 (square). If e=0, H_23=( (u+5v)/23 ). If e>0, the order-ten reduction orbit shows t=-5 mod23 (n=±2 mod10) and alpha has valuation e at this place, with no other 23-adic support. The odd-prime Hilbert formula yields H_23=(alpha/23^e /23), since (-1/23)=(7/23)=-1 cancel in the exponent e. Also F0 ≡ (alpha/23^e) v^5 D'(theta) mod23, with v square and derivative square; hence H_23=(F0/23). This proves
 S = -sgn(F)(F/3) H_23.
In particular S R = -sgn(F) on the exceptional classes. More generally, evaluating the order-ten orbit gives
 S R = sgn(F) kappa(n),
 kappa=-1 for n=1,2,8,9 mod10, +1 for n=0,3,4,5,6,7 mod10.
At n=0 mod10, u=-a^2 mod23 and F=u^6 mod23, giving kappa=+1. Other unhit classes use the t residues 0,16,22,1,22,16,0. Equivalently S C=(-1)^e sgn(F) kappa(n). The normalized 23-adic unit cancels exactly; the real sign and valuation parity must not be dropped. S itself is not asserted periodic.

## What this does and does not reduce

Write b_{ij} for multiplicity parity in the four good-prime populations with (chi69,chi_beta)=(i,j). C gives b_{-+}+b_{--} modulo2, S gives b_{+-}+b_{--}. These are two linear constraints; their right-hand sides are locally linked as above. The remaining split-cubic parity is b_{++}+b_{+-}. Neither it nor the total parity lies in the F2 span of the two character rows. Even the third character (product of the first two) only gives their sum. Indeed all four classes occur on this specific orbit, with explicit (p,n,t mod p) witnesses ++:(83,12,33), +-:(149,16,20), -+:(197,33,34), --:(631,67,142), verified by finite-field point addition. Witnesses establish support, not independence of actual global population parities.

Thus the next missing bit is nonlinear in the root-stabilizer characters, not another quadratic character of that stabilizer. The second character supplies an exact coupling but does NOT remove the other half of the prime population from the unknown Liouville parity. The even-valuation eligible correction remains. No new coverage scan or asymptotic statement.

Exact resultant, local residue computations, witnesses, and rational Jacobi check n=1..40 were executed locally using Python/SymPy. The all-n formula uses the preceding Hilbert-symbol argument, not extrapolation. Independent human review pending. PR83 and canonical paper unchanged.
