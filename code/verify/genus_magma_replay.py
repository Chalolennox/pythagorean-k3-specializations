#!/usr/bin/env python3
"""Replay the arithmetic comparisons of the owner-supplied Magma CSV.
This checks the transcript data, not Magma's class-group/primality algorithms.
"""
import csv
from pathlib import Path
p=Path(__file__).resolve().parents[2]/"notes"/"data"
rows=list(csv.DictReader((p/"genus_independent_magma_complete.csv").open()))
assert len(rows)==18
assert {(int(r["branch"]),int(r["n"])) for r in rows}=={(b,n) for b in (1,2) for n in range(1,10)}
prior={(int(r["branch"])+1,int(r["n"])):(int(r["rA"]),int(r["uK_independent"])) for r in csv.DictReader((p/"independent_A_and_units.csv").open())}
for row in rows:
    r={k:int(v) for k,v in row.items()}
    assert r["rA"]+r["uK"]==r["tauK"]+r["aK"]-1
    assert r["rB"]+r["uM"]==r["tauM"]+r["aM"]-1
    assert r["deltaA"]==r["aM"]-r["aK"]
    assert r["rB"]>=r["rA"] and r["cEven"]==0
    exponent=r["rB"]-r["rA"]+r["uM"]-r["uK"]-r["deltaA"]+r["cEven"]
    assert r["W_algebra"]==r["W_local"]==r["f"]*(-1 if exponent%2 else 1)
    assert prior[(r["branch"],r["n"])]==(r["rA"],r["uK"])
print("PASS: 18 transcript rows, both genus identities, root parity, and Python K-side comparison")
