// Standalone Magma diagnostic; not executed here.
// Unit norm indices via ramified places of quaternion algebras over FIXED K,M.
// The varying S-class ranks are then inferred by Chevalley's formula.
// Change FirstIndex/LastIndex for a short run. SUnitGroup's certification
// depends on the class/unit-group computation in your Magma installation.
FirstIndex := 1; LastIndex := 9;
Q := Rationals(); R<z> := PolynomialRing(Q);
K<th> := NumberField(z^6-30*z^4-24*z^2-1);
M<g> := NumberField(z^12-109188*z^8-991440*z^4-186624);
RM<X> := PolynomialRing(M);
h := GCD(X^6-30*X^4-24*X^2-1, 2*X*(1-X^2)-g^2);
assert Degree(h) eq 1;
thM := -Coefficient(h,0)/Coefficient(h,1);
assert thM^6-30*thM^4-24*thM^2-1 eq 0;
assert 2*thM*(1-thM^2) eq g^2;

function SUnits(F, d)
    O := MaximalOrder(F);
    S := [ q[1] : p in [2,3,23], q in Decomposition(O,p) ];
    U, mU := SUnitGroup(S);
    // Include all abstract generators; odd-order torsion maps to zero.
    gens := [ F!mU(U.i) : i in [1..Ngens(U)] ];
    print "S-unit group: degree, number S-primes, generators", Degree(F), #S, #gens;
    assert #gens ge d;
    return gens;
end function;

function NormIndexRank(F, b, units)
    ff := []; rr := [];
    for i in [1..#units] do
        A := QuaternionAlgebra<F | units[i], b>;
        fp, rp := RamifiedPlaces(A);
        Append(~ff, Seqset(fp)); Append(~rr, Seqset(rp));
    end for;
    fs := &join ff; rs := &join rr;
    fseq := Setseq(fs); rseq := Setseq(rs);
    nc := #fseq+#rseq;
    if nc eq 0 then return 0; end if;
    entries := &cat [ [ GF(2)!(q in ff[i] select 1 else 0) : q in fseq ] cat
                       [ GF(2)!(v in rr[i] select 1 else 0) : v in rseq ] : i in [1..#units] ];
    return Rank(Matrix(GF(2),#units,nc,entries));
end function;

print "Building fixed S-unit groups";
UK := SUnits(K,11); UM := SUnits(M,16);
E := EllipticCurve([ Q!0,Q!-2,Q!0,Q!2,Q!0 ]);
P := E![1,1,1]; T := E![0,0,1];
HK := [[4,6,4,5,8,7,6,7,8],[6,4,8,6,4,7,11,8,9]];
HM := [[6,10,6,7,10,10,8,11,10],[7,4,11,9,6,10,15,10,13]];
DA := [[2,3,1,1,1,1,0,3,2],[1,-1,3,2,0,2,2,1,1]];
Fsign := [[1,1,1,1,1,1,1,1,1],[-1,-1,-1,1,-1,1,1,1,-1]];
Wref := [[1,-1,-1,-1,-1,1,1,-1,1],[-1,1,-1,-1,-1,-1,1,-1,1]];
print "branch n uK uM rankA rankB rho Delta_a W";
for n in [FirstIndex..LastIndex] do
    for j in [1,2] do
        Qn := n*P+(j-1)*T;
        t := 1-Qn[1];
        print "START",j,n,"t",t;
        uk := NormIndexRank(K, th-K!t, UK);
        um := NormIndexRank(M, thM-M!t, UM);
        ra := HK[j][n]-uk; rb := HM[j][n]-um;
        assert ra ge 0 and rb ge ra;
        w := Fsign[j][n]*(-1)^((rb-ra)-DA[j][n]+um-uk);
        assert w eq Wref[j][n];
        print j,n,uk,um,ra,rb,rb-ra,DA[j][n],w;
    end for;
end for;
print "PASS unit-index computation and genus-formula consistency (varying class ranks inferred)";
