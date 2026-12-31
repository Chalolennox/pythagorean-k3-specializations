# Gap two for the uncorrected original on nP

This uses the controls M_n and N_n from genuine_common_twist_transfer_square.md. Work on the original driver branch. Let F_n be the signed homogeneous sextic and g_n=W(M_n)=(-1)^n sign(F_n). This argument is independent of prime factorization.

## Pointwise exclusion

Write Q=nP and x=x(Q) on y^2=x(x^2-2x+2), so x is nonnegative and t=1-x. If D(t)=t^6-30t^4-24t^2-1 is positive, then t^2>30 and t<=1, hence x>1+sqrt(30)>6. Addition of 2P=(1/4,-5/8) and -2P gives

    x(Q+2P)+x(Q-2P) = 2(4x^2+17x+8)/(4x-1)^2.

Subtracting this expression from one gives (8x^2-42x-15)/(4x-1)^2, strictly positive for x>6. Both neighboring x values are nonnegative and less than one, so both neighboring sextics are strictly negative. The excluded denominator x=1/4 cannot occur when D(t)>0. The rational orbit does not meet D=0 by the rational root test.

Consequently (g_n,g_{n+2}) cannot be (-,-) at odd n or (+,+) at even n. The pointwise transfer is

    g_n g_{n+2} = 1 - 2(I_n + I_{n+2}),   I_j = 1[F_j>0].

## Densities

Let L be the integral from zero to infinity of dx/sqrt(x(x^2-2x+2)), and let r>0 be the unique positive root of D. The positive-F arc has normalized length

    ell = integral from 1+r to infinity of dx/sqrt(x(x^2-2x+2)) divided by L
        = 0.20386731291947445... .

Translation by 2P is an irrational rotation on the connected real driver. The arc and its lag-two translate are disjoint by the pointwise result. Thus on either parity class each mixed pair has density ell, and the only allowed equal pair has density 1-2ell. The raw sign-product autocorrelation is 1-4ell = 0.1845307483221022... . The lag-two product sequence is aperiodic on each parity class, since on every further arithmetic progression both its signs have positive frequency.

For the control of the octic companion the same forbidden pair need not hold. At 5P,7P the recorded first-branch octic Wq signs are both +1 and the correction signs both -1, so the uncorrected companion signs are both -1. The uncorrected original signs are +1,-1. The record is notes/period9_global_signs.csv.

## Consequence for actual corrections

At odd n, two negative actual signs W_n,W_{n+2} force at least one negative correction, since g cannot have a negative pair there. At even n two positive actual signs force at least one negative correction. In particular whenever either forbidden pair appears in actual data at least one endpoint has an odd correction count. Disjointness of the two sextic supports, proved in twin_cutoffs_lag_two.md, does not force independence of those counts.
