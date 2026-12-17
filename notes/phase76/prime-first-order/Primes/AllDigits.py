"""Exact policy search and Bellman verification for all ten limiting intervals."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from Constants import policy,need


def segment(d,j,sign):
    # y = j+x. Numerator omits the constant last-digit and centering shifts.
    base=F(j>d)+F(d>0,9)
    slope=F(j==d)
    if d==0:
        base=F(0)
    ratio=F(0)
    for _ in range(32):
        init=sign*slope-ratio
        table={}
        todo=[init]
        while todo:
            z=todo.pop()
            if z in table:continue
            need(abs(z)<5)
            options=[]
            for e in range(10):
                if z>2 and e!=9:continue
                if z< -2 and e!=0:continue
                g=(sign*(F(e>d)-F(e,10))+z*e)/10
                nxt=z+sign*(F(e==d)-F(1,10))
                if nxt>2 and sign*(F(9==d)-F(1,10))>=0:
                    g+=nxt/10
                    nxt=None
                elif nxt< -2 and sign*(F(0==d)-F(1,10))<=0:
                    nxt=None
                else:
                    todo.append(nxt)
                options.append((g,nxt))
            table[z]=options
        value,choice=policy(table)
        gap=sign*base-ratio*j+value[init]
        if gap==0:return ratio
        # Read the actual optimal word and its limiting tail.
        seen=[]
        ds=[]
        z=init
        while z is not None and z not in seen:
            seen.append(z)
            pos=choice[z]
            e=9 if z>2 else pos
            ds.append(e)
            prev=z
            z=table[z][pos][1]
        if z is None:
            last=prev+sign*(F(ds[-1]==d)-F(1,10))
            need(abs(last)>2)
            tail=F(int(last>0),10**len(ds))
        else:
            n=seen.index(z)
            tail=sum(F(a,10**(i+1)) for i,a in enumerate(ds[n:],start=n))
            tail*=F(1,10**(len(ds)-n)-1)
        x=sum(F(a,10**(i+1)) for i,a in enumerate(ds))+tail
        need(0<=x<=1)
        ratio+=gap/(j+x)
    raise RuntimeError("no exact optimal policy")


for d in range(10):
    a=F(d in (1,3,7,9),4)-F(1,5)
    lo=a-max(segment(d,j,-1) for j in range(1,10))
    hi=a+max(segment(d,j, 1) for j in range(1,10))
    if d==0:need(lo==-F(1,5) and hi==-F(137174211,1234567900))
    if d in (1,3,7,9):need(lo>0)
    elif d in (2,4):need(lo<0<hi)
    else:need(hi<0)
    print(d,lo,hi,flush=True)
print('PASS')
