"""Symbolic character reduction for two complementary subsums.

A checked identity has no power to prove uniformity of the original sum.
The input list has to include the indicated rational background before a
common selection is made.  This module does not read any actual digits.
"""

from fractions import Fraction

VERSION = "split/2"
SCOPES = {"reflection_control", "reduce", "conditional_off_line", "marginals_joint", "fixed_empty",
          "universal", "zero_by_choice", "rational_offset_control"}


def _task(t):
    if type(t) is not dict or set(t) != {"base", "left", "right", "frequency", "claim"}:
        raise ValueError("a split task requires base, left, right, frequency, claim")
    if type(t["claim"]) is not str or t["claim"] not in SCOPES:
        raise ValueError("unknown split claim")
    for name in ("base", "left", "right", "frequency"):
        if type(t[name]) is not int or abs(t[name]) > 10**9:
            raise ValueError("bounded integer required: " + name)
    if t["base"] < 2 or not t["frequency"]:
        raise ValueError("base >=2 and nonzero frequency required")
    return dict(t)


def domain(spec):
    if (type(spec) is not dict or set(spec) != {"tasks"} or
            type(spec["tasks"]) is not list or not 1 <= len(spec["tasks"]) <= 32):
        raise ValueError("expected 1 to 32 split tasks")
    rows = [_task(t) for t in spec["tasks"]]
    names = ("base","left","right","frequency","claim")
    return sorted(rows, key=lambda t: tuple(t[k] for k in names))


def evaluate(task):
    t = _task(task)
    b, c, d, h, goal = (t[x] for x in ("base","left","right","frequency","claim"))
    a, k = h*(c-d), h*d
    metrics = dict(deletion=a, original=k)

    def reject(why, control):
        return dict(status="rejected", reason=why, metrics={**metrics,"control":control},
                    witness=None, missing=[why])

    if goal == "marginals_joint":
        return reject("two normal marginals do not imply joint normality",
                      "For normal U, take V=-U or 1/(base-1)-U. The sum is fixed under multiplication by base modulo one.")
    if goal == "universal":
        return reject("the list must be fixed before selection", "choose x=U(D)")
    if goal == "fixed_empty":
        return reject("existence and almost-sure statements do not select the empty subset",
                      "the empty selection at x=0 gives zero")
    if goal == "zero_by_choice":
        return reject("varying the selection alone proves no cancellation",
                      "h(cU+dV)=h((c-d)U+dX), V=X-U")
    if goal == "conditional_off_line" and (b%3 or not a):
        return reject("base outside theorem" if b%3 else "equal weights eliminate U",
                      "at equal weights the surviving mode is h*d on X")
    if goal == "reflection_control":
        if c != d or not k:
            return reject("counterexample concerns a nonzero diagonal character", "take c=d=1")
        cert = dict(kind="reflection", frequency=k, phase=0)
        reason = "take V=-U modulo one with normal U. Every nonzero diagonal mode is one."
    elif goal == "rational_offset_control":
        if c != d or not k:
            return reject("counterexample concerns a nonzero diagonal character", "take c=d=1")
        cert = dict(kind="fixed", denominator=b-1, frequency=k)
        reason = "take V=1/(b-1)-U, a rational translate of a reflected normal number"
    elif a:
        ratio = Fraction(d,d-c)
        cert = dict(kind="off", ratio=[ratio.numerator,ratio.denominator], signed_frequency=-a)
        reason = "evaluate the indicated signed frequency on the selected rational background minus U"
    else:
        cert = dict(kind="diagonal" if k else "constant", frequency=k)
        reason = "unchanged original character" if k else "the zero mode is identically one"
    return dict(status="certified", reason=reason, metrics=metrics, witness=cert,
                missing=["normality of X is open"] if a==0 and k and goal=="reduce" else [])
