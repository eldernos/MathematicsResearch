"""Mutation controls for the first-order prime-decimal certificates.

Each control copies the four certificate programs into a fresh temporary
directory, changes one literal in one program, and runs that program in an
isolated interpreter.  A control is *rejected* when the mutated program stops
with one of the exceptions that the certificates raise on purpose, and
*detected* when it exits normally but prints something other than the
reference output.  A control that exits normally with the reference output
*survived*, and a program that exceeds its time limit is *inconclusive*.  Any
other failure, such as a syntax error, makes the control invalid.  The script
exits with status 0 only if every control is rejected or detected in every
interpreter mode.

Usage (standard library only):

    python3 -I -B -S mutation_controls.py            # all controls, both modes
    python3 -I -B -S mutation_controls.py quick      # skip the Tighter.py controls

Passing controls show that each certificate checks the particular constant,
policy entry or count it names.  They are finite tests of the programs and
do not by themselves prove any asymptotic statement.

Software licence: MIT, see LICENSE-code in this directory.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "Primes"
EXPECTED = HERE / "expected"

MODES = {"plain": ["-I", "-B", "-S"], "optimized": ["-I", "-B", "-S", "-O"]}

# (identifier, program, exact old text, replacement, time limit in seconds)
CONTROLS = [
    ("V1 zero-deficit constant", "verify", "C = Q(109739369, 1234567900)", "C = Q(109739370, 1234567900)", 60),
    ("V2 decade constant", "verify", "B = Q(22726942660879097315533750,", "B = Q(22726942660879097315533751,", 60),
    ("V3 unit digits", "verify", "U = (1, 3, 7, 9)", "U = (1, 3, 7, 8)", 60),
    ("V4 zero policy", "verify", "1 if i <= 7 else 0", "1 if i <= 6 else 0", 60),
    ("V5 plus policy, high slopes", "verify", "(1, 4), (115, 9)", "(1, 4), (115, 8)", 60),
    ("V5b plus policy, low slopes", "verify", "row(0, -99, (-3, 0)", "row(0, -99, (-3, 1)", 60),
    ("V6 minus policy", "verify", "(-2, 1), (2, 7)", "(-2, 1), (2, 6)", 60),
    ("V7 edge count", "verify", "verify(zeros, zero_edges, 111, 0, C)", "verify(zeros, zero_edges, 112, 0, C)", 60),
    ("V8 start state", "verify", "verify(plus, lambda z: decade_edges(1, z), 4015, (-9, 2), Q(1, 30))",
     "verify(plus, lambda z: decade_edges(1, z), 4015, (-9, 2), Q(1, 31))", 60),
    ("V9 printed sum", "verify", "check(Q(1, 30)+B == Q(257269426608790973155337497, 899999999999999999999999910))",
     "check(Q(1, 30)+B == Q(257269426608790973155337498, 899999999999999999999999910))", 60),
    ("C1 unit digits", "Constants", "u<d for u in (1,3,7,9)),4)-Q(d,10))+Q(s*d,90)",
     "u<d for u in (1,3,7,8)),4)-Q(d,10))+Q(s*d,90)", 120),
    ("C2 initial state", "Constants", "start = (-9*sign,2*sign)", "start = (-9*sign,3*sign)", 120),
    ("A1 zero interval", "AllDigits", "-F(137174211,1234567900)", "-F(137174212,1234567900)", 300),
    ("A2 unit digits", "AllDigits", "a=F(d in (1,3,7,9),4)-F(1,5)", "a=F(d in (1,3,7,8),4)-F(1,5)", 300),
    ("A3 sign claim", "AllDigits", "if d in (1,3,7,9):need(lo>0)", "if d in (1,3,7,9):need(lo>1)", 300),
    ("T1 upper point bound", "Tighter", "point('U',26944174,10**8,", "point('U',26944169,10**8,", 600),
    ("T2 lower point bound", "Tighter", "point('L',82075309,10**8,", "point('L',82075311,10**8,", 600),
    ("T4 lower cover", "Tighter", "cover('L',2694417,10000000)", "cover('L',2694418,10000000)", 900),
    ("T5 upper cover", "Tighter", "cover('U',8207531,10000000)", "cover('U',8207530,10000000)", 900),
    ("T3 unit digits", "Tighter", "units=(0,1,0,1,0,0,0,1,0,1)", "units=(0,1,0,1,0,0,0,1,0,0)", 600),
]
SLOW = {"T1 upper point bound", "T2 lower point bound", "T3 unit digits", "T4 lower cover", "T5 upper cover"}


def run(directory, program, flags, limit):
    started = time.time()
    try:
        done = subprocess.run(
            [sys.executable, *flags, str(directory / (program + ".py"))],
            cwd=directory, capture_output=True, text=True, timeout=limit,
            env={"PATH": os.environ.get("PATH", "")},
        )
    except subprocess.TimeoutExpired:
        return None, "", "", time.time() - started
    return done.returncode, done.stdout, done.stderr, time.time() - started


# A rejection counts only when the program stops with one of the exceptions that
# the certificates raise on purpose, not with a syntax or name error that a
# careless edit could cause.
REJECTIONS = ("ArithmeticError", "ValueError", "RuntimeError")


def main(argv):
    quick = "quick" in argv
    failures = 0
    for mode, flags in MODES.items():
        for name, program, old, new, limit in CONTROLS:
            if quick and name in SLOW:
                continue
            source = (SOURCE / (program + ".py")).read_text(encoding="utf-8")
            if source.count(old) != 1:
                print(f"{mode:9} {name:24} SETUP-ERROR (target text occurs {source.count(old)} times)")
                failures += 1
                continue
            with tempfile.TemporaryDirectory(prefix="mutation-") as tmp:
                work = Path(tmp)
                for path in SOURCE.glob("*.py"):
                    shutil.copy(path, work / path.name)
                (work / (program + ".py")).write_text(source.replace(old, new), encoding="utf-8", newline="\n")
                code, out, err, seconds = run(work, program, flags, limit)
            reference = (EXPECTED / (program + ".out")).read_text(encoding="utf-8")
            if code is None:
                verdict = "INCONCLUSIVE (time limit)"
                failures += 1
            elif code != 0:
                last = (err.strip().splitlines() or [""])[-1]
                if last.startswith(REJECTIONS):
                    verdict = "rejected (" + last.split(":")[0] + ")"
                else:
                    verdict = "INVALID CONTROL (" + last[:40] + ")"
                    failures += 1
            elif out != reference:
                verdict = "detected (output differs)"
            else:
                verdict = "SURVIVED"
                failures += 1
            print(f"{mode:9} {name:24} {verdict:28} {seconds:7.1f}s", flush=True)
    print("FAIL" if failures else "PASS", "-", failures, "control(s) not rejected or detected")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
