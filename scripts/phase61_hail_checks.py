"""Independently check origin anchoring and the Phase 60 carry overlap."""

import json
import sys
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).parent
WORKER = run_path(str(HERE.joinpath("phase61_hail_worker.py")))
require = WORKER["require"]
canonical = WORKER["canonical"]
digest = WORKER["digest"]
readonly = WORKER["readonly"]
OLD_CARRY_PACKET_SHA256 = "670125b0bfdd0617ef5fe72822150a8b5a44718ae573391946745dcd158318bf"


def read_detail(base, job, stage):
    path = base.joinpath("snapshots", job + ".sqlite")
    require(path.stat().st_mode & 0o777 == 0o444, "read-only snapshot")
    with readonly(path) as db:
        row = db.execute("SELECT sha256,summary,detail FROM stage WHERE name=?", (stage,)).fetchone()
        require(row is not None and digest(row[1]+row[2]) == row[0], "snapshot stage seal")
        return json.loads(row[1]), json.loads(row[2])


def compare_carries(base, old):
    source = old.read_bytes()
    require(digest(source) == OLD_CARRY_PACKET_SHA256, "published Phase 60 carry packet hash")
    stages = {item["stage"]: item["result"] for item in json.loads(source)["stages"]}
    answer = {}
    for name in ("sqrt2", "phi"):
        prior = stages[f"carry:{name}:2"]
        current, detail = read_detail(base, "p61-quad-mod-charge", name)
        old_carries = prior["signed_carries_0_to_last"][1:]
        require(len(old_carries) == 32768 and old_carries == detail["carry_1_to_32768"],
                "Phase 60 exact full carry overlap")
        require(prior["reflected_prefix_integer_hex"] == detail["prefix_32768_hex"],
                "Phase 60 exact full digit overlap")
        require(prior["zeros"] == current["zero_carries"], "Phase 60 zero cuts")
        answer[name] = {"equal_carries": len(old_carries), "carry_sha256": digest(canonical(old_carries)),
                        "equal_binary_digits": 32768, "phase60_zero_cuts": prior["zeros"]}
    return answer


def compare_anchor(base):
    names = ("literal", "one-third", "fair-Cantor", "B2-coupled", "BA-268")
    log_source = HERE.joinpath("phase61_hail_ln2.py")
    WORKER["audited"](log_source)
    module = run_path(str(log_source))
    # Coarse total intervals already decide displacement for all fixed controls.
    # The translated control's displacement is exact, from the sealed CRT lift.
    _, slo, shi = module["stoneham"](1024)
    xlo, xhi = module["atanh"](256)
    fair = module["cantor"]((slo, shi),96,False)
    coupled = module["cantor"]((slo, shi),96,True)
    third = F(1,3)
    fixed = {"literal": (F(0), F(0)),
             "one-third": (4*slo+third-xhi, 4*shi+third-xlo),
             "fair-Cantor": (4*slo+fair[0]-xhi,4*shi+fair[1]-xlo),
             "B2-coupled": (4*slo+coupled[0]-xhi,4*shi+coupled[1]-xlo)}
    summary = []
    for q in (27,81,243,729,2187):
        stage, detail = read_detail(base,"p61-ln2-cells",str(q))
        lift = F(detail["BA268_lift"],stage["BA268_grid"] << stage["i_first"])
        deltas = {**fixed, "BA-268": (lift,lift)}
        first, den, _ = detail["numerators_i_E_J_hex"][0]
        den = int(den,16)
        for i,d,_ in detail["numerators_i_E_J_hex"]:
            require(i >= first and int(d,16) % den == 0, "Taylor lattice divisibility through packet")
        record = {"q": q, "B_q_rows": len(detail["numerators_i_E_J_hex"]),
                  "W_q_rows": stage["W_q"]["literal"]["rows"], "rounding_accepts": {}}
        for name in names:
            a,b = deltas[name]
            # First-row signed displacement in units of 1/E_first. Each later
            # scale E_i*2^i is at least as large, preserving rejection.
            lo,hi = a*(den << first), b*(den << first)
            agrees = lo == hi == 0
            require(agrees or lo > F(1,2) or hi < F(-1,2), "unresolved absolute anchor")
            record["rounding_accepts"][name] = record["B_q_rows"] if agrees else 0
            if not agrees:
                # Floor a rational lower bound on the separation, without emitting massive integers.
                bound = min(abs(lo),abs(hi))//1
                record.setdefault("displacement_sign_and_floor_log2_lower_bound", {})[name] = [
                    1 if lo > 0 else -1,bound.bit_length()-1]
        summary.append(record)
    return summary


def main():
    WORKER["clamp"]()
    source_hashes = {path.name: WORKER["audited"](path) for path in
                     (Path(__file__), HERE.joinpath("phase61_hail_worker.py"), HERE.joinpath("phase61_hail_ln2.py"))}
    base, old = map(Path,sys.argv[1:])
    WORKER["emit"]({"evidence": "Finite certificate", "source_sha256": source_hashes,
                    "assertion_tested": "All Phase 60 binary carry columns agree, and the fixed absolute Taylor "
                                        "anchor has the stated acceptance counts on all five logarithm packets.",
                    "phase60_carry_packet_sha256": OLD_CARRY_PACKET_SHA256,
                    "carry_overlap": compare_carries(base,old), "absolute_log_anchor": compare_anchor(base)})


if __name__ == "__main__":
    main()
