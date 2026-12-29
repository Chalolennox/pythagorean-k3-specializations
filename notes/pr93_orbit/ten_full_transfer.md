# 10P closed: actual inverse reciprocity and all 81 original roots

PR #93. The repository owner supplied the two factors of the previously unresolved 94-digit Q. AI-assisted verification with ChatGPT. Proof and exact [standard-library verifier](../../code/verify/pr93_orbit/verify_ten_full_transfer.py) supplied; independent human review pending. This resolves the pointwise question at 10P, not Problem H or infinitude.

## The factorization and proof of primalities

For the actual t_10 from the driver, the owner supplied
$$
p=466602132860635906136208871393487444339,\qquad
q=4606897767810257921206787533265576123550866823991684541.
$$
Their product is exactly Q. All five factors of N are distinct primes. The three old primes are checked by trial division, p is certified by recursive Pocklington, and q is certified by the following elementary Lucas order argument.

Let alpha be a root of T^2-4T+1 in the algebraic closure of any prime residue field l dividing q. The discriminant 12 is coprime to q, so its two roots are alpha,alpha^{-1} and they are distinct. The order of alpha divides l-1 or l+1. With the Lucas sequence V_0=2,V_1=4,V_{k+1}=4V_k-V_{k-1}, the verifier checks
$$
V_{q+1}=2\pmod q,\qquad
\gcd(V_{(q+1)/r_i}-2,q)=1
$$
for the certified primes r1=34763101430977921189, r2=149734841, both dividing q+1. Hence at every l dividing q the order of alpha divides q+1 but does not divide either (q+1)/r_i. In particular r1*r2 divides this order. Since (r1*r2-1)^2>q, every prime divisor l would exceed sqrt(q). Therefore q is prime. The two r_i and all their required recursive Pocklington factors are certified in the script. No BPSW or probable-prime premise is needed for the new result.

## Complete parity

The exact local characters are:

| prime | (D/p) | (-D/p) |
|---|:---:|:---:|
| 547 | + | - |
| 2557 | - | - |
| 12323894684537 | + | + |
| p (39 digits) | + | - |
| q (55 digits) | + | + |

Thus X=F3^4, Y=F3^2, with no even-depth factors. The exact uncorrected space U=X+Y has dimension six. The original, uncorrected and correction signs are all +1. In the notation of [the exact product model](uncorrected_tower.md),
$$
W_{10}=G_{10}=C_{10}=+1,\qquad
X_{10}\cong\mathbb F_9^2,\quad U_{10}\cong\mathbb F_9^3.
$$
There are exactly 81 original roots and 729 uncorrected ordered root pairs. A whole action preserving the original and the complementary two-plane exists.

## The predicted matrix really occurs

The [conditional Jacobi certificate](ten_jacobi_transfer.md) now evaluates to
$$
C=\begin{pmatrix}1&-1\\-1&-1\end{pmatrix},\quad C^tC=CC^t=-I\pmod3.
$$
The known companion source is the plane on poles 3,1367, both at positive odd valuation. The earlier known plane uses the shared sextic coordinate at 12323894684537 and the negative-valuation pole 7. On these four genuine source directions (shared p1,7,3,1367), the transfer to ordered original axes (p1,547,p,q) is
$$
L=\begin{pmatrix}
1&1&0&0\\
0&1&0&0\\
0&0&1&-1\\
0&0&-1&-1
\end{pmatrix}.
$$
Both blocks are invertible and det L=1 in F3. Thus the selected source is now isomorphic to the **whole** original space, not just an image of unknown codimension. Apply J0=(a,b)->(-b,a) independently to both source pairs; the target action is LJ0L^{-1} (with J0 interpreted block-diagonally). The verifier builds four exact CRT basis roots, enumerates all 81 outputs and checks the cubic and J^2=-I. It also evaluates the two forward hidden roots modulo Q and verifies that the sum/difference gcds recover p and q, as predicted in [the round-trip note](ten_round_trip.md).

This selected-source isomorphism is information-preserving in both directions. It is **not** an isomorphism with the entire ordinary companion fixed space, which contains further transfer coordinates. The reflected companion has cross sign -1 at this index, both unreflected and reflected transfer signs -1 and ordinary reflected companion sign -1, whereas its anti-invariant space is isomorphic to the original four-dimensional X. Hence a whole action on that anti-invariant space exists, even though the ordinary corrected companion cannot have a whole action.

## Verification and scope

The central factor archive now marks n=10 of the nP branch complete. The archive checker, new exact certificate, adapted reflected sign/rank replay, historical selected F9 plane replay, orbit sample, and horizontal original sign replay (stdlib mode) passed locally. The latter also records the new original sign W10=+1. No full CI or independent human review claim. Earlier notes whose computations were conditional or unresolved at n=10 are superseded pointwise by this note; their finite proofs and limitations at other indices remain unchanged.

The 39- and 55-digit sizes explain why the previous small-factor searches were not a reasonable substitute for the owner's completed factorization. This is a successful **pointwise** test of the proposed transfer structure, not a factorization-free proof of original parity on the infinite orbit.
