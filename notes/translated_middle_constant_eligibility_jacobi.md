# Constant weighted eligibility character on the translated middle progression

2026-12-19. AI-derived; independent review pending. Uses translated_sextic_carrier_eligibility_correction.md, triple_eligible_support_and_cubic_norm.md and translated_sextic_octic_mutual_norm_bridge.md. No absolute positivity claim.

Let m=864k+3, t=u/v=31/49 mod128 and mod27, primitive with v>0. Translated squareclasses give v a square, v-u=2r² for an integer r, v odd and prime to 3. Let U=u+v, F=v^6(t^6-30t^4-24t²-1), N0=F/54, N=|N0|. The middle cylinder has v2(F)=1,v3(F)=3, F=10 mod16 and F/2=5 mod8 (from F=10 mod16). Thus N0=7 mod8 (since 27=3 mod8). Also v2(U)=4, U=16U0 with U0 odd, and u,U are 3-units. In particular N is odd and prime to 3 and u U, using F=-v^6 mod u and F=-54v^6 mod U. The rational eligibility character gamma=2t(1-t²) has Q-squareclass [uU] because v is square and v-u=2r².

## 1. Exact constant Jacobi law

For any positive odd D coprime to N, since signed N0=-1 mod4, reciprocity gives
    (D/N)=(-1/D)(N0/D).
This is valid for composite D and either sign of N0 (the conversion from N to N0 contributes the reciprocity sign when N0<0).

Taking D=|u|, F=-v^6 mod |u| implies (N0/|u|)=(-54/|u|). Here 54 is invertible modulo |u|, hence its reciprocal has the same quadratic character. Therefore
    (|u|/N)=(54/|u|)=(6/|u|).
Because v is an odd 3-unit square and t=31/49 mod24, u=7 mod8 and u=1 mod3, so u=7 mod24. The real character (6/|u|)=-1, for both signs of u.

Similarly F=-54v^6 mod |U0| gives (N0/|U0|)=(-1/|U0|); hence (|U0|/N)=+1. As 16 is square, (|U|/N)=+1.
The remaining sign factor for (uU/N) is (-1/N)^{1_(u<0)+1_(U<0)}. If F<0, N=1 mod4 so this is +1. If F>0, the unique positive root s0 of s³-30s²-24s-1 is >30, and t<=1 on the translated real curve; hence t<-sqrt(s0)<-1, both u,U negative, and it is again +1. We conclude exactly:
    (gamma/N)=(uU/N)=-1.
The rational Jacobi symbol here is the product of the local quadratic characters raised to their valuations, not a distinct-prime product. In particular every sample has an odd total multiplicity of ineligible primes.

## 2. Original sign becomes corrected Liouville

Let A be the distinct eligible p>=5 dividing F, and b count the eligible primes having positive EVEN valuation. For p^e||N, the local weighted eligible sign is [- (gamma/p)]^e. Hence the full weighted eligible sign is lambda(N)(gamma/N)=-lambda(N), where lambda is completely multiplicative Liouville. Passing from weighted to distinct introduces exactly (-1)^b. Since stable wild factor is -1 and hypotenuse factors neutral on this cylinder, the original and correction signs become
    W=lambda(N)(-1)^b,
    E=sign(F) lambda(N)(-1)^b.
This removes every moving Jacobi character and leaves only Liouville on the fixed normalized sextic and a positive-even-depth correction. In particular if W eventually negative, lambda(N) must be negative except exactly at indices with b odd. A sufficient positive-density criterion is
    liminf fraction(lambda(N)=+1) > limsup fraction(b odd).
The latter is bounded by the upper density of samples with any eligible p²|N, but neither required asymptotic is proved. The ratio and carrier aperiodicity alone cannot yield them. One must not import square-divisor or Liouville averages over all rational parameters into this thin sequence.

## 3. Exact checks

Anchor u=31,v=49, F=-212434371414, N=23*83*2060749, all tame primes ineligible and squarefree; lambda(N)=-1 and W=-1. Independently tested 1116 coprime translated-coordinate pairs v=q²,u=q²-2r², q=7+3456i,r=3+3456j, 0<=i,j<35; all satisfy the congruence cylinder and real inequality t<=1. Exact BigInt Jacobi calculations verified (uU/N)=-1, (6/|u|)=-1, N0=7 mod8 and 3-free N in all 1116 cases (309 F>0,807 F<0). These calibration pairs are not claimed to be points of the elliptic orbit; the proof applies to the orbit by its established squareclass relations. No full factorization of new orbit values, independent CAS/reviewer, or CI.
