"""Rational bounds for the sqrt(2) support estimate."""
from fractions import Fraction as F
def need(x):
    if not x:
        raise ArithmeticError
def root(n):
    lo,hi=0,n*10**12
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**3 < n*10**36:
            lo=mid
        else:
            hi=mid
    a,b=F(lo,10**12),F(hi,10**12)
    need(a**3<n<b**3)
    return a,b
x,y,z = map(root,(4,16,25))
cl,ch=F(1325429,10**6),F(1325430,10**6)
al=F(62996,10**5)
need(cl<(z[0]+y[0])/(y[1]+x[1]) and (z[1]+y[1])/(y[0]+x[0])<ch)
need(cl**3>F(9,4) and al**3<F(1,4))
need(cl-F(63,100)>F(69,100) and F(63,100)**3>F(1,4))
need((F(2,3))**3*F(3,4)<F(63,100)**3)
r=F(16,25)
a=(cl-1)*al
ah=F(62997,10**5)
need(ah**3>F(1,4))
Ahi=(ch-1)*ah
need(cl-2*r*r*Ahi>F(69,100))
slope=ch-2*r*r*a
need(slope>F(69,100))
for num in (1981286,1986200):
    ell=F(num,10**6)
    m=(F(2,3)-4/ell**3)/al
    need(0<m<1)
    upper=ell**3*(slope*m+a*(r**4-8*r**5/15)-F(23,100)*m**3)
    need(2*r*r*m>r**4-8*r**5/15)
    coarse=ell**3*(slope*m+Ahi*(r**4-8*r**5/15)-F(23,100)*m**3)
    need(upper<=coarse<F(12,5))
    print("L",ell,"m upper",m,"12/5 minus upper",F(12,5)-upper)
print("PASS")
