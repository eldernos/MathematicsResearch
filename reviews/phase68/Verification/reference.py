"""Independent integer reference for lag mixtures, Euler bands, and quadratic windows."""
from collections import Counter
from itertools import permutations
from math import factorial,isqrt
from bisect import bisect_left
from fractions import Fraction as F

def need(x,label):
    if not x:
        raise ArithmeticError(label)

# Each cyclic lag has the same average across the list of words.
for q in range(2,5):
    for L in range(2,9):
        v,r=divmod(L,q)
        num=(q-r)*v*(v-1)+r*v*(v+1)
        a=[0]*(L-1)
        words=set(permutations([i%q for i in range(L)]))
        for w in words:
            for h in range(1,L):
                a[h-1]+=sum(w[i]==w[(i+h)%L] for i in range(L))
        need(all(c*(L-1)==len(words)*num for c in a),"balanced permutations")
print("Lag identity: q=2..4, lengths 2..8, all balanced permutations")
for L in [50,150,300]:
    w=''.join('0022'*(2*t)+'02'*(2*t) for t in range(1,L+1))
    print("two-symbol control, stages",L,"matching proportions",*[F(sum(i==j for i,j in zip(w,w[h:])),len(w)-h) for h in range(1,5)])

def pack(values,dist,mod):
    # Exact maximum circle packing by choosing each possible first point.
    a=sorted(set(values))
    best=0
    for i,x in enumerate(a):
        c=1
        j=i
        while True:
            j=bisect_left(a,a[j]+dist,j+1)
            if j==len(a) or mod+x-a[j]<dist:
                break
            c+=1
        best=max(best,c)
    return best

P,Q=[1,3],[1,1]
for k in range(1,97):
    for row in (P,Q):
        row.append((4*k+2)*row[-1]+row[-2])
den=factorial(1200)
num=sum(den//factorial(j) for j in range(1201))
def trit(mul,j):
    t=mul*3**j
    need(t*num//den==t*(num+1)//den,"ambiguous Taylor floor")
    return t*num//den%3

for s in (1,2):
    for k in range(2,97):
        q=Q[k]
        a=((-1)**(k+1)*pow(Q[k-1],-1,q))%q
        need(P[k]==2*a+q,"inverse lift")
        need(P[k]*Q[k-1]-P[k-1]*q==2*(-1)**(k+1),"orientation")
        # Test the actual last half of each cut at fixed padding 7.
        h=7
        m=0
        while 2*s*3**(m+h+1)<=q*Q[k+1]:
            m+=1
        if m<4:
            continue
        left=m//2
        residues=[(2*s*a*3**i)%q for i in range(left,m)]
        threshold=0
        for r in range(1,9):
            if 2**r>=len(residues):
                break
            step=(q*(3**(h+1)+3**r)+3**(r+h+1)-1)//3**(r+h+1)
            if pack(residues,step,q)>2**r:
                need(set(trit(s,t) for t in range(left+1,m+r))=={0,1,2},"true packing")
                threshold=r
        if k in (12,24,48,72,96):
            print("s,k,left,m,largest tested passing width",s,k,left,m,threshold)

for name,c,A in (("sqrt2",0,2),("phi",-1,1)):
    x=3**8192
    integer=(isqrt((c*c+4*A)*x*x)-c*x)//2
    v=integer%x
    d=[]
    for _ in range(8192):
        v,t=divmod(v,3)
        d.append(t)
    d.reverse()
    need(d[:4]==([1,0,2,0] if c==0 else [1,2,1,2]),"initial digits")
    last=0
    counts=Counter()
    H=0
    for n,t in enumerate(d,1):
        counts[t]+=1
        if n>1:
            last+=t!=d[n-2]
        if n>=4:
            need(last>=3+(n-3).bit_length()-1,"cumulative")
            block=Counter(d[n-4:n])
            H+=sum(k*(k-1)//2 for k in block.values())-2
        if n in (256,1024,4096,8192):
            print(name,n,"changes",last,"H",H,"H+8min",H+8*min(counts.values()))
    for n in range(3,4097):
        need(len(set(d[n:2*n-1]))>1,"truncated window")
print("PASS")
