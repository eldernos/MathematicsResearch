"""Opening theorem, exact static section and routes into the reference."""
import portal
from site_theme import SITE_TITLE, DESCRIPTION, esc, ev, link, mathblock, page, repo_link


def spectrum():
    grid = []
    for i, label in enumerate(("0", "¼", "½", "¾", "1")):
        x, y = 76 + 75*i, 320 - 75*i
        grid.append(f'<path d="M{x} 20V320 M76 {y}H376" stroke="var(--rule)" fill="none"/>'
                    f'<text x="{x}" y="345">{label}</text><text x="54" y="{y+5}">{label}</text>')
    return f"""
<figure class="spectrum" aria-labelledby="caption">
<svg viewBox="0 0 408 385" role="img" aria-labelledby="graph" aria-describedby="limits caption">
<title id="graph">Possible limiting discrepancies of a sum</title>
<g fill="currentColor" text-anchor="middle">
{''.join(grid)}
<text transform="translate(21 170) rotate(-90)">Sum · c</text>
<text x="226" y="375">Second summand · b</text>
</g>
<polygon id="region" points="76,320 76,120 176,20 376,220 276,320" fill="var(--wash)" fill-opacity=".8" stroke="var(--plot)" stroke-width="2.5"/>
<path d="M76 20V320H376" fill="none" stroke="currentColor" stroke-width="1.5"/>
<line id="allowed" x1="226" x2="226" y1="320" y2="70" stroke="var(--point)" stroke-width="5"/>
<g fill="var(--point)" stroke="var(--bg)" stroke-width="2">
<circle id="lo" cx="226" cy="320" r="6"/><circle id="hi" cx="226" cy="70" r="6"/>
</g>
</svg>
<div id="adjust" hidden>
<div class="presets"><button type="button" data-pair="0,0">Both normal</button>
<button type="button" data-pair="0,30">One normal</button>
<button type="button" data-pair="20,30">Mixed example</button></div>
<div class="controls">
<label>First summand · a<input id="first" type="range" min="0" max="60" value="20"><output id="first-value" for="first">1/3</output></label>
<label>Second summand · b<input id="second" type="range" min="0" max="60" value="30"><output id="second-value" for="second">1/2</output></label>
</div></div>
<output id="limits" for="first second" aria-live="polite">a = 1/3, b = 1/2 → c ∈ [0, 5/6]</output>
<figcaption id="caption"><span class="fig-num">Fig. 1 · Addition spectrum.</span>
For fixed <i>a</i>, the shaded region contains every possible pair (<i>b</i>, <i>c</i>).
The marked segment gives the sum discrepancies at the selected <i>b</i>. No digits are sampled.</figcaption>
</figure>"""


def index_page(papers, base, results, figure, revision=""):
    reg = {r["id"]: r for r in results}
    decl = portal.resolve(reg["OP-01"]["lean"][0], portal.load_manifest()[0])
    proof = repo_link(decl["file"] + "#L" + str(decl["line"]), "Lean proof")
    formula = mathblock("<mi>max</mi><mo>(</mo><mn>0</mn><mo>,</mo><mi>a</mi><mo>+</mo><mi>b</mi>"
                        "<mo>−</mo><mn>1</mn><mo>)</mo><mo>≤</mo><mi>c</mi><mo>≤</mo><mn>1</mn>"
                        "<mo>−</mo><mo>|</mo><mi>a</mi><mo>−</mo><mi>b</mi><mo>|</mo>",
                        "c is between the maximum of zero and a plus b minus one, and one minus the absolute difference of a and b")
    def entry(rid, title, text):
        return (f'<section><h3>{link("results/"+rid.lower()+"/index.html",title)}</h3>'
                f'<p>{text}</p>{ev(reg[rid]["status"])} · <code>{rid}</code></section>')
    body = f"""
<div class="home-top">
<section>
<p class="kicker">Theorem B · Addition of normal numbers</p>
<h1>What happens when two normal numbers are added?</h1>
<p class="lede">Fix an integer base <i>r</i> ≥ 2. Even when both numbers are normal in this base, their sum can have <strong>any limiting discrepancy from zero to one</strong>.</p>
<div class="proof-links">{ev("lean")} <a href="results/op-01/index.html">Read Theorem B</a> {proof}
<a href="papers/10-discrepancy-arithmetic/paper.pdf">Paper X</a></div>
<p class="byline">Christopher Anderson · Independent Researcher<br>Developed with extensive AI assistance. Cross-model review is not independent human peer review. <a href="verification/index.html#op-01">Check the evidence</a></p>
<p><a href="results/index.html#notation">Discrepancy</a> measures the largest error between an interval’s share of radix shifts and its length. It tends to zero exactly for normal numbers.</p>
<p>More generally, suppose the two discrepancies tend to <i>a</i> and <i>b</i> in [0, 1]. The possible limits <i>c</i> for the sum are exactly</p>
{formula}
<p>Each allowed triple occurs for some pair of numbers. A particular sum need not have a limit.</p>
</section>
{spectrum()}
</div>
<div class="paths wide">
<section><h2><a href="results/index.html">Assess the results</a></h2><p>Which bounds hold for familiar numbers?</p>
<p class="small"><a href="constants/pi/index.html">π</a> and <a href="constants/log-2/index.html">log 2</a> · <a href="constants/sqrt-2/index.html">√2</a> and <a href="constants/phi/index.html">the golden ratio</a></p></section>
<section><h2><a href="tools/index.html">Use a method or tool</a></h2><p>Which digits does a rational enclosure fix?</p><p class="small"><a href="tools/index.html#find">Choose a tool by input</a></p></section>
<section><h2><a href="learn/index.html">Learn the concepts</a></h2><p>Why do four zeros and four ones tell us so little?</p><p class="small"><a href="learn/index.html">Work through 00101101</a></p></section>
</div>
<h2 id="headline-results" class="wide">Four questions about digits</h2>
<div class="home-list wide">
{entry("LS-01", "When does a series give a normal number?", "For a localized logarithm, one prime outside the prime divisors of the base suffices. The support must be finite.")}
{entry("GF-116", "How can arithmetic force a digit bias?", "In the squarefree Lambert sum at 4, collisions can force the upper frequency of binary ones below half.")}
{entry("CC-53", "How far from uniform can the shifts be?", "For the ordinary Erdős–Borwein value E(4), the limiting binary discrepancy lies in [0.1335, 0.1359], using Stefan Ringer’s digit law as an external input. The project’s earlier bound was at most 0.873994035096 (GF-376).")}
{entry("AC-11", "Can an algorithm recognize normality?", "Even for programs giving the digits of transcendental numbers with limiting binary discrepancy zero or one, no algorithm always distinguishes the two.")}
</div>
<p class="jump"><a href="catalogue/index.html">All {len(reg):,} results</a> · <a href="declarations/index.html">Lean declarations</a> · <a href="progress/index.html">Benchmark and later work</a></p>
<h2>Five classical constants</h2>
<p><a href="constants/pi/index.html">π</a> and <a href="constants/log-2/index.html">log 2</a> have a quantitative gap from maximal discrepancy in each fixed base. This still allows discrepancy to tend to one.</p>
<p>For <a href="constants/sqrt-2/index.html">√2</a> and <a href="constants/phi/index.html">φ</a>, compare eventual bounds with those attained infinitely often. For <a href="constants/e/index.html">e</a>, see which restrictions on denominators matter.</p>
<h2>Where the proofs stop</h2>
<p><a href="open/index.html">Open questions</a> · <a href="open-problems/index.html">Named problems in the literature</a></p>
<h2>Preprints and sources</h2>
<p><a href="papers/index.html">Publication index</a> · <a href="papers/s/index.html">The gap for π and log 2</a> · {repo_link("papers/CANDIDATES.md","Manuscript candidates")} · {repo_link("docs/history.md","Research history")}</p>
"""
    head = [f'<meta name="research-commit" content="{esc(revision)}">', '<script defer src="assets/spectrum.js"></script>']
    return page(SITE_TITLE, body, depth=0, description=DESCRIPTION, head_extra=head, canonical=base, current="home")
