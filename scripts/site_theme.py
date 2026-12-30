"""Design system, page shell and inline helpers for the research site (scripts/site.py).

The site is plain static HTML and one stylesheet. It uses no external fonts, analytics or trackers. It uses
optional JavaScript for the spectrum, search, copying commands and filtering reference pages.
Body text uses a system serif stack for sustained reading. Navigation, labels and tables use the system sans stack.
Equations use native MathML. Colour is restrained: one ink-blue accent, a cool neutral surface, light and dark
schemes from ``prefers-color-scheme``. Evidence labels are small typographic marks (a square that is filled,
half filled, outlined, dotted or dashed) beside the label text, so the meaning never rests on colour.
"""

from __future__ import annotations

from contextvars import ContextVar
import html
import re

import portal

REPO = portal.REPO
RAW = "https://raw.githubusercontent.com/eldernos/MathematicsResearch"
BASE_URL = "https://eldernos.github.io/MathematicsResearch/"
DEFAULT_BRANCH = "main"
SOURCE_REF = ContextVar("site_source_ref", default=DEFAULT_BRANCH)
SITE_TITLE = "Arithmetic Digit Distributions"
DESCRIPTION = ("Research on normality, convergence dynamics and information in the radix expansions of "
               "explicit real numbers, with written proofs, Lean 4 formalization and exact computations.")
REVIEW_STATEMENT = ("Not peer reviewed. The written proofs, literature comparisons and priority statements have "
                    "been checked only by AI models from different providers; cross-model review is not "
                    "independent human peer review. The Lean kernel checks only the declarations listed in each "
                    "manuscript's verification map.")
AI_STATEMENT = ("The research was carried out with extensive AI assistance: mathematical exploration, proof "
                "development, Lean 4 formalization, computational verification, literature investigation and "
                "manuscript preparation were done largely by large language models from several providers, "
                "directed by the repository owner, who is responsible for its release.")

STYLE = """\
.result-blurb { overflow-wrap: anywhere; padding-inline-start: 1em; border-inline-start: .2em solid currentColor }
:root{color-scheme:light dark;--bg:#fcfbf7;--surface:#f1f2ed;--fg:#172330;--muted:#475563;--line:#d4d7d4;--rule:#aeb9c4;--link:#144c85;--visited:#5a3f8f;--accent:#144c85;--warn:#6b3500;--warnbg:#fbf0e0;--mark:#172330;--serif:Charter,"Bitstream Charter","Iowan Old Style","Sitka Text",Cambria,"Noto Serif",Georgia,serif;--sans:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;--mono:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
@media (prefers-color-scheme:dark){:root{--bg:#12171c;--surface:#1a2129;--fg:#e3e8ed;--muted:#a3afbb;--line:#2b3540;--rule:#4a5663;--link:#7dc0e8;--visited:#bba7ee;--accent:#7dc0e8;--warn:#f0c48a;--warnbg:#241d12;--mark:#e3e8ed}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scrollbar-color:var(--rule) var(--bg);accent-color:var(--accent);scroll-padding-top:1rem}
body{margin:0;background:var(--bg);color:var(--fg);font:1.125rem/1.62 var(--serif);font-kerning:normal;font-variant-numeric:lining-nums;overflow-wrap:break-word}
::selection{background:color-mix(in srgb,var(--accent) 30%,transparent)}
.wrap{max-width:77rem;margin:0 auto;padding:0 1.25rem}
a{color:var(--link);text-decoration:underline;text-decoration-thickness:.06em;text-underline-offset:.18em;text-decoration-color:color-mix(in srgb,currentColor 45%,transparent)}
a:visited{color:var(--visited)}a:hover{text-decoration-color:currentColor}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px;border-radius:2px}
.skip{position:absolute;left:-999px;top:0;background:var(--surface);padding:.5rem 1rem;font:600 .9rem var(--sans)}.skip:focus{left:0;z-index:10}
header.site{border-bottom:1px solid var(--line)}
header.site .wrap{display:flex;flex-wrap:wrap;align-items:baseline;gap:.2rem 2.25rem;padding-top:.75rem;padding-bottom:.45rem}
.brand{font:650 1.05rem/1.4 var(--serif);color:var(--fg);text-decoration:none;white-space:nowrap}.brand:visited{color:var(--fg)}
nav.primary ul{display:flex;flex-wrap:wrap;gap:0 1.15rem;list-style:none;margin:0;padding:0;font:500 .9rem/1.4 var(--sans)}
nav.primary a{display:inline-block;padding:.5rem 0;color:var(--muted);text-decoration:none;border-bottom:2px solid transparent}
nav.primary a:visited{color:var(--muted)}nav.primary a:hover{color:var(--fg)}
nav.primary a[aria-current=page]{color:var(--fg);border-bottom-color:var(--accent)}
.layout{display:block;padding-top:2rem}
.layout.has-toc{display:grid;grid-template-columns:minmax(0,1fr);gap:0 3.5rem}
nav.toc{font:.88rem/1.45 var(--sans);margin:0 0 1.5rem}
nav.toc p{margin:0 0 .3rem;font-weight:650;color:var(--muted)}
nav.toc ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:.1rem 1rem}
nav.toc a{display:inline-block;padding:.25rem 0;color:var(--muted);text-decoration:none}nav.toc a:visited{color:var(--muted)}nav.toc a:hover{color:var(--fg);text-decoration:underline}
@media (min-width:62em){.layout.has-toc{grid-template-columns:12.5rem minmax(0,1fr)}nav.toc{position:sticky;top:1.25rem;align-self:start;margin:0}nav.toc ol{display:block}nav.toc li{margin:0}nav.toc a{padding:.28rem 0}}
.content{min-width:0}
.content>*{max-width:44rem}
.content>.wide,.content>.scroll,.content>table,.content>.result,.content>.home-top{max-width:none}
h1,h2,h3,h4{font-family:var(--serif);line-height:1.22;text-wrap:balance;font-weight:650;margin:0}
h1{font-size:2.25rem;letter-spacing:-.012em;margin:0 0 .6rem}
h2{font-size:1.55rem;margin:3.2rem 0 .7rem;padding-top:1.4rem;border-top:1px solid var(--line)}
h2:first-child{border-top:0;padding-top:0;margin-top:0}
h3{font-size:1.22rem;margin:2rem 0 .45rem}
h4{font:650 .95rem/1.35 var(--sans);margin:1.4rem 0 .3rem}
sub,sup{line-height:0}
p{margin:.85rem 0}ul,ol{padding-left:1.35rem}li{margin:.3rem 0}
.lede{font-size:1.26rem;line-height:1.55;margin:.4rem 0 1rem}
.sub{font:1rem/1.5 var(--sans);color:var(--muted);margin:.2rem 0 1.2rem}
.byline,.small{font:.92rem/1.5 var(--sans);color:var(--muted)}
.byline{margin:.25rem 0 1rem}
.notice{background:var(--surface);border:1px solid var(--line);border-radius:2px;padding:.7rem 1rem;font:.92rem/1.5 var(--sans);margin:1.1rem 0}
.notice.warn{background:var(--warnbg);color:var(--warn)}
.pill{display:inline-block;border:1px solid var(--line);border-radius:2px;padding:0 .6rem;font:.82rem/1.6 var(--sans);color:var(--muted);margin:0 .35rem .25rem 0}
.scroll{overflow-x:auto;margin:1rem 0}
.scroll:focus-visible{outline-offset:-2px}
table{border-collapse:collapse;width:100%;font:.88rem/1.45 var(--sans);font-variant-numeric:tabular-nums}
caption{text-align:left;color:var(--muted);padding:.2rem 0 .5rem}
th,td{border-bottom:1px solid var(--line);padding:.45rem .6rem .45rem 0;text-align:left;vertical-align:top}
th{font-weight:650;color:var(--muted);border-bottom-color:var(--rule);white-space:nowrap}
td.num,th.num{text-align:right;padding-right:1rem}
td.dim{color:var(--muted)}
tbody th{color:var(--fg);white-space:normal;border-bottom-color:var(--line)}
pre{background:var(--surface);border:1px solid var(--line);border-radius:2px;padding:.75rem 1rem;overflow-x:auto;font:.84rem/1.55 var(--mono);margin:1rem 0}
code{font-family:var(--mono);font-size:.88em}
:not(pre)>code{background:var(--surface);border-radius:3px;padding:.05em .3em}
.math{font-family:"Cambria Math","STIX Two Math","Latin Modern Math",var(--serif);font-style:italic}
.mathblock{overflow-x:auto;overflow-y:hidden;padding:.5rem 0;margin:.5rem 0}
math{font-size:1.12em}
details{margin:.8rem 0}
summary{cursor:pointer;font:600 .92rem/1.5 var(--sans);color:var(--link);padding:.2rem 0}
summary:hover{text-decoration:underline}
details[open]>summary{margin-bottom:.4rem}
.ev{display:inline-flex;align-items:center;gap:.45em;font:600 .8rem/1.3 var(--sans);color:var(--muted);white-space:nowrap}
.ev::before{content:"";flex:none;width:.72em;height:.72em;border:1.5px solid var(--mark);box-sizing:border-box}
.ev-lean::before{background:var(--mark)}
.ev-lean-paper::before{background:linear-gradient(90deg,var(--mark) 50%,transparent 50%)}
.ev-finite::before{border-style:dotted}
.ev-conditional::before,.ev-open::before{border-style:dashed}
.ev-external::before{transform:rotate(45deg)}
.ev-open{opacity:.85}
.key{display:flex;flex-wrap:wrap;gap:.4rem 1.4rem;margin:.6rem 0 1.2rem;padding:0;list-style:none}
.key li{margin:0}
.result{display:grid;grid-template-columns:minmax(0,1fr);gap:.4rem 3rem;padding:1.6rem 0;border-top:1px solid var(--line)}
.result:first-of-type{border-top:0}
.result h3{margin:0 0 .5rem}
.result .body{max-width:44rem}
.result .body p{margin:.6rem 0}
.result .meta{font:.9rem/1.5 var(--sans);color:var(--muted)}
.result .meta p{margin:0 0 .5rem}
.result .meta ul{list-style:none;margin:0;padding:0}.result .meta li{margin:.15rem 0 .5rem}
@media (min-width:58em){.result{grid-template-columns:minmax(0,44rem) minmax(11rem,16rem)}.content>.result.stack{grid-template-columns:minmax(0,1fr)}}
.rows{list-style:none;margin:1rem 0;padding:0}
.content>.rows{max-width:44rem}.content>.rows.two{max-width:58rem}
.rows>li{display:grid;grid-template-columns:minmax(0,1fr);gap:.2rem 2rem;padding:.8rem 0;border-top:1px solid var(--line);margin:0}
.rows>li:last-child{border-bottom:1px solid var(--line)}
.rows .name{font:650 1rem/1.4 var(--serif)}
.rows .what{font-size:1rem;line-height:1.5}
.rows .more{font:.9rem/1.5 var(--sans);color:var(--muted)}
@media (min-width:50em){.rows.two>li{grid-template-columns:13rem minmax(0,1fr)}}
ol.flow{list-style:none;padding:0;margin:1.2rem 0;max-width:none}
ol.flow li{position:relative;margin:0;padding:0 0 1.15rem 1.5rem;border-left:1px solid var(--rule);font-size:1rem;line-height:1.5}
ol.flow li:last-child{padding-bottom:0;border-left-color:transparent}
ol.flow li::before{content:"";position:absolute;left:-.3rem;top:.45rem;width:.6rem;height:.6rem;border-radius:50%;background:var(--bg);border:1.5px solid var(--mark)}
ol.flow strong{display:block;font:650 1rem/1.4 var(--sans)}
@media (min-width:62em){ol.flow{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0 1.25rem}ol.flow li{padding:1rem 0 0;border-left:0;border-top:1px solid var(--rule);font-size:.94rem}ol.flow li:last-child{border-top-color:var(--rule)}ol.flow li::before{left:0;top:-.31rem}}
dl.terms dt{font-weight:650;margin-top:.9rem}dl.terms dd{margin:.1rem 0 0}
dl.objectives dt{font:650 1.05rem/1.4 var(--serif);margin-top:1.1rem}
dl.objectives dt{margin-bottom:.1rem}dl.objectives dd{margin:.15rem 0 0}
dl.objectives .small{display:block;margin-top:.15rem}
ul.plain{padding-left:1.2rem}
.cols{columns:2;column-gap:2.5rem;padding-left:1.2rem}.cols li{break-inside:avoid}
@media (max-width:40em){.cols{columns:1}}
.research-figure{margin:1.4rem 0;padding:.9rem 1rem;background:var(--surface);border-radius:2px;max-width:none}
.research-figure img{display:block;max-width:100%;height:auto}
.research-figure figcaption{font:.9rem/1.5 var(--sans);color:var(--muted);margin-top:.6rem;max-width:44rem}
.tool{padding:1.5rem 0;border-top:1px solid var(--line)}
.tool h3{margin-top:0}
.tool dl{display:grid;grid-template-columns:minmax(0,1fr);gap:.1rem 1.5rem;margin:.8rem 0;font-size:1rem;line-height:1.52}
.tool dt{font:650 .85rem/1.5 var(--sans);color:var(--muted);margin-top:.55rem}
.tool dd{margin:0}
@media (min-width:50em){.tool dl{grid-template-columns:9.5rem minmax(0,1fr)}.tool dt{margin-top:0;padding-top:.15rem}.tool dd{margin-bottom:.45rem}}
.tool .limits{background:var(--surface);border-radius:2px;padding:.55rem .8rem;margin:.2rem 0}
.tool .sources{font:.9rem/1.6 var(--sans);color:var(--muted)}
.gloss-controls{background:var(--surface);border:1px solid var(--line);border-radius:2px;padding:.8rem 1rem;margin:1.2rem 0;font:.92rem/1.5 var(--sans);max-width:none}
.gloss-controls[hidden]{display:none}
.gloss-row{display:flex;flex-wrap:wrap;gap:.6rem 1.2rem;align-items:flex-end;margin:.3rem 0}
.gloss-grow{flex:1 1 20rem}
.gloss-controls label{display:block;font-weight:650;color:var(--muted);margin-bottom:.2rem}
.gloss-controls input,.gloss-controls select,.gloss-controls button{font:1rem/1.4 var(--sans);color:var(--fg);background:var(--bg);border:1px solid var(--rule);border-radius:4px;padding:.4rem .6rem;min-height:2.5rem}
.gloss-controls input{width:100%}
.gloss-controls button{cursor:pointer;color:var(--link)}.gloss-controls button:hover{border-color:var(--accent)}
.gloss-controls p{margin:.5rem 0 0}
.gloss-az ul{display:flex;flex-wrap:wrap;gap:.15rem .3rem;list-style:none;margin:1rem 0;padding:0;font:600 .95rem/1 var(--sans)}
.gloss-az li{margin:0}
.gloss-az a,.gloss-az span{display:inline-block;min-width:2rem;padding:.5rem .35rem;text-align:center;border:1px solid var(--line);border-radius:4px;text-decoration:none}
.gloss-az span{border-style:dashed;color:var(--muted)}
.gloss-az a:hover{border-color:var(--accent)}
.gloss-topics{max-width:44rem}
.gloss-topic{font:650 1.02rem/1.4 var(--sans);margin:1.2rem 0 .1rem}
.gloss-letter>h2{margin-top:2.4rem}
.gloss{padding:1rem 0 .6rem;border-top:1px solid var(--line)}
.gloss[hidden],.gloss-letter[hidden]{display:none}
.gloss:target{background:color-mix(in srgb,var(--accent) 10%,transparent);outline:2px solid color-mix(in srgb,var(--accent) 55%,transparent);outline-offset:6px;border-radius:2px}
.gloss h3{margin:0 0 .3rem;font-size:1.2rem}
.gloss h3 a.anchor{color:var(--fg);text-decoration:none}.gloss h3 a.anchor:visited{color:var(--fg)}.gloss h3 a.anchor:hover{text-decoration:underline}
.gloss-tags{margin:.1rem 0 .4rem}
.gloss-short{margin:.3rem 0;font-size:1.05rem;line-height:1.55}
.gloss-dl{margin:.4rem 0;font-size:1rem;line-height:1.55}
.gloss-dl dt{font:650 .85rem/1.5 var(--sans);color:var(--muted);margin-top:.7rem}
.gloss-dl dd{margin:0}
@media (min-width:50em){.gloss-dl{display:grid;grid-template-columns:9.5rem minmax(0,1fr);gap:.15rem 1.5rem}.gloss-dl dt{margin-top:0;padding-top:.2rem}.gloss-dl dd{margin-bottom:.5rem}}
a.gl{text-decoration-style:dotted;text-decoration-color:currentColor}
.jump{font:.9rem/1.6 var(--sans)}
.dim{color:var(--muted)}
footer.site{border-top:1px solid var(--line);margin-top:4rem;padding:1.4rem 0 2.5rem;color:var(--muted);font:.88rem/1.55 var(--sans)}
footer.site p{margin:.4rem 0;max-width:52rem}
@media (max-width:40em){table.records thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}table.records,table.records tbody{display:block}table.records tr{display:block;padding:.8rem 0;border-bottom:1px solid var(--line)}table.records th[scope=row],table.records td{display:block;border:0;padding:.08rem 0;white-space:normal}table.records th[scope=row]{display:inline;font:700 .95rem var(--sans)}table.records td.name{display:inline;margin-left:.5rem;font-weight:600}table.records td::before{content:attr(data-label) ": ";color:var(--muted);font-weight:600}table.records td.name::before{content:""}table.records td:empty{display:none}table.records td.num{text-align:left;padding-right:0}table.records.stack th[scope=row]{display:block;margin-bottom:.15rem}}
@media (max-width:40em){nav.primary ul{gap:0 .85rem;font-size:.85rem}nav.primary a{padding:.4rem 0}header.site .wrap{padding-top:.6rem;padding-bottom:.2rem}body{font-size:1.0625rem}h1{font-size:1.75rem}h2{font-size:1.35rem;margin-top:2.4rem}.lede{font-size:1.14rem}.layout{padding-top:1.4rem}}
.opst{display:inline-flex;align-items:center;gap:.45em;font:600 .82rem/1.4 var(--sans);color:var(--fg);border:1px solid var(--rule);border-radius:2px;padding:0 .7rem;white-space:nowrap}
.opst::before{content:"";flex:none;width:.7em;height:.7em;border:1.5px solid var(--mark);box-sizing:border-box}
.opst-open::before{border-style:dashed}
.opst-partially-resolved::before{background:linear-gradient(90deg,var(--mark) 50%,transparent 50%)}
.opst-conditional::before{border-style:dotted}
.opst-internal-analogue-only::before{transform:rotate(45deg)}
.opst-resolved-with-formal-proof::before{background:var(--mark)}
.opst-resolved-in-written-proof::before{background:color-mix(in srgb,var(--mark) 55%,transparent)}
.op[hidden],tr.op-row[hidden]{display:none}
.op-tags{margin:.2rem 0 .6rem}
dl.terms .opst{margin-right:.4rem}
@media print{header.site nav,.skip,nav.toc,.gloss-controls,.gloss-az{display:none}body{background:#fff;color:#000}}
"""

STYLE += (portal.ROOT / "scripts/reference.css").read_text(encoding="utf-8")

NAV = (
    ("Start", "start/index.html", "start"),
    ("Results", "results/index.html", "results"),
    ("Constants", "constants/index.html", "constants"),
    ("Methods", "tools/index.html", "methods"),
    ("Papers", "papers/index.html", "papers"),
    ("Open problems", "open/index.html", "open"),
    ("Verify", "verification/index.html", "verify"),
)
# The navigation section of each page key, and the page that is each section's landing page.
SECTION = {"start": "start", "learn": "start", "glossary": "start", "about": "start",
           "results": "results", "catalogue": "results", "progress": "results", "search": "results",
           "groups": "results", "families": "results", "proofs": "results",
           "constants": "constants",
           "tools": "methods", "methods": "methods", "framework": "methods", "barriers": "methods",
           "papers": "papers",
           "open": "open", "open-problems": "open",
           "verification": "verify", "verify": "verify", "declarations": "verify", "history": "start"}
LANDING = {"start": "start", "results": "results", "constants": "constants", "methods": "tools",
           "papers": "papers", "open": "open", "verify": "verification"}
SITE_MAP = (
    ("Start", (("Where to begin", "start/index.html"), ("Eight digits", "learn/index.html"),
               ("Glossary", "glossary/index.html"), ("About", "about/index.html"), ("History", "history/index.html"),
               ("Retrospective", "retrospective/index.html"))),
    ("Results", (("Results", "results/index.html"), ("Catalogue", "catalogue/index.html"),
                 ("Subjects", "groups/index.html"), ("Families", "families/index.html"), ("Proofs", "proofs/index.html"),
                 ("Progress", "progress/index.html"),
                 ("Search", "search/index.html"))),
    ("Constants", (("All 50 constants", "constants/index.html"), ("π", "constants/pi/index.html"),
                   ("Log 2", "constants/log-2/index.html"), ("√2", "constants/sqrt-2/index.html"),
                   ("Golden ratio", "constants/phi/index.html"), ("e", "constants/e/index.html"))),
    ("Methods", (("Tools", "tools/index.html"), ("Framework", "framework/index.html"), ("Barriers", "barriers/index.html"))),
    ("Papers", (("Papers", "papers/index.html"),)),
    ("Open problems", (("Open questions", "open/index.html"), ("Literature problems", "open-problems/index.html"))),
    ("Verify", (("Verification", "verification/index.html"), ("Lean declarations", "declarations/index.html"))),
)

BUILD = ContextVar("site_build", default="")
EVIDENCE = {
    "lean": "Kernel-verified",
    "lean+paper": "Lean-supported paper proof",
    "paper": "Paper proof",
    "computation": "Finite certificate",
    "pending": "Formalization in progress",
    "withdrawn": "Withdrawn",
    "external": "External input",
    "conditional": "Conditional",
    "open": "Open",
}
EVIDENCE_CLASS = {
    "lean": "lean", "lean+paper": "lean-paper", "paper": "paper", "computation": "finite", "pending": "open",
    "withdrawn": "open", "external": "external", "conditional": "conditional", "open": "open",
}
EVIDENCE_HELP = {
    "lean": "Lean checks the stated conclusion.",
    "lean+paper": "A written deduction uses a designated formal statement. Its arithmetic inputs keep their own evidence scope.",
    "paper": "A complete written argument, with any external assumptions identified.",
    "external": "A named theorem from a published source or a separately identified preprint.",
    "conditional": "The conclusion requires the stated hypothesis.",
    "computation": "An exact check on a stated finite range, or an observed statistic with a recorded precision and sample.",
    "open": "The stated conclusion is unresolved.",
}


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def inline(text: str) -> str:
    """Escape text and render the *emphasis* and $tex$ spans that appear in abstracts."""
    out = esc(text)
    out = re.sub(r"\$([^$]+)\$", lambda m: f'<span class="math">{m.group(1)}</span>', out)
    return re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", out)


def md_inline(text: str, ids: bool = True) -> str:
    """Render the small markup of docs/data/tools.toml and benchmark text: *italic*, `code`, <sub>, <sup>,
    ``\\*`` for a literal asterisk, and linked registry identifiers."""
    out = esc(text).replace("\\*", "\u0000")
    out = re.sub(r"&lt;(/?)(sub|sup)&gt;", r"<\1\2>", out)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", out)
    out = out.replace("\u0000", "*")
    if ids:
        out = portal.ID_RE.sub(lambda m: result_link(m.group(0)), out)
    return out


def link(url, text) -> str:
    return f'<a href="{esc(url)}">{esc(text)}</a>'


def repo_link(path, label) -> str:
    return link(f"{REPO}/blob/{SOURCE_REF.get()}/{path}", label)


def result_link(rid, label=None) -> str:
    return repo_link(f"docs/results.md#{portal.anchor(rid)}", label or rid)


def gl(slug, label, depth=0) -> str:
    """First-use link from running text to the glossary entry ``slug`` (stable anchor #term-<slug>)."""
    return f'<a class="gl" href="{"../" * depth}glossary/index.html#term-{esc(slug)}">{label}</a>'


GL_LINK_RE = re.compile(r"\[\[([a-z0-9-]+)\|([^\]]+)\]\]")


def gl_links(text: str, depth=0) -> str:
    """Replace [[slug|label]] markers of already-escaped HTML by glossary links."""
    return GL_LINK_RE.sub(lambda m: gl(m.group(1), m.group(2), depth), text)


def ev(status, href=None) -> str:
    mark = f'<span class="ev ev-{EVIDENCE_CLASS[status]}">{esc(EVIDENCE[status])}</span>'
    return f'<a class="gl ev-link" href="{esc(href)}">{mark}</a>' if href else mark


def ev_key(statuses=("lean", "lean+paper", "paper", "computation", "external", "conditional", "open")) -> str:
    return '<ul class="key" aria-label="Evidence labels">' + "".join(f"<li>{ev(s)}</li>" for s in statuses) + "</ul>"


def mathblock(inner: str, label: str = "") -> str:
    aria = f' aria-label="{esc(label)}" role="group"' if label else ""
    return f'<div class="mathblock" tabindex="0"{aria}><math display="block">{inner}</math></div>'


def breadcrumbs(title, depth, page_key, crumbs=None, canonical=None) -> str:
    """Home, the navigation section and, below a section's landing page, the page itself."""
    if depth == 0 or (not crumbs and page_key not in SECTION):
        return ""
    up = "../" * depth
    if crumbs is None:
        section = SECTION[page_key]
        label, href, _ = next(n for n in NAV if n[2] == section)
        landing_dir = href.split("/")[0]
        landing = depth == 1 and (canonical.rstrip("/").endswith("/" + landing_dir) if canonical
                                  else page_key == LANDING[section])
        if landing:
            crumbs = [(label, None)]
        else:
            crumbs = [(label, up + href), (title.removesuffix(" · " + SITE_TITLE).split(" · ")[0], None)]
    items = [f'<li><a href="{up}index.html">Home</a></li>'] + [
        f'<li><a href="{esc(href)}">{esc(label)}</a></li>' if href else f'<li><span>{esc(label)}</span></li>'
        for label, href in crumbs]
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>\n'


def site_map(up) -> str:
    cols = "".join(f'<div><h2>{esc(head)}</h2><ul>'
                   + "".join(f'<li><a href="{up}{href}">{esc(label)}</a></li>' for label, href in links)
                   + "</ul></div>" for head, links in SITE_MAP)
    return f'<nav class="sitemap" aria-label="Site map">{cols}</nav>'


def page(title, body, *, depth, description, head_extra=(), canonical=None, current=None, toc=None,
         layout="prose", crumbs=None) -> str:
    up = "../" * depth
    canon = f'<link rel="canonical" href="{esc(canonical)}">' if canonical else ""
    extra = "\n".join(head_extra)
    page_key = current
    current = SECTION.get(current, current)
    def here(key):
        return ' aria-current="page"' if page_key == key else ""
    items = "".join(
        f'<li><a href="{up}{href}"' + (' aria-current="page"' if key == current else "") + f">{label}</a></li>"
        for label, href, key in NAV)
    trail = breadcrumbs(title, depth, page_key, crumbs, canonical)
    build = BUILD.get()
    revision = f' · Build <code>{esc(build[:10])}</code>' if build else ""
    if toc:
        toc_html = ('<nav class="toc" aria-label="On this page"><p>On this page</p><ol>'
                    + "".join(f'<li><a href="#{esc(i)}">{esc(label)}</a></li>' for i, label in toc)
                    + "</ol></nav>")
        inner = f'<div class="layout has-toc">{toc_html}<div class="content">\n{trail}{body}\n</div></div>'
    else:
        inner = f'<div class="layout"><div class="content">\n{trail}{body}\n</div></div>'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
{canon}
<link rel="stylesheet" href="{up}style.css">
{extra}
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="site"><div class="wrap">
<a class="brand" href="{up}index.html"{here("home")}>{esc(SITE_TITLE)}</a>
<div class="utilities">
<form class="quick-search" role="search" action="{up}search/index.html" method="get">
<label for="site-q" class="vh">Search the site</label>
<input id="site-q" name="q" type="search" placeholder="Search" autocomplete="off" maxlength="240">
<button type="submit">Search</button></form>
<a href="{REPO}">GitHub</a></div>
<nav class="primary" aria-label="Site"><ul>{items}</ul></nav>
<details class="menu"><summary>Menu</summary><nav class="primary" aria-label="Mobile"><ul>{items.replace('aria-current="page"', 'class="selected"')}</ul></nav></details>
</div></header>
<main id="main" class="wrap" tabindex="-1">
{inner}
</main>
<footer class="site"><div class="wrap">
{site_map(up)}
<p>{esc(REVIEW_STATEMENT)}</p>
<p>Corrections, missing references and questions: <a href="{REPO}/issues">GitHub issues</a>. Optional scripts run locally. No analytics or remote fonts.{revision}</p>
</div></footer>
</body>
</html>
"""
