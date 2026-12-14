"""Binary digit of sum d_4(n)2^(-n), using the arithmetic phase law of Ringer D.2."""
from math import comb
from collections import defaultdict
from fractions import Fraction as F

Q = 1 << 88
width=23

def ensure(ok,msg):
    if not ok:
        raise ValueError(msg)

def piece(v,two):
    x=comb(v+3,3)
    r=(x & -x).bit_length()-1
    return x >> r,(r+int(two and not v))%2

def product(P,L,k):
    ensure(P>=100 and L>=1 and k>=1,'parameters')
    T=5000000
    sieve = bytearray([1])*(T+1)
    tail=count=0
    law={(1,0):Q}
    for p in range(2,T+1):
        if not sieve[p]:
            continue
        if p*p<=T:
            sieve[p*p::p]=bytes((T-p*p)//p+1)
        if p>P:
            tail+=Q//(p*p)
            count+=1
            continue
        u=defaultdict(int)
        power=p
        v=0
        while (w:=Q*(p-1)//power):
            u[piece(v,p==2 and k%2==1)]+=w
            power*=p
            v+=1
        z=defaultdict(int)
        for (j,b),y in u.items():
            for (i,a),x in law.items():
                if i*j<=L:
                    z[i*j,a^b]+=x*y
        law={k:h//Q for k,h in z.items() if h>=Q}
    # Lower masses for 0 exceptions and 1 isolated valuation 2 in (P,T].
    high=tail+count+(Q+T-1)//T
    good=tail-(high*high+Q-1)//Q-(high+P-1)//P
    ensure(good>0,'exception mass')
    ans=[[0]*(L+1) for _ in range(2)]
    for (i,a),x in law.items():
        ans[a][i]+=x*(Q-high)//Q
        if 5*i<=L:
            ans[1-a][5*i]+=x*good//Q
    return ans

def pack(v):
    return int.from_bytes(b''.join(a.to_bytes(width,'little') for a in v),'little')

def mul(v,w,count,den):
    ensure(min(v)>=0 and min(w)>=0 and sum(v)<=Q and sum(w)<=2*Q,'packing mass')
    val=(pack(v)*pack(w)) & ((1 << (count*width*8))-1)
    b=val.to_bytes(count*width,'little')
    return [int.from_bytes(b[j:j+width],'little')//den for j in range(0,len(b),width)]

def expneg(x,n):
    term=total=F(1)
    for j in range(1,n+1):
        term*=-x/j
        total+=term
    return total

def column(u,other,k):
    low=F(2*sum(u),k*Q)
    hi=F(2,k)-F(2*sum(other),k*Q)
    ensure(0<low<=hi<=2,'rates')
    acc=[0]*len(u)
    acc[0]=int(Q*expneg(hi,33))
    vec=acc[:]
    for n in range(1,24):
        vec=mul(vec,[2*x for x in u],len(u),k*n*Q)
        acc=[i+j for i,j in zip(vec,acc)]
    ensure(sum(acc)<=Q,'column')
    return acc,(1+expneg(2*low,36))/2

def run(P,L,N,k):
    ensure(N%2==0 and N>=2,'depth')
    ensure([piece(v,False) for v in range(4)]==[(1,0),(1,0),(5,1),(5,0)],'marks')
    ensure(piece(0,True)==(1,1),'two phase')
    u=product(P,L,k)
    c,r=zip(*(column(u[a],u[1-a],k) for a in range(2)))
    print('cutoffs',P,L,N,k,'mass numerators',*[sum(q) for q in u],'denominator',Q,flush=True)
    print('column deficits',*[Q-sum(s) for s in c],flush=True)
    # At i=N-1 and N, the i columns behind the first bit have
    # been processed far-to-near, starting in class 0. The first
    # bit's class is i mod 2, and the cut parity is its opposite.
    v=[Q]+[0]*L
    bounds={}
    for i in range(N+1):
        phase=i%2
        if i>=N-1:
            zero=sum(v[::2])*sum(c[phase][::2])+sum(v[1::2])*sum(c[phase][1::2])
            one=sum(v[::2])*sum(c[phase][1::2])+sum(v[1::2])*sum(c[phase][::2])
            e=3524*Q
            for j in range(i):
                e=-(-(e*r[j%2])//1)
            rlo=2*F(sum(u[phase]),k*Q)
            rhi=F(2,k)-2*F(sum(u[1-phase]),k*Q)
            kmin=expneg(2*rhi,37)
            kmax=expneg(2*rlo,36)
            ev=2*F(sum(v[::2])-e,Q)-1
            od=1-2*F(sum(v[1::2])-e,Q)
            lo=(1+ev*(kmin if ev>0 else kmax))/2
            hi=(1+od*(kmax if od>0 else kmin))/2
            bounds[1-phase]=(max(lo,F(zero-e*Q,Q**2)),min(hi,1-F(one-e*Q,Q**2)))
        if i<N:
            t=mul(v,c[phase],2*L+2,Q)
            v=[a+b for a,b in zip(t[::2],t[1::2])]
            ensure(sum(v)<=Q,'carry')
    bounds['mean']=tuple((a+b)/2 for a,b in zip(bounds[0],bounds[1]))
    for label,(a,b) in bounds.items():
        ensure(0<=a<=b<=1,'order')
        print(label,a*10**10//1,-(-b*10**10//1))
    return bounds

def bit_cost():
    # Bound the product of the expected local binary digit sums.
    c=F(1)
    for p in (2,3,5,7,11,13,17,19,23,29,31):
        x=F(1,p)
        c*=((1-x)*sum(comb(v+3,3).bit_count()*x**v for v in range(16))
            + x**16*(17+x/(1-x)))
    upper=c*F(31,28)
    ensure(upper<F(9,5),'popcount')
    print('E popcount(U) below',-(-upper*10**8//1),'units of 1e-8')

def check():
    # Calibrate the vector operation with direct convolution including zeros.
    u=[Q//4,0,Q//2]; w=[Q//3,Q//5,Q//9]
    ref=[sum(u[i]*w[j] for i in range(3) for j in range(3) if i+j==h)//Q for h in range(6)]
    ensure(mul(u,w,6,Q)==ref,'convolution')
    ensure(mul(u,w,3,Q)==ref[:3],'cap')
    for x in [F(1,4), F(1), F(4)]:
        ensure(0<expneg(x,37)<expneg(x,36)<1,'exp endpoints')
    bit_cost()
    for args in [(5000,16000,44,1),(2500,1350,62,2),(2500,1350,74,3)]:
        print('intervals in units of 1e-10')
        b=run(*args)
        ensure(min(b[j][0] for j in (0,1))>F(1,2),'bias')
        ensure(b[0][1]<b[1][0] or b[1][1]<b[0][0],'distinct')
        if args[-1]==1:
            ensure(b[0][1]<b[1][0],'orientation')
            ensure(b['mean'][0]>F(5024187,10**7) and b['mean'][1]<F(5025188,10**7),'mean')
    # A false phase convention deletes the two-adic source sign.
    try:
        ensure(piece(0,False)==(1,1),'false 2-adic phase')
    except ValueError:
        print('rejected missing two-adic phase sign')
    else:
        raise RuntimeError('negative control survived')
    print('PASS')

if __name__=='__main__':
    check()
