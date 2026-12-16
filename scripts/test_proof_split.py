"""The diagonal is the original series, independently of the chosen partition."""
from copy import deepcopy
from fractions import Fraction
import json
import unittest
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from arithmetic_engine import proof_index as ix, proof_search as ps
from arithmetic_engine import proof_split as split
from arithmetic_engine import proof_split_check as checker


def task(c=2,d=1,h=1,b=3,claim="conditional_off_line"):
    return dict(base=b, left=c, right=d, frequency=h, claim=claim)


class SplitTest(unittest.TestCase):
    def test_signed_frequency(self):
        for c in range(-6,7):
            for d in range(-6,7):
                for h in (-17,1,5):
                    t = task(c,d,h,6,"reduce")
                    report = split.evaluate(t)
                    cert = report["witness"]
                    result = checker.verify(t,cert)
                    self.assertEqual(result["deletion_coefficient"],h*(c-d))
                    if c==d:
                        self.assertEqual(cert["frequency"],c*h)
                    else:
                        u,v = Fraction(2,9),Fraction(7,51)
                        r = Fraction(*cert["ratio"])
                        self.assertEqual(cert["signed_frequency"]*(r*(u+v)-u),h*(c*u+d*v))

    def test_corruption_after_rehash(self):
        t=task(17,-42,-2)
        cert=split.evaluate(t)["witness"]
        for field, invalid in [("ratio",[1,3]),("ratio",[False,1]),("other",0),
                               ("signed_frequency",117),("kind","diagonal")]:
            bad=deepcopy(cert)
            bad[field]=invalid
            with self.assertRaises(ValueError):
                ps.certify("split",t,bad)

    def test_countermodels(self):
        for b in (3,4,7):
            t=task(3,3,-7,b,"rational_offset_control")
            record=ps.evaluate("split",t)
            self.assertEqual(ps.verify(record["bundle"])["conclusion"]["kind"],"fixed")
        for t in [task(2,2),task(0,0),task(b=10)]+[
                task(claim=k) for k in ("fixed_empty","universal","marginals_joint","zero_by_choice")]:
            self.assertEqual(ps.evaluate("split",t)["status"],"rejected")

    def test_order_and_size(self):
        spec=json.loads((ix.DOCS/"split_holdout.json").read_text())
        tasks=split.domain(spec)
        spec["tasks"].reverse()
        self.assertEqual(tasks,split.domain(spec))
        for malformed in ({"tasks":[task()]*33},{"tasks":[task(c=True)]},{"tasks":[task(h=0)]}):
            with self.assertRaises(ValueError):
                split.domain(malformed)

    def test_reflection(self):
        t=task(2,2,-3,6,"reflection_control")
        cert=split.evaluate(t)["witness"]
        self.assertEqual(checker.verify(t, cert)["kind"], "reflection")
        with self.assertRaises(ValueError):
            checker.verify(t,dict(cert,phase=1))


if __name__ == "__main__":
    unittest.main()
