from fractions import Fraction as F
from math import comb, factorial, lcm


def require(v):
    if not v:
        raise ValueError('failed arithmetic control')


def mul(p, q):
    result = {}
    for i, a in p.items():
        for j, b in q.items():
            result[i+j] = result.get(i+j, 0) + a*b
    return result


def real(a, n):
    y = {0:a+1, 1:-1, -1:-a}
    poly = {0:1}
    if a == 3:
        z = y.copy()
        for i, b in mul(y, y).items():
            z[i] = z.get(i, 0)-2*b
        y = z
    for _ in range(n):
        poly = mul(poly, y)
    scale = lcm(*range(1, max(poly)+1))
    value = sum(F(b*scale, i)*(F(a)**i-1) for i, b in poly.items() if i)
    require(value.denominator == 1 and all(b % a**(-i) == 0 for i, b in poly.items() if i < 0))
    require(abs(poly[0])*scale < (32 if a == 2 else 2048)**n)


def zeta(n):
    scale = lcm(*range(1,n+1))**2
    for i in range(n+1):
        for j in range(n+1):
            if i == j:
                c = -sum(F(1,k*k) for k in range(1,i+1))
            else:
                c = sum(F(1,k*abs(j-i)) for k in range(min(i,j)+1,max(i,j)+1))
            require((scale*c).denominator == 1)
    require(sum(comb(n,i)*comb(n+i,i) for i in range(n+1)) <= 8**n)


def count(a,c,k,N):
    s = 40+k
    j = 0
    while a*s+c <= N:
        s = a*s+c+k
        j += 1
    return j


def main():
    u = F(207766,100000)
    upper = sum(u**k/factorial(k) for k in range(21))+u**21/factorial(21)/(1-u/22)
    require(upper < F(799,100))
    require(F(799,800)**800 < F(1,2) and F(4,5)**4 < F(1,2))
    require(F(62,100)**2*39/161 < F(1,10))
    require(F(27,50)*(2*F(27,50)-1)<F(1,8))
    require(F(3,5)*(2*F(3,5)-1) < F(1,8) < F(2,3)*(2*F(2,3)-1))
    require(F(1,2)-1 != int(F(1,2)-1))  # missing endpoint factor
    for n in range(1,13):
        real(2,n)
        real(3,2*n)
        zeta(n)
    print("12 rows per integral; strict exponential margins and negative controls")
    for name,a,c in [('ln2',20,65),('ln3',13600,40805),('pi',96,246),
                     ('atan',12000,36006),('e',2,1),('quadratic',2,2)]:
        for k in [2,3,13,64]:
            end = 40
            for j in range(1,9):
                start = end+k
                end = a*start+c
                require(count(a,c,k,end-1) == j-1 and count(a,c,k,end) == j)
                require((a-1)*start+c+k == a**(j-1)*((a-1)*(40+k)+c+k))
        first = 42*a+c
        require(F(first-40,32) >= 1)
        print(name, "first full window K=2 ends",first)


if __name__ == '__main__':
    main()
