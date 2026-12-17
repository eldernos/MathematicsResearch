"""Curated chronology only. No chronology edge supplies a proof premise."""
from .proof_index import get, require

# Registry revision dates. The service deployment and benchmark decision
# clocks are deliberately absent. They cannot be inferred from theorem dates.
QUADRATIC = (
    ("GF-548", "2026-12-12", "536d78a3", "Kernel-verified",
     "Larger root of every irreducible monic integer quadratic, binary ones above sqrt(8N/pi) + N^(1/4)/44 infinitely often. Zeros for its conjugate.",
     (("depends on", "GF-542"), ("improves", "GF-513"))),
    ("GF-542", "2026-12-12", "3ef63df1", "Kernel-verified",
     "Quarter power for fractional roots 2^r y^2 + b y = C with nonnegative b, positive C, including sqrt(2) and phi after shifting.",
     (("improves", "GF-513"),)),
    ("GF-513", "2026-12-10", "530d2a86", "Kernel-verified",
     "Closes SaturationEndpoint. Tenth power with strict constant 1/480 on the monic and dyadic families.",
     (("formalizes", "GF-506"), ("depends on", "GF-506"))),
    ("GF-506", "2026-12-08", "bc6fae86", "Lean-supported paper proof",
     "Generalized tenth-power excess. Formal implication takes SaturationEndpoint as an explicit premise.",
     (("improves", "GF-500"),)),
    ("GF-500", "2026-12-07", "b7123b76", "Paper proof",
     "Tenth-power excess for sqrt(2) and phi. Distinct from the eventual 23/20 convolution bound in this registration.",
     (("related", "GF-496"),)),
)


def lineage(db, key):
    require(key in {row[0] for row in QUADRATIC}, "no curated history for this ID")
    events = []
    for ident, date, revision, evidence, statement, links in QUADRATIC:
        row = get(db, ident)
        require(row["kind"] == "result", "expected registry source")
        for _, other in links:
            get(db, other)
        events.append(dict(id=ident, registry_date=date, revision=revision, evidence=evidence,
                           statement=statement, source=row["key"],
                           links=[dict(relation=r, target=t) for r,t in links]))
    return dict(family="binary quadratic excess", strongest=events[0]["id"], versions=events,
                deployment=None, benchmark_decision=None, external_inputs=[],
                policy="One research line. Edges describe versions and never certify a new inference.")
