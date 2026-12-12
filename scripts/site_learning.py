"""Learning and benchmark entry points for the static catalogue."""

from site_catalogue import OBJECTIVES, publish_page, result_path, section, source_declaration
from site_theme import esc, gl, link, repo_link


def result(rid, text=None, depth=2):
    return link("../" * depth + result_path(rid), text or rid)


def constant_page(base, path, slug, name, bench, ids, manifest):
    heading = "e = exp(1)" if slug == "e" else name
    title = f"{heading} and its digits"
    body = f'<h1>{esc(title)}</h1><p>Benchmark {esc(bench["id"])}. Full normality is {esc(bench["full_normality"])}.</p>'
    rows = []
    subsections = []
    if slug in ("pi", "log-2"):
        discrepancy = gl("discrepancy", "Extreme interval discrepancy", 2)
        rows.append(("Every fixed integer b ≥ 2", "Discrepancy gap",
                     "N(1 − D<sub>N</sub>)/(log N)² → ∞ for the whole constant.",
                     f'{result("GF-524")} · {result("GF-530")} · {link("../../papers/s/index.html", "Paper S")}',
                     "Does the lower limit of discrepancy stay below 1?"))
        body += (f"<p>{discrepancy} measures the largest error in the proportion of radix shifts in an interval. "
                 "The gap is one minus that discrepancy. The scaled gap may diverge even if the discrepancy tends to 1.</p>")
        subsections.append(("Rational-affine transforms", [
            f'{result("GF-524", "The rational-affine transfer")} gives the scaled gap for nonzero rational multiples with rational shifts.'
        ]))
        if slug == "log-2":
            subsections.append(("Restricted prime support", [
                f'{result("LS-01", "Finite-prime localized series")} gives normality under an off-base prime condition. The full logarithm uses unrestricted support.',
                f'{result("GF-477", "Base-4 carry-overlap reduction")} identifies a separate missing arithmetic condition for the whole logarithm.'
            ]))
        subsections.append(("Finite measurements", [
            f'{result("GF-516", "Checked discrepancy at a finite prefix")} measures π in base 16 and log 2 in base 4.'
        ]))
    elif slug in ("sqrt-2", "phi"):
        root = "X² − 2" if slug == "sqrt-2" else "X² − X − 1"
        body += f"<p>The constant is the larger real root of {root}. Let A(N) count ones among its first N fractional binary digits.</p>"
        rows.extend([
            ("2", "Eventual count of ones", "A(N) &gt; √(23N/10) for all sufficiently large N.",
             result("GF-512"), "Is there a positive lower density of ones?"),
            ("2", "Strict excess at infinitely many cutoffs", "A(N) &gt; √(8N/π) + N<sup>1/10</sup>/480 infinitely often.",
             result("GF-513"), "How large an eventual lower bound is possible?")
        ])
        subsections.append(("Other root and transformed numbers", [
            f'{result("GF-512", "The ordered-root theorem")} relates nonzero digits of the larger root to nonmaximal digits of the conjugate. The orientation is part of the statement.'
        ]))
    else:
        exact = manifest["NormalityChecker.ComplementaryRadixBounds.euler_smooth23_floor_five_halves"]
        body += ("<p>For the rational approximation bound, fix a positive integer s and consider q = s·2<sup>u</sup>·3<sup>v</sup> "
                 "with u, v nonnegative integers. Write ‖t‖ for the distance of t to the nearest integer.</p>")
        rows.append(("Fixed cofactor and prime support {2, 3}", "Rational approximation to e",
                     "For each ε &gt; 0, all sufficiently large such q satisfy q‖qe‖ &gt; 5/2 − ε.",
                     source_declaration(exact), "Can one bound the frequency of a specified digit in a fixed base?"))
        subsections.append(("Restricted denominator families", [
            f'{result("GF-482", "Padé and prime-support estimates")} records the restricted approximation theorem and associated digit-window consequences.'
        ]))
        subsections.append(("Other arithmetic values", [
            f'{result("GF-450", "Euler’s product")}, the infinite product of factors 1 − b<sup>−k</sup>, is a different number from exp(1).'
        ]))

    body += '<h2 id="whole">Results for the whole constant</h2>'
    body += '<div class="scroll" role="region" aria-label="Results by base and quantity" tabindex="0">'
    body += '<table class="records stack"><thead><tr>' + ''.join(
        f'<th scope="col">{label}</th>' for label in ("Base or scope", "Quantity", "Checked statement", "Source", "Open question"))
    body += '</tr></thead><tbody>'
    for radix, quantity, statement, source, question in rows:
        body += (f'<tr><th scope="row">{esc(radix)}</th><td data-label="Quantity">{esc(quantity)}</td>'
                 f'<td data-label="Checked statement">{statement}</td><td data-label="Source">{source}</td>'
                 f'<td data-label="Open question">{esc(question)}</td></tr>')
    body += '</tbody></table></div>'
    for label, items in subsections:
        body += section(label, items)
    body += section("Related registry entries", [result(rid) for rid in ids])
    body += (f'<p>{repo_link("docs/benchmarks/classical-constants.toml", "Benchmark source and evidence")} · '
             '<a href="../../progress/index.html#roster">Full constant roster</a> · '
             '<a href="../../learn/index.html#objectives">Standing research objectives</a></p>')
    return publish_page(base, path, title, body, "progress")


def learn_page(base):
    def glossary(slug, label):
        return gl(slug, label, 1)

    body = f'''<h1>Learn how to read radix expansions</h1>
<p>Start with the binary digits <code>00101101</code>. A radix shift takes the fractional part after multiplication by the radix. In base 2 each shift moves the next digit into the first fractional place.</p>
<h2 id="words">From digits to overlapping words</h2>
<p>The prefix has four zeros and four ones. Its overlapping length-three words are <code>001</code>, <code>010</code>, <code>101</code>, <code>011</code>, <code>110</code> and <code>101</code>. The finite frequency of <code>101</code> is 2/6. <a href="../tools/index.html#tool-digits">Reproduce the count with the digit utility</a>.</p>
<p>After this prefix, one continuation repeats <code>01</code> forever. Both digits then have limiting frequency 1/2, and the word <code>00</code> has limiting frequency zero and occurs only in the prefix. Another continuation appends the binary expansion of any normal number, so every length-L word has limiting frequency 2<sup>−L</sup>. The finite prefix contributes only finitely many windows to either limit.</p>
<h2 id="frequencies">Occurrence and frequency</h2>
<p>Recurrence of a word means it occurs infinitely often. Positive lower frequency means its proportion of occurrences eventually stays above some positive constant. A number is {glossary("disjunctive", "disjunctive")} when every word occurs. Occurrence of every word forces recurrence of every word by considering arbitrarily long words containing it repeatedly. The binary Lambert series in {result("CC-46", "CC-46", 1)} is disjunctive even though its ones have limiting frequency zero.</p>
<p>{glossary("normal-and-simply-normal", "Simple normality")} requires limiting frequency 1/b for each digit in base b. Normality at a fixed order L requires limiting frequency b<sup>−L</sup> for each word of length L. Full normality requires this at every order.</p>
<h2 id="limits">Discrepancy and limits</h2>
<p>{glossary("discrepancy", "Extreme interval discrepancy")} D<sub>N</sub> is the largest absolute difference between the fraction of the first N radix shifts in a half-open interval and that interval’s length. Normality is equivalent to D<sub>N</sub> → 0. D⁻ denotes the lower limit, and D⁺ the upper limit.</p>
<p>The {result("OP-01", "addition spectrum", 1)} gives exactly the possible ordinary discrepancy limits of two numbers and their sum in a fixed radix. Its result page links the formal theorem and the human-readable proof.</p>
<h2 id="certificates">Certificates and obstructions</h2>
<p>A finite certificate checks its stated finite claim. A transfer theorem can prove a limiting statement after its hypotheses have been proved. See {result("GF-87", "the two-frontier word-frequency theorem", 1)} for an example, including countermodels for each hypothesis in isolation.</p>
<h2 id="objectives">Standing research objectives</h2>
<dl>
<dt id="normality">{OBJECTIVES["normality"]}</dt><dd>{result("LS-01", "Finite-prime localized normality", 1)}</dd>
<dt id="nonnormality">{OBJECTIVES["nonnormality"]}</dt><dd>{result("CC-46", "Disjunctive Lambert series with zero limiting frequency of ones", 1)}</dd>
<dt id="distribution">{OBJECTIVES["distribution"]}</dt><dd>{result("OP-01", "Exact addition spectrum", 1)}</dd>
<dt id="limitations">{OBJECTIVES["limitations"]}</dt><dd>{result("GF-62", "A barrier to polynomial digit forcing", 1)}</dd>
</dl>
<p>{repo_link("docs/research-objectives.md", "Definitions, implications and benchmark criteria")}</p>'''
    return publish_page(base, "learn/index.html", "Learn radix expansions", body, "learn")
