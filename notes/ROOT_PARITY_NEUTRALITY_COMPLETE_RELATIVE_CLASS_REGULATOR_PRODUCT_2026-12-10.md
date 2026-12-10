# Complete relative L(1) product, four-field class-regulator formula, and uniform normalized limit

AI-derived; independent review pending. Continues be30046, 459f120, fdcf12c, 88b2628. New exact four-field formula for the projected relative L-function; GRH uniform normalized special-value bound O((log ell)^(-1/2)), explicit summable negative-part bound; unconditional absolute summability of all omitted local factors, including the division prime itself; pure class-number/regulator convergence criterion and a GRH normalized class-regulator limit. No proof of infinite product convergence, actual inert negative tail, positive/split tail or exact-neutral infinitude/finitude. Main and PR83 unchanged. Executed local Python finite group checks on 1,708,440 affine elements at ell=2,3,5,7,11, and ordinary/non-split Cartan counting at eight primes ell=3..23. No actual class number or regulator computations, new reduction-prime scan, or numerical L-function zeros.

## 1. Four-field Artin formalism

Let L be fixed degree24 eligible field, K=Q(sqrt(-3)), xi character of LK/L, unramified at all finite places by 88b2628. Let J be the fixed non-CM elliptic curve, P=(1,1). At large ell outside a fixed finite exceptional set, rank-one affine image over L is G=GL2(F_ell) semidirect V, V=F_ell²; image over LK is the same by openness restricted to this finite-index subgroup. Hence K is not contained in the full division field over L. Define F=field of one [ell] preimage of P over L, M=L(J[ell]), B=L(J[ell],[ell]^-1 P) full division field, D_ell=|GL2(F_ell)|=(ell²-1)(ell²-ell). Their relative degrees ell²,D_ell,ell² D_ell respectively. Let pi_H be the permutation character of field H, so pi_B is the regular representation of G, pi_M regular of GL2 inflated to G, and pi_F the action on affine points. Write chi_P=pi_F-1. For delta=1_(A=I), exactly
 delta chi_P=(pi_B-pi_M)/D_ell.
Indeed pi_B=ell² D_ell at affine identity only, pi_M=D_ell at all translations A=I only, and chi_P there is ell²-1 for u=0, -1 otherwise. Therefore g_ell=(1-delta)chi_P=pi_F-1-(pi_B-pi_M)/D_ell. This is an equality of rational virtual characters, valid at all Frobenius powers, and after taking inertia invariants linearly. Xi_ell=(1-xi)g_ell. Induction of characters and relative quadratic Artin formalism, with U_H=zeta_H²/zeta_HK, give
 L_ell(s)=L(s,Xi_ell)=(U_F/U_L)(U_M/U_B)^(1/D_ell).
Real logarithms on s>1 and their continuation along real s to1; equivalently raise to D_ell to obtain identity of genuine meromorphic products. No assertion L_ell is an ordinary entire Artin L-function. Every H K/H is nontrivial quadratic and finite-unramified by base change. All relative U have simple poles at1, canceled in these quotients.

Define kappa_H=Res_(s=1) zeta_H, C(H)=(h_H Reg_H/w_H)^2/(h_HK Reg_HK/w_HK), where w counts roots of unity, h ordinary class number, Reg usual regulator. Analytic class number formula and |disc HK|=|disc H|² give
 Res_(s=1) U_H=(2/pi)^(r1(H)) C(H).
For F, r1=4ell by connected real J and ell real preimages; r1(L)=4. M and B contain primitive ell-th roots of unity via Weil pairing, so totally imaginary for ell>2. Thus for the COMPLETE L-value,
 L_ell(1)=(2/pi)^(4(ell-1)) C_ell,
 C_ell = C(F)/C(L) * (C(M)/C(B))^(1/D_ell).
All class numbers here ordinary, regulators and roots of unity retained. No CM relative class number simplification assumed: F and L have mixed signature. Even though the quadratic extension is finite-unramified, class numbers alone do not determine these values. The class number formula gives exact arithmetic interpretation, not an asymptotic convergence estimate. Generalized Brauer-Siegel estimates for individual fields (e.g. Tsfasman–Vladut, https://arxiv.org/abs/math/0205129) do not immediately provide the much smaller signed error required for this product.

## 2. Uniform GRH normalized limit and negative bound

Use good incomplete L-value of be30046. Set a_ell=ell^-1 log L_ell^good(1). For fixed ell, under relevant Dedekind GRH and prior monomial decomposition,
 a_ell = sum_good p b_ell(p)/p + e_ell,
 b_ell(p)=2 n_L(p)1_(p inert)(H_ell(p)-h_ell(p)/ell).
The absolute sum over ell of (loglog(3ell))^beta |e_ell| finite for each fixed beta>=0 by be30046. More directly |e_ell| << ell^(-2/3) log(2ell): every retained rational exponent p^k has odd k>=3, coefficient bounded absolutely by constant, and support requires ell|#J(F_(p^k)), hence p^k>=c ell. Counting all integer powers of exponent>=3 up to T gives O(T^(1/3) log T); summation yields displayed estimate. Negative higher-power contribution is smaller by factor 1/ell, since g_ell/ell=H_ell-h_ell/ell>=-1/ell at every good Frobenius power.

We need bound h_ell (linear eigenvalue-one event) at small and moderate rational primes. For p in (X,2X], ell|N_p implies X>>ell. Count possible N_p multiples of ell, O(X/ell) if any. Each confines p to Hasse interval of length O(sqrt X). Classical modulus-one short interval Brun–Titchmarsh gives O(sqrt X/log X) primes per interval, independently of how many intervals overlap. Therefore
 sum_(p~X,ell|N_p) 1/p << sqrt X/(ell log X).
Alternatively GRH over the nonzero torsion-vector orbit field: normalized permutation character on nonzero torsion vectors divided by ell-1 majorizes eigenvalue-one indicator, normalized degree ell+1, mean 1/(ell-1) by transitivity. Smooth nonnegative explicit formula as in 3c196a7, root log discriminant O(log ell), gives
 sum_(p~X,p!=ell,ell|N_p) 1/p << 1/(ell log X)+ell log(2ell)/(sqrt X log X).
These are rational-prime estimates (fixed field n_L<=24 factor harmless); no need to restrict to inert primes. This second estimate uses Dedekind GRH.

Take W=ell² log ell and T=ell^8. Sum first estimate over dyadic X up to W: O(sqrt W/(ell log ell))=O((log ell)^(-1/2)). For X from W to T use second estimate: pole means sum O(1/ell) since log T/log W bounded; errors geometric O(ell/sqrt W)=O((log ell)^(-1/2)). Consequently
 sum_(p<=ell^8, p good, ell|N_p) 1/p << (log ell)^(-1/2).
For p>T the SIGNED prime sum b_ell/p is O(ell^-2) under GRH, by sharp prime ideal/Artin explicit formula, normalized degree cost O(ell), log conductor per degree O(log ell), giving O(ell sqrt x log^C(x ell)) for the weighted prime Chebyshev sum. Partial summation from T yields O(ell*T^-1/2 log^C(T ell))=O(ell^-2) for sufficiently large ell. Higher-degree/powers and fixed bad/level corrections in this sharp formula are bounded by O(sqrt x log^C(x ell)) after normalization, absorbed. We use exponent 8 only for comfortable slack, not an optimal cutoff.

Hence
 |a_ell| << 1/sqrt(log ell),
 a_ell >= -C/(ell sqrt(log ell)).
The negative bound follows since b_ell(p)>=-48 h_ell(p)/ell, the signed tail O(ell^-2), and negative higher powers O(ell^-5/3 log ell). This is an actual uniform statement, not just fixed-field convergence. It proves L_ell^good(1)^(1/ell)=1+O(1/sqrt(log ell)), and the negative part of the log series is summable across primes even with any fixed loglog weight beta, by the prime number theorem or Chebyshev and partial summation. The positive upper bound does NOT prove summability. In fact an exact further criterion is
 a_ell=2 sum_(p<=ell^8,p good,inert) n_L(p) H_ell(p)/p + r_ell,
 sum_ell (loglog(3ell))^beta |r_ell|<infinity.
The errors are the finite background O(1/(ell sqrt(log ell))), signed tail O(ell^-2), and absolutely summable e_ell from previous note. This is a fixed-ell positive truncation equivalent to the preceding moving integral, not a solution.

## 3. Restore the division prime: unconditional summable local correction

For any rational p, local logarithmic factor of L_ell divided by ell is given by the series of inertia-invariant traces of Xi_ell/ell times Norm(place)^(-k)/k. The trace at a Frobenius power is the average of Xi_ell/ell over the corresponding inertia coset (linearity also for virtual character). Since |g_ell|/ell<=1 and xi unramified, every such trace has absolute value <=2. Thus terms at p=ell of residue degree f>=2 or exponent k>=2 already total O(ell^-2), bounded number of places.

For f=k=1 and sufficiently large ell unramified in fixed L, the local base is Q_ell. Use Serre's ordinary/supersingular mod-ell inertia classification (Galois properties of points of finite order on elliptic curves, translated by Pete L. Clark, p.38 in translation, section1 Propositions12-13 and application in section4; PDF page 38 visually checked, https://static1.squarespace.com/static/57bf2a6de3df281593b7f57d/t/600db4f1676f6519410f71e9/1611511026377/serre_1972_translation.pdf).

Ordinary: the representation is upper triangular with unramified etale quotient, Frobenius on that quotient is alpha=a_ell(J) mod ell (or inverse if opposite convention). It is not 1: J has rational 2-torsion, so N_ell even and 0<N_ell<2ell by Hasse for ell>=7, and ell odd. Thus ell does not divide N_ell, equivalently a_ell(J) not congruent1. The other diagonal eigenvalue in a Frobenius-inertia coset runs uniformly over F_ell^*, because inertia determinant cyclotomic is surjective. Only proportion 1/(ell-1) can have eigenvalue1. The affine projection onto this linear inertia coset is uniform (fibers same size). On all other elements g_ell=0, so normalized inertia average absolute value <=2/(ell-1).

Supersingular: inertia linear image is the full nonsplit Cartan F_(ell²)^*, whose normalizer consists of multiplications and their compositions with field conjugation. Every Frobenius-inertia coset lies in this normalizer. Inside Cartan, eigenvalue1 forces A=I, removed by g_ell. Outside Cartan, A acts as x->a x^ell. Existence of nonzero fixed vector iff Norm(a)=1 (Hilbert90 or cyclic group), exactly ell+1 of ell²-1 elements, proportion 1/(ell-1). Same bound for inertia average. Thus in both cases f=k=1 local logarithmic term gains an extra factor 1/(ell-1) besides ell^-1 from Euler denominator. Uniform unconditional result:
 |ell^-1 log(local rational ell factor of L_ell at1)| << ell^-2.
This treats all sufficiently large ell; finitely many exceptions irrelevant. It relies on projected g, not on an assertion that unprojected affine identity is harmless. No assumption on Kummer translation inertia needed.

## 4. Restore fixed bad primes

At fixed p!=ell, J has potentially good reduction since j=128 integral, and good reduction except at2. Over each fixed completion of L, choose a fixed finite Galois local extension with good reduction. Take fixed positive integer m a multiple of the extension group order. For every Weil element sigma in a Frobenius^k inertia coset at that place (residue degree f), sigma^m belongs to the good reduction Weil subgroup, with residue Frobenius degree mfk over the rational residue field. On prime-to-p torsion its linear action is that of the good reduction Frobenius power. If sigma has eigenvalue1 modulo ell (necessary for g_ell!=0), sigma^m has eigenvalue1 too. Thus ell divides the nonzero group order of the good special fiber over F_(p^(mfk)), which is O(p^(mfk)) by Hasse. This integer is independent of sigma and ell for each fixed place and k (arithmetic Frobenius convention; inverse makes no difference to eigenvalue1). The number of distinct such ell is O(k), and each <=C p^(mfk). By the bound on normalized traces,
 sum_ell (loglog(3ell))^beta * |ell^-1 log local p factor| 
 << sum_(places,k>=1) (1+log(k+2))^beta * k * p^(-fk)/k <infinity.
Finite exceptional ell including ell=p omitted. This is unconditional and works for all fixed rational p excluded in the previous incomplete Euler product, including 2,3,23. Also the same support gives individual correction O_p(ell^-c_p) for some c_p>0, by p^(mfk)>>ell on every contributing term, so it is o((log ell)^(-1/2)). Good primes may take m=1. No numerical local Galois computations needed. This step uses potential good reduction, not a blanket assumption all ramified Euler factors cancel.

Combine sections3-4:
 sum_ell (loglog(3ell))^beta /ell * |log L_ell(1)-log L_ell^good(1)| < infinity.
In particular the incomplete and complete infinite products converge together, or both diverge to +infinity, by previous theorem under GRH. Also ell^-1 log L_ell(1)=O(1/sqrt(log ell)) by section2 and individual correction bounds.

## 5. Pure class-regulator criterion and remaining gap

For beta>1 and cutoffs as in be30046, summability of the integrated rank-one cyclic criterion is now equivalent under GRH to convergence of the COMPLETE product
 prod_ell [(2/pi)^(4(ell-1)) C_ell]^((loglog(3ell))^beta/ell),
where C_ell is the class/regulator ratio in section1. All finite local corrections are absolutely summable; no variable bad-prime deletion remains. Thus if this complete product is finite positive, the negative inert tail is summable under preceding reductions. This is still a sufficient majorant for the true negative discrepancy, not an equivalent criterion to exact neutral indices.

One also obtains a uniform GRH class-regulator asymptotic
 log C_ell = 4(ell-1) log(pi/2)+O(ell/sqrt(log ell)),
 hence C_ell^(1/ell)->(pi/2)^4.
This is a highly canceled ratio of class-number/regulator quantities, not an asymptotic for the individual class numbers. It expresses exactly the archimedean compensation from the relative functional equation. The error must be made summable on division primes after normalization by ell and loglog weight, or its positive part controlled collectively; the current O(log^-1/2) normalized error is far too weak. For example a sufficient much stronger estimate would be a_ell^+ << 1/(ell (log ell)^epsilon), any fixed epsilon>0, but we have not proved it. A global class number formula cannot alone justify such an estimate. No claim that actual negative inert tail or product convergence follows from standard Brauer–Siegel.

## 6. Executed verification

Python exhaustive all affine elements at ell=2,3,5,7,11 (24,432,12000,98784,1597200; total 1708440) verified regular character identity and g projection. Python enumerated nonsplit Cartan and its other normalizer coset at ell=3,5,7,11,13,17,19,23, checking exact eigenvalue-one counts (1 and ell+1 respectively); for every fixed nontrivial etale eigenvalue verified ordinary fraction 1/(ell-1). These are abstract finite group checks; actual local classification supplied by cited theorem. No computation of h, Reg, L(1), or Hecke zeros. Independent review pending. Main and PR83 unchanged.