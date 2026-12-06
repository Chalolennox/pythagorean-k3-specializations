// Standalone delta_8 decision. Handbook checked, not executed.
// No varying B class group. Rigorous default; timeout is inconclusive.
Q := Rationals(); Z := Integers(); F2 := GF(2);
R<t> := PolynomialRing(Q);
D := t^6-30*t^4-24*t^2-1;
K<th> := NumberField(D);
M<g> := NumberField(t^12-109188*t^8-991440*t^4-186624);
RM<X> := PolynomialRing(M);
h := GCD(X^6-30*X^4-24*X^2-1,2*X*(1-X^2)-g^2);
assert Degree(h) eq 1;
thM := -Coefficient(h,0)/Coefficient(h,1);
assert Evaluate(D,thM) eq 0 and 2*thM*(1-thM^2) eq g^2;
J := EllipticCurve([Q!0,Q!-2,Q!0,Q!2,Q!0]);
P := J![1,1,1]; T := J![0,0,1];
T8 := 1-(8*P+T)[1];
assert T8 eq -1095624421759/364237597441;
u := Numerator(T8); v := Denominator(T8);
bK := v*th-u; b := v*thM-u;
Apoly := 891715526174190502048*t^5-4755274010506740701792*t^4
       +696218686040045516704*t^3-3712743051093467261792*t^2
       +28969896548196674656*t-154488502329607475360;
aK := Evaluate(Apoly,th); a := Evaluate(Apoly,thM);
ps := [Z|181,8456963754372181,1143775645981565351,
       47753800121867236572402232971235631];
assert &and[IsPrime(p) : p in ps];
assert Abs(Norm(bK)) eq 54*(&*ps);
function PrimesOver(O, ps)
    return [q[1] : p in ps, q in Decomposition(O,p)];
end function;
function StripS(n)
    n := Abs(n);
    for p in [2,3,23] do while n mod p eq 0 do n div:= p; end while; end for;
    return n;
end function;
assert Norm(aK) eq -207015600995572076159611161020616341116752359904509952;
assert StripS(Norm(aK)) eq ps[1]*ps[3];
OK := MaximalOrder(K); OM := MaximalOrder(M);
SK := PrimesOver(OK,[2,3,23]); SM := PrimesOver(OM,[2,3,23]);
assert #SK eq 7 and #SM eq 9;
assert Discriminant(OK) eq 24681024;
assert Discriminant(OM) eq -22455814189863665664;
for q in SK do assert IsLocalSquare(aK,q) or IsLocalSquare(aK*bK,q); end for;
sa := RealSigns(aK); sb := RealSigns(bK);
assert &and[sa[i] eq 1 : i in [1..#sb] | sb[i] eq 1];
print "K ramified character and Hilbert obstruction:";
for p in ps do
    qs := [q : q in PrimesOver(OK,[p]) | Valuation(bK,q) ne 0];
    assert #qs eq 1 and Valuation(bK,qs[1]) eq 1;
    q := qs[1]; e := Valuation(aK,q);
    bit := not IsLocalSquare(aK/bK^e,q);
    assert bit eq (p in [ps[1],ps[3]]);
    assert HilbertSymbol(aK,aK*bK,q) eq (bit select -1 else 1);
    print p, "a valuation",e,"Artin nontrivial",bit;
end for;
for q in SM cat PrimesOver(OM,ps) do
    assert HilbertSymbol(a,a*b,q) eq 1;
end for;
sa := RealSigns(a); sab := RealSigns(a*b);
assert &and[not(sa[i] eq -1 and sab[i] eq -1) : i in [1..#sa]];
assert not IsSquare(a) and not IsSquare(b) and not IsSquare(a*b);
print "PASS: global dihedral embedding obstruction vanishes over M";
print "Preparing fixed M S-class group (rigorous default)";
CM,mCM := ClassGroup(OM);
SCM := quo<CM | [q @@ mCM : q in SM]>;
assert #SCM eq 1;
U,mU := UnitGroup(OM : GRH := false);
print "PASS: fixed M S-class trivial";
PP<xx,yy,zz> := ProjectiveSpace(M,2);
C := Conic(PP,xx^2-a*yy^2-a*b*zz^2);
print "Solving degree-12 conic; CPU",Cputime();
ok,pt := HasRationalPoint(C);
assert ok and pt[3] ne 0;
x0 := pt[1]/pt[3]; y0 := pt[2]/pt[3];
assert x0^2-a*y0^2 eq a*b;
print "PASS: exact conic solution; CPU",Cputime();
d := LCM(Denominator(x0),Denominator(y0));
L0<rr> := ext<M | X^2-a>;
L := AbsoluteField(L0);
gL := L!(L0!g); rL := L!rr;
function IntoL(m, gL)
    cs := Eltseq(m);
    return &+[(Parent(gL)!cs[i])*gL^(i-1) : i in [1..#cs]];
end function;
aL := IntoL(a,gL); bL := IntoL(b,gL);
assert Evaluate(DefiningPolynomial(M),gL) eq 0 and rL^2 eq aL;
z := d^2*(IntoL(x0,gL)+IntoL(y0,gL)*rL);
assert z ne 0 and IsIntegral(z);
print "Preparing auxiliary degree",Degree(L),"maximal order (no class group)";
OL := MaximalOrder(L);
print "Factoring conic denominator; digits",#IntegerToString(d);
extra := [p[1] : p in Factorization(d)];
assert &and[IsPrime(p) : p in extra];
RationalSupport := Setseq(Seqset([Z|2,3,23] cat ps cat extra));
print "Rational twist support:",RationalSupport;
TM := PrimesOver(OM,RationalSupport);
G,m := pSelmerGroup(2,Set(TM) : Integral := true);
bs,inv := AbelianBasis(G);
assert &and[i eq 2 : i in inv] and #G eq 2^#bs;
assert #bs eq 7+#TM;
basis := [M!(q @@ m) : q in bs];
print "Twist space dimension",#basis;
reps := [IntoL(c,gL) : c in basis] cat [z];
rows := [[F2|] : i in [1..#reps]];
for q in PrimesOver(OL,RationalSupport) do
    p := Minimum(q);
    if p in [2,3,23] then
        V,mq := LocalMultiplicativeGroupModSquares(q);
        vb := mq(Domain(mq)!bL); pivot := 0;
        for k in [1..Dimension(V)] do
            if vb[k] ne 0 then pivot := k; break; end if;
        end for;
        for i in [1..#reps] do
            w := mq(Domain(mq)!reps[i]);
            if pivot ne 0 then w := w+w[pivot]*vb; end if;
            rows[i] := rows[i] cat Eltseq(w);
        end for;
    elif Valuation(bL,q) mod 2 eq 0 then
        for i in [1..#reps] do
            rows[i] := rows[i] cat [F2!(Valuation(reps[i],q) mod 2)];
        end for;
    end if;
end for;
sb := RealSigns(bL);
for i in [1..#reps] do
    sa := RealSigns(reps[i]);
    rows[i] := rows[i] cat [F2!((sa[k] eq -1) select 1 else 0) : k in [1..#sb] | sb[k] eq 1];
end for;
Mat := Matrix(F2,#rows,#rows[1],&cat rows);
W := Nullspace(Mat);
print "Twist matrix dimensions",Nrows(Mat),Ncols(Mat),"rank",Rank(Mat);
sol := [w : w in Basis(W) | w[#reps] eq 1];
if #sol eq 0 then
    print "DELTA_8 = 0; no unramified cyclic quartic lift exists";
    print "Actual norm-kernel 2-rank = 2; norm sequence splits";
else
    w := sol[1]; c := M!1;
    for i in [1..#basis] do if w[i] eq 1 then c *:= basis[i]; end if; end for;
    rad := z*IntoL(c,gL);
    for q in PrimesOver(OL,RationalSupport) do
        if Minimum(q) in [2,3,23] then
            assert IsLocalSquare(rad,q) or IsLocalSquare(rad*bL,q);
        elif Valuation(bL,q) mod 2 eq 0 then
            assert Valuation(rad,q) mod 2 eq 0;
        end if;
    end for;
    sa := RealSigns(rad);
    assert &and[sa[i] eq 1 : i in [1..#sb] | sb[i] eq 1];
    print "Twist c:",c;
    print "DELTA_8 = 1; unramified cyclic quartic lift certified";
    print "Actual norm-kernel 2-rank = 3; norm sequence nonsplit";
end if;
print "PASS: EXACT DELTA_8 DECISION; CPU",Cputime();
