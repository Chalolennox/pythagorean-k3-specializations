# Anchor four-coordinate vectors through 9P+T

Follow-up to translated_mordell_bounded_solver_iterations.md. Exact
rational orbit addition from P=(1,1), T=(0,0) on
J:y²=x³-2x²+2x, t=1-x(nP+T)=u/v in lowest terms.
Define q=sqrt(v), r=sqrt((v-u)/2), h=sqrt((u²+v²)/2),
a=r/3 and l=(u+v)/16. The square constraints
q²=9a²+8l, h²=81a⁴+64l² hold at all listed points.
The reduced integer system on m=864k+3 additionally needs
gcd(a,6)=1 and l=5a² mod24.

| n | a | l | q | h |
|---:|---:|---:|---:|---:|
|3|1|5|7|41|
|4|20/3|561/8|31|689|
|5|187/3|-4305|23|49081|
|6|574|2047837/8|2239|3603685|
|7|10951/3|183900990|39889|1476087601|
|8|854360/3|-365693412159/8|603521|816413467841|
|9|11131203|-45088289607790|27466831|1172020019840081|

Only n=3 is on the selected local cylinder
49u-31v=0 mod3456 in this window. At n=9 all four
coordinates are integers, but a is divisible by 3 and
l-5a²=5 mod24, so it is not a second solution of the
restricted integer system.

Define E as the even-positive-valuation eligible-prime correction,
T_corr as the even-positive-valuation inert-prime correction, and
E_ref=E*T_corr as the even-depth correction after t->-t.
The four sign vector is (g_F,E,T_corr,E_ref), where g_F=sign(F).

| n | g_F | E | T_corr | E_ref | original W | nodal V | W*g_F |
|---:|---:|---:|---:|---:|---:|---:|---:|
|3|-|+|+|+|-|+|+|
|4|-|+|+|+|-|-|+|
|5|+|+|+|+|-|+|-|
|6|-|+|+|+|-|+|+|
|7|-|+|+|+|+|+|-|
|8|-|+|+|+|-|+|+|
|9|-|+|+|+|+|-|-|

For each row, the exact homogeneous sextic value
F=u^6-30u^4v²-24u²v^4-v^6 was recomputed, its prime-to-6
part checked against data/factorizations.json, and the
valuation of every archived prime recovered by repeated
division until the remaining cofactor was 1. All tame
valuations are exactly one (assuming the archived primality
certificates). Thus every even-depth correction is neutral.
Original W and nodal V above are taken from the direct local
replay in direct_nodal_companion_both_branches_through9.md;
they are not freshly computed absolute signs here.
The nodal companion is not the untwisted reflection.
Do not import the middle-cylinder identity W=lambda(|F/54|)E
into the other rows. No unbounded neutrality or root-number
infinitude conclusion. Independent review pending.
