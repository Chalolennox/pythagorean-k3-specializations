// Independent verification of the relative genus formula on nP and nP+T.
// Revision 3: handle actual local square-class map orientation, verify round trips,
// and run the local map preflight before expensive class-group proofs.
// Standalone; syntax reviewed against handbook, NOT executed in Magma here.
// Default: both branches, 1 <= n <= 9, rigorous fixed-field class groups.
// For MagmaCell timeouts set LastIndex := 1 or change FirstIndex/Branches.
// DirectClassGroups adds a separate ideal-class calculation in the varying
// degree-12 and degree-24 fields. It is optional and can be very expensive.

FirstIndex := 1;
LastIndex := 9;
Branches := [1,2];                 // 1 = nP; 2 = nP+T
UseGRH := false;                  // true = results conditional on GRH
DirectClassGroups := false;       // optional third check
DirectThrough := 1;              // do direct ClassGroup only for n <= this
CheckGlobalRootNumber := false;   // may factor large conductor integers

function SPrimes(O)
    out := [];
    for p in [2,3,23] do
        dec := Decomposition(O,p);
        for q in dec do
            Append(~out,q[1]);
        end for;
    end for;
    return out;
end function;

// Actual ordinary S-class group: quotient ordinary class group by S primes.
// No genus formula. Used for fixed fields and optionally varying fields.
function OrdinarySClassRank(O, S)
    C, mC := ClassGroup(O);
    print "  ordinary class group invariants:", AbelianInvariants(C);
    SC := quo<C | [ q @@ mC : q in S ]>;
    print "  S-class group invariants:", AbelianInvariants(SC);
    return #[ d : d in AbelianInvariants(SC) | d mod 2 eq 0 ];
end function;

// Return basis representatives of the full 2-Selmer squareclass space.
// For T=S and odd S-class number, this is precisely S-units modulo squares.
function SquareClassBasis(F,T)
    G,m := pSelmerGroup(2, Set(T) : Integral := true);
    bs, inv := AbelianBasis(G);
    assert &and[d eq 2 : d in inv];
    assert #G eq 2^#bs;
    return [ F!(a @@ m) : a in bs ];
end function;

function PrepareBase(F, expectedS, expectedDim, UseGRH)
    c0 := Cputime();
    O := MaximalOrder(F); S := SPrimes(O);
    print "Fixed field degree, discriminant, #S:", Degree(F), Discriminant(O), #S;
    assert #S eq expectedS;
    assert OrdinarySClassRank(O,S) eq 0;
    // Force the unit-group proof (in rigorous mode) before using pSelmerGroup.
    U,mU := UnitGroup(O : GRH := UseGRH);
    U2 := SquareClassBasis(F,S);
    assert #U2 eq expectedDim;
    print "  fixed unit squareclasses:", #U2, "CPU:", Cputime(c0);
    return O,S,U2;
end function;

// Given the certified rational prime support of Norm(b), find odd valuations
// outside S by ideal valuations in this particular fixed base field.
function OddGoodPrimes(O,S,b,ps)
    I := ideal<O | O!b>;
    out := [];
    for p in ps do
        dec := Decomposition(O,p);
        for q in dec do
            pp := q[1];
            if pp notin S then
                if Valuation(I,pp) mod 2 eq 1 then
                    Append(~out,pp);
                end if;
            end if;
        end for;
    end for;
    assert #out eq #Set(out);
    return out;
end function;

// Magma V2.30-1 returns a representative map V -> K here. Some handbook
// descriptions describe the opposite direction. Use the actual domain.
// Verify every computed coordinate by an independent local square test.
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

// Test the actual map implementation before the rigorous class-group proof.
procedure LocalMapPreflight(F,b)
    O := MaximalOrder(F);
    for p in SPrimes(O) do
        V,mp := LocalMultiplicativeGroupModSquares(p);
        one := LocalSquareVector(F,V,mp,p,F!1);
        assert IsZero(one);
        vb := LocalSquareVector(F,V,mp,p,b);
        print "  local map PASS; norm:",Norm(p),"dimension:",Dimension(V),
              "test vector:",vb;
    end for;
end procedure;

// Independent class rank via unramified quadratic characters.
// Odd base S-class number and a ramified place of F(sqrt(b))/F imply that
// its elementary unramified S-class field is elementary abelian over F.
// Therefore its rank is dim(kernel of local restrictions) - 1.
// At S require a in span(b) locally; at real places with b>0 require a>0.
// At odd primes of b with odd valuation, no further restriction is needed.
function CharacterClassRank(F,S,Tgood,b,unitDim)
    c0 := Cputime();
    signs := RealSigns(b);
    // In all requested rows, either a good prime ramifies or a real place does.
    assert #Tgood gt 0 or (-1 in signs);
    bs := SquareClassBasis(F,S cat Tgood);
    d := #bs;
    assert d eq unitDim+#Tgood;
    print "  character space dimension before restrictions:",d;
    k2 := GF(2);
    rows := [ [ k2 | ] : i in [1..d] ];
    for p in S do
        V, mp := LocalMultiplicativeGroupModSquares(p);
        vb := LocalSquareVector(F,V,mp,p,b);
        pivot := 0;
        for j in [1..Dimension(V)] do
            if vb[j] ne 0 then pivot := j; break; end if;
        end for;
        for i in [1..d] do
            va := LocalSquareVector(F,V,mp,p,bs[i]);
            // Remove the component along the line spanned by vb.
            if pivot ne 0 then va := va+va[pivot]*vb; end if;
            rows[i] := rows[i] cat Eltseq(va);
        end for;
        rnow := Rank(Matrix(k2,d,#rows[1],&cat rows));
        print "  finite restriction, norm prime:",Norm(p),"kernel dim:",d-rnow;
    end for;
    for i in [1..d] do
        sa := RealSigns(bs[i]);
        rows[i] := rows[i] cat [ k2!((sa[j] eq -1) select 1 else 0) :
                                  j in [1..#signs] | signs[j] eq 1 ];
    end for;
    dimKer := d-Rank(Matrix(k2,d,#rows[1],&cat rows));
    assert dimKer ge 1;
    print "  final character kernel dimension:",dimKer,
          "class rank:",dimKer-1,"CPU:",Cputime(c0);
    return dimKer-1;
end function;

// Independent global unit norm index from local Hilbert-symbol matrix.
// Every other finite odd place contributes trivially (both valuations even).
function UnitNormRank(F,S,Tgood,b,units)
    c0 := Cputime();
    k2 := GF(2); signs := RealSigns(b);
    rows := [ [ k2 | ] : i in [1..#units] ];
    for p in S cat Tgood do
        for i in [1..#units] do
            h := HilbertSymbol(units[i],b,p);
            assert h in [-1,1];
            rows[i] := rows[i] cat [ k2!((1-h) div 2) ];
        end for;
    end for;
    for i in [1..#units] do
        sa := RealSigns(units[i]);
        rows[i] := rows[i] cat [ k2!((sa[j] eq -1 and signs[j] eq -1) select 1 else 0) :
                                  j in [1..#signs] ];
        // Hilbert reciprocity checks completeness of the local row.
        assert &+rows[i] eq k2!0;
    end for;
    rk := Rank(Matrix(k2,#units,#rows[1],&cat rows));
    print "  unit Hilbert rank:",rk,"CPU:",Cputime(c0);
    return rk;
end function;

function ExceptionalCount(S,b)
    return #[ p : p in S | not IsLocalSquare(b,p) ]
           + #[ s : s in RealSigns(b) | s eq -1 ];
end function;

function DirectVaryingRank(F,b)
    c0 := Cputime();
    Rf<y> := PolynomialRing(F);
    assert IsIrreducible(y^2-b);
    L := ext<F | y^2-b>;
    A := AbsoluteField(L);
    print "  DIRECT ClassGroup, absolute degree:",Degree(A);
    O := MaximalOrder(A);
    r := OrdinarySClassRank(O,SPrimes(O));
    print "  DIRECT S-class rank:",r,"CPU:",Cputime(c0);
    return r;
end function;

// All assertions and success messages are in this single driver.
// A runtime error stops the driver before any final PASS can be printed.
procedure RunVerification(FirstIndex,LastIndex,Branches,UseGRH,DirectClassGroups,DirectThrough,CheckGlobalRootNumber)
    assert 1 le FirstIndex and FirstIndex le LastIndex and LastIndex le 9;
    assert #Branches gt 0;
    assert #Set(Branches) eq #Branches;
    assert &and[j in [1,2] : j in Branches];
    SetVerbose("ClassGroup", 1);
    if UseGRH then
        SetClassGroupBounds("GRH");
        print "MODE: CONDITIONAL ON GRH";
    else
        print "MODE: rigorous (fresh session, default Minkowski bounds)";
    end if;

    Q := Rationals(); Z := Integers(); R<z> := PolynomialRing(Q);
    D := z^6-30*z^4-24*z^2-1;
    Gpoly := z^12-109188*z^8-991440*z^4-186624;
    assert IsIrreducible(D) and IsIrreducible(Gpoly);
    K<th> := NumberField(D);
    M<g> := NumberField(Gpoly);
    RM<X> := PolynomialRing(M);
    h := GCD(X^6-30*X^4-24*X^2-1, 2*X*(1-X^2)-g^2);
    assert Degree(h) eq 1;
    thM := -Coefficient(h,0)/Coefficient(h,1);
    assert thM^6-30*thM^4-24*thM^2-1 eq 0;
    assert 2*thM*(1-thM^2) eq g^2;

    // Previously archived complete factorizations of N=|F| away from 2,3.
    // Every prime is proved again and the product is checked before use.
    Fac :=
    [
        [
            [ Integers() |  ],
            [ Integers() | 23, 4241 ],
            [ Integers() | 307, 7743563 ],
            [ Integers() | 4372373, 146767982243 ],
            [ Integers() | 2851, 12281, 2694341003516553346451 ],
            [ Integers() | 631, 6907, 69736487, 42860533277935211047396357 ],
            [ Integers() | 2479847, 6272027, 346414885467478394713, 1504836637469463028067 ],
            [ Integers() | 23, 541, 55102940955616303821050453, 1962865819290420917439766320759157138315321 ],
            [ Integers() | 599, 27269502419, 505725298418800171, 941088050120417071, 949422469729513196700385704989772978754361 ]
        ],
        [
            [ Integers() |  ],
            [ Integers() | 823 ],
            [ Integers() | 23, 83, 2060749 ],
            [ Integers() | 1379423, 5982317269 ],
            [ Integers() | 32079199, 21478240030528002427 ],
            [ Integers() | 163, 307191923, 10786212765010455097276823633 ],
            [ Integers() | 23, 62653, 238858259, 138886167672809043791, 210834378622780780591 ],
            [ Integers() | 181, 8456963754372181, 1143775645981565351, 47753800121867236572402232971235631 ],
            [ Integers() | 83, 412824010409, 472497673951447, 100417459941548449040182946403104515552059185634197047726873909 ]
        ]
    ];

    // Reference values used ONLY as post-computation checks.
    RAref := [[0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,1,1,0]];
    UKref := [[4,6,4,5,8,7,6,7,8],[6,4,8,6,4,7,10,7,9]];
    HKref := [[4,6,4,5,8,7,6,7,8],[6,4,8,6,4,7,11,8,9]];
    HMref := [[6,10,6,7,10,10,8,11,10],[7,4,11,9,6,10,15,10,13]];
    DAref := [[2,3,1,1,1,1,0,3,2],[1,-1,3,2,0,2,2,1,1]];
    Fref  := [[1,1,1,1,1,1,1,1,1],[-1,-1,-1,1,-1,1,1,1,-1]];
    Wref  := [[1,-1,-1,-1,-1,1,1,-1,1],[-1,1,-1,-1,-1,-1,1,-1,1]];

    print "=== LOCAL MAP PREFLIGHT K ===";
    LocalMapPreflight(K,th);
    print "=== LOCAL MAP PREFLIGHT M ===";
    LocalMapPreflight(M,thM);
    print "=== PREPARE K ===";
    OK,SK,UK := PrepareBase(K,7,11,UseGRH);
    print "=== PREPARE M ===";
    OM,SM,UM := PrepareBase(M,9,16,UseGRH);
    assert Discriminant(OK) eq 24681024;

    J := EllipticCurve([Q!0,Q!-2,Q!0,Q!2,Q!0]);
    P := J![1,1,1]; T := J![0,0,1];
    Done := 0;
    DirectDone := 0;
    print "CSV_HEADER: branch,n,rA,rB,uK,uM,tauK,tauM,aK,aM,deltaA,cEven,f,W_algebra,W_local";
    for n in [FirstIndex..LastIndex] do
        for j in Branches do
            c0 := Cputime();
            Qn := n*P+(j-1)*T;
            t := 1-Qn[1]; u := Numerator(t); v := Denominator(t);
            assert IsSquare(v);
            Fn := u^6-30*u^4*v^2-24*u^2*v^4-v^6;
            N := Abs(Fn);
            while N mod 2 eq 0 do N := N div 2; end while;
            while N mod 3 eq 0 do N := N div 3; end while;
            ps := Fac[j][n];
            print "=== START branch,n,t:",j,n,t," ===";
            assert #Set(ps) eq #ps;
            assert (&*([Z!1] cat ps)) eq N;
            for p in ps do
                assert IsPrime(p : Proof := true);
            end for;
            print "  full factor product and rigorous primality: PASS";
            // Integral representative of theta-t; denominator is a square.
            bK := v*th-u; bM := v*thM-u;
            assert Norm(bK) eq Fn and Norm(bM) eq Fn^2;
            good := [p : p in ps | p ne 23];
            TK := OddGoodPrimes(OK,SK,bK,good);
            TM := OddGoodPrimes(OM,SM,bM,good);
            print "  odd good valuations in K,M:",#TK,#TM;

            print "  --- independent K class rank ---";
            ra := CharacterClassRank(K,SK,TK,bK,#UK);
            print "  --- independent K unit norm index ---";
            uk := UnitNormRank(K,SK,TK,bK,UK);
            print "  --- independent M class rank ---";
            rb := CharacterClassRank(M,SM,TM,bM,#UM);
            print "  --- independent M unit norm index ---";
            um := UnitNormRank(M,SM,TM,bM,UM);

            // New results above have not used Chevalley's formula or reference ranks.
            ak := ExceptionalCount(SK,bK); am := ExceptionalCount(SM,bM);
            da := am-ak;
            // All archived good prime valuations are one; retain correction explicitly.
            cEven := 0;
            splitCount := 0;
            for p in ps do
                chi := LegendreSymbol(2*u*v*(v^2-u^2),p);
                assert chi in [-1,1];
                if p eq 23 then assert chi eq -1; end if;
                if chi eq 1 then
                    splitCount +:= 1;
                    if Valuation(Fn,p) mod 2 eq 0 then cEven +:= 1; end if;
                end if;
            end for;
            // Local elliptic-curve signs, independently via Magma.
            Et := EllipticCurve([4*(1-t^2)/(1+t^2), -16*t/(1+t^2)]);
            // On both branches the primitive Pythagorean hypotenuse is a square.
            d := GCD(v^2-u^2,2*u*v);
            assert d in [1,2];
            assert IsSquare((v^2+u^2) div d);
            fsign := -RootNumber(Et,2)*RootNumber(Et,3);
            Wloc := fsign;
            for p in ps do
                wp := RootNumber(Et,p);
                assert wp eq -LegendreSymbol(2*u*v*(v^2-u^2),p);
                Wloc *:= wp;
            end for;
            exponent := rb-ra+um-uk-da+cEven;
            Walg := fsign*(exponent mod 2 eq 0 select 1 else -1);
            print "RESULT",j,n,"rA,rB,uK,uM:",ra,rb,uk,um,
                  "deltaA:",da,"W:",Walg;


            // Separate equalities, not only agreement of the final parity bit.
            assert ra eq RAref[j][n] and uk eq UKref[j][n];
            assert ra+uk eq #TK+ak-1;
            assert rb+um eq #TM+am-1;
            assert ra+uk eq HKref[j][n] and rb+um eq HMref[j][n];
            assert da eq DAref[j][n] and cEven eq 0;
            assert rb ge ra and fsign eq Fref[j][n];
            assert #TM-#TK+cEven eq splitCount;
            assert Walg eq Wloc and Walg eq Wref[j][n];
            if CheckGlobalRootNumber then
                Wdirect := RootNumber(Et);
                assert Wdirect eq Walg;
                print "  MAGMA GLOBAL ROOT NUMBER PASS:",Wdirect;
            end if;
            if DirectClassGroups and n le DirectThrough then
                assert DirectVaryingRank(K,bK) eq ra;
                assert DirectVaryingRank(M,bM) eq rb;
                DirectDone +:= 1;
                print "  direct varying class-group comparison: PASS";
            end if;
            printf "CSV_ROW: %o,%o,%o,%o,%o,%o,%o,%o,%o,%o,%o,%o,%o,%o,%o\n",
                  j,n,ra,rb,uk,um,#TK,#TM,ak,am,da,cEven,fsign,Walg,Wloc;
            Done +:= 1;
            print "ROW PASS",j,n,"CPU:",Cputime(c0);
        end for;
    end for;
    expected := (LastIndex-FirstIndex+1)*#Branches;
    assert Done eq expected;
    if DirectClassGroups then
        assert DirectDone eq #Branches*Maximum([0,Minimum([LastIndex,DirectThrough])-FirstIndex+1]);
    else
        assert DirectDone eq 0;
    end if;
    print "Rows independently verified:",Done,"direct varying class-group rows:",DirectDone;
    if UseGRH then
        print "PASS: INDEPENDENT GENUS VERIFICATION (CONDITIONAL ON GRH)";
    else
        print "PASS: INDEPENDENT GENUS VERIFICATION (RIGOROUS MODE)";
    end if;
end procedure;

RunVerification(FirstIndex,LastIndex,Branches,UseGRH,DirectClassGroups,DirectThrough,CheckGlobalRootNumber);
