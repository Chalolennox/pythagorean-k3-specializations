# Expanding private-transfer windows generate the real orbit

2026-12-21. AI-derived proof given; independent review pending. Complements horizontal_symmetric_difference_private_window_obstruction.md. Distinguishes finite observation windows from expanding ones. No absolute-root-number infinitude claim.

## 1. The private two-color partition has no nontrivial rotational symmetry

On J(R) (connected circle), t=1-x, d=64 H(t)/((t²-1)^3(1+t²)) as in full_circle_nodal_transfer.md. Put g=sign(d) away from the finite real boundaries. At t=1 (T=(0,0)) the sign on both sides is negative; fill this removable sign discontinuity by -1. At O use the positive limiting sign. The real negative intervals in t are (alpha,-1) and (beta,1), alpha<-1, 0<beta<1, from the earlier Sturm certificate. On J(R) the first interval lifts to two disjoint open arcs (y positive and negative), while the second lifts to one arc through T after this sign filling. Hence the negative set has three connected components. Its six real boundaries consist of the two rational points t=-1 (x=2,y=+/-2) and the four lifts of the two real H-roots.

Each H-root theta has degree 8 by irreducibility. The lift has y²=(1-theta)(1+theta²). Independent exact SymPy calculation:
    Norm_Q(theta)/Q((1-theta)(1+theta²))
    = Res(H,(1-t)(1+t²))/46647^3
    = 41600/3759303514149 = (2^7*5²*13)/(3^3*71^3*73^3).
This is not a rational square, so y² is not a square in Q(theta) and every H-lift has field degree 16 (strengthens the earlier degree 8-or-16 statement).

If a nonidentity real group translation preserved the private sign almost everywhere, it would permute the three open negative arcs cyclically. A translation fixing an arc fixes its oriented endpoints and is the identity. Thus a nonidentity symmetry would have order three. A nonzero 3-torsion point has algebraic degree at most eight (there are eight nonzero 3-torsion points). Translating a rational boundary by such a torsion point produces a point of degree <=8, so it cannot reach any of the degree-16 H-boundaries. It would have to permute the two rational boundaries; order three is impossible on that two-element set without fixing a point. Contradiction. Thus the private sign partition has trivial translation symmetry, even up to finitely many boundary values.

## 2. A one-sided itinerary determines the real point

Fix any even multiple L of ord(P mod p*=767397887), and a congruence a mod L avoiding the exceptional disc (a=1 works). Write n=a+kL. The existing exact vertical law on this progression gives
    R_{n+jL}=epsilon_a * g(Q_n+jLP),  j>=0,
with epsilon_a fixed. Here Q_n=nP and the step LP is irrational on the connected real circle. More generally freeze the exceptional factor on a suitable deeper return progression.

For Q!=Q' in J(R), let delta=Q'-Q. By trivial symmetry there is a nonempty open interval of z away from boundaries with g(z)!=g(z+delta). Density of the forward LP-orbit gives some j>=0 where the itineraries of Q,Q' differ. Hence the whole one-sided private-transfer itinerary identifies the real point uniquely. This is a statement about the real dynamics, not about efficient evaluation of arithmetical corrections.

Uniform finite-resolution strengthening: for any epsilon>0, consider the compact set of pairs at circular distance >=epsilon. For each such pair choose a j separating their signs strictly away from boundaries as above. The separating pair condition is open. A finite subcover exists, so one sufficiently long initial observation window distinguishes every pair at distance >=epsilon. Thus maximal diameter of private-word fibers tends to zero as the window grows. No quantitative rate is claimed.

## 3. Raw horizontal decoder and its limitation

For any fixed integer s!=0, the raw parity target G_F(Q,s)=(-1)^s sign(D(t(Q))D(t(Q+sP))) has finitely many real boundaries. Given the private word of length K on the L-step sampling progression, consider all real points compatible with it; output the target sign if constant on this fiber, otherwise leave undecided (or choose either sign). For every actual rational orbit point away from these raw boundaries (all sufficiently large regular n, since D irreducible and nonzero rationally), the diameter result implies some finite K depending on n suffices to determine G_F exactly. For a fixed K, undecided fibers must lie within the maximum fiber diameter of a raw boundary; equidistribution then bounds the upper undecided/error density by the Haar measure of those neighborhoods, tending to zero as K->infinity. The preceding distinct-boundary theorem rules out a fixed finite K giving zero asymptotic error. Thus the growing-window decoder is real and a uniform finite observation window is impossible.

Under eventual original constancy, the actual horizontal correction G_C would equal G_F, so an expanding observation window could in principle reproduce the required compensation with arbitrarily small error, and pointwise with index-dependent finite resolution. This does NOT show that the actual arithmetic correction follows this decoder, nor prove that original constancy is possible. It does show that no contradiction can be deduced merely from distinct real boundary degrees once arbitrary expanding windows are allowed. The necessary next target is an arithmetic restriction on the moving support, beyond finite-memory symbolic coding. No main or PR83 changes.
