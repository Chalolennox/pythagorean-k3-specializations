// Standalone delta_8 decision, revision 2.
// Corrected after owner Magma V2.30-1 transcript: prime-list helper,
// rational-to-integer coercion, local map orientation and fail-closed driver.
// Rigorous default. NOT executed in Magma here.
// If the run times out after the conic checkpoint, paste the printed
// SavedX and SavedY assignments below and rerun in a fresh session.
// ConicOnly := true runs only through the exact conic checkpoint.
ConicOnly := false;
SavedX := [ Rationals() | ];
SavedY := [ Rationals() | ];

function PrimesOver(O, ps)
    out := [];
    for p in ps do
        dec := Decomposition(O,Integers()!p);
        for q in dec do
            Append(~out,q[1]);
        end for;
    end for;
    return out;
end function;

function StripS(value)
    n := Abs(Integers()!value);
    assert n ne 0;
    for p in [Integers() | 2,3,23] do
        while n mod p eq 0 do
            n := n div p;
        end while;
    end for;
    return n;
end function;

function IntoL(m, gL)
    cs := Eltseq(m);
    return &+[(Parent(gL)!cs[i])*gL^(i-1) : i in [1..#cs]];
end function;

// Same orientation-aware map used in the successful genus verification.
function LocalSquareVector(F,V,mp,p,a)
    assert a ne 0;
    if Domain(mp) eq V then
        va := V!((Codomain(mp)!a) @@ mp);
        rep := F!mp(va);
    else
        assert Codomain(mp) eq V;
        va := V!mp(Domain(mp)!a);
        rep := F!(va @@ mp);
    end if;
    assert rep ne 0;
    assert IsLocalSquare(a/rep,p);
    assert IsZero(va) eq IsLocalSquare(a,p);
    return va;
end function;

// All PASS messages and decisions are inside this procedure.
procedure RunDelta8(ConicOnly,SavedX,SavedY)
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
    // Reduced squareclass mask 11391 in the independently certified K basis.
    Apoly := 891715526174190502048*t^5-4755274010506740701792*t^4
           +696218686040045516704*t^3-3712743051093467261792*t^2
           +28969896548196674656*t-154488502329607475360;
    aK := Evaluate(Apoly,th); a := Evaluate(Apoly,thM);
    ps := [Z|181,8456963754372181,1143775645981565351,
           47753800121867236572402232971235631];
    for p in ps do
        assert IsPrime(p : Proof := true);
    end for;
    assert Abs(Z!Norm(bK)) eq 54*(&*ps);
    assert IsSquare(v);
    assert Norm(aK) eq -207015600995572076159611161020616341116752359904509952;
    assert StripS(Norm(aK)) eq ps[1]*ps[3];
    assert StripS(Norm(bK)) eq (&*ps);
    OK := MaximalOrder(K); OM := MaximalOrder(M);
    SK := PrimesOver(OK,[2,3,23]); SM := PrimesOver(OM,[2,3,23]);
    assert #SK eq 7 and #SM eq 9;
    print "Prime-list preflight PASS: K",#SK,"M",#SM;
    assert Discriminant(OK) eq 24681024;
    assert Discriminant(OM) eq -22455814189863665664;
    // Independently replay local character and conic obstruction.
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
    // Solve or resume the conic before the expensive class-group proof.
    if #SavedX eq 0 and #SavedY eq 0 then
        PP<xx,yy,zz> := ProjectiveSpace(M,2);
        C := Conic(PP,xx^2-a*yy^2-a*b*zz^2);
        print "Solving degree-12 conic; CPU",Cputime();
        ok,pt := HasRationalPoint(C);
        assert ok and pt[3] ne 0;
        x0 := pt[1]/pt[3]; y0 := pt[2]/pt[3];
    else
        assert #SavedX eq Degree(M) and #SavedY eq Degree(M);
        x0 := &+[ (M!SavedX[i])*g^(i-1) : i in [1..#SavedX] ];
        y0 := &+[ (M!SavedY[i])*g^(i-1) : i in [1..#SavedY] ];
        print "Using saved conic coordinates";
    end if;
    assert x0^2-a*y0^2 eq a*b;
    printf "SavedX := %o;\n",Eltseq(x0);
    printf "SavedY := %o;\n",Eltseq(y0);
    print "PASS: exact conic solution; CPU",Cputime();
    if ConicOnly then
        print "CONIC CHECKPOINT COMPLETE; DELTA_8 NOT YET DECIDED";
        return;
    end if;
    // Class group of M only, not of the varying field B or auxiliary L.
    print "Preparing fixed M S-class group (rigorous default)";
    CM,mCM := ClassGroup(OM);
    SCM := quo<CM | [q @@ mCM : q in SM]>;
    assert #SCM eq 1;
    U,mU := UnitGroup(OM : GRH := false);
    print "PASS: fixed M S-class trivial; CPU",Cputime();
    // Multiply the radical by a rational square so that it is integral.
    // Its norm then equals a*b times a rational fourth power.
    d := LCM(Denominator(x0),Denominator(y0));
    L0<rr> := ext<M | X^2-a>;
    L := AbsoluteField(L0);
    gL := L!(L0!g); rL := L!rr;
    aL := IntoL(a,gL); bL := IntoL(b,gL);
    assert Evaluate(DefiningPolynomial(M),gL) eq 0 and rL^2 eq aL;
    z := d^2*(IntoL(x0,gL)+IntoL(y0,gL)*rL);
    assert z ne 0 and IsIntegral(z);
    assert Norm(z) eq Norm(a*b)*d^(4*Degree(M));
    print "Preparing auxiliary degree",Degree(L),"maximal order (no class group)";
    OL := MaximalOrder(L);
    // All possible twists have even valuations away from this finite set.
    // The norm identity ensures the support of z is contained in these primes.
    print "Factoring conic denominator; digits",#IntegerToString(d);
    extra := [p[1] : p in Factorization(d)];
    for p in extra do
        assert IsPrime(p : Proof := true);
    end for;
    RationalSupport := Setseq(Seqset([Z|2,3,23] cat ps cat extra));
    Sort(~RationalSupport);
    print "Rational twist support:",RationalSupport;
    TM := PrimesOver(OM,RationalSupport);
    assert #TM eq #Set(TM);
    print "Preparing twist Selmer group; #primes",#TM,"CPU",Cputime();
    G,m := pSelmerGroup(2,Set(TM) : Integral := true);
    bs,inv := AbelianBasis(G);
    assert &and[i eq 2 : i in inv] and #G eq 2^#bs;
    assert #bs eq 7+#TM; // unit rank 6 plus torsion bit, trivial S-class
    basis := [M!(q @@ m) : q in bs];
    print "Twist space dimension",#basis;
    // Columns encode conditions on z*c. The last row represents z.
    // A nullspace vector with last coordinate 1 gives a valid twist.
    reps := [IntoL(c,gL) : c in basis] cat [z];
    rows := [[F2|] : i in [1..#reps]];
    TL := PrimesOver(OL,RationalSupport);
    print "Auxiliary primes:",#TL;
    for q in TL do
        p := Z!MinimalInteger(q);
        if p in [2,3,23] then
            V,mq := LocalMultiplicativeGroupModSquares(q);
            vb := LocalSquareVector(L,V,mq,q,bL); pivot := 0;
            for k in [1..Dimension(V)] do
                if vb[k] ne 0 then pivot := k; break; end if;
            end for;
            for i in [1..#reps] do
                w := LocalSquareVector(L,V,mq,q,reps[i]);
                if pivot ne 0 then w := w+w[pivot]*vb; end if;
                rows[i] := rows[i] cat Eltseq(w);
            end for;
            print "Exceptional local block PASS; prime norm",Norm(q),"columns",#rows[1];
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
    assert Dimension(W) eq Nrows(Mat)-Rank(Mat);
    print "Twist matrix dimensions",Nrows(Mat),Ncols(Mat),"rank",Rank(Mat);
    sol := [w : w in Basis(W) | w[#reps] eq 1];
    TwistMat := Matrix(F2,#basis,#rows[1],&cat rows[1..#basis]);
    assert (#sol eq 0) eq (Rank(Mat) gt Rank(TwistMat));
    if #sol eq 0 then
        print "DELTA_8 = 0; no unramified cyclic quartic lift exists";
        print "Actual norm-kernel 2-rank = 2; norm sequence splits";
    else
        w := sol[1];
        assert IsZero(w*Mat) and w[#reps] eq 1;
        c := M!1;
        for i in [1..#basis] do if w[i] eq 1 then c *:= basis[i]; end if; end for;
        rad := z*IntoL(c,gL);
        for q in TL do
            if (Z!MinimalInteger(q)) in [2,3,23] then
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
end procedure;

RunDelta8(ConicOnly,SavedX,SavedY);
