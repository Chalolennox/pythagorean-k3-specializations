# Odd-order projection: direct prime scan and characteristic-zero independence (2026-12-08)

Continues ee41e4b. AI-authored, independent review pending. No all-depth theorem claimed.

## Prime-side exact algorithm
For S=3P and any positive integer M annihilating S modulo p, write M=2^b r with r odd. Set e=2^b*((2^b)^(-1) mod r), with e=0 for r=1. The CRT gives e=0 mod 2^b and e=1 mod r, hence [e]S is exactly the odd-order component of S, independently of the choice of annihilator M. An actual return phase at sufficiently large k gives +-this component, and its double. This permits testing all actual depths at once without factoring resultants or even computing exact odd order. Obtain M by BSGS in the Hasse interval; verify [M]S=O. Compute exact 2-depth by counting doublings of [r]S to O. Inert p>=5, p!=23; test both finite x-coordinates for h(x)=0 and gamma=2(1-x)(1-(1-x)^2) a nonzero square.

Archived code/dyadic_odd_projection_scan.cpp is the actual source, compiled g++ -O3 -std=c++20. A first compile with -std=c++17 failed because operator!= is synthesized from operator== only in C++20; corrected invocation succeeded. Tested numeric range <=10^7, not an arbitrary-size implementation.

Actual outputs:
```
./return_scan 1000000
DONE count=39264 roots=0 range=5..1000000 depth counts 0:16615 1:9565 2:6532 3:3290 4:1694 5:797 6:407 7:170 8:84 9:56 10:24 11:11 12:11 13:5 14:1 15:2
./return_scan 10000000 1000001
INELIGIBLE p=7743563 U=3441589,286788 V=1901589,2636618
DONE count=293118 roots=1 range=1000001..10000000 depth counts 0:124312 1:71021 2:48877 3:24376 4:12323 5:6145 6:3024 7:1520 8:726 9:378 10:224 11:89 12:50 13:27 14:16 15:2 16:4 17:2 18:1 19:1
```
Total 332382 primes, no forbidden return, exactly one raw sextic-root return. Independent Python group arithmetic at p=7743563 verifies S=(3441589,286788), ord(S)=1290675=3*5^2*17209, so a=0. gamma=5470585, Euler character -1. This is the previously known ineligible prime, not a new obstruction. Finite scan does not settle the six depth-three cofactors or unbounded primes.

## No fixed characteristic-zero linear group relation
Let h=x^6-6x^5-15x^4+100x^3-189x^2+162x-54, K=Q(u) for a root h(u)=0, L=K(v) with v^2=u(u^2-2u+2), U=(u,v). Exact SymPy irreducibility test returned true; disc(h)=2^6*3^18*23^2 (absolute value). Since h(0)<0 and h(x)>0 for sufficiently negative x, K has a real embedding with u<0, hence v^2<0 there, so L/K is quadratic and sign conjugation sends U to -U. U itself is nontorsion: at the degree-one primes over 7 and 47 given by (u,v)=(5,1) and (10,16), direct enumeration by exact affine group addition gives respective orders 12 and 56. Both primes are good, h has simple roots there and v!=0, so these reductions exist (Hensel lifts the coordinates). For a characteristic-zero torsion U the prime-to-residue-characteristic torsion order injects under good reduction, and thus the 3-primary order would be preserved at both primes, contradiction. Therefore U is nontorsion. If [A]U+[B]S were torsion, sign conjugation and subtraction would imply [2A]U torsion, hence A=0, then B=0 because S nontorsion. This excludes a fixed linear group-law identity modulo torsion over the number field as an explanation; it does not exclude other algebraic or arithmetic identities. The remaining all-depth question is the support of denominators of [2^a](U+-S) or [2^(a-1)](U+-2S) at degree-one inert primes where U has odd order and gamma is square. No uniform support exclusion has been proved. Main and PR83 untouched.
