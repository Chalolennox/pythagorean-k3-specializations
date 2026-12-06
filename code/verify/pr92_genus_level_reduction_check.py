#!/usr/bin/env python3
"""Genus-level check (stdlib only). Reads owner CSVs; no class-group computation.
Checks, on the 18 rows (n=1..9, both branches):
 (a) Chevalley bookkeeping: rA = tauK+aK-1-uK, rB = tauM+aM-1-uM  (h2 formula, with u incl.)
 (b) rho = rB-rA = dTau + dA - dU   (dTau=tauM-tauK etc.)
 (c) W_algebra = f * (-1)^(dTau + cEven): unit/exceptional terms cancel EXACTLY mod 2
 (d) cross-check against ramified_character_bounds.csv (r2A,r2B,split_good_count)
Branch map: genus csv branch 1 = nP (ramified csv branch 0), 2 = nP+T (ramified 1).
"""
import csv,sys,os
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","notes","data")
rows=list(csv.DictReader(open(os.path.join(d,"genus_independent_magma_complete.csv"))))
ram={(int(r["branch"]),int(r["n"])):r for r in csv.DictReader(open(os.path.join(d,"ramified_character_bounds.csv")))}
bad=0
print("br n  rA rB  dTau dA dU  rho  f cE  W_alg  (-1)^dTau*f  ok_a ok_b ok_c ok_d")
for r in rows:
    g={k:int(v) for k,v in r.items()}
    dT=g["tauM"]-g["tauK"]; dA=g["aM"]-g["aK"]; dU=g["uM"]-g["uK"]
    rho=g["rB"]-g["rA"]
    a=(g["rA"]==g["tauK"]+g["aK"]-1-g["uK"]) and (g["rB"]==g["tauM"]+g["aM"]-1-g["uM"])
    b=(rho==dT+dA-dU)
    pred=g["f"]*(-1)**(dT+g["cEven"])
    c=(pred==g["W_algebra"]==g["W_local"])
    q=ram[(g["branch"]-1,g["n"])]
    dd=(int(q["r2A"])==g["rA"] and int(q["r2B"])==g["rB"] and int(q["split_good_count"])==dT)
    Cn=g["W_algebra"]*(-1)**rho
    e=(Cn==g["f"]*(-1)**(dU-dA))   # constant C = f (-1)^(dU-dA) when cEven=0
    bad+= not(a and b and c and dd and e)
    print(f"{g['branch']} {g['n']:2d}  {g['rA']:2d} {g['rB']:2d}  {dT:3d} {dA:3d} {dU:3d}  {rho:3d} {g['f']:2d} {g['cEven']:2d}  {g['W_algebra']:3d}  {pred:6d}      {a!s:5} {b!s:5} {c!s:5} {dd!s:5}")
print("rows failing:",bad,"(includes check C_n = W_n(-1)^rho_n = f_n(-1)^(dU-dA) on every row)")
# parity of rho vs W without f: rho mod 2 alone does not determine W (needs dA,dU)
import collections
print("rho parity vs W (no corrections):",collections.Counter(((g:=r)["rB"],) and ((int(r["rB"])-int(r["rA"]))%2,int(r["W_algebra"])) for r in rows))
sys.exit(1 if bad else 0)
