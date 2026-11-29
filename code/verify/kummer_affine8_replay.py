"""Replay owner Magma affine generators; no number-field computations."""
from collections import Counter
from itertools import product
G = [(1,0,0,1,4,0),(1,0,0,1,4,4),(1,4,0,1,4,4),(5,4,0,5,6,4),(1,4,4,1,6,2),(3,6,0,3,6,2),(7,6,6,7,3,0),(7,7,2,7,4,6)]
def mul(a,b,n):
    x,y,z,w,u,v=a
    A,B,C,D,U,V=b
    return tuple(t%n for t in (x*A+y*C,x*B+y*D,z*A+w*C,z*B+w*D,x*U+y*V+u,z*U+w*V+v))
def closure(gs,n):
    q=[(1,0,0,1,0,0)]
    seen=set(q)
    for a in q:
        for b in gs:
            c=mul(a,b,n)
            if c not in seen:
                seen.add(c)
                q.append(c)
    return q
def smith(a,n):
    x,y,z,w,b,c=a
    m=(x-1,y,b,z,w-1,c)
    im={((i*m[0]+j*m[1]+k*m[2])%n,(i*m[3]+j*m[4]+k*m[5])%n) for i,j,k in product(range(n),repeat=3)}
    q=n*n//len(im)
    u=0
    while 2**u<n and all(t%2**(u+1)==0 for t in m):
        u+=1
    return u,q.bit_length()-1-u,q
for j in range(1,9):
    assert len(closure(G[:j],8))==2**j
H=closure(G,8)
C=Counter(smith(a,8)[:2] for a in H)
Q=Counter(smith(a,8)[2] for a in H)
assert Q=={2:160,4:48,8:40,16:2,32:5,64:1}
assert C=={(0,1):160,(0,2):16,(0,3):16,(1,1):32,(1,2):24,(2,2):2,(2,3):5,(3,3):1}
assert len(closure(G,4))==32
print("Smith counts:",sorted(C.items()))
print("Quotient counts:",sorted(Q.items()))
print("PASS")
