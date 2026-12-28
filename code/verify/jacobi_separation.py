#!/usr/bin/env python3
"""Exact archive coverage partition and conditional residue densities.
Usage: python jacobi_separation.py parity_cutoff_30m_archive.zip
Distinct support only; CRT independence also holds for finite valuation data.
"""
import sys,zipfile,hashlib,math,csv
from collections import defaultdict
rows=[]
with zipfile.ZipFile(sys.argv[1]) as z:
 assert z.testzip() is None
 manifest=[l.split() for l in z.read('SHA256SUMS.txt').decode().splitlines() if l.strip()]
 for sha,name in manifest:
  raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==sha
  if not name.startswith('parity_hits_'):continue
  for l in raw.splitlines():
   p,r,ne,*s=map(int,l.split());e=s[:ne];j=s[ne+1:];assert len(j)==s[ne] and len(set(e+j))==len(e+j)
   rows.append((p,r,e,j))
assert len(rows)==len({x[0] for x in rows})==202601
print('PASS archive',len(manifest),'hashes',len(rows),'active records')
with open('separation.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['L','B','gcd_r_6','active','mass_E','mass_J','share_E','share_J','E_plus','E_minus','J_plus','J_minus','E_gap_Kplus','E_gap_Kminus','J_gap_Kplus','J_gap_Kminus'])
 for L,B in [(0,200000),(0,1000000),(0,5000000),(0,30000000),(200000,30000000)]:
  a=[x for x in rows if L<x[0]<=B]; totals=[math.fsum(len(x[k])/x[1] for x in a) for k in (2,3)]
  for g in (1,2,3,6):
   b=[x for x in a if math.gcd(x[1],6)==g];mass=[math.fsum(len(x[k])/x[1] for x in b) for k in (2,3)];v=[];v_gap=[]
   for k in (2,3):
    # Conditional mean of total distinct incidences for epsilon +/-.
    for cs in ((0,1,5),(2,3,4)):
     v.append(math.fsum(g*sum((h-c)%g==0 for h in x[k] for c in cs)/(3*x[1]) for x in b))
    for cs in ((0,),(1,2)):
     # Gap sign flip support: symmetric difference of the two shifted hit sets.
     v_gap.append(math.fsum(math.gcd(x[1],3)*sum((h-c)%math.gcd(x[1],3)==0 for h in ({(a+1)%x[1] for a in x[k]}^{(a-1)%x[1] for a in x[k]}) for c in cs)/(len(cs)*x[1]) for x in b))
   if g%2:assert abs(v[0]-v[1])<1e-12 and abs(v[2]-v[3])<1e-12
   if g%3:assert abs(v_gap[0]-v_gap[1])<1e-12 and abs(v_gap[2]-v_gap[3])<1e-12
   vals=[L,B,g,len(b),*mass,*[m/t for m,t in zip(mass,totals)],*v,*v_gap];w.writerow(vals);print(*vals)
  print('state blind shares',*[math.fsum(len(x[k])/x[1] for x in a if x[1]%2)/t for k,t in zip((2,3),totals)])
  print('gap blind shares',*[math.fsum(len(x[k])/x[1] for x in a if x[1]%3)/t for k,t in zip((2,3),totals)])
print('PASS exact CRT conditional-density identities; floating sums only')
