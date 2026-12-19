"""Page builders for the research site: overview, results, progress, tools, framework, verification, open problems.

Manuscript pages and the manuscript index stay in scripts/site.py because they depend on the paper registry. All
text here is curated from the registry, the benchmark records and docs/data/tools.toml, and every claim names its
evidence label. Generated Markdown for docs/tools.md comes from the same tools.toml source.
"""

from __future__ import annotations

import pathlib
import re
import tomllib

import portal
import site_occurrence
from site_home import index_page
from site_theme import (AI_STATEMENT, DESCRIPTION, EVIDENCE, REPO, SITE_TITLE, ev, ev_key, esc, gl, gl_links, inline,
                        link, md_inline, mathblock, page, repo_link, result_link)

ROOT = portal.ROOT
TOOLS_TOML = "docs/data/tools.toml"
TOOLS_MD = "docs/tools.md"

CONVERGENCE_FIGURE = "classical-denominator-growth"


# ---------------------------------------------------------------------------
# MathML helpers (native rendering; no scripts)

def mi(x):
    return f"<mi>{x}</mi>"


def mn(x):
    return f"<mn>{x}</mn>"


def mo(x):
    return f"<mo>{x}</mo>"


def msup(a, b):
    return f"<msup>{a}{b}</msup>"


def msub(a, b):
    return f"<msub>{a}{b}</msub>"


def mfrac(a, b):
    return f"<mfrac>{a}{b}</mfrac>"


def mrow(*parts):
    return "<mrow>" + "".join(parts) + "</mrow>"


def lambert_sum(base: str):
    """Sum over n >= 1 of 1/(base^n - 1), as MathML."""
    return (f"<munderover>{mo('∑')}{mrow(mi('n'), mo('='), mn('1'))}{mo('∞')}</munderover>"
            + mfrac(mn("1"), mrow(msup(mn(base), mi("n")), mo("−"), mn("1"))))


E4_DISPLAY = (mi("E") + mo("(") + mn("4") + mo(")") + mo("=") + lambert_sum("4"))
E4_BOUND = (msup(mi("D"), mo("+")) + mo("(") + mi("E") + mo("(") + mn("4") + mo(")") + mo(";") + mn("2") + mo(")")
            + mo("≤") + mn("0.873994035096"))
CAP_TWO_RATE = (mi("O") + mo("(") + mrow(
    "<msqrt>" + mfrac(mrow(mn("1"), mo("+"), mi("log"), mi("log"), mo("("), mn("4"), mi("N"), mo(")")), mi("N"))
    + "</msqrt>") + mo(")"))
ESTAR_DISPLAY = (msup(mi("E"), mo("∗")) + mo("(") + mn("4") + mo(")") + mo("=")
                 + f"<munderover>{mo('∑')}{mrow(mi('m'), mo('='), mn('1'))}{mo('∞')}</munderover>"
                 + mfrac(msup(mrow(mi("μ"), mo("("), mi("m"), mo(")")), mn("2")),
                         mrow(msup(mn("4"), mi("m")), mo("−"), mn("1"))))
TRANSLATION_DISPLAY = (
    f"<munder>{mi('max')}{mi('x')}</munder>" + mo("|") + msub(mi("D"), mi("N")) + mo("(") + mi("x") + mo("+")
    + mi("z") + mo(")") + mo("−") + msub(mi("D"), mi("N")) + mo("(") + mi("x") + mo(")") + mo("|") + mo("=")
    + mn("1") + mo("−") + msub(mi("D"), mi("N")) + mo("(") + mi("z") + mo(")"))
COLLISION_DISPLAY = ("<msqrt>" + mi("Q") + "</msqrt>" + mo("≤") + "<msqrt>" + mi("K") + "</msqrt>" + "<msqrt>"
                     + msub(mi("Q"), mi("A")) + "</msqrt>" + mo("+") + mi("ε"))


# ---------------------------------------------------------------------------
# registry helpers

def by_id(results):
    return {r["id"]: r for r in results}


def library_counts():
    _, entries = portal.load_manifest()
    modules = sum(1 for _ in (ROOT / "NormalityChecker").rglob("*.lean"))
    return len(entries), modules


STRENGTH = ("lean", "lean+paper", "paper", "computation", "pending", "withdrawn")


def sources_html(ids, reg, lean_from=None, extra=()):
    """Compact source list: one line per registry entry with its statement, proof and label, then one or two
    Lean statements and the exact computation."""
    items = []
    for rid in ids:
        r = reg[rid]
        items.append(f"<li>{result_link(rid)} · {repo_link(r['proof'][0], 'proof')}<br>{ev(r['status'])}</li>")
    manifest, _ = portal.load_manifest()
    lean_ids = [lean_from] if isinstance(lean_from, str) else (lean_from or ids)
    shown = 0
    for rid in lean_ids:
        for name in reg[rid].get("lean", [])[:1]:
            e = portal.resolve(name, manifest)
            if e and shown < 2:
                items.append(f"<li>{repo_link(e['file'] + '#L' + str(e['line']), 'Lean: ' + e['label'])}</li>")
                shown += 1
    for rid in ids:
        scripts = [s for s in (reg[rid].get("computation") or []) if (ROOT / s).exists()]
        if scripts:
            items.append(f"<li>{repo_link(scripts[0], 'Exact computation')}</li>")
            break
    items += [f"<li>{x}</li>" for x in extra]
    return "<ul>" + "".join(items) + "</ul>"


def evidence_summary(ids, reg):
    statuses = []
    for rid in ids:
        s = reg[rid]["status"]
        if s not in statuses:
            statuses.append(s)
    statuses.sort(key=STRENGTH.index)
    return "".join(f"<p>{ev(s)}</p>" for s in statuses)


# ---------------------------------------------------------------------------
# principal results (shared by the overview and the results page)

FLAGSHIPS = (
    dict(
        key="many-source", lead=("GF-116", "GF-136"), ids=("GF-116", "GF-117", "GF-132", "GF-136", "GF-142"), lean_from="GF-132",
        title="Many-source collisions and fixed digit deficits",
        short=("In the squarefree-index Lambert series, [[source-disjoint-matching|source-disjoint collisions]] among the [[raw-arrivals|arrivals]] 2<i>n</i> − "
               "ω(<i>n</i>) force the upper frequency of the binary digit 1 strictly below ½. The counting extends to "
               "weighted series and to the divisor bits of ordinary <i>E</i>(2<sup><i>k</i></sup>)."),
        body=lambda: (
            "<p>Let <i>E</i><sup>∗</sup>(4) be the sum of 1/(4<sup><i>m</i></sup> − 1) over positive squarefree "
            "integers <i>m</i>:</p>" + mathblock(ESTAR_DISPLAY, "E star of 4 as a squarefree sum") +
            "<p>There is a δ &gt; 0 such that every sufficiently long binary prefix has one-frequency at most "
            "½ − δ. For fixed integers <i>k</i> ≥ 1 and <i>r</i> ≥ 2, a positive proportion of the integers in every "
            "sufficiently late interval (<i>X</i>/2, <i>X</i>] lie in disjoint groups of <i>r</i> with equal "
            "arrival <i>kn</i> − ω(<i>n</i>), where ω counts distinct primes. The triple-collision case gives a "
            "ternary digit mean strictly below one for the sum of 3<sup>ω(<i>n</i>) − <i>n</i></sup>.</p>"
            "<p>Weighted many-source collisions extend the count to bounded additive weights. In ordinary "
            "<i>E</i>(2<sup><i>k</i></sup>) the upper binary one-frequency is strictly below <i>C</i>/<i>k</i>, "
            "where <i>C</i> is the mean raw divisor popcount, and in <i>E</i><sup>∗</sup>(4) each of the binary "
            "words 001 and 100 has positive lower frequency.</p>"),
        scope=(
            "<p>The count bounds the total contribution of omitted primes and uses the resulting collisions in the "
            "infinite carry law, with classical Mertens estimates. Lean checks the finite carry-cost inequality. "
            "The earlier exact dyadic collision asymptotic keeps a separate preprint input. The popcount saving "
            "for the ordinary series does not reach the simple-normality threshold of <i>E</i>(4) or "
            "<i>E</i>(2).</p>")),
    dict(
        key="lambert-words", lead=("GF-134",), ids=("GF-134", "GF-131", "GF-127", "GF-128", "CC-51"), lean_from="GF-131",
        title="Word frequencies in ordinary, signed and odd-index Lambert series",
        short=("Every fixed word in every power-of-two radix has positive lower frequency in ordinary "
               "<i>E</i>(2<sup><i>k</i></sup>), signed <i>E</i><sub>+</sub>(2<sup><i>k</i></sup>) and odd-index "
               "<i>E</i><sub>odd</sub>(2<sup><i>k</i></sup>), on late windows. Frequency need not be uniform."),
        body=lambda: (
            "<p>For every fixed <i>k</i> ≥ 1 and <i>s</i> ≥ 1, the ordinary series <i>E</i>(2<sup><i>k</i></sup>), "
            "the signed series <i>E</i><sub>+</sub>(2<sup><i>k</i></sup>) and the odd-index series "
            "<i>E</i><sub>odd</sub>(2<sup><i>k</i></sup>) have positive lower frequency for every fixed word in "
            "radix 2<sup><i>s</i></sup>. The complete count is uniform for all sufficiently late windows "
            "<i>N</i><sup>α</sup> ≤ <i>H</i> ≤ <i>N</i> with 7/12 &lt; α ≤ 1. In particular the [[discrepancy|discrepancy]] "
            "<i>D</i><sup>+</sup> is strictly below one in every fixed power-of-two radix.</p>"
            "<p>This includes the Erdős–Borwein constant <i>E</i>(2) and the signed value <i>E</i><sub>+</sub>(8), "
            "which is nonnormal in every power-of-two radix, so positive word frequencies and nonnormality "
            "coexist there.</p>"),
        scope=(
            "<p>The ordinary <i>k</i> = 1 case is Mira Cult's unrefereed public claim, which the project "
            "reconstructs from published short-interval prime-progression theorems (Huxley–Iwaniec, as printed by "
            "Perelli–Pintz–Salerno) and an upper-bound sieve. The new arithmetic proof uses arbitrary fixed "
            "cofactors on a common retained prime-incidence event. Lean supplies the alignment transfer only. The "
            "constant depends on the word, so a bound uniform in the word length is open. For binary simple nonnormality, distinguish <a href='gf-36/index.html'>ordinary stretch ≥ 3</a> and <a href='gf-209/index.html'>signed stretch ≥ 17</a>, the earlier unconditional thresholds.</p>"
            "<p><strong>Subsequent result (14 December 2026).</strong> Stefan Ringer’s preprint (Hexagon 2612.01141v1, 10 December 2026) proves exact natural limiting frequencies for every binary word, an external input. "
            f"With it, {result_link('CC-51')} and {result_link('CC-52')} give positive limiting word frequencies and a strict excess of binary zeros for five Lambert series at every fixed stretch, "
            "so none is simply normal in any power-of-two radix. GF-134 keeps its own scope: moving-window lower bounds with the inputs cited there.</p>")),
    dict(
        key="e4-discrepancy", lead=("GF-376",), ids=("GF-376", "GF-164", "GF-144", "GF-118", "CC-53"), lean_from="GF-118",
        title="Strict discrepancy for the ordinary value <i>E</i>(4)",
        short="A finite rational sweep gives upper binary discrepancy at most 0.873994035096.",
        body=lambda: (
            "<p>Let <i>E</i>(4) be the sum of 1/(4<sup><i>n</i></sup> − 1) over positive integers <i>n</i>:</p>"
            + mathblock(E4_DISPLAY, "E of 4 as a Lambert sum") +
            "<p>Its upper binary interval [[discrepancy|discrepancy]] <i>D</i><sup>+</sup> satisfies</p>"
            + mathblock(E4_BOUND, "discrepancy bound for E of 4") +
            "<p>The earlier GF-164 bound also gives lower frequency at least 37/5000 for each of 01 and 10.</p>"),
        scope=(
            "<p>GF-376 uses a finite rational arc sweep with occupancy and carry estimates. The deduction "
            "is a paper proof. The Lean confinement lemma belongs to the earlier GF-118 argument. "
            "At its date, binary simple normality and full normality of <i>E</i>(4) were open.</p>"
            f"<p><strong>Subsequent result (14 December 2026).</strong> With Ringer’s external word law, {result_link('CC-52')} and "
            f"{result_link('CC-53')} show that the limiting binary discrepancy of <i>E</i>(4) exists and lies in [0.133510888463, 0.135868337935] "
            "and that its zero frequency lies in [0.595445081682, 0.595446912457], so <i>E</i>(4) is not simply normal in base 2. "
            "These statements do not change what GF-376 proved. They supply no convergence rate.</p>")),
    dict(
        key="cap-two", lead=("GF-152", "GF-101"), ids=("GF-152", "GF-101", "GF-126", "GF-150"), lean_from="GF-126",
        title="A computable cap-two field with a joint discrepancy rate",
        short=("A computably presented real closed field, generated by continued fractions with partial "
               "quotients in {1, 2}, has every transcendental element absolutely normal and a square-root "
               "joint discrepancy rate for every eligible tuple."),
        body=lambda: (
            "<p>There is a computably presented real closed field of countably infinite transcendence degree, "
            "generated by a uniformly computable, algebraically independent sequence of continued fractions with "
            "every partial quotient in {1, 2} (the [[cap-two-and-cap-m|cap-two]] condition). Every transcendental element is absolutely normal.</p>"
            "<p>For every eligible fixed tuple <i>y</i> in the field, that is, linearly independent over ℚ modulo "
            "the real algebraic numbers, and every integer radix <i>b</i> ≥ 2, the first <i>N</i> "
            "fractional-part vectors of successive powers of <i>b</i> times <i>y</i> have joint rectangle "
            "discrepancy</p>" + mathblock(CAP_TWO_RATE, "square root of one plus log log 4N over N") +
            "<p>with constants depending on <i>y</i> and <i>b</i>. Discrepancy is the supremum, over "
            "axis-aligned boxes, of the absolute difference between the fraction of visits and the box volume.</p>"),
        scope=(
            "<p>The direct rectangle-moment method removes the harmonic logarithms of the earlier rate "
            "(GF-126) and is pointwise on a fresh selection of the field. The analytic inputs are published: the "
            "Fourier-decay theorem of Baker and Banaji, Li's uniform oscillatory-integral estimate for projective "
            "stationary measures, and the Erdős–Turán–Koksma inequality. Numerical Fourier exponents and a "
            "uniform effective onset are not claimed. Lean checks a Weyl-transfer implication for monomials.</p>")),
    dict(
        key="factorial-information", lead=("GF-141", "GF-110"), ids=("GF-141", "GF-110", "GF-122"), lean_from="GF-122",
        title="Information invariance for rational stages and the digits of e",
        short=("Rational radix stages of scaled error below one preserve [[finite-state-dimension|finite-state dimension]] and collision "
               "exponents. For <i>e</i>, the actual rational factorial source and its canonical digits have equal "
               "lower and strong finite-state dimension in every integer radix."),
        body=lambda: (
            "<p>Rational radix stages of scaled error less than one and sublinear stage count preserve both "
            "finite-state dimensions and the ordered collision exponents, with errors of either sign across "
            "stages. In every integer radix, the rational factorial-stage string of <i>e</i> and the canonical "
            "digit string have equal lower and equal strong finite-state dimension, and their Shannon entropies "
            "differ by at most log 2.</p>"
            "<p>If each true word admits at most <i>K</i> arithmetic readings off an exceptional event of mass "
            "ε, and <i>Q</i> and <i>Q</i><sub><i>A</i></sub> are the collision probabilities of the word and of "
            "its arithmetic reading, then</p>" + mathblock(COLLISION_DISPLAY, "collision transfer inequality") +
            "<p>and the coefficient two on the exceptional exponent is sharp.</p>"),
        scope=(
            "<p>Lean proves the finite entropy split, the collision comparison and the exceptional-mass "
            "inequality. The factorial application and the signed-error version are written proofs. A positive "
            "lower information rate for the rational blocks of <i>e</i> is open, and with it any digit law for "
            "<i>e</i> from this transfer.</p>")),
    dict(
        key="combined-constraints", lead=("GF-87",), ids=("GF-87", "GF-77", "GF-140"), lean_from="GF-87",
        title="Exact combined-constraint theorems",
        short=("Two hypotheses, each insufficient alone, can force an exact digit statistic. Two calibrated binary "
               "frontiers of one real force the word 100 to have frequency exactly 1/5."),
        body=lambda: (
            "<p>Suppose two monotone half-place binary lower frontiers converge to the same number. On the first, "
            "innovation 2 has lower frequency at least 2/5. On the second, the four raw triples 020, 021, 100 and "
            "101 have combined upper frequency at most 1/5. Then the word 100 has frequency 1/5 and the digit 1 "
            "has frequency 2/5. Either hypothesis alone permits the word 100 to be absent.</p>"
            "<p>A second example: if the digit 1 has lower frequency at least α and the interval [3/16, 13/16) "
            "has upper visit frequency at most 2ρ, then 1111 has lower frequency at least α − 3ρ.</p>"),
        scope=(
            "<p>The proofs give integer dual certificates with finite endpoint losses, a period-five equality "
            "example and separate countermodels. The same-limit hypothesis ties both inputs to one output. A "
            "finite mass envelope for marked correction lists (GF-140) supplies the sharp collision and entropy "
            "bounds for combining marked laws.</p>")),
)


def flagship_article(f, reg, headline=False):
    ids = f["ids"]
    meta = f'<div class="meta"><p class="small">Registry, proofs and evidence</p>{sources_html(ids, reg, f["lean_from"])}</div>'
    return (f'<article class="result" id="{f["key"]}"><div class="body"><h3>{f["title"]}</h3>{gl_links(f["body"](), 1)}'
            f'<details><summary>Scope, inputs and limits</summary>{gl_links(f["scope"], 1)}</details></div>{meta}</article>')


EARLIER_THEOREMS = (
    ("I", "Polynomial images of Stoneham numbers",
     "For coprime <i>b</i> ≥ 2 and <i>c</i> &gt; 2, every nonconstant rational polynomial of the Stoneham number "
     "α(<i>b</i>, <i>c</i>) is normal in base <i>b</i>, and the radix orbits of finitely many distinct positive powers are "
     "jointly uniformly distributed.", "kernel", "theorem-i-polynomial-images-of-stoneham-numbers"),
    ("II", "A normality switch for valuation-weighted series",
     "A valuation-weighted series is nonnormal with discrepancy tending to 1 when the weight is trivial and "
     "normal when it is not. The same schedules realize every prescribed limiting discrepancy in [0, 1].",
     "kernel+paper", "theorem-ii-a-normality-switch-for-valuation-weighted-series"),
    ("III", "Disjunctive but nonnormal multiplicative Lambert series",
     "For a nonprincipal real character χ, the series Σ χ(<i>m</i>)/(2<sup><i>m</i></sup> − 1) contains every "
     "binary word and yet is not normal, with the exact gap order of 1 − <i>D</i><sub><i>N</i></sub>.",
     "lean-paper", "theorem-iii-disjunctive-but-nonnormal-multiplicative-lambert-series"),
    ("IV", "Zero or one on a finite prime support",
     "A localized logarithm on a finite prime support is normal if some prime of the support does not divide the "
     "radix, and has discrepancy tending to 1 if every prime of the support divides it.", "kernel",
     "theorem-iv-zero-or-one-on-a-finite-prime-support"),
    ("V", "Discrepancy under translation and addition",
     "Translation changes finite discrepancy by exactly 1 − <i>D</i><sub><i>N</i></sub>(<i>z</i>) in the worst case, and the "
     "attainable limiting discrepancies of <i>x</i>, <i>y</i> and <i>x</i> + <i>y</i> are exactly "
     "max(0, α + β − 1) ≤ γ ≤ 1 − |α − β|.", "kernel",
     "theorem-v-discrepancy-under-translation-and-addition"),
)
EARLIER_EVIDENCE = {"kernel": ("lean",), "kernel+paper": ("lean", "paper"), "lean-paper": ("lean+paper",)}


def results_page_content(results):
    reg = by_id(results)
    key = ev_key(("lean", "lean+paper", "paper", "computation", "external", "conditional", "open"))
    earlier = []
    for roman, title, text, kind, anchor in EARLIER_THEOREMS:
        marks = " ".join(ev(s) for s in EARLIER_EVIDENCE[kind])
        earlier.append(
            f'<li><div class="name">Theorem {roman}. {title}</div>'
            f'<div class="what">{text}</div><div class="more">{marks} · '
            f'{repo_link("docs/principal-results.md#" + anchor, "Full statement and scope")}</div></li>')
    return reg, key, "".join(earlier)


# ---------------------------------------------------------------------------
# overview

FRAMEWORK_STEPS = (
    ("[[arithmetic-representation|Arithmetic representation]]",
     "A series, product, continued fraction or rational approximation, with its coefficients, denominators and "
     "prime divisors."),
    ("Convergence dynamics",
     "Where approximations resolve digits. Scaled errors and integer-prefix corrections record exact carries."),
    ("Information transfer",
     "Word certificates, entropy, [[finite-state-dimension|finite-state dimension]] and collision bounds pass from arithmetic states to "
     "canonical digits."),
    ("Constraint synthesis",
     "Exact rational certificates and marked laws combine across expansions. Countermodels mark what stays "
     "undetermined."),
    ("Intrinsic classification",
     "[[normal-and-simply-normal|Normality]], nonnormality, quantitative frequencies and [[discrepancy|discrepancy]], or a rigorous [[barrier-identifiers|barrier]]."),
)

OBJECTIVE_GROUPS = (
    ("Establish normality", ("ST-01", "ST-05", "LS-01", "GF-101", "GF-126")),
    ("Establish nonnormality", ("GF-44", "GF-66", "GF-116", "GF-117", "CC-52")),
    ("Quantify digit distribution", ("OP-01", "GF-376", "CC-53", "GF-513", "GF-87", "GF-110", "GF-118", "GF-122", "GF-127", "GF-128")),
    ("Establish rigorous limitations", ("AC-11", "GF-80", "GF-92", "GF-123", "GF-130")),
)


def results_page(results, base):
    reg = by_id(results)
    _, key, earlier = results_page_content(results)
    decls, modules = library_counts()

    def entries(group):
        return '<ul class="plain">' + "".join(
            f'<li><a href="{r["id"].lower()}/index.html">{esc(r["id"])} · {esc(r["title"])}</a> '
            f'<span class="small">{ev(r["status"])}</span></li>' for r in group) + "</ul>"

    objectives = "\n".join(f"<h3>{esc(label)}</h3>{entries(reg[rid] for rid in ids)}"
                           for label, ids in OBJECTIVE_GROUPS)
    family_links = "".join(f'<li><a href="#{k.lower()}">{esc(label)}</a></li>'
                           for k, (label, _) in portal.FAMILIES.items())
    families = "\n".join(
        f'<details><summary>{esc(label)} ({sum(1 for r in results if r["id"].startswith(k + "-"))})'
        f'</summary><div id="{k.lower()}">{entries(r for r in results if r["id"].startswith(k + "-"))}</div></details>'
        for k, (label, _) in portal.FAMILIES.items())
    articles = "".join(flagship_article(f, reg) for f in FLAGSHIPS)
    evid = evidence_dl(1)
    toc = [("principal", "Principal results"), ("earlier", "Earlier theorems"), ("notation", "Notation"),
           ("evidence", "Evidence labels"), ("objectives", "By objective"), ("families", "By family")]
    body = f"""
<h1>Results</h1>
<p class="page-sub">What is proved, by objective and by family, with the evidence for each statement.</p>
<p class="jump"><a href="../catalogue/index.html">Browse by topic</a> · <a href="../declarations/index.html">Lean directory</a> · <a href="../progress/index.html">Progress</a> · <a href="../open-problems/index.html">Named problems</a> · <a href="../search/index.html">Search</a></p>
<ul class="rows two">
<li><div class="name"><a href="op-01/index.html">Addition spectrum</a></div><div>Necessity and realization for a fixed radix. {ev("lean")}</div></li>
<li><div class="name"><a href="ls-01/index.html">Localized logarithms</a></div><div>Finite support and the off-base prime criterion. {ev("lean")}</div></li>
<li><div class="name"><a href="gf-87/index.html">Combining observations</a></div><div>{ev("lean")} implication. Applying it to a named constant is {ev("conditional")} on both hypotheses for that real.</div></li>
<li><div class="name"><a href="gf-450/index.html">Euler’s product cubed</a></div><div>The formal identity and word coverage strengthen <a href="gf-04/index.html">GF-04</a>. See <a href="gf-442/index.html">written refinements</a> separately.</div></li>
</ul>
<p class="lede">The principal theorems, each with its scope, and a browser of all {len(results):,} registered results.</p>
<p>The registry labels the main claim. A result with a Lean label has a kernel-checked core, and its written inputs keep their own labels. Open conclusions are named as open next to the result they qualify.</p>
{key}

<h2 id="principal">Principal results</h2>
<p>Priority is provisional: a failed search for earlier statements does not prove novelty. {repo_link("notes/reviewers.md#relation-to-prior-work", "Literature comparisons")}</p>
{articles}

<h2 id="earlier">Earlier theorems</h2>
<p>Five earlier theorems remain in force. Their full statements, with scopes, are on the {repo_link("docs/principal-results.md", "principal results page")} of the repository.</p>
<ul class="rows two">{earlier}</ul>

<h2 id="notation">Notation</h2>
<p>For a real number <i>x</i> and an integer radix <i>b</i> ≥ 2, <i>D</i><sub><i>N</i></sub>(<i>x</i>; <i>b</i>) is the {gl("discrepancy", "extreme interval discrepancy", 1)} of the first <i>N</i> fractional parts {{<i>b</i><sup><i>n</i></sup><i>x</i>}}, 0 ≤ <i>n</i> &lt; <i>N</i>: the supremum, over half-open intervals [<i>u</i>, <i>v</i>) ⊆ [0, 1), of the absolute difference between the proportion of those points in [<i>u</i>, <i>v</i>) and <i>v</i> − <i>u</i>. Write <i>D</i><sup>+</sup> for its limit superior. Then <i>x</i> is <em>{gl("normal-and-simply-normal", "normal", 1)}</em> in base <i>b</i> exactly when <i>D</i><sub><i>N</i></sub> → 0.</p>
<p><em>{gl("normal-and-simply-normal", "Simple normality", 1)}</em> asks only that each digit 0, …, <i>b</i> − 1 has limiting frequency 1/<i>b</i>. A number is <em>{gl("disjunctive", "disjunctive", 1)}</em> when every finite word occurs. The distinctions matter: a number can be disjunctive and have <i>D</i><sub><i>N</i></sub> → 1. {repo_link("docs/survey.md#distribution-terminology", "Full terminology")} · <a href="../glossary/index.html">Glossary</a></p>

<h2 id="evidence">Evidence labels</h2>
<dl class="terms">{evid}</dl>
<p class="small">{gl("cross-provider-adversarial-review", "Cross-model review", 1)} is not independent human peer review. {link("../verification/index.html", "What verification covers")}</p>

<h2 id="browse">Browse every registered result</h2>
<p>{len(results):,} registered results, {decls:,} named Lean declarations and {modules:,} Lean source modules. Each registry entry links its proof and, where available, its formal statement and exact reproduction script. {repo_link("docs/results.md", "Complete result registry")} · {repo_link("docs/theorems.md", "Lean declaration directory")} · {repo_link("docs/survey.md", "Detailed mathematical survey")}</p>
<h3 id="objectives">By research objective</h3>
{objectives}
<h3 id="families">By mathematical family</h3>
<ul class="cols">{family_links}</ul>
{families}
"""
    return page(f"Results · {SITE_TITLE}", body, depth=1,
                description="Principal theorems, notation and a browser of all registered results by objective, "
                            "family and evidence.",
                canonical=f"{base}results/", current="results", toc=toc)


EVIDENCE_GLOSSARY = {
    "lean": "kernel-verified", "lean+paper": "lean-supported-paper-proof", "paper": "paper-proof",
    "external": "external-input", "conditional": "conditional", "computation": "finite-certificate",
    "open": "open-evidence",
}


def evidence_dl(depth) -> str:
    """The evidence-label definitions, each label linking to its glossary entry."""
    up = "../" * depth
    return "".join(
        f"<dt>{ev(s, up + 'glossary/index.html#term-' + EVIDENCE_GLOSSARY[s])}</dt><dd>{esc(EVIDENCE_HELP_TEXT[s])}</dd>"
        for s in ("lean", "lean+paper", "paper", "external", "conditional", "computation", "open"))


EVIDENCE_HELP_TEXT = {
    "lean": "Lean checks the stated conclusion.",
    "lean+paper": "A written deduction uses a designated formal statement. Its arithmetic inputs keep their own evidence scope.",
    "paper": "A complete written argument, with any external assumptions identified.",
    "external": "A named theorem from a published source or a separately identified preprint, used as a black box.",
    "conditional": "The conclusion requires the stated hypothesis.",
    "computation": "An exact check on a stated finite range, or an observed statistic with a recorded precision and sample.",
    "open": "The stated conclusion is unresolved.",
}


# ---------------------------------------------------------------------------
# progress

def status_cell(value, label=""):
    text = md_inline(portal.BENCH_DISPLAY[value], ids=False)
    dim = ' class="dim"' if value in ("open", "no_barrier_recorded") else ""
    return f'<td{dim} data-label="{esc(label)}">{text}</td>'


def reg_links_html(rids, limit=4):
    if not rids:
        return "—"
    shown = " ".join(result_link(r) for r in rids[:limit])
    return shown + (f' <span class="small">+{len(rids) - limit} more</span>' if len(rids) > limit else "")


def short_scope(scope):
    return "all bases" if scope == portal.BENCH_ALL_BASES else scope


def roster_table(entries):
    head = ("<tr><th scope=\"col\">ID</th><th scope=\"col\">Constant</th><th scope=\"col\">Scope</th>"
            "<th scope=\"col\">Normality</th><th scope=\"col\">Simple</th><th scope=\"col\">Disjunctive</th>"
            "<th scope=\"col\">Discrepancy</th><th scope=\"col\">Digit law</th><th scope=\"col\">Barrier</th>"
            "<th scope=\"col\">Evidence</th><th scope=\"col\">Registry</th></tr>")
    rows = []
    for e in entries:
        mark = ' <span class="small">(control)</span>' if e.get("cohort") == "control" else ""
        evidence = ev(e["evidence"]) if e["evidence"] in EVIDENCE else esc(e["evidence"])
        rows.append(
            f'<tr><th scope="row">{esc(e["id"])}</th><td class="name" data-label="">{md_inline(e["name"], ids=False)}{mark}</td>'
            f'<td class="dim" data-label="Scope">{esc(short_scope(e["radices_scope"]))}</td>'
            + status_cell(e["full_normality"], "Normality") + status_cell(e["simple_normality"], "Simple normality")
            + status_cell(e["disjunctivity"], "Disjunctive") + status_cell(e["discrepancy_status"], "Discrepancy")
            + status_cell(e["digit_frequency_status"], "Digit law") + status_cell(e["barrier_status"], "Barrier")
            + f'<td data-label="Evidence">{evidence}</td>'
            f'<td data-label="Registry">{reg_links_html(e["registry_ids"])}</td></tr>')
    return ('<div class="scroll" role="region" aria-label="Benchmark constants" tabindex="0">'
            f'<table class="records"><thead>{head}</thead><tbody>{"".join(rows)}</tbody></table></div>')


def progress_page(results, base, occurrence=None):
    c_data, f_data = portal.load_benchmarks()
    constants, families = c_data["constant"], f_data["family"]
    status_as_of = c_data["meta"].get("status_as_of", "")
    control = [e for e in constants if e["cohort"] == "control"]
    unresolved = [e for e in constants if e["cohort"] == "unresolved"]
    rows = portal.bench_cohort_counts(constants)
    obj_rows = "".join(
        f'<tr><th scope="row">{esc(label)}</th><td class="num" data-label="Controls (of {len(control)})">{len(ctrl)}</td>'
        f'<td class="num" data-label="Unresolved targets (of {len(unresolved)})">{len(unres)}</td>'
        f'<td class="num" data-label="By repository result">{len(repo)}</td>'
        f'<td class="num" data-label="By external input">{len(ext)}</td></tr>'
        for label, ctrl, unres, repo, ext in rows)
    decided = [e for e in unresolved if e["full_normality"] != "open"]
    quantitative = [e for e in unresolved if e["full_normality"] == "open"
                    and any(e[k] != "open" for k in ("simple_normality", "disjunctivity", "discrepancy_status",
                                                     "digit_frequency_status"))]
    barriers = [e for e in unresolved if e["barrier_status"] == "barrier_proved"]
    attached = {r for e in constants + families for r in e["registry_ids"]}
    supporting = [r for r in results if r["id"] not in attached]

    cats = []
    for key, label in portal.BENCH_CATS:
        mine = [e for e in constants if e["category"] == key]
        if mine:
            cats.append(f'<h3 id="cat-{key.replace("_", "-")}">{esc(label)} ({len(mine)})</h3>{roster_table(mine)}')
    fam_rows = "".join(
        f'<tr><th scope="row"><a href="../families/{e["id"].lower()}/index.html">{esc(e["id"])}</a></th>'
        f'<td>{md_inline(e["name"], ids=False)}</td>'
        f'<td>{md_inline(e["open_frontier"])}</td><td>{reg_links_html(e["registry_ids"][:6])}</td></tr>'
        for e in families)
    toc = [("objectives", "By objective"), ("how", "How to read the counts"), ("new", "New classifications"),
           ("quantitative", "Quantitative gains"), ("families", "Arithmetic families"),
           *([("occurrence", "Occurrence benchmarks")] if occurrence else []), ("barriers", "Barriers"),
           ("roster", "The 50 constants")]
    occurrence_html = (f'''<h2 id="occurrence">Occurrence benchmarks</h2>
{site_occurrence.section_html(occurrence)}''' if occurrence else "")
    body = f"""
<h1>Research progress</h1>
<h2 id="later">Selected results through 14 December 2026</h2>
<p><a href="../results/gf-512/index.html">Eventual binary digit counts</a> and <a href="../results/gf-513/index.html">infinitely frequent excess</a> for √2 and φ give lower bounds, not densities. For π and log 2, see the <a href="../results/gf-524/index.html">all-radix implication</a>, <a href="../verification/index.html#s">external inputs</a> and <a href="../results/gf-530/index.html">sharpness example</a>.</p>
<h2>Current benchmark</h2><p>The original cohorts are fixed. The counts below include the Lambert results and overlap across objectives.</p>
<p class="lede">Status as of {esc(status_as_of)}. The {gl("benchmark-constants", "benchmark", 1)} fixes {len(constants)} classical constants and {len(families)} arithmetic families, and the roster is never changed to improve the statistics.</p>
<p>The status of a benchmark changes only when a registered result or a named published theorem establishes it, never because of a finite computation, a conditional theorem or a heuristic.</p>

<h2 id="objectives">Progress by objective</h2>
<div class="scroll" role="region" aria-label="Progress by objective" tabindex="0"><table class="records">
<thead><tr><th scope="col">Objective</th><th scope="col" class="num">Controls (of {len(control)})</th><th scope="col" class="num">Unresolved targets (of {len(unresolved)})</th><th scope="col" class="num">By repository result</th><th scope="col" class="num">By external input</th></tr></thead>
<tbody>{obj_rows}</tbody></table></div>
<p class="small">Objective 4 counts constants with a proved barrier. {repo_link("docs/benchmarks/progress.md", "The generated progress document")} keeps every per-radix record, the pre-program classification of each control and the counts by category.</p>

<h2 id="how">How to read the counts</h2>
<ul>
<li><strong>{gl("control-and-unresolved-cohorts", "Controls", 1)}.</strong> {len(control)} constants had their normality or nonnormality settled in the published literature, or can be read directly off an explicit lacunary expansion, before this project. They test the methods and do not measure progress.</li>
<li><strong>{gl("control-and-unresolved-cohorts", "Initially unresolved targets", 1)}.</strong> {len(unresolved)} constants were open in their scope radix when the roster was fixed. Counts here measure progress. A count is credited to a repository result when a qualifying property has a Lean, Lean-supported or paper-proof label, and to external input when every qualifying property rests on a named external theorem.</li>
<li><strong>Overlap.</strong> Objective counts overlap: one constant can be nonnormal, in {gl("translation-kernel", "<i>K</i><sub><i>b</i></sub>", 1)} and simply normal at once.</li>
</ul>

<h2 id="new">New intrinsic classifications</h2>
<p>Of the {len(unresolved)} initially unresolved constants, {len(decided)} now have a proof of nonnormality in the stated radix. The three Lambert sums have strict discrepancy bounds. Their exact word probabilities do not identify an exact maximum discrepancy.</p>
<p>Stefan Ringer’s <a href="https://hexagonmath.org/2612.01141v1">preprint</a> gives the ordinary result (BC-37) and the signed word law and nonnormality (BC-39). The <a href="../results/cc-51/index.html">odd-index specialization</a> (BC-38) and the <a href="../results/cc-52/index.html">strict one-bit comparisons</a> for BC-38 and BC-39 use that external transfer. Thus Objective 2 includes BC-39 in the repository column for its additional simple-normality result.</p>
{roster_table(decided)}

<h2 id="quantitative">Quantitative improvements</h2>
<p>Unresolved constants whose normality is still open but which now have a strict upper discrepancy bound or a word-frequency result: {len(quantitative)}. These are real information about the digits and not a classification.</p>
{roster_table(quantitative)}

<h2 id="families">Arithmetic-family progress</h2>
<p>The {len(families)} {gl("benchmark-families", "families", 1)} group series and constructions by arithmetic mechanism. Each row names the frontier that remains open; <a href="../families/index.html">each family has a page</a>.</p>
<div class="scroll" role="region" aria-label="Arithmetic families" tabindex="0"><table>
<thead><tr><th scope="col">ID</th><th scope="col">Family</th><th scope="col">Open frontier</th><th scope="col">Registry</th></tr></thead>
<tbody>{fam_rows}</tbody></table></div>

{occurrence_html}

<h2 id="barriers">Remaining barriers and supporting results</h2>
<p>{len(barriers)} of the {len(unresolved)} initially unresolved targets have a rigorous {gl("barrier-identifiers", "barrier", 1)} recorded: a statement that a named method class cannot decide the constant. <a href="../barriers/index.html">Barrier atlas</a> · {repo_link("docs/open-problems.md", "Open problems")}</p>
<p>{len(supporting)} of the {len(results):,} registered results are supporting lemmas or constructions that are not attached to a benchmark row. They matter because later results depend on them. {result_link("GF-01", "Start the registry")}</p>

<h2 id="roster">The 50 fixed constants</h2>
<p>Grouped by category. Open fields are shown in grey. Each record gives the status of the five distributional properties, the barrier status and the registry results behind them.</p>
<ul class="cols jump">{''.join(f'<li><a href="#cat-{k.replace("_", "-")}">{esc(l)}</a></li>' for k, l in portal.BENCH_CATS if any(e["category"] == k for e in constants))}</ul>
{''.join(cats)}
"""
    return page(f"Research progress · {SITE_TITLE}", body, depth=1,
                description="Progress on the 50 fixed benchmark constants and 27 arithmetic families, with "
                            "controls and unresolved targets kept separate.",
                canonical=f"{base}progress/", current="progress", toc=toc)


# ---------------------------------------------------------------------------
# framework

DISTINCTIONS = (
    ("Ordinary prefixes and moving windows", "A statement about the first <i>N</i> digits is not a statement about a window [<i>N</i>, <i>N</i> + <i>H</i>)."),
    ("All-prefix bounds and subsequential bounds", "A bound at every prefix is stronger than one along a subsequence."),
    ("Base <i>b</i> and base <i>b</i><sup><i>s</i></sup>", "Words in a power radix are blocks of the base radix, with alignment to account for."),
    ("Unmarked and clock-conditioned measures", "A law conditioned on a clock mark is a different measure from the unmarked law."),
    ("Arithmetic-source words and true digits", "A word of the arithmetic source becomes a digit word only after carries are accounted for."),
    ("Actual orbits and synthetic comparison trajectories", "A countermodel for a weaker information class need not be a countermodel for a stronger joint class."),
    ("Positive lower frequency and mere recurrence", "A word can occur infinitely often with lower frequency zero."),
    ("<i>D</i><sup>+</sup> &lt; 1 and <i>D</i><sub><i>N</i></sub> → 1", "A strict upper discrepancy bound is the opposite extreme from convergence to one."),
)

CONCLUSIONS = (
    ("Disjunctive and nonnormal.", "Every word occurs in signed <i>E</i><sub>+</sub>(8), which has a rigorous distributional bias.", ("GF-57", "GF-44")),
    ("Simply normal and nonnormal.", "The periodic binary word 0101… gives each digit frequency ½ and omits 00.", ()),
    ("Strict discrepancy below one and zero information rate.", "The same periodic example alternates between phases ⅓ and ⅔. Its limiting interval discrepancy is ⅔ and its finite-state dimension is zero.", ("CC-04",)),
    ("Positive lower finite-state dimension and nonnormality.", "A binary sequence generic for independent bits with one-probability ⅓ has positive Shannon entropy rate and biased one-frequency.", ("GF-103",)),
    ("Positive lower frequency for every fixed word.", "The word-dependent bounds for signed <i>E</i><sub>+</sub>(8) coexist with nonnormality and leave binary simple normality open.", ("GF-128",)),
)


def framework_page(results, base, figure):
    flow = gl_links("".join(f"<dt>{t}</dt><dd>{d}</dd>" for t, d in FRAMEWORK_STEPS), 1)
    concl = "".join(
        f"<li><strong>{t}</strong> {d} {' · '.join(result_link(i) for i in ids)}</li>" for t, d, ids in CONCLUSIONS)
    dist = "".join(f"<li><strong>{t}.</strong> {d}</li>" for t, d in DISTINCTIONS)
    toc = [("chain", "The chain of ideas"), ("combine", "Combining results"), ("distinct", "What conclusions distinguish"),
           ("figure", "Denominator growth"), ("records", "Where the records are")]
    body = f"""
<h1>Framework and method</h1>
<p class="lede">An arithmetic representation of a number is followed through convergence to the digits, information is transferred between the two, and exact constraints are combined across expansions.</p>

<h2 id="chain">From arithmetic to intrinsic digits</h2>
<dl class="terms">{flow}</dl>
<p>The Lambert argument uses arithmetic collisions and the carry law. The {gl("cap-two-and-cap-m", "cap-two", 1)} field uses effective selection and Fourier decay. Both reach intrinsic digit distributions through different arithmetic mechanisms.</p>
<figure class="research-figure">
{mathblock(msup(mn("2"), mrow(mo("−"), mi("j"))) + mo("+") + msup(mn("2"), mrow(mo("−"), mi("j"))) + mo("=") + msup(mn("2"), mrow(mn("1"), mo("−"), mi("j"))), "two to the minus j plus two to the minus j equals two to the one minus j")}
<figcaption>Two sources arriving at the same binary place require one carry. The all-prefix result accounts for further carries and the infinite tail. {result_link("GF-116", "Collision and carry proof")}</figcaption>
</figure>

<h2 id="combine">Combining results</h2>
<p>Can positive results, negative restrictions and arithmetic constraints together force conclusions that none gives alone? Results combine only when they concern the same object. In particular, two valid limsup or liminf statements may concern different subsequences and then cannot be imposed together. The distinctions below are kept explicit in every theorem statement.</p>
<ul>{dist}</ul>

<h2 id="distinct">What the conclusions distinguish</h2>
<ul class="plain">{concl}</ul>

<h2 id="figure">Denominator growth on the binary logarithm frontier</h2>
<figure class="research-figure">
<picture><source media="(prefers-color-scheme: dark)" srcset="../{esc(figure['dark'])}">
<img src="../{esc(figure['light'])}" alt="{esc(figure['alt'])}" loading="lazy"></picture>
<figcaption>Exact reduced denominators on selected binary logarithm frontiers. The plot compares finite values of the natural log of each denominator divided by the digit position with reference rates from the proofs. {repo_link(f"docs/figures.md#{CONVERGENCE_FIGURE}", "Figure data and generator")}</figcaption>
</figure>

<h2 id="records">Where the records are</h2>
<ul class="plain">
<li>{repo_link("docs/framework.md", "Proof framework and dependency map")}</li>
<li>{repo_link("docs/atlas/convergence-frontiers.toml", "Convergence frontiers and observables")}</li>
<li>{repo_link("docs/atlas/expansions.toml", "Expansion atlas")} and <a href="../barriers/index.html">barrier atlas</a></li>
<li>{repo_link("docs/guide-newcomers.md", "A guided tour for newcomers")} and {repo_link("docs/guide-mathematicians.md", "how to check a theorem")}</li>
<li><a href="../tools/index.html">Tools</a>: the proof mechanisms of this framework, with their inputs and limits.</li>
</ul>
"""
    return page(f"Framework · {SITE_TITLE}", body, depth=1,
                description="How arithmetic representations, convergence dynamics, information transfer and "
                            "constraint synthesis fit together.",
                canonical=f"{base}framework/", current="framework", toc=toc)


# ---------------------------------------------------------------------------
# verification

def verification_page(results, base):
    decls, modules = library_counts()
    evid = evidence_dl(1)
    from site_features import trails
    toc = [("op-01", "Addition"), ("s", "π and log 2"), ("evidence", "Evidence labels"), ("covers", "What Lean checks"), ("reproduce", "Reproduce"),
           ("check", "Checking a theorem")]
    body = f"""
<h1>Verify</h1>
<p class="page-sub">Formal verification and reproducibility.</p>
{trails()}
<p class="lede">Read each evidence label together with its hypotheses. This page explains the labels, what the Lean kernel does and does not check, and how to rerun the checks.</p>

<h2 id="evidence">Evidence labels</h2>
<dl class="terms">{evid}</dl>
<p class="small">{gl("finite-digit-statistics", "Finite digit statistics", 1)} are finite measurements. They never establish a limit statement.</p>

<h2 id="covers">What Lean checks</h2>
<p>The library has {decls:,} named public theorems and lemmas in {modules:,} source modules. The Lean kernel checks the declarations listed in each verification map and nothing else. It does not check whether a Lean statement says what the prose claims, whether a written argument is complete, or whether a result is new. None of these has been checked by an independent human expert.</p>
<p>{ev("lean")} means the complete stated theorem is a Lean declaration that passed the kernel replay and the axiom audit, which permits <code>propext</code>, <code>Classical.choice</code> and <code>Quot.sound</code>. {ev("lean+paper")} means the named steps are Lean declarations and the remaining deduction is written.</p>
<p>{repo_link("docs/attribution.md", "What Lean verification does and does not establish")} · {repo_link("Audit.lean", "Axiom audit")} · {repo_link("docs/theorems.md", "Declaration directory")}</p>

<p class="small">Related glossary entries: {gl("hail-verification-gate", "the Hail verification gate", 1)}, {gl("cross-provider-adversarial-review", "cross-provider adversarial review", 1)}, {gl("result-identifiers", "result identifiers", 1)}.</p>

<h2 id="reproduce">Reproduce</h2>
<p>The repository pins Lean and Mathlib. With Elan installed, run these commands from the repository root.</p>
<pre><code>export PATH="$HOME/.elan/bin:$PATH"
scripts/verify.sh</code></pre>
<p>The script runs the exact-arithmetic tests, builds the library, audits the listed theorems for transitive axioms, checks the declaration directory and manifest against the compiled library, checks documentation links, result identifiers and figures, and replays every project module through the Lean kernel.</p>
<p>The documentation and the site check on their own:</p>
<pre><code>python3 scripts/portal.py check
python3 -B scripts/test_site.py
python3 scripts/site.py build --strict</code></pre>
<p>{repo_link("docs/verification.md", "Verification guide")} · {repo_link("notes/phase34/verification.md", "Phase 34 verification record")} · {repo_link(".github/workflows/lean.yml", "Hosted workflow")}</p>

<h2 id="check">Checking a theorem</h2>
<ol>
<li>Find the result in the {repo_link("docs/results.md", "registry")}. Read its statement, scope and evidence label.</li>
<li>Open the written proof it links. Inputs from the literature are named as external inputs.</li>
<li>For a Lean label, open the linked declaration and read the statement against the prose.</li>
<li>Run the exact computation, where one is linked, to reproduce its finite check.</li>
</ol>
<p>{repo_link("docs/guide-mathematicians.md", "A longer guide for mathematicians")} · {repo_link("docs/guide-formal-review.md", "A guide for Lean reviewers")}</p>
"""
    return page(f"Verification · {SITE_TITLE}", body, depth=1,
                description="Evidence labels, what the Lean kernel checks and how to reproduce the verification.",
                canonical=f"{base}verification/", current="verification", toc=toc)


# ---------------------------------------------------------------------------
# open problems

def open_page(results, base):
    reg = by_id(results)

    def cite(rid):
        if rid not in reg:
            raise ValueError(f"Unknown open-question reference {rid}")
        return link(f"../results/{rid.lower()}/index.html", rid) + " " + ev(reg[rid]["status"])

    toc = [("scope", "Scope"), ("constants", "Classical constants"), ("problems", "Ternary Stoneham"),
           ("limitations", "Proved limitations"), ("external", "External questions"),
           ("collaboration", "Corrections")]
    body = f"""
<h1>Open problems</h1>
<p class="page-sub">Open questions: what the proofs do not yet reach.</p>
<p class="lede" id="scope">Can a bound that grows with the number of digits force a positive share of them?
These are project targets as of 14 December 2026. The <a href="../open-problems/index.html">external problem registry</a>
records named questions and the sources for their literature status.</p>

<h2 id="constants">Classical constants</h2>
<h3 id="gap">Can π or log 2 avoid maximal discrepancy?</h3>
<p>{ev("open")} For <a href="../constants/pi/index.html">π</a> in base 16 or
<a href="../constants/log-2/index.html">log 2</a> in base 4, find a fixed ε &gt; 0 and infinitely many
<i>N</i> with {gl("discrepancy", "<i>D</i><sub><i>N</i></sub>", 1)} ≤ 1 − ε.
This would give <i>D</i><sup>−</sup> &lt; 1 and exclude membership in the
{gl("translation-kernel", "translation kernel", 1)}. A bound for all sufficiently large <i>N</i>
would give the stronger <i>D</i><sup>+</sup> &lt; 1.</p>
<p>{cite("GF-524")} In each fixed base <i>b</i> ≥ 2,
<i>N</i>(1 − <i>D</i><sub><i>N</i></sub>)/(log <i>N</i>)² → ∞ for both numbers.
The restricted-denominator inputs are due to Yu for π and Krisman for log 2.
The <a href="#limitations">sparse witness</a> explains the gap.</p>
<p><strong>Try one step.</strong> For one proportional window, bound the fraction of starts missed by the
base-4 matching shifts in {cite("GF-531")} or isolate the growing-lag term in the hexadecimal
repetition estimate in {cite("GF-533")}. A count growing faster than log <i>N</i> can still have density zero.</p>

<h3 id="ones">Can the binary one-count grow linearly?</h3>
<p>{ev("open")} For <a href="../constants/sqrt-2/index.html">√2</a> or
<a href="../constants/phi/index.html">the golden ratio φ</a>, let <i>C</i>(<i>N</i>) count ones among the first
<i>N</i> fractional binary digits. Can one show liminf <i>C</i>(<i>N</i>)/<i>N</i> &gt; 0?</p>
<p>{cite("GF-512")} Both are larger roots of monic irreducible integer quadratics. The formal bound gives
<i>C</i>(<i>N</i>) &gt; √(23<i>N</i>/10) eventually.
{cite("GF-513")} Infinitely often the count exceeds √(8<i>N</i>/π) + <i>N</i><sup>1/10</sup>/480.
Both right sides divided by <i>N</i> tend to zero.</p>
<p><strong>Try one step.</strong> Test the inference from counts alone. Put ones at the positions
⌈<i>j</i>²/4⌉ for positive integers <i>j</i> and zeros elsewhere. Check that duplicate positions affect
only the first few terms. This sequence clears both bounds with zero density. Which quadratic identity would exclude it?</p>

<h3 id="e">Can the factorial expansion of <i>e</i> give a positive information rate?</h3>
<p>{ev("open")} Prove that the binary factorial-stage string of <a href="../constants/e/index.html"><i>e</i></a>
has lower {gl("finite-state-dimension", "finite-state dimension", 1)} strictly above zero.
{cite("GF-110")} transfers the lower and upper dimensions to the canonical digits, but leaves their values unknown.</p>
<p><strong>Try one step.</strong> In the sampling countermodel of {cite("GF-534")}, identify which
continued-fraction denominator labels survive while the observation windows miss the orbit.
Look for one additional constraint involving the actual numerators of <i>e</i>.</p>

<h2 id="problems">A two-pair test for ternary Stoneham digits</h2>
<p>{ev("open")} For the ternary expansion of α(2, 3) = Σ<sub><i>j</i> ≥ 1</sub>
1/(3<sup><i>j</i></sup> · 2<sup>3<sup><i>j</i></sup></sup>), count adjacent pairs outside
{{00, 22}} and, separately, pairs other than 11. Can both counts be bounded below by ε<i>N</i>
for some ε &gt; 0 and every sufficiently large prefix of length <i>N</i>?</p>
<p>{cite("GF-364")} These two lower bounds together are equivalent to strict upper ternary discrepancy.
{cite("GF-416")} Each count divided by log <i>N</i> already tends to infinity. Even a count of order
√<i>N</i> would pass that test and still give zero density.</p>
<p><strong>Try one step.</strong> Use {cite("GF-417")} to compare just the count of 11 in the original
and stitched sequences. Bound the error after dividing by <i>N</i>, then try to bound the stitched proportion
away from one. See <a href="../open-problems/index.html#eop-01">Bailey and Borwein’s 2012 question</a>.</p>

<h2 id="limitations">What has been ruled out?</h2>
<p>{cite("GF-530")} The kernel-verified witness has the growing discrepancy gap above in every fixed radix
and still has <i>D</i><sub><i>N</i></sub> → 1 in bases 2 and 16. The extension to every power of two
uses a written argument and a finite step. These witnesses are separate from π and log 2.</p>
<p>{cite("GF-199")} For the specified nested log 2 ray sums cut at powers of two, at most one tail has
strong finite-state dimension below 1/2. A sequence of distinct such tails cannot have cost tending to zero.
<a href="../tools/index.html#tool-synthesis">Inspect the missing hypothesis</a>.</p>
<p>For another distinction, {cite("GF-134")} gives positive lower word frequencies for ordinary
<i>E</i>(2) and signed <i>E</i><sub>+</sub>(8) in every power-of-two base.
{cite("GF-231")} excludes simple normality of the signed value in base 16.
These were the project’s results at 12 December 2026. Binary simple normality of the ordinary value was then a separate question.</p>
<p><strong>Subsequent answer (14 December 2026).</strong> {cite("CC-51")} Using Stefan Ringer’s preprint
(Hexagon 2612.01141v1, 10 December 2026) as an external input, every finite binary word has a positive limiting frequency in the
ordinary Erdős–Borwein sum <i>E</i>(2) and in four related Lambert sums. {cite("CC-52")} Zeros strictly outnumber ones, so
<i>E</i>(2) and <i>E</i>(4) are not simply normal in binary or in any power-of-two base. {cite("CC-53")} Limiting discrepancies
and the critical squarefree mean carry follow. {cite("CC-54")} Taking digit limits first and increasing the stretch next, the zero frequencies tend to 1 for the three unsigned sums and 2/3 for both signed sums. These results give no convergence rates.
Normality of <i>E</i>(2) in a base unrelated to 2 is not decided here.</p>

<h2 id="external">Externally named problems</h2>
<p>The <a href="../open-problems/index.html">external registry</a> preserves each source, date and tracker
assessment separately from the project’s progress. Consult the
{repo_link("docs/open-problems.md", "project problem notes")} for additional targets and dated intermediate results.</p>

<h2 id="collaboration">Corrections and collaboration</h2>
<p>Report a missing reference, an earlier proof or a correction through
<a href="{REPO}/issues">GitHub issues</a>. Include the result or problem identifier, the exact claim and
a page or theorem number. {repo_link("CONTRIBUTING.md", "Contributing")}</p>
"""
    return page(f"Open questions · {SITE_TITLE}", body, depth=1,
                description="Open digit-distribution targets, adjacent theorems and proved limits of specific methods.",
                canonical=f"{base}open/", current="open", toc=toc)


# ---------------------------------------------------------------------------
# tools: shared source for docs/tools.md and /tools/

def load_tools():
    return tomllib.loads((ROOT / TOOLS_TOML).read_text(encoding="utf-8"))


def validate_tools(data, results):
    errors = []
    reg = by_id(results)
    for group in ("utility", "mechanism", "route"):
        if not data.get(group):
            errors.append(f"{TOOLS_TOML}: no {group} entries")
    if errors:
        return errors
    ids = {m["id"] for m in data["mechanism"]}
    uids = {u["id"] for u in data["utility"]}
    meta = data["meta"]
    if len(ids | uids) != len(data["utility"]) + len(data["mechanism"]):
        errors.append(f"{TOOLS_TOML}: duplicate mechanism or utility ID")
    for item in data["utility"] + data["mechanism"] + data["route"]:
        for value in item.values():
            if isinstance(value, str):
                for match in portal.ID_RE.finditer(value):
                    if match[0] not in reg:
                        errors.append(f"{TOOLS_TOML}: unknown result {match[0]}")
    for uid in ids | uids:
        if not re.fullmatch(r"[a-z0-9-]+", uid):
            errors.append(f"{TOOLS_TOML}: invalid ID {uid}")
    for m in data["mechanism"]:
        for rid in m["results"] + m.get("barriers", []):
            if rid not in reg:
                errors.append(f"{TOOLS_TOML}: mechanism {m['id']} cites unknown result {rid}")
        for path in m.get("computation", []):
            if not (ROOT / path).exists():
                errors.append(f"{TOOLS_TOML}: mechanism {m['id']} cites missing file {path}")
        if m.get("tool") and m["tool"] not in uids:
            errors.append(f"{TOOLS_TOML}: mechanism {m['id']} names unknown utility {m['tool']}")
    for u in data["utility"]:
        for rid in u.get("related", []):
            if rid not in reg:
                errors.append(f"{TOOLS_TOML}: utility {u['id']} cites unknown result {rid}")
        for field in ("command", "input", "reports", "guarantee", "fails", "cost", "stdout",
                      "example_input", "example_result"):
            if not u.get(field, "").strip():
                errors.append(f"{TOOLS_TOML}: utility {u['id']} is missing {field}")
        if "INPUT.json" in u.get("command", ""):
            errors.append(f"{TOOLS_TOML}: utility {u['id']} needs a real example")
        for field in ("code", "guide", "fixture"):
            if u.get(field) and not (ROOT / u[field]).is_file():
                errors.append(f"{TOOLS_TOML}: utility {u['id']} cites missing file {u[field]}")
    for r in data["route"]:
        if r["mechanism"] not in ids | uids:
            errors.append(f"{TOOLS_TOML}: route cites unknown mechanism {r['mechanism']}")
    for key in ("cli_script", "cli_note"):
        if not meta.get(key) or not (ROOT / meta[key]).is_file():
            errors.append(f"{TOOLS_TOML}: meta.{key} is missing")
    return errors


def mechanism_evidence(m, reg):
    return [(rid, reg[rid]["status"]) for rid in m["results"]]


def mechanism_lean(m, reg):
    manifest, _ = portal.load_manifest()
    out = []
    for rid in m["results"]:
        for name in reg[rid].get("lean", []):
            e = portal.resolve(name, manifest)
            if e and (e["label"], e["file"], e["line"]) not in [(a, b, c) for a, b, c in out]:
                out.append((e["label"], e["file"], e["line"]))
            if len(out) >= 3:
                return out
    return out


def mechanism_proofs(m, reg):
    seen, out = set(), []
    for rid in m["results"]:
        for proof in reg[rid]["proof"][:1]:
            if proof not in seen:
                seen.add(proof)
                out.append((rid, proof))
    return out


def tools_page(results, base):
    data = load_tools()
    errors = validate_tools(data, results)
    if errors:
        raise ValueError("\n".join(errors))
    reg = by_id(results)
    meta = data["meta"]
    script, note = meta["cli_script"], meta["cli_note"]
    utilities = {u["id"]: u for u in data["utility"]}

    def detail(rid):
        return link(f"../results/{rid.lower()}/index.html", rid)

    def prose(text):
        return portal.ID_RE.sub(lambda m: detail(m[0]), md_inline(text, ids=False))

    def index(items, prefix):
        return '<ul class="cols">' + "".join(
            f'<li><a href="#{prefix}{item["id"]}">{esc(item["name"])}</a></li>' for item in items) + "</ul>"

    util_html = []
    for u in utilities.values():
        sources = [repo_link(u.get("code", script), "Source"), repo_link(u.get("guide", note), "Usage and mathematics")]
        sample = ""
        if u.get("fixture"):
            # Small checked examples must also work offline and in previews
            # whose proof links target a revision preceding the UI changes.
            fixture = (ROOT / u["fixture"]).read_text(encoding="utf-8")
            sample = (f'<details><summary>Sample input · {esc(u["fixture"])}</summary>'
                      f'<pre><code>{esc(fixture)}</code></pre></details>')
        related = " · ".join(detail(r) for r in u["related"])
        if related:
            related = f'<details><summary>Related results ({len(u["related"])})</summary><p>{related}</p></details>'
        util_html.append(f"""<section class="tool" id="tool-{u['id']}">
<h3>{esc(u['name'])}</h3>
<p>{esc(u['question'])}</p>
<p class="small">{esc(meta['python'])}. {prose(u['cost'])}</p>
<pre><code>{esc(u['command'])}</code></pre>
<p class="sources">{' · '.join(sources)}</p>
{sample}
<p>{prose(u['example_input'])}</p>
<pre tabindex="0" role="region" aria-label="{esc(u['name'])} output"><samp>{esc(u['stdout'])}</samp></pre>
<p>{prose(u['example_result'])}</p>
<dl>
<dt>Guarantee</dt><dd>{prose(u['guarantee'])}</dd>
<dt>Where it fails</dt><dd class="limits">{prose(u['fails'])}</dd>
</dl>
<details><summary>Inputs and output fields</summary><p>{prose(u['input'])}</p><p>{prose(u['reports'])}</p></details>
{related}
</section>""")
    route_rows = []
    for r in data["route"]:
        target = ("#tool-" if r["mechanism"] in utilities else "#") + r["mechanism"]
        route_rows.append(
            f'<tr><th scope="row">{prose(r["have"])}</th>'
            f'<td data-label="Use"><a href="{target}">{prose(r["use"])}</a></td>'
            f'<td data-label="It can give">{prose(r["gives"])}</td>'
            f'<td class="dim" data-label="It stops at">{prose(r["stops"])}</td></tr>')
    mech_html = []
    for m in data["mechanism"]:
        evid = " · ".join(f'{detail(rid)} {ev(s)}' for rid, s in mechanism_evidence(m, reg))
        proofs = " · ".join(repo_link(p, f"{rid} proof") for rid, p in mechanism_proofs(m, reg))
        lean = " · ".join(repo_link(f"{f}#L{ln}", label) for label, f, ln in mechanism_lean(m, reg))
        comp = [repo_link(c, c.rsplit("/", 1)[-1]) for c in m.get("computation", [])]
        if m.get("tool"):
            comp.insert(0, link("#tool-" + m["tool"], utilities[m["tool"]]["name"]))
        barrier = " · ".join(detail(b) for b in m.get("barriers", []))
        mech_html.append(f"""<section class="tool" id="{m['id']}">
<h3>{esc(m['name'])}</h3>
<p>{prose(m['problem'])}</p>
<dl>
<dt>Inputs</dt><dd>{prose(m['inputs'])}</dd>
<dt>Assumptions</dt><dd>{prose(m['assumptions'])}</dd>
<dt>Conclusion</dt><dd>{prose(m['guarantee'])}</dd>
<dt>Applies to</dt><dd>{prose(m['families'])}</dd>
<dt>Worked example</dt><dd>{prose(m['example'])}</dd>
<dt>Known limits</dt><dd class="limits">{prose(m['limits'])} {barrier}</dd>
<dt>Tools</dt><dd>{' · '.join(comp)}</dd>
</dl>
<p class="sources">{evid}</p>
<p class="sources">{proofs}</p>
{('<details><summary>Lean declarations</summary><p>' + lean + '</p></details>') if lean else ''}
</section>""")
    toc = [("find", "Starting points"), ("run", "Runnable utilities"), ("tool-digits", "Eight bits"),
           ("tool-frontier", "Log 2 enclosure"), ("tool-synthesis", "Synthesis"),
           ("tool-arithmetic-research-engine", "Offline engine"), ("mechanisms", "Proof mechanisms")]
    body = f"""
<h1 id="find">Methods</h1>
<p class="page-sub">What do you have? Choose a proof mechanism or a utility by its input. The <a href="../framework/index.html">framework</a> explains how the methods fit together.</p>
<p class="lede">Try <a href="#tool-digits">eight binary digits</a> or a
<a href="#tool-frontier">rational enclosure of log 2</a>. Each example includes the command and selected output.</p>
<p>Choose among {len(data['route'])} starting points below, or browse
<a href="#run">{len(utilities)} executable utilities</a> and
<a href="#mechanisms">{len(data['mechanism'])} proof mechanisms</a>.</p>
<p>No tool here decides whether a given constant is normal. A finite measurement alone gives no limiting frequency.
<a href="../learn/index.html">See why with eight bits</a>.</p>
<div class="scroll" role="region" aria-label="Methods by starting point" tabindex="0"><table class="records stack">
<thead><tr><th scope="col">You have</th><th scope="col">Use</th><th scope="col">It can give</th><th scope="col">It stops at</th></tr></thead>
<tbody>{''.join(route_rows)}</tbody></table></div>
<p class="small">See the definitions of {gl("arithmetic-frontier", "convergence frontier", 1)},
{gl("carry-seam", "carry seam", 1)} and {gl("dither-barrier", "dither barrier", 1)}.
The {repo_link('notes/phase35/classical-compatibility.md', 'classical benchmark scan')} starts from a constant.
The {repo_link('notes/phase35/constraint-synthesis.md', 'constraint inventory')} lists missing hypotheses.</p>

<h2 id="run">Run a tool</h2>
<p>From the root of a <a href="{REPO}">repository checkout</a>, run the commands in order.
Output excerpts use … for omitted lines. See the {repo_link(note, 'command-line note')} for background.</p>
{index(utilities.values(), 'tool-')}
{''.join(util_html)}

<h2 id="mechanisms">Proof mechanisms</h2>
<p>Check the assumptions for your own expansion. The accompanying scripts illustrate or check parts of these arguments.</p>
{index(data['mechanism'], '')}
{''.join(mech_html)}
"""
    return page(f"Tools · {SITE_TITLE}", body, depth=1,
                description="Proof methods and runnable utilities with sample data, command output, guarantees and limits.",
                canonical=f"{base}tools/", current="tools", toc=toc,
                head_extra=['<script src="../assets/copy.js" defer></script>'])


# ---- docs/tools.md --------------------------------------------------------

def md_text(text: str) -> str:
    """Markdown rendering of a tools.toml text field: registry identifiers become links to docs/results.md."""
    return portal.ID_RE.sub(lambda m: f"[{m.group(0)}](results.md#{portal.anchor(m.group(0))})", text)


def tools_markdown(results):
    data = load_tools()
    reg = by_id(results)
    manifest, _ = portal.load_manifest()
    meta = data["meta"]
    script, note = meta["cli_script"], meta["cli_note"]
    out = [portal.GENERATED_NOTE.format(src=TOOLS_TOML).replace("scripts/portal.py", "scripts/site.py"),
           "# Mathematical tools\n",
           "Reusable proof mechanisms and small utilities that run on your own data. "
           f"Status: {meta['status_as_of']}.\n",
           "> **No tool here decides whether a given constant is normal.** Each proof mechanism proves a stated "
           "conclusion under stated hypotheses, for the families named. Each utility reports exact facts about the "
           "finite data you give it. A finite computation is never evidence for a limit statement.\n",
           "[Find a method](#find-a-method) · [Run a tool](#runnable-utilities) · "
           "[Proof mechanisms](#proof-mechanisms) · "
           "[Site page](https://eldernos.github.io/MathematicsResearch/tools/)\n",
           "Proof mechanisms are theorems and methods with a written proof, and some with Lean declarations. "
           "Runnable utilities are finite computations that check, tabulate or demonstrate. Both link to the "
           "registry results they rest on.\n"]
    out.append("## Find a method\n")
    out.append("| You have | Use | It can give | It stops at |\n| --- | --- | --- | --- |")
    for r in data["route"]:
        anchor = next((u["name"] for u in data["utility"] if u["id"] == r["mechanism"]), None) or \
            next(m["name"] for m in data["mechanism"] if m["id"] == r["mechanism"])
        out.append(f"| {md_text(r['have'])} | [{r['use']}](#{portal.slug(anchor)}) | {md_text(r['gives'])} | "
                   f"{md_text(r['stops'])} |")
    out.append("")
    out.append("The [classical benchmark scan](../notes/phase35/classical-compatibility.md) starts from a constant. "
               "The [constraint inventory](../notes/phase35/constraint-synthesis.md) links its representations to available tools and missing hypotheses.\n")
    out += ["## Runnable utilities\n",
           f"The utilities use {meta['python']}. Exact flags and output fields are in the [command-line note](../{note}).\n"]
    for u in data["utility"]:
        out.append(f"### {u['name']}\n")
        out.append(f"{u['question']}\n")
        out.append(f"```sh\n{u['command']}\n```\n")
        if u.get("fixture"):
            out.append(f"[Sample input](../{u['fixture']})\n")
        out.append(f"Selected output (… marks omitted lines)\n\n```text\n{u['stdout']}\n```\n")
        out.append(f"- **Resources.** {md_text(u['cost'])}")
        out.append(f"- **Input.** {md_text(u['input'])}")
        out.append(f"- **It reports.** {md_text(u['reports'])}")
        out.append(f"- **Guarantee.** {md_text(u['guarantee'])}")
        out.append(f"- **Where it fails.** {md_text(u['fails'])}")
        out.append(f"- **Example.** {md_text(u['example_input'].rstrip('.'))}. {md_text(u['example_result'])}")
        out.append(f"- [Script](../{u.get('code', script)})")
        if u.get("guide"):
            out.append(f"- [Usage, mathematics and caveats](../{u['guide']})")
        if u.get("related"):
            out.append("- **Related results.** " + " · ".join(md_text(r) for r in u["related"]))
        out.append("")
    out.append("## Proof mechanisms\n")
    out.append(f"{len(data['mechanism'])} mechanisms. Each states the inputs and assumptions that make its "
               "conclusion valid.\n")
    for m in data["mechanism"]:
        out.append(f"### {m['name']}\n")
        out.append(f"- **Problem.** {md_text(m['problem'])}")
        out.append(f"- **Inputs.** {md_text(m['inputs'])}")
        out.append(f"- **Assumptions.** {md_text(m['assumptions'])}")
        out.append(f"- **Guarantee.** {md_text(m['guarantee'])}")
        out.append(f"- **Applies to.** {md_text(m['families'])}")
        out.append(f"- **Worked example.** {md_text(m['example'])}")
        barrier = (" Barriers: " + " · ".join(md_text(b) for b in m["barriers"]) + ".") if m.get("barriers") else ""
        out.append(f"- **Known limits.** {md_text(m['limits'])}{barrier}")
        ev_txt = " · ".join(f"[{rid}](results.md#{portal.anchor(rid)}) ({EVIDENCE[s]})"
                            for rid, s in mechanism_evidence(m, reg))
        out.append(f"- **Evidence.** {ev_txt}")
        proofs = " · ".join(f"[{rid} proof](../{p})" for rid, p in mechanism_proofs(m, reg))
        out.append(f"- **Proofs.** {proofs}")
        lean = " · ".join(f"[`{label}`](../{f}#L{ln})" for label, f, ln in mechanism_lean(m, reg))
        out.append(f"- **Lean.** {lean or 'none for this mechanism'}")
        comp = " · ".join(f"[{c.rsplit('/', 1)[-1]}](../{c})" for c in m.get("computation", []))
        out.append(f"- **Exact computation.** {comp}")
        if m.get("tool"):
            name = next(u["name"] for u in data["utility"] if u["id"] == m["tool"])
            out.append(f"- **Runnable.** [{name}](#{portal.slug(name)})")
        out.append("")
    out.append("## Where the code lives\n")
    out.append(f"- Script: [`{script}`](../{script})")
    out.append(f"- Usage, mathematics, examples and caveats: [`{note}`](../{note})")
    out.append("- Underlying constraint machinery: [`scripts/phase29_constraint_synthesis.py`](../scripts/phase29_constraint_synthesis.py)")
    out.append("- Source of this page: [`docs/data/tools.toml`](data/tools.toml), rendered by `python3 scripts/site.py tools-doc`")
    out.append("- Related: [results](results.md) · [benchmark progress](benchmarks/progress.md) · [framework](framework.md) · [verification](verification.md)")
    return "\n".join(out).rstrip() + "\n"
