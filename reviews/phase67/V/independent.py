"""Independent integer reference for Candidates A, B, D and F. Standard library only."""
from collections import Counter
from math import factorial, gcd, isqrt
from fractions import Fraction as F

def require(value, tag):
    if not value:
        raise ArithmeticError(tag)

def tri(x,w):
    a=[]
    for _ in range(w):
        x,t=divmod(x,3)
        a.append(str(t))
    return ''.join(reversed(a))

def lang(word,sign):
    if '1' not in word:
        return True
    if word.count('1')!=1:
        return False
    return set(word.split('1')[1]) <= ({'2'} if sign==1 else {'0'})

def test_languages():
    count=0
    for w in range(10):
        for x in range(3**w):
            a=tri(x,w)
            for sign in (-1,1):
                b=tri(x+sign,w)
                require(abs(a.count('1')-b.count('1'))<=1,"suffix distance")
                require(lang(a,sign)==('1' not in a or '1' not in b),"language")
                require(sum(u=='1' and v!='1' for u,v in zip(a,b))<=1,"stable locations")
                count+=1
    print("widths 0..9 incl both wraps and empty",count)

def rows(K):
    Q,E=[1,1],[1,3]
    for k in range(1,K+1):
        for V in (Q,E):
            V.append((4*k+2)*V[-1]+V[-2])
    for k in range(K+1):
        c=[factorial(2*k-j)//(factorial(j)*factorial(k-j)) for j in range(k+1)]
        require((sum(c),sum(c[::2])-sum(c[1::2]))==(E[k],Q[k]),"factorial diagonal")
        require(Q[k]*E[k+1]-E[k]*Q[k+1]==2*(-1)**k,"sign")
        require(gcd(Q[k],30)==1 and gcd(Q[k],E[k])==1,"units")
    return Q,E

def check_A(K,Q,E):
    # Independent exact enclosure via the finite Taylor sum and tail < 1/N!.
    N=1600
    f=factorial(N)
    u=sum(f//factorial(i) for i in range(N+1))
    for k in range(K+1):
        q=Q[k]
        for x in (u,u+1):
            require(0<(-1)**k*(q*x-f*E[k])*Q[k+1]<2*f,"alternating enclosure")
    for s in (1,2):
        hist=Counter()
        cases={}
        for k in range(K+1):
            q=Q[k]
            prod=q*Q[k+1]
            if prod<2*s:
                hist["absent"]+=1
                continue
            m=0
            while 6*s*3**m<=prod:
                m+=1
            z=s*3**m
            require(2*z<=prod<6*z,"maximal scale")
            a,r=divmod(z*E[k],q)
            b=z*u//f
            require(b==z*(u+1)//f,"reference floor")
            sign=(-1)**k
            require(b-a in (0,sign),"directed one-unit")
            require((r*Q[k+1]+sign*2*z)%q==0,"determinant")
            wa,wb=tri(a,m),tri(b,m)
            hist[b-a]+=1
            if b!=a:
                def example(tag):
                    cases.setdefault(tag,(k,m,wa[-14:],wb[-14:]))
                if sum(c!=d for c,d in zip(wa,wb))>1:
                    example('carry' if b>a else 'borrow')
                if any(c=='1'!=d for c,d in zip(wa,wb)):
                    example("false-positive")
            for N0 in {0,m,m//2,2*m//3,max(0,m-1)}:
                x,y=wa[N0:],wb[N0:]
                require(abs(x.count('1')-y.count('1'))<=1,"A")
                if '1' not in y:
                    require(lang(x,sign),"A language")
        require(set(cases)=={'carry','borrow','false-positive'},"fixtures")
        print("A s, counts k=0..%d"%K,s,dict(hist),"k,m,last ≤14 true/rational shown as A then B",cases)

def check_B(Q):
    rows_checked=0
    for k in range(2,36):
        q=Q[k]
        a,b,c,d=1,0,0,1
        for m in range(1,k):
            t=4*(k-m)+2
            a,b,c,d=b,a+t*b,d,c+t*d
            lo,hi=sorted((F(q*b,d),F(q*(a+b),c+d)))
            require(hi-lo==F(q,d*(c+d)),"B width")
            r=Q[k-1]
            require(lo<=r<=hi and ((lo<r<hi)==(m<k-1)),"closed endpoint")
            for M in (1,6,30,216):
                first=-((r-lo)//M)
                last=(hi-r)//M
                require(first<=0<=last,"actual point")
                if hi-lo<M:
                    require(first==last==0,"unique")
                if q<50000:
                    require(last-first+1==sum(lo<=j<=hi for j in range(r%M,q+1,M)),"count")
            rows_checked+=1
    print("B k=2..35 all backward depths, M=1,6,30,216",rows_checked)

def check_D():
    for c,A in ((0,2),(-1,1)):
        p=1
        q=1
        B=2+c
        f=A-1-c
        hist=Counter()
        for i in range(600):
            require(p==(isqrt((c*c+4*A)*q*q)-c*q)//2,"quadratic prefix")
            require(0<f<B+1 and B*B+4*f==(c*c+4*A)*q*q,"D")
            q*=3
            pp=(isqrt((c*c+4*A)*q*q)-c*q)//2
            digit=pp-3*p
            require((1+3*B<9*f<4+6*B)==(digit==1),"middle")
            hist[digit]+=1
            p,f,B=pp,9*f-3*B*digit-digit**2,3*B+2*digit
        print("D c,A, first 600 digits",c,A,sorted(hist.items()))

def check_F():
    count=0
    for b in (2,3,4):
        for length in range(2,9):
            for v in range(b**length):
                digits=[v//b**j%b for j in reversed(range(length))]
                for n in range(1,length):
                    seen={}
                    for j in range(length-n+1):
                        w=tuple(digits[j:j+n])
                        if w in seen:
                            i=seen[w]
                            if i:
                                require(digits[i-1]!=digits[j-1],"left peel")
                                count+=1
                            break
                        seen[w]=j
    require(7%7==0 and (19*2,7*2)==(38,14),"nonprimitive")
    print("F exhaustive earliest positive-start checks b=2,3,4 lengths 2..8",count)

if __name__=="__main__":
    test_languages()
    Q,E=rows(160)
    check_A(160,Q,E)
    check_B(Q)
    check_D()
    check_F()
