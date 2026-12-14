"""Exact finite checks for the window bounds. Python 3.11+, no dependencies."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rejects(test):
    try:
        test()
    except ValueError:
        return
    raise RuntimeError("accepted a deliberately false statement")


def pairs(w):
    return sum(n * (n - 1) // 2 for n in Counter(w).values())


def e(w):
    return pairs(w) - 2


def local(w, d):
    return 13*w[0] + 4*w[1] + w[2] + 3 - d


def good(w, d):
    return d not in w and e(w) == 0


def graph():
    for d in range(3):
        delta = 1 + int(d == 1)
        for w in product(range(3), repeat=4):
            r = sum(w) - 2*(3-d)
            p, q = local(w[:3], d), local(w[1:], d) + 40*w[0]
            require(q - 3*p == r, "raw residual")
            y = q//delta - 3*(p//delta)
            t = w.count(d)
            require(int(not good(w, d)) <= e(w)+2*t, "defect bound")
            require(abs(y) <= min(6, e(w)+3*t), "mass")
            if good(w, d):
                require(y == 0 and p % delta == 0, "good zero")
                require(p//delta % 4 != 0, "good mod four")
                require((p//delta % 2 != 0) == (w[0] == w[2]), "alternation")
        for w in product(range(3), repeat=5):
            g = int(w[0] != w[4]) - e(w[:4]) - e(w[1:])
            require(g <= sum(a for a,b in zip((2,3,3,3,2), w) if b==d), "dual 13")
            require(pairs(w) >= 4-2*w.count(d), "dual 10")
            if d not in w:
                u,v = (sum(z)-2*(3-d) for z in (w[:4],w[1:]))
                require(delta**2*g == -2*u*v <= 0, "signed gap")
        for k in (2,3,4):
            for w in product(range(3), repeat=k):
                require(pairs(w) >= k-2-2*w.count(d), "boundary")
    print("suffix graph: 81 vertices, 243 edges, three targets, all local inequalities pass")


def profile(w):
    n = len(w)
    a = [sum(x==y for x,y in zip(w,w[h:])) for h in range(1,5)]
    h = sum(e(w[i:i+4]) for i in range(n-3))
    return h, n-4-a[3], sum(k*v for k,v in zip((4,3,2,1), a)), a


def examples():
    for w in product(range(3),repeat=8):
        h, D, W, _ = profile(w)
        c = min(w.count(d) for d in range(3))
        require(D-2*h <= 13*c and W>=22-10*c, "eight-trit boundary")
    period = (1,0,2,0,2)
    cycle = period+period[:4]
    cyclic_h = sum(e(cycle[i:i+4]) for i in range(5))
    cyclic_d = sum(cycle[i]!=cycle[i+4] for i in range(5))
    cyclic_w = sum(pairs(cycle[i:i+5]) for i in range(5))
    require((cyclic_h, cyclic_d, cyclic_w)==(-4,5,10), "sharp cyclic components")
    w = period*30
    h,D,W,_ = profile(w)
    require(D-2*h <= 13*w.count(1), "gap 13")
    rejects(lambda: require(D-2*h <= 12*w.count(1), "gap 12"))
    rejects(lambda: require(W >= 4*len(w)-10-9*w.count(1), "weight 9"))
    require(profile((0,2)*10)[2] == 4*20-10, "boundary sharpness")
    w = ()
    for t in range(1,41):
        w += (0,0,2,2)*(2*t)+(0,2)*(2*t)
        h,_,_,a = profile(w)
        n = len(w)
        require((n,h,a[:3]) == (6*t*(t+1),2*t-1,[n//3,n//3-1,n//3+2*t-2]), "mixture")
    edges = [w for w in product((0,2),repeat=5) if w.count(0) in (2,3)]
    require(len(edges)==20 and Counter(w[:4] for w in edges)==Counter(w[1:] for w in edges), "flow")
    require(all(Fraction(sum(w[0]==w[h] for w in edges),20)==Fraction(2,5) for h in range(1,5)), "tie")
    # Two tours from the same starting suffix by splicing at the same vertex.
    def tour(reverse):
        outgoing = {}
        for word in edges:
            outgoing.setdefault(word[:4], []).append(word[1:])
        stack, trail = [(0,0,2,2)], []
        while stack:
            choices = outgoing[stack[-1]]
            if choices:
                stack.append(choices.pop(0 if reverse else -1))
            else:
                trail.append(stack.pop())
        vertices = trail[::-1]
        words = [u+(v[-1],) for u,v in zip(vertices,vertices[1:])]
        require(vertices[0]==vertices[-1] and sorted(words)==edges, "Euler tour")
        return "".join(str(v[-1]) for v in vertices[1:])
    t1,t2 = tour(False),tour(True)
    require(t1!=t2,"distinct tours")
    rejects(lambda: require(t1==t2, "mutated tour"))
    for tour_word in (t1,t2):
        v = [int(x) for x in "0022"+tour_word*6]
        f = [1]
        for digit in v:
            f.append(3*f[-1]+digit)
        B = [(sum(f[j:j+4])+2)//2 for j in range(len(v)-2)]
        Y = B[:1]+[t-3*s for s,t in zip(B,B[1:])]
        L = sum(map(abs,Y))
        Q = sum(abs(v)*sum(map(abs,Y[:len(Y)-i])) for i,v in enumerate(Y))
        for a,b in ((0,2),(1,1)):
            U, carry = [], 0
            for i,z in enumerate(conv(Y,Y,len(Y))):
                carry = 3*carry+z-a*20*Y[i]-(b*400 if i==0 else 0)
                U.append(carry)
            lift(Y,U,a,20,B)
            budget = Q+160*L+18900
            require(2*sum(u!=0 for u in U) <= budget, "toy support")
            require(2*sum(map(abs,U)) > budget, "toy fails true mass budget")
    print("8-trit boundaries: 6561 words; mixture: 40 stages; Euler tours from 0022:",t1,t2)
    print("both tours, both polynomials: formal lifts and support pass, absolute mass fails")


def conv(a,b,n):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(n)]


def lift(Y,U,a,M,n):
    # Exact rationals avoid modular inverse conventions.
    A = [Fraction(y,3**i) for i,y in enumerate(Y)]
    V = [Fraction(u,3**i) for i,u in enumerate(U)]
    def parity(f):
        require(f.denominator % 2 == 1, "nonintegral dyadic lift")
        return f.numerator % 2
    partial, H, C, B = Fraction(0), [], [], []
    for i,x in enumerate(A):
        partial += x
        H.append(parity(partial))
        C.append(H[i]-(H[i-1] if i else 0))
        B.append(2*x-C[i]-(a*M if i==0 else 0))
        require(B[i]==0 or Y[i]!=0, "lift support")
    for i,v in enumerate(V):
        require(parity(v)==H[i//2], "Frobenius one")
    m = len(Y)//2
    q = m//2
    h = sum(H[:m])
    A1 = [(x-y)/2 for x,y in zip(A,C)]
    V1 = [(x-y)/4 for x,y in zip(V,conv(B,H,m))]
    P, J = Fraction(0), []
    for x in A1[:m]:
        P += x
        J.append(parity(P))
    for i,v in enumerate(V1):
        require(parity(v)==J[i//2], "Frobenius two")
        if parity(v) and V[i]==0:
            require(sum(abs(Y[j])*H[i-j] for j in range(i+1))>=2,"two mass units")
    u = sum(v!=0 for v in U)
    L = sum(map(abs,Y))
    require(2*h<=u and 4*sum(J[:q])<=2*u+L*h,"lift costs")
    for j in range(q):
        require((H[j] or J[j]) == (n[j]%4!=0), "two low bits")


def root(a,b,N):
    # x=(a+sqrt(a^2+4b))/2.  All digits follow from one exact integer square root.
    D = a*a+4*b
    p = 3**N
    F = (a*p+isqrt(D*p*p))//2
    require((2*F-a*p)**2 < D*p*p < (2*F+2-a*p)**2,"root bracket")
    f = [F//3**(N-j) for j in range(N+1)]
    w = [f[j]-3*f[j-1] for j in range(1,N+1)]
    h,D4,W,ags = profile(w)
    for d in range(3):
        c = w.count(d)
        delta = 1+int(d==1)
        M = 40//delta
        R = [sum(f[j:j+4])+3-d for j in range(N-2)]
        T = [f[j+4]-f[j] for j in range(N-3)]
        r = [R[j]-3*R[j-1] for j in range(1,len(R))]
        require(T == [2*x+y for x,y in zip(R,r)], "40/80 coupling")
        require([T[j]-3*T[j-1] for j in range(1,len(T))] ==
                [v-u for u,v in zip(w,w[4:])], "lag-four residual")
        require(D4-2*h<=13*c and W>=4*N-10-10*c, "dual bounds")
        B = [x//delta for x in R]
        Y = B[:1]+[v-3*u for u,v in zip(B,B[1:])]
        U, carry = [], 0
        col = conv(Y,Y,len(Y))
        for i,z in enumerate(col):
            carry = 3*carry+z-a*M*Y[i]-(b*M*M if i==0 else 0)
            U.append(carry)
        lift(Y,U,a,M,B)
        rejects(lambda: lift(Y,[U[0]+1]+U[1:],a,M,B))
        for k in range(4,N+1):
            l = k-2
            L = sum(map(abs,Y[:l]))
            bad = sum(not good(w[i:i+4],d) for i in range(k-3))
            H,_,_,_ = profile(w[:k])
            count = w[:k].count(d)
            require(bad <= H+8*count and L<=79+H+12*count, "prefix mass")
            u = sum(v!=0 for v in U[:l])
            cost = sum(abs(Y[j])*sum(map(abs,Y[:l-j])) for j in range(l))
            require(2*u <= cost+160*L+18900, "triangular carry")
            require(2*k<=8*bad+8*u+L*u+10, "cube bound")
            m = l//2
            A2 = sum(x==y for x,y in zip(w[:m],w[2:m+2]))
            require(2*(A2-bad)<=u, "alternating cost")
    print("finite root", (a,b), "N",N,"H",h,"D4",D4,"W",W,"A",ags,"all prefixes pass")


if __name__=="__main__":
    graph()
    examples()
    root(0,2,160)
    root(1,1,160)
    print("PASS including deliberate failures for coefficients 12 and 9, tour equality, and corrupted carries")
