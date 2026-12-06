#!/usr/bin/env python3
"""Independent stdlib-only re-check of the exact arithmetic in
notes/JOINT_BRIDGE_DIHEDRAL_TWIST_2026-12-05.md (PR #92).

Written by Claude (a language model), independent of the PR author's
bridge_dihedral_twist.py. No human has checked it.
Runtime: well under 1 second. Needs only the Python standard library
(the author's script needs SymPy, which is not installed here).

CHECKS (exact integer/Fraction arithmetic, no floats):
  1. Res(D,B) = 3^9*23 (Sylvester determinant).
  2. B(t)B(-t)(3t^4-60t^2-24)^2 = 69*3^8*t^4 mod D.
  3. g(-1)<0<g(-1/2), g(0)<0<g(31) for g(s)=s^3-30s^2-24s-1.
  4. Local data at the two simple roots of D mod 23 (t=5, t=409 mod 529):
     D, D', B residues used in the note.
  5. Odd-prime Hilbert symbols at 23 (from the standard formula) giving the
     table rows (69,beta),(69,-1),(beta,-1) and (-69,-2beta); real row taken
     from the sign pattern; the "all four central extensions excluded" step.
DOES NOT CHECK: the global/class-field claims (central-extension cocycle
formula, beta<0 at real places beyond root-sign check of g, dyadic and
remaining-23 projection, 3-adic row, the sextic splitting field), nor any
claim about Problem H.
"""
from fractions import Fraction
from itertools import product

def padd(a,b):
    n=max(len(a),len(b)); a=a+[0]*(n-len(a)); b=b+[0]*(n-len(b)); return [x+y for x,y in zip(a,b)]
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def pev(a,x): return sum(c*x**i for i,c in enumerate(a))   # coeffs low->high
def pder(a): return [i*c for i,c in enumerate(a)][1:]
def prem(a,m):
    a=[Fraction(c) for c in a]; dm=len(m)-1
    while len(a)-1>=dm and any(a):
        if a[-1]==0: a.pop(); continue
        q=a[-1]/m[-1]; sh=len(a)-1-dm
        for i,c in enumerate(m): a[sh+i]-=q*c
        a.pop()
    return a
def det(M):
    M=[[Fraction(x) for x in r] for r in M]; n=len(M); d=Fraction(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return Fraction(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            for c in range(i,n): M[r][c]-=f*M[i][c]
    return d
def resultant(a,b):  # coeffs low->high, Sylvester
    m=len(a)-1; n=len(b)-1; N=m+n
    A=a[::-1]; B=b[::-1]; rows=[]
    for i in range(n): rows.append([0]*i+A+[0]*(N-m-1-i))
    for i in range(m): rows.append([0]*i+B+[0]*(N-n-1-i))
    return det(rows)

D=[-1,0,-24,0,-30,0,1]               # t^6-30t^4-24t^2-1
B=pmul([0,1],[2,30,0,-1])            # t*(-t^3+30t+2)
assert B==[0,2,30,0,-1]
def Bm(): return [c*(-1)**i for i,c in enumerate(B)]   # B(-t)

r=resultant(D,B); assert r==3**9*23, r
print('PASS Res(D,B) =',int(r),'= 3^9*23')

gp=[-24,0,-60,0,3]                   # g'(t^2)=3t^4-60t^2-24, low->high
lhs=pmul(pmul(B,Bm()),pmul(gp,gp))
lhs=padd(lhs,[0,0,0,0,-69*3**8])
rem=prem(lhs,[Fraction(c) for c in D])
assert not any(rem), rem
print('PASS B(t)B(-t)g\'(t^2)^2 = 69*3^8*t^4 mod D')

g=lambda s: s**3-30*s**2-24*s-1
assert g(-1)<0<g(Fraction(-1,2)) and g(0)<0<g(31)
print('PASS g sign changes on (-1,-1/2),(-1/2,0),(0,31): two negative roots, one positive')

def leg(u,p):
    u%=p; assert u
    z=pow(u,(p-1)//2,p); return 1 if z==1 else -1
def hilbert(p,m,u,n,v):              # (p^m u, p^n v)_p, p odd, u,v units
    return (-1)**(m*n*((p-1)//2))*leg(u,p)**n*leg(v,p)**m

assert pev(D,5)%23==0 and pev(pder(D),5)%23==14 and pev(B,5)%23==20
assert pev(D,409)%529==0 and pev(pder(D),409)%23==9 and pev(B,409)%529==7*23
assert leg(20,23)==-1 and leg(7,23)==-1 and leg(3,23)==1  # 69/23=3 is a square
print('PASS local data at 23: theta=5: beta=20 (nonsquare); theta=-5(409 mod 529): beta=23*7')

rows=[('real',1,1,-1)]               # real row as in note (beta<0, so (beta,-1)=-1)
for lab,n,v in [('23:+5',0,20),('23:-5',1,7)]:
    rows.append((lab,hilbert(23,1,3,n,v),hilbert(23,1,3,0,-1),hilbert(23,n,v,0,-1)))
assert rows==[('real',1,1,-1),('23:+5',-1,-1,1),('23:-5',1,-1,-1)]
for row in rows: print('row',*row)
for a,b in product(range(2),repeat=2):
    bad=[nm for nm,c,x,y in rows if c*x**a*y**b==-1]
    assert bad; print('(r,s)=',(a,b),'killed at',bad)
for lab,n,v in [('23:+5',0,20),('23:-5',1,7)]:
    assert hilbert(23,1,-3,n,-2*v)==1
print('PASS twisted pair (-69,-2beta) trivial at both simple 23-adic roots')
print('NOT CHECKED here: real places beyond sign of g, 2-adic, 3-adic, remaining 23 places, global argument')
