# Square-divisor Dirichlet model and periodic approximation obstruction

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. The full orbit tail remains open.

## Exact ordinary-integer model

For positive integers m define g(m)=(-1)^{#{p: v_p(m)>0 is even}}. This is multiplicative. Writing q=p^{-s}, its local series is 1+q-q^2+q^3-...=(1+2q)/(1+q). Hence for Re(s)>1,

D_g(s)=zeta(s) product_p (1-2p^{-2s}/(1+p^{-s})).

The correction product converges absolutely locally uniformly for Re(s)>1/2. Its value at s=1 is positive. The mean of g is product_p (1-2/[p(p+1)]). Indeed, the density of positive even p-adic valuation is (1-1/p) sum_{j>=1}p^{-2j}=1/[p(p+1)]. Finite prime and valuation truncations are periodic by CRT. The upper density of omitted primes p>Y with p^2|m is bounded by sum_{p>Y}p^{-2}, by counting multiples up to X (only p<=sqrt(X) contribute). Fixed-prime valuation truncation errors are bounded by p^{-K}. This establishes the mean and periodic approximation in density without a Tauberian assumption.

## Candidate orbit correction

In the previously derived k=0 support formula, write F_n=S_n Q_n^2 with signed squarefree S_n and U_n the product of p>=5 with positive even valuation in F_n. The correction is mu(U_n)(2S_n/U_n), with Jacobi symbol. This is not asserted to be the full nonlinear correction. Nor is the moving-character expression asserted multiplicative in n. The ordinary model g omits the character. Its Euler product is in the integer argument, not the elliptic orbit index.

For the orbit, a sufficient tail condition is lim_{Y->infty} limsup_{N->infty} N^{-1} #{n<=N: some p>Y has p^2|F_n}=0. This is unproved; the ordinary-integer counting proof does not transfer. Even fixed-prime periodic approximation of the moving squarefree-part character requires justification: removing squares of other primes preserves a local quadratic character, but the p-adic normalization and valuation must be controlled. The weaker target is vanishing upper density of negative combined omitted correction signs, allowing cancellation.

## Periodic approximation obstruction

On a fixed branch let W_n=C_n U_n^geom, where U_n^geom is a nonconstant Riemann-integrable +/-1 coding of an irrational circle rotation. (The superscript distinguishes it from the square-prime product above.) Let d in (0,1) be its positive Haar density. For any periodic +/-1 sequence P, equidistribution on each residue class gives lower density of P_n U_n^geom=+1 at least min(d,1-d). Thus

lower_density(W_n=+1) >= min(d,1-d) - upper_density(C_n != P_n).

All densities are normalized on the chosen branch. In particular a single approximation with error strictly below min(d,1-d) suffices; convergence in density of periodic approximations is stronger than needed. An exactly periodic linear factor can be absorbed into P or frozen on a progression. The same argument applies after removing a geometric correction provided the new coding remains nonconstant and Riemann integrable.

On a frozen progression, eventual negativity forces the residual to equal minus the geometric coding times the frozen linear sign. Consequently its Fourier-Bohr coefficient at each required irrational harmonic equals the corresponding geometric coefficient with the appropriate phase and sign. A single vanishing required nonzero coefficient contradicts eventual negativity. Equivalently, by Abel summation, a twisted Dirichlet series of the residual has a nonzero radial normalized limit (s-1)D(s,beta) as real s decreases to 1 at such a frequency. Showing that limit is zero suffices; no analytic continuation is required. No classical L-function identification is established.

## Status

Proof given for the ordinary multiplicative model, Euler product, mean, periodic approximation, abstract density and spectral obstruction. Open: identification with the complete nonlinear correction, fixed-prime control where needed, and uniform large-prime parity tail on the actual elliptic orbit. No claim of positive-root-number infinitude for the original family follows yet.
