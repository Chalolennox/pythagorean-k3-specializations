# First negative returns on the odd uncorrected original

Continues uncorrected_gap_two.md. Independent review pending. This concerns M_n on the original driver branch, not the uncorrected octic companion.

At odd n, g_n=W(M_n)=-1 exactly on the real arc of length ell=0.20386731291947445... centered at zero. Write omega=0.29567987352534367... for the angle of P, choosing the positive orientation. The negative arc can be translated to [0,ell), and one step of the odd subsequence adds 2 omega mod 1. Actual orbit points do not hit the endpoints since D has no rational root.

For j=1,3,4,6 the distance from 2j omega to the nearest integer exceeds ell, so those steps never return to the arc. Put u=4 omega-1 and v=3-10 omega. We have 0<v<u<ell<u+v. At step 2 the displacement is +u, at step 5 it is -v, and at step 7 it is u-v. Thus for a starting coordinate z on the arc the first return is:

    [0,ell-u)   step 2, index gap 4
    [ell-u,v)   step 7, index gap 14
    [v,ell)     step 5, index gap 10.

In the middle case z+u-v lies in [ell-v,u), inside the arc. Every interval has positive length. Irrational rotation gives relative frequencies (ell-u)/ell, (u+v-ell)/ell and (ell-v)/ell respectively among negative returns. Consequently runs of positive signs between consecutive negatives on odd indices have lengths exactly 1,4,6. Each occurs infinitely often.

There is also a four-position bound. With delta=2-6 omega we have ell<delta and 3 delta<1-ell. Thus the four negative arcs at offsets 0,6,12,18 are disjoint. At most one of these four odd positions is negative. The proportion of odd starts attaining exactly one negative is 4 ell. Four is optimal for an at-most-one constraint with fixed distinct even offsets, since five arcs of length ell have total length greater than one and some pair then overlaps on an open interval.

Since W_n=g_n C_n, two positive corrections among those four positions force at least one positive actual root number. Likewise, on an all-negative actual odd tail the positive C signs would have precisely the same return law and long-run frequencies as the negative g signs. This necessary condition does not establish occurrence of violations.

scripts/verify_odd_negative_returns.py checks the strict inequalities with rational bounds. Under x=(z/(1-z))^2 the real integral has integrand 2/sqrt((2z-1)^2+(1-z)^4). Each of the 10000 cells has endpoints bounding each summand separately, since 1/2 is a grid point. The code uses integer square roots with outward rounding. The integral from zero to one gives the denominator L, that from 1/2 to one divided by 2L gives omega and the integral starting at the transformed sextic boundary divided by L gives ell.
