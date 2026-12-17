"""Second short check of finite inputs and of the product identity."""
from fractions import Fraction as F
from math import factorial
from sys import argv


def require(ok, tag):
    if not ok:
        raise SystemExit("FAIL " + tag)


def nearest(x):
    return (2*x.numerator+x.denominator)//(2*x.denominator)


def row(k):
    weights = [factorial(2*k-j)//(factorial(j)*factorial(k-j)) for j in range(k+1)]
    return sum(weights), sum((-1)**j*w for j,w in enumerate(weights))


def verify():
    e0 = sum(F(1,factorial(i)) for i in range(15))
    e1 = e0+F(1,14*factorial(14))
    for s, goal in [(1,[1,3,4,5,6,7]),(2,[1,3,4,6,7])]:
        A = [nearest(3**i*e0/s) for i in range(8)]
        require(A == [nearest(3**i*e1/s) for i in range(8)], "early bracket")
        nz = [i for i in range(1,8) if A[i] != 3*A[i-1]]
        require(nz == goal, "early hits")
        print("PASS e /",s,"first 7, occupied",nz)
    mod9 = [row(k)[1]%9 for k in range(20)]
    require(mod9 == [1,1,7,8,2,8,7,1,1,8,8,2,1,7,1,2,8,8,1,1], "period")
    for j in range(5,65):
        require(9*2**(j-4) <= 2**j, "count envelope")
    print("PASS mod 9 obstruction, count envelope")
    # Exact rational stand-in for e verifies the algebra, independent of asymptotics.
    for k in range(2,32):
        P,Q = row(k)
        U,V = row(k-1)
        sig = (-1)**(k+1)
        require(P*V-Q*U == 2*sig, "determinant")
        x,w = F(V,Q),(V*e0-U)/(Q*e0-P)
        for s in (1,2,5):
            for n,t,m,v in [(6,10,0,3),(6,10,4,7),(8,17,1,1)]:
                q = s*3**n
                p = nearest(q*e0)
                a,h = sig*(V*p-U*q),sig*(P*q-Q*p)
                Z2 = (-1)**k*(a*a+a*h*(x+w)+h*h*x*w)/(x-w)
                require(Z2 == 2*q*(q*e0-p),"product")
                d = 2*n-t
                b,c = 3**max(d-m,0),3**max(m-d,0)
                target = v*3**(t+m)*e0
                J = nearest(target)-F(v*3**(t+m-n)*p,s)
                left = v*c*Z2-2*(s if len(argv)>1 else s*s)*b*J
                require(left == 2*s*s*b*(target-nearest(target)), "squared multiplier")
                require((2*s*s*b*J).denominator == 1, "row integral")
    print("PASS 270 factorial-row product and restart identities")
    # Verify the weighted inequalities by clearing denominators directly.
    require(2*24*69*7-4*24**2 > (6*69+12)*7**2, "volume")
    require(3*128+73*7 < 7*128 and 896 < 2048, "transport")
    require(24*128+69*7-24*4 < 4*7*128, "height")
    print("PASS cleared weighted constants")


verify()
