// Reconstructed compact replay of three owner-tested certificates.
// This combined formatting variant has not been separately run.
// Set Direct:=true to replay the slower square-class test.
Direct:=false;
function SqrtExt(K,a)
    ok,r:=IsSquare(K!a);
    if ok then return K,r; end if;
    R<X>:=PolynomialRing(K);
    L<w>:=ext<K|X^2-a>;
    assert w^2 eq L!a;
    return L,w;
end function;
function Half(K,i,Q)
    x:=K!(Q[1]/Q[3]); y:=K!(Q[2]/Q[3]);
    L,r:=SqrtExt(K,x);
    x:=L!x; y:=L!y; i:=L!i;
    M,s:=SqrtExt(L,x-1-i);
    x:=M!x; y:=M!y; i:=M!i; r:=M!r;
    N,t:=SqrtExt(M,x-1+i);
    x:=N!x; y:=N!y; i:=N!i; r:=N!r; s:=N!s;
    if r*s*t ne -y then t:=-t; end if;
    assert r*s*t eq -y;
    b:=r*s+r*t+s*t;
    E:=EllipticCurve([N!0,N!-2,N!0,N!2,N!0]);
    W:=E![x+b,-y-(r+s+t)*b,1];
    assert 2*W eq E![x,y,1];
    return N,i,W;
end function;
function Move(E,Q)
    K:=BaseRing(E);
    return E![K!Q[1],K!Q[2],K!Q[3]];
end function;

function Flat(a,j)
    if j eq 0 then return [Rationals()!a]; end if;
    C:=Eltseq(a); assert #C le 2;
    Z:=[Rationals()|0:k in [1..2^(j-1)]];
    return ( #C ge 1 select Flat(C[1],j-1) else Z) cat
           ( #C ge 2 select Flat(C[2],j-1) else Z);
end function;
function Red(C,M,k)
    p:=Characteristic(k);
    if exists{a:a in C|Denominator(a) mod p eq 0} then return false,k!0; end if;
    assert #C eq #M;
    return true,&+[(k!Numerator(C[j]))/(k!Denominator(C[j]))*M[j]:j in [1..#C]];
end function;
procedure Main(Direct)
    R<X>:=PolynomialRing(Rationals());
    K<i>:=NumberField(X^2+1);
    E:=EllipticCurve([K!0,K!-2,K!0,K!2,K!0]);
    S:=E![1,1,1]; U:=E![0,0,1]; V:=E![1+i,0,1];
    K,i,S:=Half(K,i,S);
    E:=EllipticCurve([K!0,K!-2,K!0,K!2,K!0]);
    U:=Move(E,U); V:=Move(E,V);
    assert AbsoluteDegree(K) eq 4;
    for n in [4,8] do
        K,i,U:=Half(K,i,U);
        E:=EllipticCurve([K!0,K!-2,K!0,K!2,K!0]);
        V:=Move(E,V); S:=Move(E,S);
        K,i,V:=Half(K,i,V);
        E:=EllipticCurve([K!0,K!-2,K!0,K!2,K!0]);
        U:=Move(E,U); S:=Move(E,S);
        K,i,S:=Half(K,i,S);
        E:=EllipticCurve([K!0,K!-2,K!0,K!2,K!0]);
        U:=Move(E,U); V:=Move(E,V);
        assert n*S eq E![1,1,1];
        assert n*U eq E!0 and n*V eq E!0;
        assert (n div 2)*U ne E!0 and (n div 2)*V ne E!0;
        assert (n div 2)*U ne (n div 2)*V;
        printf "Level %o degree %o\n",n,AbsoluteDegree(K);
        if n eq 4 then assert AbsoluteDegree(K) eq 32;
        else assert AbsoluteDegree(K) eq 256; end if;
    end for;

    z:=WeilPairing(U,V,8);
    assert z^4 eq -1 and z^8 eq 1;
    ok,z16:=IsSquare(z); assert ok and z16^2 eq z and z16^8 eq -1;
    ok,w:=IsSquare(z16); assert not ok;
    print "Cyclotomic containment stops at 16: PASS";
    D:=[];
    for Q in [U,V,S] do
        x:=K!(Q[1]/Q[3]); y:=K!(Q[2]/Q[3]);
        assert x*(x-1-i)*(x-1+i) eq y^2 and y ne 0;
        Append(~D,x); Append(~D,x-1-i);
    end for;
    if Direct then
        Span:=[0]; B:=[]; Rel:=[];
        for j in [1..6] do
            bit:=2^(j-1); dep:=false;
            for m in Span do
                t:=m+bit;
                a:=&*[D[k]:k in [1..6]|(t div 2^(k-1)) mod 2 eq 1];
                ok,w:=IsSquare(a); printf "Mask %o: %o\n",t,ok;
                if ok then assert w^2 eq a; Append(~Rel,t); dep:=true; break; end if;
            end for;
            if not dep then Append(~B,bit); Span cat:=[m+bit:m in Span]; end if;
        end for;
        assert #B eq 5 and Rel eq [6];
        print B,Rel;
    end if;
    T:=[* *]; L:=K;
    while AbsoluteDegree(L) gt 1 do Append(~T,L); L:=BaseField(L); end while;
    assert #T eq 8;
    Rads:=[];
    for j in [1..8] do
        f:=DefiningPolynomial(T[9-j]);
        assert Degree(f) eq 2 and Coefficient(f,1) eq 0 and Coefficient(f,2) eq 1;
        Append(~Rads,Flat(-Coefficient(f,0),j-1));
    end for;
    DC:=[Flat(a,8):a in D];
    Rows:=[]; Primes:=[]; p:=17;
    while p le 1000000 and #Rows lt 5 do
        if p mod 16 eq 1 then
            k:=GF(p); M:=[k|1]; I:=[k|]; good:=true;
            for C in Rads do
                ok,a:=Red(C,M,k);
                if not ok or a eq 0 then good:=false; break; end if;
                ok,w:=IsSquare(a);
                if not ok then good:=false; break; end if;
                assert w^2 eq a;
                Append(~I,w); M cat:=[w*m:m in M];
            end for;
            if good then
                Values:=[k|];
                for C in DC do
                    ok,a:=Red(C,M,k);
                    if not ok or a eq 0 then good:=false; break; end if;
                    Append(~Values,a);
                end for;
                if good then
                    Bits:=[a^((p-1) div 2) eq 1 select 0 else 1:a in Values];
                    A:=Matrix(GF(2),#Rows+1,6,&cat(Rows cat [Bits]));
                    if Rank(A) gt #Rows then
                        Append(~Rows,Bits); Append(~Primes,p);
                        print p,I,Values,Bits;
                    end if;
                end if;
            end if;
        end if;
        p:=NextPrime(p);
    end while;
    assert #Rows eq 5;
    A:=Matrix(GF(2),5,6,&cat Rows);
    assert Rank(A) eq 5;
    assert Basis(Nullspace(Transpose(A))) eq [Vector(GF(2),[0,1,1,0,0,0])];
    print Primes,A;
    print "Exact rank 5; relative degree 32; absolute degree 8192: PASS";
end procedure;
Main(Direct);
