// Delta8 decision V3: resume the owner-verified conic, work only over M.
// All good-prime valuation constraints eliminated before local tests.
// Fresh Magma V2.30-1 session, rigorous default, NOT executed here.
// Every decision is inside the fail-closed driver.
SavedX := [ Rationals() | -5113913766467893038646188520410432/221065270708411704709763069, -152400842301163950900414791229924/221065270708411704709763069, 4711763747743432718666096551397148/221065270708411704709763069, -4512008257818189601143379392109098/221065270708411704709763069, -3943496560239195551712608534517384/221065270708411704709763069, -15394786668084980058850094379891685/221065270708411704709763069, 444769399075804772804597028833983/221065270708411704709763069, -3879331735270883359162067102957747/1326391624250470228258578414, -400301045607664329138540171510102/221065270708411704709763069, -61624902758632347023972692810230823/7958349745502821369551470484, -617429655379088210380576908282637/23875049236508464108654411452, -406530579925810107113495444071537/47750098473016928217308822904 ];
SavedY := [ Rationals() | -563799324671744755477658729450609/221065270708411704709763069, 705151353017252669929459067538741/221065270708411704709763069, -22653305230744622233579946133438881/884261082833646818839052276, 22114433745684113791495058514122561/1326391624250470228258578414, -26971196666188535847691019497069/663195812125235114129289207, 1098173682770044010239225675516609/2652783248500940456517156828, -269152508205064023848519339646761905/95500196946033856434617645808, 60018247077943337281997472573612793/31833398982011285478205881936, 35584766906024849697858976495/95500196946033856434617645808, -2172418986202310770036802844475/573001181676203138607705874848, 14790225934782355495599747692095/573001181676203138607705874848, -19788366920784548840430406332895/1146002363352406277215411749696 ];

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

// Full squareclasses with even valuations away from T.
function SCBasis(F,T,dim)
    G,m := pSelmerGroup(2,Set(T) : Integral := true);
    bs,inv := AbelianBasis(G);
    assert &and[i eq 2 : i in inv] and #G eq 2^#bs;
    assert #bs eq dim;
    return [F!(w @@ m) : w in bs];
end function;

// Find a global element with the specified local squareclass of z.
// If a is a local square, z=x+y*sqrt(a) on one split component.
// Otherwise a*b is a local square and z has restricted class
// 2*(x+sqrt(a*b)), since (z+sqrt(a*b))^2/z=2*(x+sqrt(a*b)).
// Approximate roots are accepted ONLY after exact Hensel bounds in M.
function LocalCorrection(M,q,a,b,x,y)
    if IsLocalSquare(a,q) then
        target := a; slope := y; scale := M!1;
    else
        assert IsLocalSquare(a*b,q);
        target := a*b; slope := M!1; scale := M!2;
    end if;
    e2 := Valuation(M!2,q);
    for prec in [40,80,160,320] do
        C,mp := Completion(M,q : Precision := prec);
        ok,rr := IsSquare(mp(target));
        if not ok then continue; end if;
        s := M!(rr @@ mp);
        if s eq 0 then continue; end if;
        w := x+slope*s;
        if w eq 0 then continue; end if;
        err := s^2-target;
        if err eq 0 then return scale*w; end if;
        ve := Valuation(err,q); vd := Valuation(2*s,q);
        if ve gt 2*vd and
           Valuation(slope,q)+ve-vd gt Valuation(w,q)+2*e2 then
            return scale*w;
        end if;
    end for;
    error "Local root precision insufficient; no decision";
end function;

procedure RunDelta8(SavedX,SavedY)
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
    // Owner V2 output saved; no conic solver call.
    assert #SavedX eq Degree(M) and #SavedY eq Degree(M);
    x0 := &+[ (M!SavedX[i])*g^(i-1) : i in [1..#SavedX] ];
    y0 := &+[ (M!SavedY[i])*g^(i-1) : i in [1..#SavedY] ];
    assert x0 ne 0 and y0 ne 0 and x0^2-a*y0^2 eq a*b;
    print "PASS: saved conic solution; CPU",Cputime();
    d := LCM(Denominator(x0),Denominator(y0));
    assert d eq 1146002363352406277215411749696;
    assert d eq 2^6*3^4*7*257*347*641*552461289460868353;
    extra := [Z|7,257,347,641,552461289460868353];
    for p in extra do assert IsPrime(p : Proof := true); end for;
    RationalSupport := Setseq(Seqset([Z|2,3,23] cat ps cat extra));
    Sort(~RationalSupport);
    TM := PrimesOver(OM,RationalSupport);
    assert #TM eq 61 and #TM eq #Set(TM);
    Good := []; Bad := []; Fixed := []; Bits := [F2|];
    // Outside S, the only a-ramified places also have v(b)=1.
    // If v(b)=1, every base-field twist is allowed (see proof note).
    // If a,b are units, both split z-valuations have the parity of
    // min(v(x),v(y)); in the inert case that minimum is zero.
    for q in TM do
        if q in SM then continue; end if;
        va := Valuation(a,q); vb := Valuation(b,q);
        assert va in [0,1] and vb in [0,1] and va le vb;
        if vb eq 1 then
            Append(~Good,q);
        else
            vmin := Minimum([Valuation(x0,q),Valuation(y0,q)]);
            assert vmin le 0;
            if vmin lt 0 then assert IsLocalSquare(a,q); end if;
            bit := F2!(vmin mod 2);
            Append(~Fixed,q); Append(~Bits,bit);
            if bit eq 1 then Append(~Bad,q); end if;
        end if;
    end for;
    assert #Good eq 5 and #Fixed eq 47 and #Bad le #Fixed;
    print "Good free primes",#Good,"fixed parity primes",#Fixed,
          "nonzero prescribed parities",#Bad,"CPU",Cputime();
    // Local affine targets can be computed without the class-group proof.
    Corrections := [M|];
    for i in [1..#SM] do
        q := SM[i];
        c := LocalCorrection(M,q,a,b,x0,y0);
        assert c ne 0;
        Append(~Corrections,c);
        print "Local target Hensel PASS",i,"of",#SM,"norm",Norm(q),"CPU",Cputime();
    end for;
    print "Preparing fixed M S-class group (rigorous default)";
    CM,mCM := ClassGroup(OM);
    SCM := quo<CM | [q @@ mCM : q in SM]>;
    assert #SCM eq 1;
    U,mU := UnitGroup(OM : GRH := false);
    print "PASS: fixed M S-class trivial; CPU",Cputime();
    // One particular solution to all good-prime valuation conditions.
    // Only primes with required parity one need be included in its Selmer set.
    c0 := M!1;
    if #Bad gt 0 then
        bs0 := SCBasis(M,SM cat Bad,16+#Bad);
        Vals := [[F2!(Valuation(c,q) mod 2) : q in Bad] : c in bs0];
        Vmat := Matrix(F2,#bs0,#Bad,&cat Vals);
        assert Rank(Vmat) eq #Bad;
        aug := Matrix(F2,#bs0+1,#Bad,&cat(Vals cat [[F2!1 : q in Bad]]));
        sol0 := [w : w in Basis(Nullspace(aug)) | w[#bs0+1] eq 1];
        assert #sol0 gt 0;
        w0 := sol0[1];
        assert IsZero(w0*aug);
        for i in [1..#bs0] do
            if w0[i] eq 1 then c0 *:= bs0[i]; end if;
        end for;
    end if;
    for i in [1..#Fixed] do
        assert F2!(Valuation(c0,Fixed[i]) mod 2) eq Bits[i];
    end for;
    // All remaining twists are c0 times this 21-dimensional space.
    basis := SCBasis(M,SM cat Good,16+#Good);
    assert #basis eq 21;
    print "Reduced twist dimension",#basis,"(previously 68); CPU",Cputime();
    for c in basis do
        assert &and[Valuation(c,q) mod 2 eq 0 : q in Fixed];
    end for;
    rows := [[F2|] : i in [1..#basis+1]];
    for k in [1..#SM] do
        q := SM[k];
        V,mp := LocalMultiplicativeGroupModSquares(q);
        vb := LocalSquareVector(M,V,mp,q,b);
        pivot := 0;
        for j in [1..Dimension(V)] do
            if vb[j] ne 0 then pivot := j; break; end if;
        end for;
        // Last row is the affine target c0*z, computed in M.
        vtarget := LocalSquareVector(M,V,mp,q,c0)
                  +LocalSquareVector(M,V,mp,q,Corrections[k]);
        vecs := [LocalSquareVector(M,V,mp,q,c) : c in basis] cat [vtarget];
        for i in [1..#vecs] do
            w := vecs[i];
            if pivot ne 0 then w := w+w[pivot]*vb; end if;
            rows[i] := rows[i] cat Eltseq(w);
        end for;
        PartialMat := Matrix(F2,#rows,#rows[1],&cat rows);
        print "Exceptional block PASS",k,"of",#SM,"norm",Norm(q),
              "rank",Rank(PartialMat),"CPU",Cputime();
    end for;
    sb := RealSigns(b); sa := RealSigns(a); sx := RealSigns(x0);
    assert &and[sa[i] eq 1 : i in [1..#sb] | sb[i] eq 1];
    for i in [1..#basis] do
        sc := RealSigns(basis[i]);
        rows[i] := rows[i] cat [F2!((sc[k] eq -1) select 1 else 0) : k in [1..#sb] | sb[k] eq 1];
    end for;
    sc := RealSigns(c0);
    rows[#rows] := rows[#rows] cat [F2!((sc[k]*sx[k] eq -1) select 1 else 0) : k in [1..#sb] | sb[k] eq 1];
    Mat := Matrix(F2,#rows,#rows[1],&cat rows);
    TwistMat := Matrix(F2,#basis,#rows[1],&cat rows[1..#basis]);
    W := Nullspace(Mat);
    assert Dimension(W) eq Nrows(Mat)-Rank(Mat);
    sol := [w : w in Basis(W) | w[#rows] eq 1];
    print "FINAL MATRIX rows, columns, homogeneous rank, augmented rank:",
          Nrows(Mat),Ncols(Mat),Rank(TwistMat),Rank(Mat);
    assert (#sol eq 0) eq (Rank(Mat) gt Rank(TwistMat));
    if #sol eq 0 then
        print "DELTA_8 = 0; no unramified cyclic quartic lift exists";
        print "Actual norm-kernel 2-rank = 2; norm sequence splits";
    else
        w := sol[1]; assert IsZero(w*Mat) and w[#rows] eq 1;
        c := c0;
        for i in [1..#basis] do
            if w[i] eq 1 then c *:= basis[i]; end if;
        end for;
        // Direct verification independent of the matrix coordinate maps.
        for i in [1..#Fixed] do
            assert F2!(Valuation(c,Fixed[i]) mod 2) eq Bits[i];
        end for;
        for k in [1..#SM] do
            rad := c*Corrections[k];
            assert IsLocalSquare(rad,SM[k]) or IsLocalSquare(rad*b,SM[k]);
        end for;
        sc := RealSigns(c);
        assert &and[sc[i]*sx[i] eq 1 : i in [1..#sb] | sb[i] eq 1];
        print "Twist c:",c;
        print "DELTA_8 = 1; unramified cyclic quartic lift certified";
        print "Actual norm-kernel 2-rank = 3; norm sequence nonsplit";
    end if;
    print "PASS: EXACT DELTA_8 DECISION; CPU",Cputime();
end procedure;

RunDelta8(SavedX,SavedY);
