"""Exact finite gap-one/two strip optimum, independently checked by exhaustive node signs."""
from itertools import product
from random import Random

def formula(n, labels, c1, c2):
    rungs = [i for i in range(n-1) if (i,i+1) in labels]
    total = run = 0
    for a,b in zip(rungs,rungs[1:]):
        rails = [(i,i+2) for i in range(a,b)]
        frustrated = False
        if all(e in labels for e in rails):
            z=labels[a,a+1]*labels[b,b+1]*c2**(b-a)
            for e in rails:z*=labels[e]
            frustrated = z == -1
        if frustrated:run+=1
        else:total+=(run+1)//2;run=0
    return total+(run+1)//2

def brute(n, labels, c1, c2):
    preferences = [(i,j,s*(c1 if j-i==1 else c2)) for (i,j),s in labels.items()]
    return min(sum(w[i]*w[j]!=s for i,j,s in preferences)
               for w in product((-1,1),repeat=n))

cases=0
for n in range(2,6):
    edges=[(i,i+h) for h in (1,2) for i in range(n-h)]
    for values in product((-1,0,1),repeat=len(edges)):
        labels={e:s for e,s in zip(edges,values) if s}
        # c1 can be removed by a (-1)^i gauge; test both c2 choices.
        for c2 in (-1,1):
            assert formula(n,labels,1,c2)==brute(n,labels,1,c2)
            cases+=1
rng=Random(20261218)
for n in (6,7,8,9,10):
    for _ in range(100):
        labels={(i,i+h):v for h in (1,2) for i in range(n-h)
                if (v:=rng.choice((-1,0,1)))}
        c1,c2=(rng.choice((-1,1)) for _ in (1,2))
        assert formula(n,labels,c1,c2)==brute(n,labels,c1,c2)
        cases+=1
print("PASS",cases,"finite signed strip cases")
