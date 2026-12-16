"""Prove a uniform enclosure of both endpoints by integer subdivision.
Nothing from previous searches is used except the proposed rational endpoints
and two terminating mantissas. All positions and all bounds use integers.
"""
from heapq import heappush, heappop
from collections import Counter
import sys
Q=2*10**14
A=36*Q*Q
TEN=[10**j for j in range(15)]
counts=Counter()
units=(0,1,0,1,0,0,0,1,0,1)
before=(0,0,1,1,2,2,2,2,3,3)
def need(b):
    if not b:raise ValueError('not certified')


def enclosure(Y, depth, index):
    # center of a decimal interval in X, both coordinates scaled by Q.
    step=TEN[depth]
    x=(2*index+1)*(Q//(2*step))
    def R(t):
        a=max(0,10*t-Q)
        return a+9*min(a,Y-Q)
    p=4*Q*R(x)-36*Y*x
    s=Y%Q
    for j in range(15):
        if not s:break
        p+=36*(Q*min(s,x)-s*x)//TEN[j]
        s=s*10%Q
    need(not s)
    z=x
    for j in range(depth):
        d,w=divmod(10*z,Q)
        p+=(9*Y*(before[d]*Q-4*z)+(Q*R(w) if units[d] else 0))//TEN[j]
        z=w
    # Only the K tail is missing. Every discarded floor costs < 1.
    tail=40*Q*Y//step+32
    radius=(7+14*depth)*(A//step)
    return p,tail,radius


def osc(Y,err,side):
    # err bounds motion of the numerator over a mantissa interval.
    # side L asks for a lower bound, U for an upper bound.
    best=[0,0]
    heaps=[[],[]]
    seen=set()
    def add(d,index):
        counts['x']+=1
        p,t,r=enclosure(Y,d,index)
        for i,v in enumerate((p,-p)):
            best[i]=max(best[i],v-t)
            if v+t+r>best[i]:heappush(heaps[i],(-(v+t+r),d,index))
    add(0,0)
    while True:
        upper=[max(b,-h[0][0] if h else 0) for b,h in zip(best,heaps)]
        lower=sum(best)
        top=sum(upper)
        if side=='L':
            if lower-err>=0:return True
            if top<err:return False
        else:
            if top<=err:return True
            if lower>err:return False
        i=int(upper[1]-best[1]>upper[0]-best[0])
        if not heaps[i]: raise ValueError('empty')
        _,d,j=heappop(heaps[i])
        if (d,j) in seen:continue
        seen.add((d,j))
        if d>=13:return False
        for a in range(10):add(d+1,10*j+a)


def cover(side, num, den):
    todo=[(0,j) for j in range(1,10)]
    leaves=Counter()
    while todo:
        d,j=todo.pop()
        counts['y']+=1
        Y=(2*j+1)*(Q//(2*TEN[d]))
        # osc moves by <= (d+3)*10^(-d), endpoint y moves by at most half a cell.
        err=(A//Q)*Y*num//den
        rad=(A//TEN[d])*(d+4)+1
        if osc(Y,err+rad if side=='L' else err-rad,side):
            leaves[d]+=1
        else:
            if d>=12:raise ValueError(('depth',side,d,j))
            todo.extend((d+1,10*j+k) for k in range(10))
    need(sum(n*TEN[12-d] for d,n in leaves.items())==9*TEN[12])
    print(side,num,den,sorted(leaves.items()),dict(counts),flush=True)


def point(side,num,den,Y):
    target=(A//Q)*Y*num
    need(target%den==0 and osc(Y,target//den,side))
    print('point',side,num,den,Y,Q,dict(counts),flush=True)


if __name__=='__main__':
    point('U',26944174,10**8,9767107*(Q//10**6))
    point('L',82075309,10**8,33333333333*(Q//10**10))
    cover('L',2694417,10000000)
    cover('U',8207531,10000000)
    print('PASS')
