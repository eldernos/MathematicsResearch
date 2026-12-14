"""Exact independent check of lifted supports and of their state-machine inputs."""
from fractions import Fraction as F
from math import comb, gcd, isqrt, lcm
from itertools import product
from random import Random
from collections import Counter

counts=Counter()
def need(ok,what):
    if not ok:
        raise ArithmeticError(what)
    counts[what]+=1

def val(n,p):
    if n==0:
        raise ValueError("zero has no finite valuation")
    a=0
    while n%p==0:
        a+=1
        n//=p
    return a

def prefix(D,b,N):
    # Returns floors for x=(1+sqrt(5))/2 or sqrt(2), including position 0.
    return [(isqrt(D*b**(2*n))+(b**n if D==5 else 0))//(2 if D==5 else 1)
            for n in range(N+1)]

def square_carry(y,D,b,k):
    u=[]
    for i in range(len(y)):
        w=sum(y[j]*y[i-j] for j in range(i+1))-(D if i==2*k else 0)
        u.append((b*u[-1] if u else 0)+w)
    return u

def scale(y,b,mod):
    return [(a*pow(b,-i,mod))%mod for i,a in enumerate(y)]

def audit(y,D,b,p,k=0):
    n=len(y)
    need(gcd(b,p)==1 and val(D,p)%2==1,'valuation')
    a=val(D,p)//2
    mod=p**(2*a+2)
    A=scale(y,b,mod)
    V=scale(square_carry(y,D,b,k),b,mod)
    s=sum(t!=0 for t in y)
    u=sum(t!=0 for t in V)
    need(n<p**(a+1)*(2*k+1)+(p+s**(p-1))**(a+1)*u,'shifted')
    C=D*pow(b,-2*k,mod)%mod
    while True:
        cnt=sum(x!=0 for x in A)
        v=sum(x!=0 for x in V)
        h=[]
        t=0
        for j in range(n):
            t=(t+A[j])%p
            h.append(t)
        inc=[h[j]-(h[j-1] if j else 0) for j in range(n)]
        G=[2*x-z for x,z in zip(A,inc)]
        cut=n//p
        need(p*sum(x!=0 for x in h[:cut])<=comb(cnt+p-3,p-2)*v if cnt else not any(h),'Frobenius')
        need(all(not G[j] or A[j] for j in range(n)),'support')
        Vnew=[]
        for j in range(n):
            c=sum(G[i]*h[j-i] for i in range(j+1))
            rem=V[j]-c
            need(rem%(p*p)==(-C if j>=2*k else 0)%(p*p),'lift')
            if mod==p*p and j>=2*k and V[j]==0 and all(not x or x%p for x in A[:j+1]):
                need(sum(G[i]*h[j-i]%p!=0 for i in range(j+1))>=2,'two units')
            Vnew.append(rem//(p*p))
        if mod==p*p:
            break
        mod//=p*p
        A=[((x-z)//p)%mod for x,z in zip(A[:cut],inc)]
        V=[x%mod for x in Vnew[:cut]]
        C//=p*p
        n=cut
        need(sum(x!=0 for x in A)<=cnt,'descent')
        need(p*sum(x!=0 for x in V)<=(p+cnt**(p-1))*v,'cost')
    return u

for D,p,b,mult in [(5,5,3,1),(5,5,3,5),(5,5,3,25),(2,2,3,1),(2,2,3,2),(2,2,3,8),(5,5,2,5)]:
    R=[(isqrt(mult*mult*D*b**(2*j)*4)+1)//2 for j in range(351)]
    y=[R[0]]+[t-b*u for t,u in zip(R[1:],R)]
    audit(y,D*mult**2,b,p)

rng=Random(20261214)
for D,p,b in ((5,5,3),(2,2,3),(5,5,2),(2,2,5)):
    N=140
    floors=prefix(D,b,N)
    digits=[t-b*u for t,u in zip(floors[1:],floors)]
    for size in (1,2,4,6):
        pred=[rng.randrange(b) for _ in range(size)]
        step=[[rng.randrange(size) for _ in range(b)] for i in range(size)]
        # First state cycle test deliberately exercises periods of length four.
        if size==4:
            for i in range(size):
                step[i][pred[i]]=(i+1)%size
        def potential(i):
            seen={}
            z=F(0)
            t=0
            while i not in seen:
                seen[i]=(t,z)
                t+=1
                z+=F(pred[i],b**t)
                i=step[i][pred[i]]
            j,head=seen[i]
            return head+(z-head)/(1-F(1,b**(t-j))),t-j
        v,period=zip(*(potential(i) for i in range(size)))
        M=b**size*lcm(*(b**l-1 for l in period))
        need(M<=b**(2*size) and all((M*z).denominator==1 for z in v),'states')
        H,c=(2,-1) if D==5 else (1,0)
        impulses=[M*(H*(floors[0]+v[0])+c)]
        state=errors=0
        for x in digits:
            dest=step[state][x]
            u=M*H*(x+v[dest]-b*v[state])
            if x==pred[state]:
                need(u==0,'zero error')
            else:
                errors+=1
            impulses.append(u)
            state=dest
        need(sum(u*b**(N-j) for j,u in enumerate(impulses))==
             M*(H*(floors[N]+v[state])+c*b**N),'exact telescoping')
        K=2*size+4
        Y=[0]*(N+1)
        for j,u in enumerate(impulses):
            need(u.denominator==1,'integral')
            t=abs(int(u))
            for h in range(K+1):
                t,d=divmod(t,b)
                if j+K-h<=N:
                    Y[j+K-h]+=d if u>=0 else -d
            need(t==0,'width')
        need(sum(abs(y) for y in Y)<=(K+1)*(b-1)*(errors+1),'cost bound')
        audit(Y,D*M*M,b,p,K)

# Exhaust all ternary four-letter windows and all target symbols.
for v in product(range(3),repeat=4):
    h=sum(v[i]==v[j] for i in range(4) for j in range(i))-2
    for d in range(3):
        need(int(sum(v)!=2*(3-d))<=h+2*v.count(d),'lags')

# Wrong lift: a single residue need not force two products without the unit premise.
need((2*15)*1%25==5 and sum([1,-2,31])-5==25,'nonunit control')
print("PASS",sum(counts.values()),"comparisons")
for label in sorted(counts):
    print(label,counts[label])
