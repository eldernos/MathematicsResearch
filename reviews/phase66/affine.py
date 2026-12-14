"""Exact polynomial degree audit for the segment of Markov maximizers.
Use the certificate's knot lists and transition matrix at its final endpoint.
Track the coefficient of h-23/100 in every entry, knot and branch image.
"""
from pathlib import Path
import runpy
g=runpy.run_path(str(Path(__file__).with_name("D-certificate.py")))
K,T,w,I,vertex=[g[name] for name in ("K","T","w","I","vertex")]
def need(t):
    if not t:
        raise ValueError("non-affine term")
def slope(i,j):
    return K(({0:1,2:-1}.get(i,0))*({1:1,2:-1}.get(j,0)))/w[i]
def step(i,j,y,dy):
    need((slope(i,j)*dy).sign()==0)
    return sum(slope(i,l) for l in range(j))+T[i][j]*dy+slope(i,j)*y
def deriv(i,s):
    if s in ("","E"):
        return K(0)
    j=int(s[0])
    return step(i,j,vertex(j,s[1:])[1],deriv(j,s[1:]))
n=0
for name in ("lower","upper"):
    for j,row in enumerate(g[name]):
        for s in row:
            dy=deriv(j,s)
            need((dy.sign()!=0)==(name=="lower" and j==0 and s=="2"))
            for i in I:
                step(i,j,vertex(j,s)[1],dy)
                n+=1
need(n==124)
print("PASS affine ordinate checks on",n,"branch images across both walls")
