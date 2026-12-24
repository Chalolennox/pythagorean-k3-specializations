import sympy as s
t=s.symbols('t')
N=46647*t**8+11663*t**7-92304*t**6-11634*t**5-54*t**4-11640*t**3+92376*t**2+11665*t-46665
assert s.resultant(N,(1-t)*(1+t*t),t)==1123200
assert 1123200%13==0 and 1123200%169!=0 and 46647%13!=0
for p,typ in [(13,[1,1,1,2,3]),(19,[1,7]),(29,[1,2,5]),(43,[8])]:
    f=s.Poly(N,t,modulus=p)
    assert f.degree()==8 and s.gcd(f,f.diff()).degree()==0
    factors=s.factor_list(f)[1]
    assert sorted(g.degree() for g,e in factors)==typ and all(e==1 for g,e in factors)
    print(p,typ,[(str(g.as_expr()),e) for g,e in factors])
assert N.subs(t,5)%13==0 and N.subs(t,1)%13 and N.subs(t,8)%13
for p,r,order in [(17,0,20),(19,15,22)]:
    z=(1-r)%p;d=((1-r)*(1+r*r))%p
    y=next(y for y in range(1,p) if (y*y-d)%p==0)
    assert N.subs(t,r)%p==0 and s.diff(N,t).subs(t,r)%p!=0
    assert (y*y-z*(z*z-2*z+2))%p==0
    count=1+sum(1 if (g:=x*(x*x-2*x+2)%p)==0 else 2 if pow(g,(p-1)//2,p)==1 else 0 for x in range(p))
    assert count==order
    print('reduction',p,'root',r,'point',(z,y),'#J',count,'trace',p+1-count)
a=s.Matrix([[-2,0,-2,10],[1,-2,0,-2],[10,2,-2,-32],[-8,0,2,24]])
assert a.det()==-8
print('frequency determinant',a.det(),'inverse',a.inv())
print('PASS')
