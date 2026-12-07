#!/usr/bin/env python3
"""Bounded moving-modulus scan of the Phase 54 Euler survivor classes."""

import argparse
import importlib.util
import json
import math
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from collections import Counter
from functools import cache, lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arithmetic_engine import phase54_checkpoints as checkpoints

JOB = "P54-E-MovingMod"
MANIFEST = "08ce6cae0f3010de2e99538eb2ffcbb9f02752b88dfe3710e7089170e26844a5"
CHECKER = "4b562bde7a5e6fccd4526834d9ff96b962aac95c5dcd397e9f46eb709887f8ee"
LIFT_LIMIT = 150000
PRIME_LIMIT = 50000000

# Both recurrences return the entire pair after q steps of length two.
# A projection streams only matching indices, without storing the cycle.
KERNEL = r"""
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    if (argc != 6) return 2;
    int64_t a = strtoll(argv[1], NULL, 10), b = strtoll(argv[2], NULL, 10);
    int64_t branch = atoi(argv[3]), q = strtoll(argv[4], NULL, 10);
    int project = atoi(argv[5]);
    if (q < 3 || q > 50000000 || q % 2 == 0 || branch < 0 || branch > 1 ||
        a < -1000 || a > 1000 || b < -1000 || b > 1000) return 2;
    unsigned char *bits = calloc((size_t)q, 1);
    if (!bits) return 3;
    if (project && fread(bits, 1, (size_t)q, stdin) != (size_t)q) return 4;
    int64_t u = 1, v = branch ? 1 : q - 1;
    for (int64_t k = branch; k < 2*q + branch; k += 2) {
        int64_t z = (a*u + b*v) % q;
        if (z < 0) z += q;
        if (!project) bits[z] = 1;
        else if (bits[z]) printf("%lld %lld\n", (long long)z, (long long)(k % q));
        int64_t middle = ((4*k + 2)*u + v) % q;
        u = ((4*k + 6)*middle + u) % q;
        v = middle;
    }
    if (u != 1 || v != (branch ? 1 : q - 1)) return 5;
    if (!project && fwrite(bits, 1, (size_t)q, stdout) != (size_t)q) return 6;
    free(bits);
    return ferror(stdout) ? 7 : 0;
}
"""


@cache
def primes_up_to(bound):
    sieve = bytearray(b"\x01") * (bound + 1)
    sieve[:2] = b"\0\0"
    for p in range(2, math.isqrt(bound) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((bound - p*p) // p + 1)
    return tuple(p for p in range(2, bound + 1) if sieve[p])


def small_factors(value):
    factors = []
    for p in primes_up_to(math.isqrt(PRIME_LIMIT)):
        if p*p > value:
            break
        while value % p == 0:
            factors.append(p)
            value //= p
    if value > 1:
        factors.append(value)
    return factors


@cache
def order(p):
    result = p - 1
    for ell in set(small_factors(result)):
        while result % ell == 0 and pow(2, result // ell, p) == 1:
            result //= ell
    return result


def load_checker(checkout):
    path = checkout / "scripts/phase54_w1_e_astra.py"
    if checkpoints.digest(path) != CHECKER:
        raise ValueError("unexpected Euler checker digest")
    spec = importlib.util.spec_from_file_location("phase54_w1_e", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.audit_source()
    return module


class Cycles:
    def __init__(self, directory, fallback):
        self.path = None
        self.fallback = fallback
        if shutil.which("cc") is not None:
            self.path = Path(directory) / "euler-cycle"
            subprocess.run(["cc", "-x", "c", "-O3", "-std=c11", "-o", str(self.path), "-"],
                           input=KERNEL.encode("ascii"), check=True)

    @lru_cache(maxsize=128)
    def small_image(self, a, b, branch, q):
        return self.stream(a, b, branch, q)

    def __call__(self, a, b, branch, q, targets=None):
        if targets is None and q <= 262144:
            return self.small_image(a, b, branch, q)
        return self.stream(a, b, branch, q, targets)

    def stream(self, a, b, branch, q, targets=None):
        if self.path is None:
            return self.fallback(a, b, branch, q, targets)
        if not 3 <= q <= PRIME_LIMIT or not q % 2:
            raise ValueError(f"cycle cap or parity: {q}")
        project = targets is not None
        bits = None
        if project:
            bits = bytearray(q)
            for z in targets:
                bits[z] = 1
        output = subprocess.run([str(self.path), *map(str, (a, b, bool(branch) * 1, q, int(project)))],
                                input=bits, stdout=subprocess.PIPE, check=True, timeout=90).stdout
        if not project:
            if len(output) != q:
                raise ValueError("short recurrence image")
            return output
        image = {z: [] for z in targets}
        for line in output.splitlines():
            z, k = map(int, line.split())
            image[z].append(k)
        return image


def factor_anchor(math_module, value):
    if shutil.which("factor") is not None:
        output = subprocess.run(["factor", str(value)], stdout=subprocess.PIPE,
                                text=True, check=True, timeout=15).stdout
        factors = tuple(map(int, output.split(":", 1)[1].split()))
    else:
        factors = small_factors(value)
    known, cofactor = [], 1
    for p in factors:
        if p == 2:
            continue
        if p <= PRIME_LIMIT:
            math_module.check_prime(p)
            known.append(p)
        else:
            cofactor *= p
    twos = math_module.v2(value)
    if (math.prod(known) * cofactor) << twos != value:
        raise ValueError("anchor factorization product mismatch")
    return {"known": sorted(known), "cofactor": cofactor, "twos": twos}


def anchor_data(math_module, key, r, fact=None):
    a, b, _, root = key
    g = (-1 if (root - r) % 2 else 1) * math_module.form(a, b, r)
    t = math_module.v2((root - r) % 4096)
    if fact is None:
        fact = factor_anchor(math_module, abs(g))
    if (math.prod(fact["known"]) * fact["cofactor"]) << fact["twos"] != abs(g):
        raise ValueError("anchor factors do not reconstruct G")
    if not all(3 <= p <= PRIME_LIMIT for p in fact["known"]):
        raise ValueError("invalid factor bound")
    for p in fact["known"]:
        math_module.check_prime(p)
        if fact["cofactor"] % p == 0:
            raise ValueError("incomplete valuation of a retained prime")
    square_class = sorted(p for p, e in Counter(fact["known"]).items() if e % 2)
    return {"r": r, "t": t, "G": g, "factorization": fact, "square_class": square_class}


def controls(module, cycles, spec):
    module.controls()
    if module.form(7, -41, 2) != 8:
        raise ValueError("missing secondary positive seed")
    for a, b in ((73, 1), (31, -9), (7, -41)):
        for parity in (0, 1):
            for q in (3, 9, 49, 107, 961):
                targets = {0, 1, 2, q - 1}
                if cycles(a, b, parity, q, targets) != cycles.fallback(a, b, parity, q, targets):
                    raise ValueError("native and reference recurrence projections differ")
    keys = ((73, 1, 0, 386), (7, 15, 0, 2258))
    terminal = {}
    for key in keys:
        modulus, columns = module.root_columns(0)
        a, b, _, root = key
        if [k for k, u, v in columns if (a*u + b*v) % modulus == 0] != [root]:
            raise ValueError("wrong mandatory root")
        proofs = [module.replay_stage(key, row) for row in module.WITNESSES[key]]
        if module.compose(proofs):
            raise ValueError("mandatory control has live classes")
        terminal[f"{a},{b}"] = module.WITNESSES[key][-1]
    large = cycles(7, 15, 0, 39360773, {64})
    if sorted(large[64]) != [2, 28584002] or any(
        module.jacobi(k - 7, 39360773) != -1 for k in large[64]
    ):
        raise ValueError("large-prime control drift")
    return {"mandatory": spec["mandatory_controls"], "terminals": terminal, "secondary_seed": [7, -41, 2, 3, 8],
            "p39360773_indices": sorted(large[64]), "p39360773_required_symbol": 1}


@cache
def sieve_primes(period, bound):
    return tuple(p for p in primes_up_to(bound) if p > 2 and period % (p - 1) == 0)


def fixed_lift(cycles, key, base, seeds, period, bound):
    a, b, branch, _ = key
    candidates = sorted(z for n in seeds for z in range(n, period, base))
    initial = len(candidates)
    applied = []
    for p in sieve_primes(period, bound):
        image = cycles(a, b, branch, p)
        kept = [n for n in candidates if image[pow(2, n, p)]]
        if len(kept) < len(candidates):
            applied.append(p)
            candidates = kept
            if len(candidates) <= 1:
                break
    return [base, seeds, period, applied, [], [], candidates], initial


def project(cycles, a, b, branch, p, q, targets):
    raw = cycles(a, b, branch, q, targets)
    return {z: sorted({k % p for k in indices}) for z, indices in raw.items()}


def attack(module, cycles, branch, stage, spec, supplied=None):
    a, b = branch["a"], branch["b"]
    root, root_modulus = branch["k_mod"]
    seed, base = branch["N_mod"]
    if root_modulus != 4096:
        raise ValueError("unsupported moving index modulus")
    key = (a, b, 0, root)
    row_data = [anchor_data(module, key, r, None if supplied is None else supplied[i]["factorization"])
                for i, r in enumerate(stage["anchors"])]
    factors = sorted({p for row in row_data for p in row["square_class"]})
    powers = {p: p*p for p in factors if p in stage["squares"] and p*p <= PRIME_LIMIT}
    moduli = {p: powers.get(p, p) for p in factors}
    seed_indices = {}
    for p, q in moduli.items():
        target = pow(2, seed, q)
        seed_indices[p] = project(cycles, a, b, 0, p, q, {target})[target]
    result = {"key": key, "anchors": row_data, "seed_indices": seed_indices, "stages": [],
              "tuple_convention": ["input_period", "input_classes", "period", "fixed_primes", "anchors",
                                   "prime_squares", "surviving_classes"]}
    budget = spec["bounds"]["fixed_sieve_prime_max"]
    period = base
    live = [seed]
    if any(row["factorization"]["cofactor"] != 1 for row in row_data):
        return {**result, "outcome": "cofactor outside cycle cap", "remaining": [period, live]}
    for row in row_data:
        if row["t"] + 3 > 12:
            # When G is a positive square and N is even, both symbols are 1
            # at every genuine solution, regardless of the missing bit of w.
            if row["G"] <= 0 or row["square_class"] or row["factorization"]["twos"] % 2 or seed % 2:
                return {**result, "outcome": "odd part requires a deeper root", "remaining": [period, live]}
    required = {}
    for p, q in moduli.items():
        required[p] = order(p)
        if q != p and pow(2, required[p], q) != 1:
            required[p] *= p
    missing = math.lcm(period, *required.values()) // period
    # Factor each individual order; their lcm can exceed the small-factor bound.
    factors_to_lift = []
    for ell in sorted({ell for n in required.values() for ell in small_factors(n)}):
        while missing % ell == 0:
            missing //= ell
            factors_to_lift.append(ell)
    if missing != 1:
        raise ValueError("incomplete order factorization")
    for ell in factors_to_lift:
        if len(live) * ell > LIFT_LIMIT:
            return {**result, "outcome": "exponent lift cap", "blocked_factor": ell, "remaining": [period, live]}
        record, _ = fixed_lift(cycles, key, period, live, period * ell, budget)
        result["stages"].append(record)
        period, live = record[2], record[-1]
        if not live:
            return {**result, "outcome": "closed", "remaining": [period, live]}
    projected = {}
    for p, q in moduli.items():
        if pow(2, period, q) != 1:
            raise ValueError("target is not determined on a surviving class")
        targets = {pow(2, n, q) for n in live}
        projected[p] = project(cycles, a, b, 0, p, q, targets)
    kept = []
    rules = [(r["r"], r["t"], r["G"], r["square_class"]) for r in row_data]
    for n in live:
        indices = {p: projected[p][pow(2, n, q)] for p, q in moduli.items()}
        relations = [module.allowed_tuples(root, rule, indices, n) for rule in rules]
        if module.consistent(sorted(relations, key=len), {}):
            kept.append(n)
    result["stages"].append([period, live, period, [], stage["anchors"], sorted(powers.items()), kept])
    return {**result, "outcome": "partial" if kept else "closed", "remaining": [period, kept]}


def plan(spec):
    stages = [{"control": True}]
    for i, branch in enumerate(spec["branches"]):
        priorities = branch["anchor_indices"]
        cap = spec["bounds"]["absolute_anchor_max"]
        for r in list(dict.fromkeys([*priorities, *range(-cap, cap + 1)])):
            stages.append({"branch": i, "anchors": [r], "squares": []})
            if r in priorities:
                stages.append({"branch": i, "anchors": [r], "squares": branch["prime_power_refinements"]})
        # Keep shared-prime index constraints in the same join.
        groups = [(-4, -3, -2, -1, 0, 1, 2, 3, 4), (-3, 3, 7), (-9, -8, -7),
                  (3, 5, 6, 8), (-7, -6, -5, -4, -3, -2)]
        stages.extend({"branch": i, "anchors": group, "squares": branch["prime_power_refinements"]}
                      for group in groups)
    return stages


def evaluate(module, cycles, stage, spec, supplied=None):
    if stage.get("control"):
        return {"stage": stage, "control": controls(module, cycles, spec)}
    branch = spec["branches"][stage["branch"]]
    return {"stage": stage, **attack(module, cycles, branch, stage, spec, supplied)}


def summary(result):
    if result["stage"].get("control"):
        return {"outcome": "controls passed"}
    return {"key": result["key"], "stage": result["stage"], "outcome": result["outcome"],
            "sub_stages": len(result["stages"]), "remaining_period": result["remaining"][0],
            "remaining_classes": len(result["remaining"][1])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("run", "replay"):
        command = commands.add_parser(action)
        command.add_argument("checkout", type=Path)
        command.add_argument("manifest", type=Path)
        if action == "run":
            command.add_argument("job_dir", type=Path)
            command.add_argument("--batches", type=int, required=True)
        else:
            command.add_argument("witness", type=Path)
    for action in ("status", "export", "snapshot"):
        command = commands.add_parser(action)
        command.add_argument("job_dir", type=Path)
        if action == "snapshot":
            command.add_argument("target", type=Path)
    args = parser.parse_args()
    try:
        execute(args)
    except (ValueError, KeyError, json.JSONDecodeError, OSError, sqlite3.Error, subprocess.SubprocessError) as exc:
        parser.exit(2, f"{JOB}: {exc}\n")


def execute(args):
    if args.action == "status":
        print(checkpoints.encode(checkpoints.read_status(args.job_dir, full=True)))
    elif args.action == "export":
        print(checkpoints.encode(checkpoints.export(args.job_dir)))
    elif args.action == "snapshot":
        print(checkpoints.encode(checkpoints.snapshot(args.job_dir, args.target)))
    else:
        if checkpoints.digest(args.manifest) != MANIFEST:
            raise ValueError("unexpected Euler batch manifest digest")
        spec = json.loads(args.manifest.read_bytes())
        module = load_checker(args.checkout)
        with tempfile.TemporaryDirectory(prefix="p54-euler-") as directory:
            cycles = Cycles(directory, module.modular_image)
            module.modular_image = cycles
            if args.action == "run":
                metadata = {"job": JOB, "manifest_sha256": MANIFEST, "checker_sha256": CHECKER,
                            "worker_sha256": checkpoints.digest(Path(__file__)),
                            "checkpoints_sha256": checkpoints.digest(Path(checkpoints.__file__))}
                checkpoints.run(args.job_dir, metadata, plan(spec), args.batches,
                                lambda stage, db: evaluate(module, cycles, stage, spec), summary, 48)
            else:
                packet = json.loads(args.witness.read_bytes())
                if not isinstance(packet, dict) or "run" not in packet or "stages" not in packet:
                    raise ValueError("Euler replay expects a full stage-export packet with 'run' and 'stages' (e.g. euler-hail-wave2.json)")
                if packet["run"]["manifest_sha256"] != MANIFEST or packet["run"]["checker_sha256"] != CHECKER:
                    raise ValueError("Euler packet uses different inputs")
                stages = packet["stages"]
                if len(stages) != packet["run"]["cursor"] or not stages:
                    raise ValueError("Euler packet cursor mismatch")
                for stage, row in zip(plan(spec), stages, strict=False):
                    actual = evaluate(module, cycles, stage, spec, row.get("anchors"))
                    if json.loads(checkpoints.encode(actual)) != row:
                        raise ValueError(f"Euler receipt did not replay: {stage}")
                if len(stages) > len(plan(spec)):
                    raise ValueError("Euler packet has additional stages")
                print(checkpoints.encode({"verified_stages": len(stages),
                      "closed": sorted({tuple(row["key"]) for row in stages if row.get("outcome") == "closed"})}))


if __name__ == "__main__":
    main()
