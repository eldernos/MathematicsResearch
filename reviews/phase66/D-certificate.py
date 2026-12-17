"""Exact Phase 66 D certificate. Run with python -I -B D-certificate.py.
The polynomial arithmetic only needs evaluation at the isolated real root.
All proof obligations are explicit checks, retained under -O.
"""
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter

poly = (-5096, -2496, 41985, 59734, 23265)
lo, hi = (Q(n, 10**15) for n in (306303494012352, 306303494012353))
counts = Counter()


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)
    counts[name] += 1


def ev(x):
    return sum(c * x**i for i, c in enumerate(poly))


check(Q(3,10) < lo < hi < Q(307,1000), "isolation")
check(ev(lo) < 0 < ev(hi), "isolation")


class K:
    """Elements of Q[P]/(poly) as coefficient tuples in ascending order."""

    def __init__(self, x):
        if isinstance(x, K):
            self.v = x.v
            return
        t = list(map(Q, x if isinstance(x, (tuple, list)) else [x]))
        for i in range(len(t)-1, 3, -1):
            q = t.pop()/poly[4]
            for j in range(4):
                t[i-4+j] -= q * poly[j]
        self.v = tuple(t + [Q(0)]*(4-len(t)))

    def __add__(self, y):
        return K([a+b for a,b in zip(self.v,K(y).v)])

    __radd__ = __add__

    def __neg__(self):
        return K([-a for a in self.v])

    def __sub__(self, y):
        return self + (-K(y))

    def __rsub__(self, y):
        return K(y) + (-self)

    def __mul__(self, y):
        t = [Q(0)]*7
        y = K(y)
        for i,a in enumerate(self.v):
            for j,b in enumerate(y.v):
                t[i+j] += a*b
        return K(t)

    __rmul__ = __mul__

    def __truediv__(self, y):
        if isinstance(y,K):
            return self * inverse(y.v)
        return self * (Q(1)/y)

    def sign(self):
        if not any(self.v):
            return 0
        lower = sum(t*(lo if t>0 else hi)**j for j,t in enumerate(self.v))
        upper = sum(t*(hi if t>0 else lo)**j for j,t in enumerate(self.v))
        if lower > 0:
            return 1
        if upper < 0:
            return -1
        raise ArithmeticError(("unresolved sign", self.v, lower, upper))


@lru_cache(None)
def inverse(v):
    # Solve for a polynomial inverse and then verify its product directly.
    x = K(v)
    columns = [(x*K([0]*i+[1])).v for i in range(4)]
    rows = [list(r)+[Q(i==0)] for i,r in enumerate(zip(*columns))]
    for i in range(4):
        j = next(j for j in range(i,4) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [z/rows[i][i] for z in rows[i]]
        for j in range(4):
            if j != i:
                rows[j] = [a-rows[j][i]*b for a,b in zip(rows[j], rows[i])]
    y = K([r[4] for r in rows])
    check((x*y-1).sign()==0, "inverse")
    return y


p = K([0,1])
a, c = 1+p, 1-p
u, L = 3*c/8, (2-p)/4
b = 3*a/(16*(a-u))
d = L-b
w = [a,c,a,c]
I = range(4)
for k in (22,23):
    B = [[a/4,K(Q(k,100)),None,u],
         [b,K(Q(19,100)),None,K(0)],
         [p+Q(1,4),K(Q(38-k,100)),None,u],
         [d,c-Q(57,100),None,c/4]]
    for i in I:
        B[i][2] = w[i] - B[i][0] - B[i][1] - B[i][3]
    T = [[x/w[i] for x in B[i]] for i in I]
    for i in I:
        check((sum(T[i])-1).sign()==0, "row sum")
        check((sum(w[j]*T[j][i] for j in I)-w[i]).sign()==0, "stationarity")
        for j in I:
            check(T[i][j].sign()==int((i,j)!=(1,3)), "entry")
            check((1-2*T[i][j]).sign()>0, "atom bound")
    check((b*(1-u/a)-Q(3,16)).sign()==0, "contact")
    check((d*(1-u/a)*(1+u*d/(a*c))-c+Q(205,384)).sign()==0, "contact")

    # The cache below is fresh at each endpoint.
    # A word denotes the left boundary .word in base 4. E denotes 1.
    # Each list gives the successive upper or lower vertices from left to right.
    upper = [['','3','303','30303','E'],['','03','121','21','3','E'],
             ['','03','0303','030303','1','E'],['','03','0303','E']]
    lower = [['','2','E'],['','E'],['','E'],['','2','E']]


    def branch(i,j,point):
        x,y = point
        return ((x+j)/4, sum(T[i][:j])+T[i][j]*y)


    @lru_cache(None)
    def vertex(i,s):
        if s in ('','E'):
            return Q(s=='E'), K(int(s=='E'))
        j = int(s[0])
        return branch(i,j,vertex(j,s[1:]))


    def slack(edge,point,sgn):
        (x1,y1),(x2,y2) = edge
        x,y = point
        return sgn*((y2-y1)*(x-x1) - (y-y1)*(x2-x1))


    for name, knots, sgn in [('upper',upper,1), ('lower',lower,-1)]:
        for i in I:
            wall = [vertex(i,s) for s in knots[i]]
            check(knots[i][0]=='' and knots[i][-1]=='E', "endpoints")
            for x,y in wall:
                err = w[i]*y-x
                check((err+(p if i%2 else 0)).sign()>=0, "strip")
                check(((0 if i%2 else p)-err).sign()>=0, "strip")
            for edge in zip(wall,wall[1:]):
                check(edge[0][0]<edge[1][0], "ordered")
                for point in wall:
                    check(slack(edge,point,sgn).sign()>=0, "support")
                for j in I:
                    for s in knots[j]:
                        image = branch(i,j,vertex(j,s))
                        test = slack(edge,image,sgn).sign()
                        check(test>=0, name+(" tight" if test==0 else " strict"))

    check(counts['upper tight']+counts['upper strict']==357*(k-21), "coverage")
    check(counts['lower tight']+counts['lower strict']==60*(k-21), "coverage")
print("B01 endpoints 22/100, 23/100")
print("P ascending",poly)
print("unique positive root in",lo,hi)
for key,n in sorted(counts.items()):
    print(key,n)
print("PASS",sum(counts.values()),"exact checks")
