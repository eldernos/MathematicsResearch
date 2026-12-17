"""Check the two coefficients by substitution. No arithmetic search imports."""
from math import gcd

VERSION = "split-check/2"


def _need(ok, msg):
    if not ok:
        raise ValueError(msg)


def integer(value, limit=10**9):
    _need(type(value) is int and abs(value) <= limit, "invalid integer")
    return value


def verify(task, witness):
    _need(type(task) is dict and set(task)=={"base","left","right","frequency","claim"},
          "unexpected split parameter")
    b,c,d,h = (integer(task[k]) for k in ("base","left","right","frequency"))
    claim = task["claim"]
    _need(b>=2 and h!=0 and claim in ("reduce","conditional_off_line","rational_offset_control","reflection_control"),
          "unlicensed claim, frequency or base")
    _need(type(witness) is dict, "bad witness")
    if claim=="conditional_off_line":
        _need(b%3==0 and c!=d, "unavailable base or original mode survives")
    if claim=="reflection_control":
        _need(c==d and d!=0 and set(witness)=={"kind","frequency","phase"} and
              witness["kind"]=="reflection" and integer(witness["phase"])==0 and
              integer(witness["frequency"],10**18)==h*d, "wrong reflection")
        scope="V=-U modulo one. All nonzero diagonal Fourier characters are one at every cut."
    elif claim=="rational_offset_control":
        _need(c==d and d!=0 and set(witness)=={"kind","denominator","frequency"}
              and witness["kind"]=="fixed", "bad fixed-point control")
        den=integer(witness["denominator"])
        k=integer(witness["frequency"],10**18)
        _need(den==b-1 and k==h*d and (b*k-k)%den==0,"nonconstant counterexample")
        scope="Constant nonzero character of X=1/(b-1) at every cut. Normal marginals use rational translation."
    elif c==d:
        _need(set(witness)=={"kind","frequency"} and
              witness["kind"]==("constant" if d==0 else "diagonal"), "wrong diagonal")
        _need(integer(witness["frequency"],10**18)==h*c, "changed original character")
        scope="Identity at each cut. No normality deduction for X."
    else:
        _need(set(witness)=={"kind","ratio","signed_frequency"} and witness["kind"]=="off",
              "wrong split form")
        pair=witness["ratio"]
        _need(type(pair) is list and len(pair)==2, "missing rational")
        u,v=(integer(x,2*10**9) for x in pair)
        k=integer(witness["signed_frequency"],2*10**18)
        _need(v>0 and gcd(u,v)==1 and k!=0, "noncanonical rational or zero mode")
        # Expand k*(u/v*(U+V)-U) directly in the independent symbols U and V.
        _need(k*(u-v)==h*c*v and k*u==h*d*v,"wrong signed frequency or coefficients")
        scope=("Conditional on the same selection for the specified list of rational multiples of X."
               if claim=="conditional_off_line" else "Algebraic reduction only.")
    return dict(status="verified", kind=witness["kind"], base=b, scope=scope,
                deletion_coefficient=h*(c-d), original_coefficient=h*d)
