// Compact reconstruction of owner-tested generator method.
// This formatting variant has not been separately executed.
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
function EvalTower(a,I,j,F)
    if j eq 0 then return F!(Rationals()!a); end if;
    C:=Eltseq(a); assert #C le 2;
    return &+[EvalTower(C[k],I,j-1,F)*I[j]^(k-1):k in [1..#C]];
end function;
function ApplyPoint(E,Q,I,j)
    F:=BaseRing(E);
    return E![EvalTower(Q[k],I,j,F):k in [1..3]];
end function;
function Mul(A,B,n)
    return [v mod n:v in [A[1]*B[1]+A[2]*B[3],A[1]*B[2]+A[2]*B[4],A[3]*B[1]+A[4]*B[3],A[3]*B[2]+A[4]*B[4],A[1]*B[5]+A[2]*B[6]+A[5],A[3]*B[5]+A[4]*B[6]+A[6]]];
end function;
function Closure(G,n)
    Q:=[[1,0,0,1,0,0]]; S:=SequenceToSet(Q); j:=1;
    while j le #Q do
        for B in G do
            C:=Mul(Q[j],B,n);
            if not C in S then Include(~S,C); Append(~Q,C); end if;
        end for;
        j+:=1;
    end while;
    return Q;
end function;
function Qsize(A,n)
    S:={Integers()|};
    for u,v,w in [0..n-1] do
        r:=(u*(A[1]-1)+v*A[2]+w*A[5]) mod n;
        s:=(u*A[3]+v*(A[4]-1)+w*A[6]) mod n;
        Include(~S,r+n*s);
    end for;
    return n^2 div #S;
end function;
procedure Main()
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
    F:=K; L:=K; Rev:=[* *];
    while L ne Rationals() do
        assert Degree(L) eq 2;
        Append(~Rev,L); L:=BaseField(L);
    end while;
    T:=[* *];
    for j in [#Rev..1 by -1] do Append(~T,Rev[j]); end for;
    assert #T eq 8;
    I0:=[F!(T[j].1):j in [1..8]];
    for W in [S,U,V] do assert ApplyPoint(E,W,I0,8) eq W; end for;
    B:=[a*U+b*V:a,b in [0..7]];
    assert #SequenceToSet(B) eq 64;
    G:=[]; tests:=0;
    for j in [8..1 by -1] do
        I:=[];
        for k in [1..8] do
            f:=DefiningPolynomial(T[k]);
            assert Degree(f) eq 2 and Coefficient(f,1) eq 0 and Coefficient(f,2) eq 1;
            d:=-Coefficient(f,0);
            if k lt j then r:=I0[k];
            elif k eq j then r:=-I0[k];
            else
                ok,r:=IsSquare(EvalTower(d,I,k-1,F));
                assert ok; tests+:=1;
            end if;
            assert r^2 eq EvalTower(d,I,k-1,F);
            Append(~I,r);
        end for;
        a:=Index(B,ApplyPoint(E,U,I,8))-1;
        b:=Index(B,ApplyPoint(E,V,I,8))-1;
        c:=Index(B,ApplyPoint(E,S,I,8)-S)-1;
        assert Minimum([a,b,c]) ge 0;
        A:=[a div 8,b div 8,a mod 8,b mod 8,c div 8,c mod 8];
        Append(~G,A);
        assert #Closure(G,8) eq 2^(9-j);
        printf "Generator %o: %o PASS\n",j,A;
    end for;
    assert tests eq 28;
    H:=Closure(G,8);
    H4:=Closure([[v mod 4:v in A]:A in G],4);
    assert #H4 eq 32 and #H eq 256;
    assert #[A:A in H4|Qsize(A,4) eq 2] eq 20;
    C:=[#[A:A in H|Qsize(A,8) eq 2^j]:j in [0..6]];
    assert C eq [0,160,48,40,2,5,1];
    print G; print C;
    print "ALL CHECKS PASSED";
end procedure;
Main();
