"""Negative controls for graph_check.py: every listed alteration must be rejected.

Run from any directory: python3 -I -B graph_mutants.py. The script exits
with an error if an altered certificate is accepted."""
import json
from copy import deepcopy
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
checker = run_path(str(HERE.joinpath("graph_check.py")))
for file in ("graph_construct.py","graph_check.py","graph_mutants.py"):
    checker["audit_source"](HERE.joinpath(file))
original = checker["read_witness"](HERE.joinpath("graph_certificate.json"))
passed = []


def rejected(label, f):
    try:
        f()
    except ValueError as err:
        passed.append([label,str(err)])
        return
    raise RuntimeError("accepted tamper: "+label)


def alter(label,key,index,val):
    data = deepcopy(original)
    target = data[key]
    for item in index[:-1]:
        target = target[item]
    target[index[-1]] = val
    rejected(label, lambda: checker["verify"](data))


alter("boolean as height","heights10",[0],True)
alter("height out of range","heights10",[0],-191)
alter("positive branch wrong sign","arcs",[1,0,0],0)
alter("central interval shrunk","arcs",[1,1,0],0)
alter("negative interval shrunk","arcs",[1,2,1],-original["denominator"]//2-1)
alter("depth six endpoint lost","arcs",[6,0,1],original["denominator"]-1)
alter("degenerate interval","arcs",[6,0,0],original["denominator"])
data = deepcopy(original)
data["heights10"] = [0]*243
rejected("all heights zero",lambda: checker["verify"](data))
data = deepcopy(original)
data["heights10"][60] = -1
data["heights10"][182] = 0
rejected("alternating edge with positive height difference",lambda: checker["verify"](data))
data = deepcopy(original)
data["heights10"][24] = -1
data["heights10"][72] = 0
rejected("quadratic zero with positive height difference",lambda: checker["verify"](data))
data = deepcopy(original)
data["arcs"].pop()
rejected("missing level",lambda: checker["verify"](data))
data = deepcopy(original)
data["heights10"].pop()
rejected("missing vertex",lambda: checker["verify"](data))
L,U = original["arcs"][6][364]
digits = (0,2,0,2,0,2)
rejected("isolated 020202 at positive delta",
         lambda: checker["candidate"](digits,1,L,U,original["denominator"]))
lq,uq = original["arcs"][6][145]
rejected("isolated 002200 at positive delta",
         lambda: checker["candidate"]((0,0,2,2,0,0),1,lq,uq,original["denominator"]))
proof = checker["candidate"](digits,0,L,U,original["denominator"])
checker["check_identity"](digits,0,L,U,original["denominator"],proof)
proof[2][0] += 1
rejected("edit nonnegative Bernstein coefficient",
         lambda: checker["check_identity"](digits,0,L,U,original["denominator"],proof))
proof[2][0] = -1
rejected("negative Bernstein coefficient",
         lambda: checker["check_identity"](digits,0,L,U,original["denominator"],proof))
print(json.dumps({"rejected":passed,"source_audit":"passed"},sort_keys=True,separators=(",",":")))
