from verify_period9_global import pari,driver,branch,multipliers,primes
import csv
from pathlib import Path

def chi(s):
    return (1 if s>0 else -1)*(-1)**(int(s.valuation(11))%2)

def simple(a,b,r):
    E=pari.ellinit([a*r**2,b*r**3])
    m=abs(r.numerator()*r.denominator())
    for p in (2,3):
        m //= pari(p)**m.valuation(p)
    return -int(E.ellrootno(2))*int(E.ellrootno(3))*int(pari(-1).kronecker(m))

def inputs(n):
    x=driver.ellmul([1,1],n)[0]
    X=x-2+2/x
    c=2*(X.numerator()-X.denominator())
    curves=[branch(1-x),branch(1-2/x)]
    N=curves[0][3]*curves[1][3]
    return curves,c,N*multipliers[int(N%24)]

rows=list(csv.DictReader((Path(__file__).resolve().parents[1]/'notes/period9_global_signs.csv').open()))
counts={}
for row in rows:
    n=int(row['n'])
    curves,c,d=inputs(n)
    a,b,comp,F,H=curves[int(row['branch']=='T')]
    mode=row['q']
    q={'base':pari(1),'octic':comp,'ramified':F}[mode]
    # Use the vertex q for the ramified tests and qd for the others.
    r=q if mode=='ramified' else q*d
    assert all(r.valuation(p)%2 for p in primes(int(F)))
    j0=(-1)**((n%2==0)+(n%3==0))
    J=j0 if row['branch']=='0' else j0*(-1 if n%9 in (2,7) else 1)
    # Use the actual signed branch sextic as in uncorrected_controls_four_twists.
    x=driver.ellmul([1,1],n)[0]
    t=1-x if row['branch']=='0' else 1-2/x
    u,v=t.numerator(),t.denominator()
    base=(-1)**(n+1)*(u**6-30*u**4*v**2-24*u**2*v**4-v**6)
    anchor=simple(a,b,r)
    other=simple(a,b,r*c)
    z=[int(row[k]) for k in ('Wq','Wqc','Wqd','Wqcd')]
    if mode=='ramified':
        z=z[2:]+z[:2]
    assert anchor == z[2] and other==z[3]
    assert J*anchor==z[0]*z[1]*z[3]
    assert J*anchor*other*z[1]==z[0]
    s=q*d if mode=='ramified' else q
    L=[-chi(base*t)*w for t,w in zip([s,s*c,r,r*c],z)]
    A=-chi(base*r)*anchor
    Ac=-chi(base*r*c)*other
    assert L[0]*L[1]*L[3]==J*A and L[0]==J*A*Ac*L[1]
    counts[mode]=counts.get(mode,0)+1
assert counts==dict(base=16,octic=16,ramified=16)
print('PASS',counts)
# Use the combined form, then reduce at the target prime.
for n,p,expected in [(32,23,-1),(612,83,1)]:
    x=driver.ellmul([1,1],n)[0]
    X=x-2+2/x
    A,B=X.numerator(),X.denominator()
    c=2*(A-B)
    G=27*A**6-999*A**4*B**2+2030*A**3*B**3-1365*A**2*B**4+312*A*B**5-32*B**6
    assert G.valuation(3) in (3,4) and G.valuation(2)==0
    N=abs(G)//(3**int(G.valuation(3)))
    d=N*multipliers[int(N%24)]
    t=(1-x)%(p**3)
    a,b,_,F,_=branch(t)
    assert F.valuation(p)==d.valuation(p)==2 and c.kronecker(p)==expected
    units=[(r//(p*p))%p for r in (d,c*d)]
    local=[int(pari.ellinit([a*u**2,b*u**3]).ellrootno(p)) for u in units]
    assert local[0]*local[1]==expected
    print(n,p,expected,units[0],local)
