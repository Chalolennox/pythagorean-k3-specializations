"""Independent exhaustive verification of joint-state block optima."""
from itertools import product
from random import Random

states=list(product((-1,1),repeat=2))
def sequences(R):
    for a,bits in product((-1,1),product((-1,1),repeat=len(R)+1)):
        z=[]
        for j,b in enumerate(bits):
            z.append((a,b))
            if j<len(R):a*=b*R[j]
        yield z
def cover(R,b):
    # bad triangle demands an endpoint different from chosen joint state.
    ans=run=0
    for r in R:
        if r!=b:run+=1
        else:ans+=(run+1)//2;run=0
    return ans+(run+1)//2
def col(R,b):
    a=1;ones=0
    for r in R:
        a*=b*r;ones+=a==-1
    return min(ones,len(R)+1-ones)
cases=0
for k in range(1,7):
    for R in product((-1,1),repeat=k-1):
        zs=list(sequences(R))
        for a,b in states:
            c=(a,b)
            f=lambda z:sum(t!=c for t in z)
            assert min(map(f,zs))==cover(R,b)
            assert min(f(z) for z in zs if all(t[0]==a for t in z))==sum(r!=b for r in R)
            assert min(f(z) for z in zs if all(t[0]*t[1]==a*b for t in z))==sum(r!=b for r in R)
            assert min(f(z) for z in zs if all(t[1]==b for t in z))==col(R,b)
            cases+=4
# Test the realizability of a triangle-consistent joint-state labeling by original node signs.
rng=Random(20261218)
for n in range(3,11):
    for _ in range(40):
        joint=[i for i in range(n-2) if rng.randrange(2)]
        J={(i,h):rng.choice((-1,1)) for i in joint for h in (1,2)}
        R={i:J[i,1]*J[i+1,1]*J[i,2] for i in joint if i+1 in joint}
        feasible={tuple((w[i]*w[i+1]*J[i,1],w[i]*w[i+2]*J[i,2]) for i in joint)
                  for w in product((-1,1),repeat=n)}
        # Exhaust candidate state vectors only up to 6 joint starts.
        if len(joint)>6:continue
        expected={z for z in product(states,repeat=len(joint))
                  if all(z[j][0]*z[j][1]*z[j+1][0]==R[i]
                         for j,i in enumerate(joint[:-1])
                         if joint[j+1]==i+1)}
        assert feasible==expected
        cases+=1
print('PASS',cases,'joint-block optimum and realizability checks')
