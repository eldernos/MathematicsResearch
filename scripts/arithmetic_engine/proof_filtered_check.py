"""Direct algebraic check for the two-price graph. No optimization dependency."""
from . import proof_graph_check as algebra

VERSION = "filtered-check/1"
UNIT = 1000000


def verify(task,witness):
    if not isinstance(task,dict) or task.keys()!={"depth","alternating"}:
        raise ValueError("filtered task fields")
    depth, other = task["depth"],task["alternating"]
    if type(depth) is not int or not 5<=depth<=7 or type(other) is not int or not UNIT<=other<=7*UNIT:
        raise ValueError("invalid depth or four-letter price")
    if not isinstance(witness,dict) or witness.keys()!={"regular","potential","span"}:
        raise ValueError("filtered proof fields")
    h,p = witness["potential"],witness["regular"]
    if type(p) is not int or not 0<=p<=14*UNIT:
        raise ValueError("price outside range")
    if (not isinstance(h,list) or len(h)!=3**(depth-1)
            or any(type(v) is not int or abs(v)>10**10 for v in h)
            or type(witness["span"]) is not int or max(h)-min(h)!=witness["span"]):
        raise ValueError("invalid graph potential")
    table=algebra._CosTable(algebra.BITS)
    base=algebra.base_polynomial()
    for k in range(3**depth):
        word=algebra._digits(k,depth)
        bad=tuple(word[:3]) not in algebra.GOOD_TRIPLES
        alt=tuple(word[:4]) in ((0,2,0,2),(2,0,2,0))
        # Reconstruct the unpriced cost, including the alternating-triple correction.
        poly=list(algebra.edge_polynomial(word,3,18,0,0,base))
        poly=[v*(UNIT//10) for v in poly]
        poly[0]-= (other if alt else p*bad) + h[k%len(h)]-h[k//3]
        if not algebra.nonnegative_on(poly,*table.cell(k,depth))[0]:
            raise ValueError("failed filtered edge %d"%k)
    # Extra starts can only pay more. Each regular bad triple pays at least
    # c, and an alternating four-letter word pays at least c/2.
    return dict(status="verified",prefix=3,slope=18,edges=3**depth,unit=UNIT,regular=p,alternating=other,
                coefficient=min(p,2*other),endpoint=156*UNIT+witness["span"],
                statement="For all real x and N>=0: UNIT*(Phi+225C) >= coefficient*(D-A/2)-endpoint, "
                          "A counts 0202 or 2020 entirely in the N-trit prefix.",
                missing=["monic quadratic interval argument for D-A/2", "initialized upper estimate"])


def _audit_exact_source():
    import ast
    from pathlib import Path
    for node in ast.walk(ast.parse(Path(__file__).read_bytes())):
        if isinstance(node,(ast.Assert,ast.Div)) or (
            isinstance(node,ast.Constant) and type(node.value).__name__ in ("float","complex")
        ) or (isinstance(node,ast.Call) and (
            getattr(node.func,"id","") in ("float","complex","eval","exec") or
            getattr(node.func,"attr","") in ("float","complex","from_float")
        )):
            raise ValueError("non-exact checker syntax")


_audit_exact_source()
