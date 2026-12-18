"""Finite rational Bellman certificates, no external libraries.
Each certificate checks the maximizing policy against every digit.
"""
from fractions import Fraction as Q


def need(ok):
    if not ok:
        raise ValueError("failed exact verification")


def policy(table):
    # Each edge describes reward plus 1/10 of a successor value.
    def solve(choice):
        values = {None: Q(0)}
        for z in table:
            path = []
            while z not in values and z not in path:
                path.append(z)
                z = table[z][choice[z]][1]
            if z not in values:
                cycle = path[path.index(z):]
                v = sum(table[t][choice[t]][0] * Q(1,10)**i for i,t in enumerate(cycle))
                values[z] = v / (1-Q(1,10)**len(cycle))
            for t in reversed(path):
                gain, nxt = table[t][choice[t]]
                values[t] = gain + values[nxt]/10
        return values
    choose = {z:0 for z in table}
    for step in range(200):
        vals = solve(choose)
        better = {}
        for z,options in table.items():
            rewards = [a+vals[y]/10 for a,y in options]
            best = max(rewards)
            need(best>=vals[z])
            if best>vals[z]:
                better[z] = rewards.index(best)
        if not better:
            for z,options in table.items():
                need(vals[z] == max(a+vals[t]/10 for a,t in options))
            return vals,choose
        choose.update(better)
    raise ValueError("policy did not stabilize")


def expansion(start, table, choice):
    path, digits = [], ""
    while start is not None and start not in path:
        path.append(start)
        d = choice[start]
        digits += str(9 if isinstance(start,tuple) and start[0]>=100 else d)
        start = table[start][d][1]
    if start is None:
        return digits+" boundary"
    n = path.index(start)
    return digits[:n]+"("+digits[n:]+")"


def decade(sign):
    # state (s,t): maximize sign*a(x)+s*x/9+t*H(x)/2, t in {0,5 sign}.
    # H(x)=(10x-1)_+/9 and a the series of right endpoint terms.
    start = (-9*sign,2*sign)
    table = {}
    todo = [start]
    while todo:
        s,t = z = todo.pop()
        if z in table:
            continue
        opts = []
        for d in range(10):
            if abs(s)>=100 and d!=(9 if s>0 else 0):
                continue
            gain = sign*(Q(sum(u<d for u in (1,3,7,9)),4)-Q(d,10))+Q(s*d,90)+Q(t*max(d-1,0),18)
            nxt = (s-9*sign+(5*t if d else 0), 5*sign if d in (1,3,7,9) else 0)
            a,c = nxt
            if sign==1 and a<=-100 and c==0:
                nxt = None
            elif sign==1 and a>=100 and c==5:
                gain += (Q(a,9)+Q(c,2))/10
                nxt = None
            else:
                need(abs(a)<=500)
                todo.append(nxt)
            opts.append((gain,nxt))
        table[z] = opts
    val,choice = policy(table)
    print("decade sign",sign,"states",len(table),"value",val[start],"path",expansion(start,table,choice))
    return val[start]


def zero(c, show=False):
    # Maximize F(t)-(c+i/10)t, where F(t)=sum 10^-a f_{.1}(10^a t).
    need(0<c<Q(1,10))
    tab = {}
    for i in range(-10,11):
        alpha=c+Q(i,10)
        opts=[]
        for d in range(10):
            if alpha>=Q(9,10) and d!=0:
                continue
            if alpha<=Q(-1,10) and d!=9:
                continue
            j = i-9 if d==0 else i+1
            need(-10<=j<=10)
            gain = Q(0) if d==0 else (1-(alpha+Q(1,10))*d)/10
            opts.append((gain,j))
        tab[i] = opts
    vs,choice=policy(tab)
    # digits of the optimal t starting from state 0
    path,ds=[],[]
    i=0
    while i not in path:
        path.append(i)
        d=9 if len(tab[i])==1 and i<0 else choice[i]
        ds.append(d)
        i=tab[i][choice[i]][1]
    n=path.index(i)
    head=sum(Q(d,10**(j+1)) for j,d in enumerate(ds[:n]))
    cycle=sum(Q(d,10**(j+1)) for j,d in enumerate(ds[n:]))
    t=head+cycle*Q(1,10**n)/(1-Q(1,10**(len(ds)-n)))
    if show:
        print("zero extremal t",t,ds[:n],ds[n:])
    return vs[0]-c,t


def sharp_zero():
    c=Q(9,100)
    for _ in range(30):
        gap,t=zero(c)
        if gap==0:
            need(zero(c,True)[0]==0)
            print("max correction",c,"minimum zero deficit",Q(1,5)-c,float(Q(1,5)-c))
            return
        c+=gap/(1+t)
    raise ValueError("no exact ratio")


if __name__=="__main__":
    a,b=decade(1),decade(-1)
    print("block end discrepancy constant",a+b,float(a+b))
    sharp_zero()
