Q := Rationals();
R<X> := PolynomialRing(Q);
K<i> := NumberField(X^2 + 1);

function HalfPoint(K, V)
    e := [K!0, K!1 + K.1, K!1 - K.1];
    // Recover i explicitly, including in extended fields.
    S<z> := PolynomialRing(K);
    ii := Roots(z^2 + 1)[1][1];
    e := [K!0, 1 + ii, 1 - ii];

    x := K!V[1];
    y := K!V[2];
    rr := [K|];

    for j in [1..3] do
        a := x - e[j];
        ok, b := IsSquare(a);

        if not ok then
            L := ext<K | z^2 - a>;
            b := L.1;

            x := L!x;
            y := L!y;
            e := [L!v : v in e];
            rr := [L!v : v in rr];

            K := L;
            S<z> := PolynomialRing(K);
        end if;

        Append(~rr, K!b);
    end for;

    if &*rr ne -y then
        rr[1] := -rr[1];
    end if;

    assert &*rr eq -y;

    s1 := &+rr;
    s2 := rr[1]*rr[2]
        + rr[1]*rr[3]
        + rr[2]*rr[3];

    xx := x + s2;
    yy := -y - s1*s2;

    E := EllipticCurve(
        [K!0, K!(-2), K!0, K!2, K!0]
    );

    W := E![xx, yy, 1];

    assert 2*W eq E![x,y,1];

    return K, [xx,yy];
end function;

start := Cputime();

print "========================================";
print "EXACT CYCLOTOMIC CONTAINMENT";
print "========================================";

A := [K!0,K!0];
B := [1+i,K!0];
P := [K!1,K!1];

printf "Initial absolute degree: %o\n",
    AbsoluteDegree(K);

for k in [2..3] do
    printf "\nTORSION LEVEL %o\n", 2^k;

    K, A := HalfPoint(K,A);
    B := [K!v : v in B];
    P := [K!v : v in P];

    printf "First torsion generator: degree %o\n",
        AbsoluteDegree(K);

    K, B := HalfPoint(K,B);
    A := [K!v : v in A];
    P := [K!v : v in P];

    printf "Second torsion generator: degree %o\n",
        AbsoluteDegree(K);
end for;

printf "\nTorsion field degree: %o\n",
    AbsoluteDegree(K);

for k in [1..3] do
    K,P := HalfPoint(K,P);
    A := [K!v : v in A];
    B := [K!v : v in B];

    printf "P/%o constructed; degree %o; CPU %o\n",
        2^k,AbsoluteDegree(K),Cputime(start);
end for;

E := EllipticCurve(
    [K!0,K!(-2),K!0,K!2,K!0]
);

AA := E![A[1],A[2],1];
BB := E![B[1],B[2],1];
PP := E![P[1],P[2],1];

assert 8*AA eq E!0;
assert 8*BB eq E!0;
assert 4*AA ne E!0;
assert 4*BB ne E!0;
assert 4*AA ne 4*BB;
assert 8*PP eq E![1,1,1];

assert #{a*AA+b*BB :
    a,b in [0..7]} eq 64;

print "TORSION BASIS CERTIFICATE: PASS";
print "EIGHTH DIVISION POINT CERTIFICATE: PASS";

deg := AbsoluteDegree(K);

printf "Affine division field degree: %o\n",deg;
assert deg eq 256;

print "EXPECTED FIELD DEGREE: PASS";

print "Testing cyclotomic containment...";

S<z> := PolynomialRing(K);
roots := Roots(z^8+1);

printf "Number of cyclotomic roots: %o\n",#roots;

if #roots gt 0 then
    w := roots[1][1];

    assert w^8 eq -1;
    assert w^16 eq 1;

    print "PRIMITIVE SIXTEENTH ROOT: VERIFIED";
    print "CYCLOTOMIC CONTAINMENT: PASS";
    print "TRACE-ZERO LEVEL 3: CERTIFIED";
else
    print "CYCLOTOMIC CONTAINMENT: NO";
end if;

printf "Total CPU: %o\n",Cputime(start);
