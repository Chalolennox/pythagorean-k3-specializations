# Explicit full integer multinorm witnesses at 3P, 6P, 9P (2026-12-08)

AI-authored, independent review pending. Returns to the full support-primitive integer equation from ROOT_PARITY_QUADRIC_PRIMITIVE_MULTINORM, not the norm-one Pell substitution. Original branch. New actual coordinate solutions, no new successful n or infinitude claim.

For primitive t_n=u/v let F=u^6-30u^4 v^2-24u^2 v^4-v^6. For the three rows F has no factor 23. Equation:
 (A²+3B²)(C²-2u E²)=e |F| k²
with gcd(A,B,F)=gcd(C,E,F)=gcd(k,F)=1. Here e=1 for n3,9 (3-divisible suborbit), e=2 for n6 (even-index correction).

n | A | B | C | E | k | e
3 | 1 | 0 | 82824 | 19741 | 4 | 1
6 | 460 | 89 | 71684712571940833268650528 | 11929478130443493336303 | 227349095 | 2
9 | 19414181619745779908 | 10379235288132057157 | 4392933115612692799982662129707988489148 | 163227189529659372976459680397907 | 2705706132708 | 1

First norms respectively 1, 235363=631*373, 700096023463692116980838864349321256411=505725298418800171*941088050120417071*1471.

Actual local container Python runs: SymPy diop_ternary_quadratic_normal solves C²+80E²=2377273841 k² at n3. At n6 solve 373(C²+4095674E²)=41289258902451685149525057760207344226 k². At n9 solve 1471(c²-45088289607790 e²)=15508276722630206721475040889470529134027326854883256141 h², yielding c=1098233278903173199995665532426997122287, e=163227189529659372976459680397907, h=676426533177. Scale C=4c,E=e,k=4h to use the original radicand 2u=721412633724640 rather than the squarefree radicand. This avoids silently assuming divisibility of e by 4. All three full identities and all three gcd tests per row were actually checked by Python integer arithmetic using the retrieved main:data/factorizations.json prime lists (no new primality proof). Standalone replay script reconstructs the rational orbit and checks the full equations, not merely local solvability. Script reconstructed from the tested coordinate checks. No claim that any specific size pattern is necessary for solutions. No change to main or PR83.
