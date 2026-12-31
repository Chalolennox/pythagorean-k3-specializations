# Bounded solver iterations for the translated primitive Mordell system

Follow-up to notes/translated_sextic_primitive_mordell_cubic_index.md (commit
0781835f43f553ff4f2a1ff1635cabb44eefeb3a). This is an exact bounded
enumeration, not a proof of finiteness of the correction locus.

## Elimination and completeness within the bound

On the selected translated cylinder, use coprime u,v, v>0, with
v=q², v-u=2r², u²+v²=2h², gcd(v,6)=1, and
49u-31v=0 mod 3456 (the cylinder t=31/49 mod 3456).
The mod-27 condition gives v_3(v-u)=2, and the mod-16 condition
forces r odd; write r=3a with gcd(a,6)=1. The local condition
also implies v_2(u+v)=4 (use modulus 32). Write u+v=16l.
Consequently

    u = 8l-9a², v = 8l+9a² = q²,
    h² = 64l²+81a⁴,
    49u-31v = 144(l-5a²),
    X = (v²-u²)/6 = 48a²l,
    Y = uvh,
    l = 5a² mod 24.

Take a,q,h positive without loss for these square constraints.
Since a²=1 mod 24, l=5 mod 24, so |l|>=5. For K bounding
|X|/48, it suffices to enumerate 1<=a<=floor(sqrt(K/5)) with
gcd(a,6)=1, then all positive q with

    |q²-9a²| <= 8 floor(K/a²),
    q² = 49a² mod 192.

Recover l exactly, filter gcd(u,v)=1, and test h² for a perfect square.
This enumerates all candidates of the stated relaxed coordinate system
inside the bound (membership of the original elliptic orbit is not
required by the solver). Each survivor is checked against
F/54=-(Y²+4X³)=db², with the signed squarefree d, and the primitive
and local conditions in the preceding note. R=rad(b)/gcd(rad(b),|d|),
T=(-1)^{(R-1)/2}; original W=mu(|d|R)*(u(u+v)/R),
with the final factor a Jacobi symbol.

## Reproducible runs

Run python code/verify/pr93_mordell_bounded_solver.py (SymPy).
Optional --norm runs the fixed parameter norm solver, --orbit checks
actual orbit heights, and --cutoff-csv PATH consumes the complete
all-translated inert-prime hit-class scan through 10^6 (not the
selected-step scan; the optional input is not supplied by this script).

| K | q candidates | primitive | solutions |
|---:|---:|---:|---:|
| 1000 | 5 | 5 | 1 |
| 1000000 | 230 | 218 | 1 |
| 1000000000 | 9428 | 8830 | 1 |
| 1000000000000 | 366385 | 341370 | 1 |
| 100000000000000 | 4116884 | 3826492 | 1 |

Every run returned precisely
(a,l,q,h,u,v,X,Y,d,b,R,T,W) =
(1,5,7,41,31,49,240,62279,-3933969841,1,1,+1,-1).
The final run bounds |X| by 4.8e15. This is not a practical orbit-index
bound: by exact division-polynomial recurrence on J, the next positive
index in m=864k+3 already has enormous coordinates:

| m | digits(v) | digits(|X|) | digits(|Y|) | sign X |
|---:|---:|---:|---:|---:|
| 3 | 2 | 3 | 5 | + |
| 867 | 141137 | 282272 | 423409 | - |

Both pass the coordinate and primitivity checks. No factorization of
the latter F was attempted. Thus there are more actual orbit solutions
outside the bounded search, and the enumeration tells us nothing about
the finiteness of either sign class.

For comparison, using the preexisting all-translated scan (4824 inert
primes with 13266 hit classes), exact modular ladder checks find:

| m | (p,valuation) through 10^6 | truncated T |
|---:|---|---:|
| 3 | (23,1),(83,1) | +1 |
| 867 | (23,1),(83,1) | +1 |
| 1731 | none | +1 |
| 2595 | none | +1 |
| 3459 | (1307,1),(1811,1) | +1 |

These are only the truncated reflection correction results, not absolute
root numbers and not a bound on the omitted tail.

## Relaxed norm-equation solver

Fix X and signed squarefree d and use SymPy diop_DN on
Y²+db²=-4X³; filter b>0, gcd(X,Y)=gcd(b,6)=1, Y=±1 mod 9.
The following examples arise from a targeted parameter selection
(not a complete search in X,d):

| X | d | Y | b | R | T |
|---:|---:|---:|---:|---:|---:|
| -48 | 442367 | 1 | 1 | 1 | +1 |
| -48 | 191 | 143 | 47 | 47 | -1 |
| -240 | 456671 | 197 | 11 | 11 | -1 |
| -240 | 55295999 | 1 | 1 | 1 | +1 |
| 48 | -193 | 145 | 49 | 7 | -1 |
| 48 | -193 | 7200515555 | 518304451 | 518304451 | -1 |

For negative d the reported solutions are filtered absolute Pell class
representatives, not a complete list across unit powers.
The example b=49 illustrates why rad(b), not b modulo 4, matters.
None of these relaxed examples is an orbit solution of the full system.
For d=-193 the unit 6224323426849+448036604040 sqrt(193)
establishes infinitely many solutions of the isolated norm equation
by multiplication, but need not preserve the extra coordinate constraints
or correction sign.

All five bounded runs, targeted norm cases and both exact orbit height
checks, and the optional truncated diagnostic were replayed together
successfully. No full CI or independent review is claimed.

Conclusion: even an exact bounded solver gives no finiteness result
at orbit heights. The new elimination enables a height-free study of
the radical parity subject to the joint square constraints; excluding
solutions solely through the isolated norm equation is insufficient.
