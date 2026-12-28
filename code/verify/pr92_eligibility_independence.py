from math import isqrt
p=136057
assert all(p%d for d in range(2,isqrt(p)+1))
i=8190
assert i*i%p==p-1
def chi(a):
    v=pow(a%p,(p-1)//2,p)
    return -1 if v==p-1 else v
def h(x):
    return x**6-6*x**5-15*x**4+100*x**3-189*x**2+162*x-54
roots=[x for x in range(p) if h(x)%p==0]
assert len(roots)==6
print("Prime and six distinct roots: PASS")
rows=[]
for x in roots:
    t=1-x
    y2=x*(x*x-2*x+2)
    y2p=(2-x)*((2-x)**2-2*(2-x)+2)   # partner coordinate: y'^2=f(2-x)
    g=2*t*(1-t*t)
    c=x-1-i
    assert chi(y2)==1
    s=t**4-29*t*t-26
    assert (2*x*81*y2p+6*t*t*s*s)%p==0   # identity 2x=-6(ts/(9y'))^2 involves the partner's y'
    a,b=chi(g),chi(c)
    assert a*b!=0
    rows.append((a,b,a*b))
    print(x,a,b,a*b)
assert len({r[0] for r in rows})==2
assert len({r[2] for r in rows})==2
print("Complete splitting and both noninvariance witnesses: PASS")
