"""Independent exact verification of actual Euler change pairs and threshold waits."""
from bisect import bisect_right
from math import factorial
from collections import Counter

def check(b):
    if not b:
        raise ValueError("failed exact comparison")

# Exact interval [P/F,(P+1)/F] and, independently, the two adjacent Pade rows.
P=F=1
for t in range(1,6201):
    P,F=t*P+1,t*F
check(F==factorial(6200) and F>2**60500)
Q,E=[1,1],[1,3]
while Q[-2] < 2**60500:
    k=len(Q)-1
    for row in Q,E:
        row.append((4*k+2)*row[-1]+row[-2])
    check(E[k+1]*Q[k]-E[k]*Q[k+1]==2*(-1)**k)
def exact(scale):
    lo=P*scale//F
    check(lo==(P+1)*scale//F==E[-1]*scale//Q[-1]==E[-2]*scale//Q[-2])
    return lo

def q(k):
    return Q[k] if k>=0 else -Q[-k-1]
def val(x):
    return (x & -x).bit_length()-1
c=Counter()
for k in range(-300,600):
    for l in range(k+1,600):
        if (k-l)%4==0:
            check(val(q(k)-q(l))==1+val(l-k))
            c['same']+=1
        else:
            c['other']+=1
            c['other fails']+=val(q(k)-q(l))!=1+val(l-k)
print("valuation -300..599",sorted(c.items()))
check(q(0)==q(1) and val(q(35)-7)==14)
# Joint inverse lift. The term product for n has n extra factors of two
# before dividing by n!, from (2n)!/n! times an integer binomial.
def residue(k,h):
    mod=1<<h
    term=1
    s=1
    for j in range(1,min(k+1,2*h+3)):
        term=-(term*(k+1-j)*(k+j))//j
        s+=term
    return ((-1 if k%2 else 1)*s)%mod
for k in range(151):
    check(residue(k,40)==Q[k]%(1<<40))
for rho,r in ((3,7),(0,-7)):
    k=rho
    for h in range(4,65):
        if (residue(k,h)-r)%(1<<h):
            k+=1<<(h-2)
        check((residue(k,h)-r)%(1<<h)==0 and k%4==rho)
        if h in (20,40,64):
            print("class target bits index next",rho,r,h,k,residue(k+1,h))
check({375937624308,320274996778} == {k for k in (375937624308,320274996778) if min(residue(k,40),2**40-residue(k,40))<200})
M=60000
e=exact(1<<M)
def digit(i):
    return (e>>(M-i))&1
def nearest(i):
    return (e>>(M-i))+digit(i+1)
heights=[(x*x).bit_length()-1+(x>1) for x in Q]
for lim in (19500,59500):
    ts=[i for i in range(1,lim) if digit(i)!=digit(i+1)]
    pairs=marked=0
    for u,v,z in zip(ts,ts[1:],ts[2:]):
        if u<8 or z>lim-10:
            continue
        k=bisect_right(heights,z)-1
        if k<2:
            continue
        g,w=v-u,z-v
        c=nearest(v)-(nearest(u)<<g)
        check(abs(c)==1)
        sg=(-1)**k
        a=sg*((E[k+1]<<v)-nearest(v)*Q[k+1])
        b=sg*(nearest(v)*Q[k]-(E[k]<<v))
        check(a*Q[k]+b*Q[k+1]==2<<v and a*E[k]+b*E[k+1]==2*nearest(v))
        check((a+sg*c*Q[k+1])%(1<<g)==(b-sg*c*Q[k])%(1<<g)==0)
        check((b*b<<w)<(9<<v))
        pairs+=1
        marked+=u>=64 and 2*g>=u and 2*w>=v
    print("binary limit, changes, checked pairs, half-marked pairs with u>=64",lim,len(ts),pairs,marked)
for base,N,L,hi in ((2,55000,200,54700),(3,13800,100,13700)):
    # For a single guarded floor A=floor(b^(N+160)(b-1)e),
    # x_n lies strictly between r/mod and (r+1)/mod, with no wrap.
    mod=base**160
    r=exact(mod*base**N*(base-1))
    first=None
    waits=[]
    for n in range(N,-1,-1):
        t=r%mod
        a=(base+1)*t
        b=(base+1)*(t+1)
        if a>=mod and b<=base*mod:
            first=n
        else:
            check(b<=mod or a>=base*mod)
        if L<=n<hi:
            check(first is not None and 2*(2*n-first)>n)
            waits.append((first-n,n))
        mod*=base
    print("base, first, exclusive last, maximum wait and last attaining position",base,L,hi,max(waits))
print("PASS")
