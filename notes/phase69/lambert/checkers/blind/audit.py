"""Check the tables and the stored dyadic masses without importing the solver."""
import csv
from fractions import Fraction as F
from pathlib import Path

def check(ok,where):
    if not ok:
        raise ValueError(where)

B=2**96
with open('results.csv',encoding='ascii') as fp:
    rows=list(csv.DictReader(fp))
pkeys = {(c,k,0) for c in ('ordinary','odd','plus','squarefree','squarefree_plus') for k in range(1,20)}
dkeys = {('ordinary',2,10),('ordinary',3,10),('squarefree',1,10)}
check(len(rows)==98, 'row count')
seen=set()
for row in rows:
    c,k,m = row['case'],int(row['k']),int(row['grid_bits'])
    key = c,k,m
    seen.add(key)
    lo,hi = F(row['lower']),F(row['upper'])
    check(0<lo<hi<1,key)
    r,t = int(row['final_deficit']),int(row['tail_bound'])
    check(0<=r<B and 0<t<=F(B,10**10),key)
    check(0<=int(row['column_deficit'])<=r,key)
    if m==0:
        check(hi-lo<F(1,50000),key)
        check(1-lo==F(row['complement_upper']) and 1-hi==F(row['complement_lower']),key)
    else:
        check(hi-lo<F(1,100),key)
        masses = list(map(int,Path(f'grid_{c}_{k}.txt').read_text().split()))
        check(len(masses)==2**m and min(masses)>=0 and sum(masses)==B-r,key)
        # All pairs of endpoints, independent of the range algorithm.
        best,left,right = 0,0,0
        for a in range(2**m):
            total=0
            for b in range(a+1,2**m+1):
                total += masses[b-1]
                value = abs(total-(b-a)*(B>>m))
                if value>best:
                    best,left,right=value,a,b
        check(lo<=F(best-r-t,B) and F(best+r+t,B)+F(2,2**m)<=hi,key)
        print(c,k,'grid witness',left,right,'denominator',2**m,'D',row['lower'],row['upper'])
check(seen==pkeys|dkeys,'key coverage')
for label,selected in [('k=1',[r for r in rows if r['k']=='1' and r['grid_bits']=='0']),
                       ('probabilities',[r for r in rows if r['grid_bits']=='0']),
                       ('discrepancies',[r for r in rows if r['grid_bits']!='0'])]:
    width=max(F(r['upper'])-F(r['lower']) for r in selected)
    print(label,len(selected),'max width in trillionths',width*10**12)
print('PASS: coverage, widths, complements, deficits and all grid intervals')
