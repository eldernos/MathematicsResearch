"""Optimize the payment on bad triples that are NOT followed by another alternation."""
from . import proof_graph as flow

VERSION = "filtered/1"
Q = 10**6


def domain(spec):
    if not isinstance(spec,dict) or set(spec)-{"depths","alternating"} or "depths" not in spec or type(spec["depths"]) is not list:
        raise ValueError("expected depths")
    depths = spec["depths"]
    if not 1<=len(depths)<=3 or not all(type(d) is int and 5<=d<=7 for d in depths):
        raise ValueError("one to three depths in 5..7 required")
    a = spec.get("alternating",[7*Q])
    if type(a) is not list or not a or len(a)*len(depths)>32 or any(type(x) is not int or not Q<=x<=7*Q for x in a):
        raise ValueError("invalid alternation rate or domain")
    return [{"depth":d,"alternating":p} for d in sorted(set(depths)) for p in sorted(set(a))]


def evaluate(task):
    try:
        return _evaluate(task)
    except (KeyError,TypeError,ValueError) as exc:
        return dict(status="rejected",reason=str(exc),metrics={},missing=[],witness=None)


def _evaluate(task):
    if set(task)!={"depth","alternating"}:
        raise ValueError("wrong profile")
    d = task["depth"]
    a=task["alternating"]
    domain({"depths":[d],"alternating":[a]})
    flow._check_bounds()
    count, original = flow._graph(d,3,18)
    edges = []
    for i, (u,v,cost,bad) in enumerate(original):
        alt = int(i//(3**(d-4)) in (20,60))  # 0202, 2020
        edges.append((u,v,cost-a*alt,bad-alt))
    h,cycle = flow._solve(count,edges,0)
    if h is None:
        return dict(status="inconclusive",reason="rounded cycle after fixed alternation charge",
                    witness=None,metrics=cycle,missing=["refine these cells"])
    low,high = 0,14*Q+1
    while high-low>1:
        mid=(low+high)//2
        trial,negative = flow._solve(count,edges,mid)
        if trial is None:
            high=mid
        else:
            low,h=mid,trial
    span=max(h)-min(h)
    return dict(status="certified",reason="lower envelope verified at chosen precision",
                metrics={"coefficient":min(low,2*a),"regular":low,"alternating":a,"span":span,"edges":len(edges)},
                missing=["use interval carry transfer before taking square-root limit",
                         "upper bound on the initialized orbit"],
                witness={"regular":low,"potential":h,"span":span})
