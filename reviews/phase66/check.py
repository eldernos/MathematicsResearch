"""Phase 66. Exact finite sanity checks. No asymptotic inference."""
from math import factorial
from bisect import bisect_right
from itertools import product

def need(x, why):
    if not x:
        raise ValueError(why)

P = F = 1
for j in range(1,1201):
    P,F = j*P+1,j*F
need(F == factorial(1200), "factorial")
need(P == sum(F//factorial(j) for j in range(1201)), "independent Taylor sum")
def floor_e(m):
    a = m*P//F
    need(a == m*(P+1)//F, ("floor",m))
    return a

def digits(b,n):
    v = floor_e(b**n) % b**n
    return tuple(v//b**i % b for i in reversed(range(n)))
w = digits(2,7)
need(w == (1,0,1,1,0,1,1) and w[:4]==w[3:7],"binary")
w = digits(10,2001)
need(w[1:5]==w[5:9] and w[5]!=w[9], "decimal L=4")
need(32*10004<2**19 and len({w[i:i+1000] for i in range(19,1001)})==982,"window")
print("A binary 1011011, decimal (1,5,4), 982 distinct decimal blocks, starts 20..1001")
marks = [4**m//3**m for m in range(4,51)]
count = 0
for n in range(80,513):
    seen = set()
    for i in range(5*n//4+1):
        t = bisect_right(marks,i+n)
        pair = tuple(a-i for a in marks[t-2:t])
        need(len(pair)==2 and 1<=pair[0]<pair[1]<=n and pair not in seen, (n,i))
        seen.add(pair)
        count += 1
need(count==160481,"B count")
print("B lengths 80..512, distinct last pairs per length",count)
Q,E=[1,1],[1,3]
for k in range(1,130):
    for row in (Q,E):
        row.append((4*k+2)*row[-1]+row[-2])
def middle(q,a):
    return q<3*a<2*q
need([middle(9,a) for a in range(3,7)]==[False,True,True,False],"strict thirds")
def window(k,x):
    return Q[k]<=x<Q[k+1]
tot=hits=0
for s in (1,2):
    eligible=found=duplicates=below=above=0
    cuts=set()
    for k in range(2,129):
        q,r=Q[k:k+2]
        need(q%2 and q%3 and E[k+1]*q-E[k]*r==2*(-1)**k,k)
        need(window(k,q) and not window(k,r) and not window(k,q-1),"range")
        need(max(abs(q*v-E[k]*F) for v in (P,P+1))*r<2*F,"error")
        i=0
        while 6*s*3**i<q:
            i+=1
        if i:
            below+=1
            need(6*s*3**(i-1)<q,"lower edge")
        while window(k,6*s*3**i):
            need(i not in cuts,"duplicate range")
            cuts.add(i)
            z=s*3**i
            a=z*E[k]%q
            need((a*r-2*(-1)**(k+1)*z)%q==0,"orientation")
            ref=floor_e(3*z)%3==1
            need(middle(q,a)==ref and middle(r,z*E[k+1]%r)==ref,"two representations")
            eligible+=1
            found+=ref
            duplicates+=1
            i+=1
        need(6*s*3**i>=r and 6*s*3**(i-1)<r,"upper edge")
        above+=1
    need(cuts==set(range(min(cuts),max(cuts)+1)),"partition")
    tot+=eligible
    hits+=found
    print("C s, first/last cut, eligible, hits, duplicated valid tests, lower/upper neighbours",s,min(cuts),max(cuts),eligible,found,duplicates,below,above)
need((tot,hits)==(1228,427),"C totals")
print("C total",tot,hits)
for p in (7,11,13):
    print("nonunit",p,"first vanishing index",next(i for i,q in enumerate(Q) if q%p==0))
need(19*14==38*7 and Q[2]==7 and E[2]==19,"coincidence")
need(all(2*floor_e(q*2)+2>=4*p and 2*floor_e(q*2)<=4*p for q,p in ((7,19),(14,38))),"nearest")
print("coincident nearest fractions 19/7, 38/14")
# Independent exhaustive check of the common-overlap transfer. Indices are zero based.
tested=0
for w in product((0,1),repeat=12):
    rows=[]
    for j in range(1,len(w)):
        for i in range(j):
            L=0
            while j+L<len(w) and w[i+L]==w[j+L]:
                L+=1
            if L:
                rows.append((j,j-i,L))
    for a,(j,p,n) in enumerate(rows):
        for J,q,N in rows[a+1:]:
            M=min(n+j-J,N)
            if M>0 and (p==q or M>=max(p,q)):
                need(j+n>=J+N,"extension")
                tested+=1
print("all binary words length 12, applicable overlap pairs",tested)
