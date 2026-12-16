# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == '4bc2897069119d42d650699bfbb3b7748415e11999f41f20070c0c0eacec68b8', 'input fingerprint')
data = json.loads(raw)
for row in data['rows']:
    joint,xi=float(row['joint']),float(row['xi'])
    ratio=joint/xi
    low=(joint-0.005)/(xi+0.005)
    high=(joint+0.005)/(xi-0.005)
    print(row['column'],ratio,low,high)
    check(round(ratio,1)==float(row['printed']) and low>2,'display and lower bound')
    check(all(math.isclose(a,b) for a,b in zip([low,high],row['ratio_box'])),'interval')
print('PASS: selected summary calculations')
