"""Observed public editions, separate from approval and release records."""
import json
import re
import tomllib

import portal
from site_theme import REPO, SOURCE_REF, SITE_TITLE, esc, link, page


def records(root=portal.ROOT):
    data = tomllib.loads((root / "docs/data/postings.toml").read_text(encoding="utf-8"))
    ledger = tomllib.loads((root / "papers/alphaxiv-records.toml").read_text(encoding="utf-8"))["record"]
    ids, urls = set(), set()
    for record in ledger:
        if record["id"] in ids or record["alphaxiv"] in urls or not record["versions"]:
            raise ValueError("Duplicate or unversioned posting " + record["id"])
        ids.add(record["id"])
        urls.add(record["alphaxiv"])
    s = data["posted_only"]
    if (not re.fullmatch(r"https://www\.alphaxiv\.org/abs/[0-9]{4}\.[a-z0-9-]+", s["alphaxiv"])
            or not re.fullmatch("[0-9a-f]{64}", s["public_pdf_sha256"])
            or not re.fullmatch("[0-9a-f]{40}", s["draft_commit"]) or "release" in s):
        raise ValueError("Invalid public record or release information in posted-only catalogue")
    draft = portal.read_metadata(root / s["draft"])
    if not draft or draft["id"] != s["id"] or draft["version"] != s["draft_version"]:
        raise ValueError("Draft identity differs from posted-only catalogue")
    for r in ledger:
        if r["id"] in (s["id"], s["number"]) or r["alphaxiv"] == s["alphaxiv"]:
            if r["alphaxiv"] != s["alphaxiv"] or r["id"] not in (s["id"], s["number"]):
                raise ValueError("Conflicting public paper identity")
            s["incorporated"] = True
    return s, ledger, data["platform"]


def paper_s(base, s):
    url = s["alphaxiv"]
    title = s["title"]
    author = ", ".join(s["authors"])
    date = str(s["published"])
    source = f'{REPO}/blob/{s["draft_commit"]}/{s["draft"]}/'
    citation = f'{author}. {title}. alphaXiv {s["platform_version"]}, {date}.'
    bib = (f'@misc{{2612.radix-discrepancy-gap,\n  title = {{{title}}},\n  author = {{{author}}},\n'
           f'  year = {{{date[:4]}}},\n  publisher = {{alphaXiv}},\n  url = {{{url}}}\n}}')
    body = f"""
<h1>{esc(title)}</h1>
<p class="byline">{esc(author)} · {date} · {esc(s["track"])} · {esc(s["review"])}</p>
<p class="proof-links">{link(url, "Public record")} {link(url+".pdf", "Public PDF · "+s["platform_version"])}
<a href="../../verification/index.html#s">Verify the argument</a></p>
<h2>What the gap measures</h2>
<p>Write <i>D</i><sub>N</sub> for the extreme interval discrepancy of the first <i>N</i> radix shifts.
For π and log 2 in each fixed integer base at least two, <i>N</i>(1 − <i>D</i><sub>N</sub>)/(log <i>N</i>)² tends to infinity.
This leaves room for discrepancy to tend to one. Normality would require convergence to zero.</p>
<p><a href="../../results/gf-524/index.html">GF-524 · Kernel-verified implication</a> uses a condition on approximation by rationals with restricted denominators.
The applications use <strong>External input</strong> from the unrefereed preprints of Yin-Kai Yu (π, Lean 4.36.0) and Shawn Krisman (logarithms, Lean 4.34.1).</p>
<p><a href="../../results/gf-530/index.html">GF-530 · Kernel-verified sharpness</a> constructs a separate witness in bases 2 and 16.
The simultaneous extension to every power of two is a <strong>Paper proof</strong>.</p>
<h2>Cite the posted edition</h2>
<p>{link(url,citation)} Platform license setting · {esc(s["license"])}.</p>
<pre><code>{esc(bib)}</code></pre>
<details><summary>Public PDF identity and repository history</summary>
<p>SHA-256 observed on {date} for the public PDF <code>{s["public_pdf_sha256"]}</code>.</p>
<p>The repository’s {link(source+"paper.tex", "candidate source")} (project version {s["draft_version"]}) and
{link(source+"VERIFICATION.md","verification map")} are historical companions. The candidate PDF differs from the posted file.
The platform record alone grants no repository release or change of license.</p></details>
<p><a href="../index.html">All papers</a></p>"""
    metadata = {"citation_title": title, "citation_author": "Anderson, Christopher", "citation_publication_date": date.replace("-", "/"),
                "citation_pdf_url": url+".pdf", "citation_abstract_html_url": base+"papers/s/"}
    head = [f'<meta name="{k}" content="{esc(v)}">' for k,v in metadata.items()]
    data = {"@context":"https://schema.org","@type":"ScholarlyArticle","headline":title,"datePublished":date,
            "sameAs":[url],"author":{"@type":"Person","name":author},"creativeWorkStatus":s["review"]}
    head.append('<script type="application/ld+json">'+json.dumps(data).replace("<", "\\u003c")+"</script>")
    return page(f"{title} · {SITE_TITLE}", body, depth=2, description=title, head_extra=head,
                current="papers", canonical=base+"papers/s/")


def paper_p(base, rec, meta, info):
    url = rec["alphaxiv"]
    ver = rec["versions"][-1]
    title = meta["title"]
    author = ", ".join(meta["authors"])
    date = str(ver["published"])
    pver = ver.get("platform_version", info["version"])
    source = f'{REPO}/tree/{SOURCE_REF.get()}/papers/{ver["dir"]}'
    citation = f'{author}. {title}. alphaXiv {pver}, {date}.'
    slug_id = url.rstrip("/").rsplit("/", 1)[-1]
    bib = (f'@misc{{{slug_id},\n  title = {{{title}}},\n  author = {{{author}}},\n'
           f'  year = {{{date[:4]}}},\n  publisher = {{alphaXiv}},\n  url = {{{url}}}\n}}')
    sha = ver.get("public_pdf_sha256", "")
    body = f"""
<h1>{esc(title)}</h1>
<p class="byline">{esc(author)} · {date} · AI Track · Preprint, not peer reviewed</p>
<p class="proof-links">{link(url, "Public record")} {link(url+".pdf", "Public PDF · "+pver)}
{link(source, "Repository source")} <a href="../../results/gf-512/index.html">GF-512</a>
<a href="../../results/gf-513/index.html">GF-513</a></p>
<h2>Main bounds</h2>
<p>Let <i>x</i> be the larger real root of an irreducible monic quadratic over the integers, such as √2 or (1 + √5)/2,
and write <i>C</i><sub>1</sub>(<i>N</i>; <i>x</i>) for the number of ones in fractional binary positions 1 through <i>N</i>.
We prove <i>C</i><sub>1</sub>(<i>N</i>; <i>x</i>) &gt; √(23<i>N</i>/10) for all sufficiently large <i>N</i>
(<a href="../../results/gf-512/index.html">GF-512</a>), and
<i>C</i><sub>1</sub>(<i>N</i>; <i>x</i>) &gt; √(8<i>N</i>/π) + <i>N</i><sup>1/10</sup>/480 for infinitely many <i>N</i>
(<a href="../../results/gf-513/index.html">GF-513</a>).</p>
<p>The additive excess <i>N</i><sup>1/10</sup>/480 tends to infinity but vanishes after division by √<i>N</i>.
Positive lower density of ones and simple normality remain open. The underlying family bounds are kernel-verified in Lean 4
with no external arithmetic inputs; the written exposition and literature comparison have undergone cross-provider AI review only.</p>
<h2>Cite the posted edition</h2>
<p>{link(url, citation)} Platform license · {esc(info["license"])}.</p>
<pre><code>{esc(bib)}</code></pre>
<details><summary>Public PDF identity and repository companion</summary>
<p>SHA-256 verified on {date} (public PDF matches committed repository PDF): <code>{esc(sha)}</code>.</p>
<p>See the repository {link(source+"/VERIFICATION.md", "verification map")} and {link(source+"/LEDGER.md", "literature ledger")}.</p></details>
<p><a href="../index.html">All papers</a></p>"""
    metadata = {"citation_title": title, "citation_author": "Anderson, Christopher", "citation_publication_date": date.replace("-", "/"),
                "citation_pdf_url": url+".pdf", "citation_abstract_html_url": base+"papers/p/"}
    head = [f'<meta name="{k}" content="{esc(v)}">' for k, v in metadata.items()]
    data = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "headline": title, "datePublished": date,
            "sameAs": [url], "author": {"@type": "Person", "name": author}, "creativeWorkStatus": "Preprint, not peer reviewed"}
    head.append('<script type="application/ld+json">'+json.dumps(data).replace("<", "\\u003c")+"</script>")
    return page(f"{title} · {SITE_TITLE}", body, depth=2, description=title, head_extra=head,
                current="papers", canonical=base+"papers/p/")


def candidates():
    items = []
    for path in sorted((portal.ROOT / "papers").glob("candidate-*/metadata.toml")):
        meta = tomllib.loads(path.read_text(encoding="utf-8"))
        name = path.parent.name
        items.append(f'<li>{link(REPO+"/tree/"+SOURCE_REF.get()+"/papers/"+name, name)} · {esc(meta["title"])}</li>')
    return '<details><summary>Repository drafts by directory</summary><ul>' + "".join(items) + "</ul></details>"
