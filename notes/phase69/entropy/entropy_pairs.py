"""Paired entropy intervals from finite residues and a decodable binary code.
Run with python3 -I -B entropy_pairs.py and again with -O. Standard library only.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from exact_entropy import Q, cost, conv, require, log2ratio
sys.path.insert(0, str(Path(__file__).resolve().parents[1] /
                       "lambert/checkers/blind"))
import blind

def as_residues(table, M):
    a = [0]*M
    for z, wt in table.items():
        a[z % M] += wt
    return a

def decode_probabilities(jump, state, m):
    M = 1 << m
    col = as_residues(jump, M)
    v = [Q] + [0]*(M-1)
    for j in range(m):
        w = [0]*M
        for i,x in enumerate(v):
            w[2*i % M] += x
        v = conv(w, col)
    return v, conv(v, as_residues(state, M))

def log_cost_bound(w, err):
    # Pair words with the same low bits. Code the high bit conditionally.
    require(0 < min(w) and sum(w) <= Q, "invalid code masses")
    loss = ceiling = 0
    for a,b in zip(w,w[len(w)//2:]):
        left = log2ratio(a+b,a,True)
        right = log2ratio(a+b,b,True)
        ceiling = max(left,right,ceiling)
        loss += a*left + b*right
    return loss + (Q - sum(w) + err)*ceiling

def estimate(case,k,W,m):
    L,H = {'ordinary':(500,260),'odd':(256,135),'plus':(400,210),
           'squarefree':(24,20),'squarefree_plus':(24,20)}[case]
    u = blind.marks(case,W,729)
    s = blind.column(u,k,L)
    states = range(-H if min(u)<0 else 0,H+1)
    n,err = blind.depth(blind.parity(case,k)[1])
    mat = blind.matrix(s,states)
    v = [Q * int(i == 0) for i in states]
    for _ in range(n):
        v = blind.step(mat,v)
    state = dict(zip(states,v))
    # Short-depth calibration against the independently implemented grid.
    _,check = decode_probabilities(s,state,4)
    reference = blind.grid(s,states,v,4)
    require(sum(max(a,b) for a,b in zip(check,reference))<=Q, "incompatible grids")
    # Reject a false shift of the signed output digit.
    if case == 'plus' and k==1:
        wrong = reference[8:] + reference[:8]
        require(sum(max(a,b) for a,b in zip(check,wrong))>Q,"negative control failed")
    vcells,cells = decode_probabilities(s,state,m)
    low = sum(cost(a,b) for a,b in zip(vcells,vcells[1<<(m-1):]))
    high = log_cost_bound(cells,err)
    require(0 < low < high <= Q*Q,"interval out of range")
    return low, high, n, err, Q-sum(cells)

def main(m):
    require(4<=m<=13 and blind.B==Q, "width or units")
    W = blind.odd_primes(729)
    last = 0
    print("width",m,"scale 10^10: row k lower upper error-floor/10^8 depth tail deficit")
    for case,k in [('squarefree_plus',1),('plus',1),('squarefree',1),
                   ('odd',1),('ordinary',1),('ordinary',2),('ordinary',3)]:
        lo,hi,n,e,f = estimate(case,k,W,m)
        if k==1:
            require(last<lo,"families not separated")
            last=hi
        a,b = 0,50000000
        lower=lo*10**10//(Q*Q)
        while b-a>1:
            t=(a+b)//2
            if cost(t,100000000-t,True)*10**10 < lower*100000000*Q:
                a=t
            else:
                b=t
        print(case,k,lower,-(-hi*10**10//(Q*Q)),a,n,e,f,flush=True)
    print("PASS: five disjoint intervals, four-bit cross-check, negative control")

if __name__=="__main__":
    main(int(sys.argv[1]) if len(sys.argv)>1 else 10)
