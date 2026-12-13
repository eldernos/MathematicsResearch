"""Phase 64 Q1. Exact finite checks only. No files or network required."""
from fractions import Fraction
from math import isqrt
from sys import stdout


def check(ok):
    if not ok:
        raise ArithmeticError("Q1 check failed")


def emit(*args):
    stdout.buffer.write((" ".join(map(str, args)) + "\n").encode("ascii"))


def prefix(values):
    result = [0]
    for x in values[1:]:
        result.append(result[-1] + x)
    return result


def potential(t):
    return 2 * (max(t, 2).bit_length() - 2)


def columns(bits):
    # Base 2^24 is larger than every column.
    check(len(bits) < 1 << 24)
    packed = bytearray(3 * len(bits))
    packed[::3] = bytes(bits)
    square = (int.from_bytes(packed, "little") ** 2).to_bytes(2 * len(packed), "little")
    return [int.from_bytes(square[3*i:3*i+3], "little") for i in range(len(bits))]


def windows(bits, r, T, n, lengths, weight, e):
    S, P = prefix(bits), prefix(r)
    deep = [int(T[t] == 0 and not any(bits[t+1:t+3])) for t in range(n+1)]
    G = sum(deep)
    check(G == weight)
    for length in lengths:
        holes = restricted = moment = total = 0
        for t in range(n-length+1):
            z = P[t+length] - P[t]
            total += z
            short = max(0, 2*length-z)
            moment += short**4
            if z == 0:
                holes += 1
                restricted += int(T[t] == 0 and S[t+length] == S[t])
                if length >= e and 2**(length-e) >= max(S[n], 4):
                    check(T[t] == 0 and S[t+length-e] == S[t])
            if short:
                low = sum(v < 2 for v in T[t:t+length])
                diag = S[(t+length)//2] - S[t//2]
                check(short <= 2*low + diag + potential(T[t+length]) - potential(T[t]))
        check(G <= restricted + length*S[n] and restricted <= holes)
        check(holes*(2*length)**4 <= moment)
        if length >= e and 2**(length-e) >= max(S[n], 4):
            check(holes <= G)
        if n >= 1024:
            emit("L Zsum H restricted M4", length, total, holes, restricted, moment)


def union_test(E, S, P, T, rows):
    blocks = []
    for R,k in rows:
        if blocks and R <= blocks[-1][1]:
            blocks[-1][1] = max(blocks[-1][1], R+k)
        else:
            blocks.append([R,R+k])
    length = sum(b-a for a,b in blocks)
    check(2*length >= sum(k for R,k in rows))
    mass = paid = pieces = 0
    for a,b in blocks:
        while a < b:
            B = E[S[a]]
            stop = min(b,B-1)
            h = stop-a
            if h:
                pieces += 1
                cutoff = max(0,B-a-4)
                l = min(h,max(0,(E[S[cutoff]-1] if S[cutoff] else 0)-1))
                check(2*l >= h-8)
                check(all(T[a+j] > 0 for j in range(l)))
                paid += l
                mass += P[a+l]-P[a]-2*S[l]
            a = B
    check(2*paid >= length-9*len(E))
    if all(2*k <= R-E[S[R]-2] for R,k in rows):
        check(3*length >= 2*sum(k for R,k in rows))
    return length,pieces,paid,mass


def root(H, C):
    n = 16384
    m = n+128
    b = 1 << m
    delta = H*H-4*C
    a = (H*b-isqrt(delta*b*b)-1)//2
    bits = [0] + list(map(int, format(a, "0%db" % m)))
    E = [i for i in range(m+1) if bits[i]]
    e = E[0]
    check(e == 5-H and E[-3] > n+2)
    r = columns(bits)
    S, P = prefix(bits), prefix(r)
    T = [-C]
    A = J = 0
    # J is the integer old square tail at the current cut.
    for i in range(1, m+1):
        v = bits[i]
        J = 4*J + (4*A+1)*v - (r[i] << i)
        A = 2*A+v
        D = A*A - (H*A << i) + (C << (2*i))
        check(0 < D < (H << i)-2*A-1)
        T.append(2*T[-1] - r[i]+H*v)
        check(-H < T[i] < S[i] and J-D == T[i] << i)
        check(2-r[i] <= potential(T[i])-potential(T[i-1]) +
              2*int(T[i-1] < 2) + (r[i] % 2))
        if i <= 128:
            check(r[i] == sum(bits[j]*bits[i-j] for j in range(i+1)))
    passes = []
    demand = old = rows = eligible = 0
    for p, R, B in zip(E, E[1:], E[2:]):
        if p > n:
            break
        d = B-R
        # Post-gap demand applies to every occupied R.
        cut = max(0, d-4)
        h = max(0, (E[S[cut]-1] if S[cut] else 0)-1)
        check(h < R and all(T[R+j] > 0 for j in range(h+1) if h))
        check(P[R+h]-P[R] >= 2*h - potential(T[R+h]) -
              (S[(R+h)//2]-S[R//2]) - 2*sum(T[R+j] == 1 for j in range(h)))
        mass = P[R+h]-P[R]-2*S[h]
        check(mass >= 0)
        if h:
            rows += 1
            demand += h
            old += mass
            if R <= 512:
                check(mass == sum(R < i+j <= R+h for i in E[:S[p]] for j in E[:S[p]]))
        if R-p < 3:
            continue
        eligible += 1
        t = R-3
        q = max([p] + [s for s in range(p+1,t+1) if r[s]])
        check([s for s in range(p,t+1) if T[s] == 0] ==
              (list(range(q,t+1)) if T[t] == 0 else []))
        # Independent old square via the prefix and subtracted columns.
        if R <= 512 or T[t] == 0:
            A = a >> (m-p)
            D = A*A - (H*A << p) + (C << (2*p))
            W = sum(1 << (2*p-i-j) for i in E[:S[p]] for j in E[:S[p]] if i+j > q)
            check((W == D) == (T[q] == 0))
            U = sum(1 << (2*p+R-i-j) for i in E[:S[p]] for j in E[:S[p]] if i+j > t)
            check(U == (8*T[t] << (2*p)) + (D << R))
            if T[t] == 0:
                check(2*(R-q-2) <= R-p)
                passes.append((p, R, q, d, U, 1 << (2*p)))
    emit("H S eligible passes(p,R,q,dprime,U_num,U_den)", H, S[n], eligible, passes)
    emit("post rows length old", rows, demand, old)
    check([row[:3] for row in passes] == ([(1,4,1)] if H == 4 else [(3,8,5)]))
    emit("pass union",union_test(E,S,P,T,[(R,R-q-2) for _,R,q,*_ in passes]))
    emit("stress union",union_test(E,S,P,T,[(R,R-p) for p,R in zip(E,E[1:]) if R <= n]))
    for N in list(range(1,65)) + [n]:
        weights = [max(0, min(N,R-3)-q+1) for _,R,q,*_ in passes]
        long = sum(k for k in weights if (100*k)**10 > N)
        check(long == sum(weights))
        if N == n:
            emit("N G G_long", N, sum(weights), long)
        windows(bits,r,T,N,sorted({0,1,min(2,N),min(4,N),min(16,N),
                                     isqrt(isqrt(N))//512}), sum(weights),e)


def cluster():
    # Floor bounds at fourth powers via alternating Machin sums.
    def atan_bounds(x):
        lower = sum(Fraction((-1)**i, (2*i+1)*x**(2*i+1)) for i in range(12))
        return lower, lower + Fraction(1, 25*x**25)

    a,b = atan_bounds(5)
    c,d = atan_bounds(239)
    lo,hi = 16*a-4*d,16*b-4*c
    check(Fraction(25,8) < lo < hi)
    def count(j):
        x = isqrt((8*j**4*lo.denominator)//lo.numerator)
        check(x == isqrt((8*j**4*hi.denominator)//hi.numerator))
        return x

    n = 32**4
    bits = bytearray(n+1)
    for j in range(1,33):
        size = count(j)-count(j-1)
        check(0 < size <= j**4-(j-1)**4)
        bits[j**4-size+1:j**4+1] = bytes([1])*size
    E = [i for i,v in enumerate(bits) if v]
    r = [0]*(n+1)
    for i in E:
        for j in E:
            if i+j > n:
                break
            r[i+j] += 1
    P = prefix(r)
    for length in (1,32):
        holes = moment = 0
        for t in range(n-length+1):
            z = P[t+length]-P[t]
            holes += int(z == 0)
            moment += max(0,2*length-z)**4
        check(holes > n//2)
        emit("cluster N S L H M4",n,len(E),length,holes,moment)
    # Common four-band avoidance, checked independently at sampled starts.
    S = prefix(bits)
    for t in range(0,n-31,4093):
        bands = [0]*4
        for i in E:
            if i > t+32:
                break
            bands[(4*i-1)//n] += S[t+32-i]-S[max(0,t-i)]
        check(sum(bands) == P[t+32]-P[t])
    gaps = [(R,R-p) for p,R in zip(E,E[1:]) if R-p >= 32]
    check(all(bits[R+1] for R,k in gaps))
    emit("cluster long-short count weight",len(gaps),sum(k for R,k in gaps))
    for H,C in ((4,2),(3,1)):
        T = -C
        for i in range(1,65):
            T = 2*T-r[i]+H*bits[i]
            if not -H < T < S[i]:
                emit("cluster wall exit",H,i)
                break
        else:
            raise ArithmeticError("unexpected wall survival")


if __name__ == "__main__":
    check(Fraction(1,32)+Fraction(1,320) < Fraction(1,27))
    check(Fraction(1,41) < Fraction(2,81))
    for m in range(2,24):
        width = 1 << m
        end = weight = 0
        for power in range(m-1,0,-1):
            end += 1 << power
            weight += 1 << (power-1)
            check(end+(1 << (power-1)) <= width)
        check(2*(width+weight) == 3*width-2)
    root(4,2)
    root(3,1)
    cluster()

