"""Exact level-two accessibility via the two isogenies.
Usage: python neutrality_level2_isogeny_spikes.py circle_roots_30m.csv.gz
Uses the archived full-circle root file (not orbit data). Independently verifies
all prime rows through 1000 by direct group enumeration.
"""
import sys,csv,gzip,collections

def chi(a,p):
    a%=p
    if not a:return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1

def sqrtm(a,p):
    a%=p;assert chi(a,p)==1
    if p%4==3:return pow(a,(p+1)//4,p)
    q=p-1;s=0
    while q%2==0:q//=2;s+=1
    z=2
    while chi(z,p)!=-1:z+=1
    c=pow(z,q,p);t=pow(a,q,p);r=pow(a,(q+1)//2,p)
    while t!=1:
        i=0;w=t
        while w!=1:w=w*w%p;i+=1
        b=pow(c,1<<(s-i-1),p);r=r*b%p;c=b*b%p;t=t*c%p;s=i
    assert r*r%p==a
    return r

def local(p,ts):
    B=[0,0];C=[0,0];n=0
    for t in ts:
        if chi((1-t)*(1+t*t),p)!=1 or chi(2*t*(1-t*t),p)!=1:continue
        n+=2
        for e in [0,1]:
            r=(1-t)%p if not e else 2*pow(1-t,-1,p)%p
            first=1+chi(r,p);B[e]+=2*first
            if first==2 and p%8==1:
                d=(r*r-2*r+2)%p;assert chi(d,p)==1
                w=2*(r-1+sqrtm(d,p))%p;w1=-4*pow(w,-1,p)%p
                assert chi(w,p)==chi(w1,p)!=0
                C[e]+=4*chi(w,p)
    if p%8==1:
        assert B[0]==B[1];ct=chi(-2+2*sqrtm(2,p),p);assert C[1]==ct*C[0]
    else:assert C==[0,0]
    W=[a+b for a,b in zip(B,C)];assert min(W)>=0
    return (n,*B,*C,*W)

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;z,w=B
    if x==z and (y+w)%p==0:return None
    m=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==z else (w-y)*pow(z-x,-1,p))%p
    u=(m*m+2-x-z)%p;return u,(m*(x-u)-y)%p

def brute(p,ts):
    ytab=collections.defaultdict(list)
    for y in range(p):ytab[y*y%p].append(y)
    G=[None]+[(x,y) for x in range(p) for y in ytab[x*(x*x-2*x+2)%p]]
    D={add(A,A,p) for A in G};D|={add(A,(1,1),p) for A in D};I=len(G)//len(D);C=[0,0]
    for t in ts:
        if chi(2*t*(1-t*t),p)!=1:continue
        for y in ytab[(1-t)*(1+t*t)%p]:
            Q=((1-t)%p,y);C[0]+=Q in D;C[1]+=add(Q,(0,0),p) in D
    return [I*c for c in C]

BMAX=30000000;stats=collections.defaultdict(lambda: [0]*9);rows=[];cur=0;ts=[]
def process(p,ts):
    if p in [0,2,3,23]:return
    n,b0,b1,c0,c1,w0,w1=local(p,ts)
    if p<=1000:
        allts=[t for t in range(p) if (t**6-30*t**4-24*t*t-1)%p==0]
        assert sorted(ts)==allts
        assert [w0,w1]==brute(p,ts),(p,[w0,w1],brute(p,ts))
    if n:
        st=stats[p%8];st[0]+=1;st[1]+=b0!=b1;st[2]+=c0!=c1;st[3]+=w0!=w1
        st[4]+=c0!=0 or c1!=0;st[5]+=w0;st[6]+=w1;st[7]+=abs(b1-b0);st[8]+=abs(c1-c0)
    if p<=1000:rows.append((p,n,b0,b1,c0,c1,w0,w1))
with gzip.open(sys.argv[1],'rt') as f:
    for row in csv.DictReader(f):
        p,t=map(int,[row['p'],row['t']])
        if p>BMAX:break
        if p!=cur:process(cur,ts);cur=p;ts=[]
        ts.append(t)
    process(cur,ts)
print('exact group cross-check through 1000 PASS')
print('columns: eligible primes, first diff, final diff, full diff, final active, W0,W1, absolute first diff, absolute final diff')
for k,v in sorted(stats.items()):print(k,v)
assert dict(stats)=={1:[79585,0,20094,20094,40133,229912,230472,0,220992],
3:[104067,100435,0,100435,0,232472,233000,421728,0],
5:[80044,80044,0,80044,0,232164,233236,439784,0],
7:[104155,0,0,0,0,232712,232712,0,0]}
with open('level2_exact_spikes_through1000.csv','w') as f:
    w=csv.writer(f);w.writerow(['p','C_ambient','B0','B1','D0','D1','W2_0','W2_1']);w.writerows(rows)
print('LEVEL TWO ISOGENY SPECTRUM PASS')
