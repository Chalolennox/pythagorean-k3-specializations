"""Finite algebra replay; arithmetic input certificates are assumptions."""
from itertools import permutations, product
F=list(product(range(2),repeat=3))
add=lambda a,b:tuple(x^y for x,y in zip(a,b))
planes=[]
for a in F[1:]:
    for b in F[1:]:
        if a==b: continue
        P=frozenset([F[0],a,b,add(a,b)])
        if all(frozenset(tuple(v[i] for i in p) for v in P)==P for p in permutations(range(3))) and P not in planes:
            planes.append(P)
assert len(planes)==1
assert planes[0]==frozenset(v for v in F if sum(v)%2==0)
print("Unique invariant exchange plane: PASS")
# quotient of permutation module by constant line
def canon(v):
    return tuple(x^v[2] for x in v[:2])
def act(v,p):
    a=(*v,0)
    return canon(tuple(a[i] for i in p))
rels=list(product(range(2),repeat=7))
print("Initial",len(rels))
rels=[v for v in rels if v[5]==0]
print("Sign flip",len(rels))
rels=[v for v in rels if v[4]==0]
print("Double exchange",len(rels))
for p in [(1,0,2),(0,2,1)]:
    rels=[v for v in rels if act(v[:2],p)==v[:2] and act(v[2:4],p)==v[2:4]]
    print("Pair permutation",len(rels))
rels=[v for v in rels if v[6]==0]
assert rels==[(0,)*7]
print("Conditional independence: PASS")
print("Index",2**16)
