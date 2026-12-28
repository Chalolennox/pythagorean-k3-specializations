// Compact replay of owner-executed central scalar certificate.
S:=Sym(12);
G:=sub<S| (1,8,5,3,11,9)(2,12,10)(4,7,6), (1,11,10)(2,12,9,4,7,5)(3,8,6), (8,11),(5,9),(7,12),(2,4),(1,9)(2,10)(3,5)(4,6)(7,12),(1,3),(1,6,3,10)(2,9,4,5)(7,12),(6,10)>;
assert #G eq 1536 and IsSolvable(G);
assert #DerivedGroup(G) eq 384;
R:=Integers(9); M:=MatrixRing(R,2);
// Explicit ordering: a outer, b inner.
function Perm(A)
 v:=[];
 for a in [0..8] do for b in [0..8] do
 Append(~v,9*Integers()!(A[1,1]*(R!a)+A[1,2]*(R!b))+Integers()!(A[2,1]*(R!a)+A[2,2]*(R!b))+1);
 end for; end for;
 return Sym(81)!v;
end function;
a:=Perm(M![1,1,0,1]); b:=Perm(M![1,0,1,1]); z:=Perm(M![-1,0,0,-1]);
L:=sub<Sym(81)|a,b>; assert #L eq 648 and z in L and Order(z) eq 2;
assert z*a eq a*z and z*b eq b*z;
NL:=NormalSubgroups(L); NG:=NormalSubgroups(G);
print "Normal subgroup counts:",#NL,#NG;
assert #NL eq 6 and #NG eq 20;
sources:=[];
for n in NL do
 N:=n`subgroup;
 if z in N or #G mod (#L div #N) ne 0 then continue; end if;
 Q,pi:=quo<L|N>; assert Order(pi(z)) eq 2;
 Append(~sources,Q);
end for;
assert #sources eq 1 and #sources[1] eq 24;
targets:=0; candidates:=0; matches:=0;
for n in NG do
 N:=n`subgroup;
 if (#G div #N) mod 24 ne 0 then continue; end if;
 Q,pi:=quo<G|N>; targets+:=1; print "Target order:",#Q;
 for h in NormalSubgroups(Q) do
 H:=h`subgroup;
 if #H ne 24 then continue; end if;
 candidates+:=1;
 if IsIsomorphic(H,sources[1]) then matches+:=1; end if;
 end for;
end for;
print "Targets, candidates, matches:",targets,candidates,matches;
assert targets eq 13 and candidates eq 12 and matches eq 0;
print "CENTRAL INVOLUTION OBSTRUCTION: PASS";
// Arithmetic prerequisites for published large-prime result.
J:=EllipticCurve([Rationals()!0,-2,0,2,0]);
c4,c6:=Explode(cInvariants(J));
assert c4 eq -32 and c6 eq -640 and Discriminant(J) eq -256;
assert jInvariant(J) eq 128 and Conductor(J) eq 128;
assert not (jInvariant(J) in [0,1728,-3375,8000,-32768,54000,287496,-884736,-12288000,16581375,-884736000,-147197952000,-262537412640768000]);
print "Conductor:",Conductor(J);
print "ARITHMETIC INPUT CERTIFICATE: PASS";
