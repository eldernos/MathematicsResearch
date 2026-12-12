"""A first route from finite words to a theorem on limiting discrepancy."""

from site_theme import SITE_TITLE, ev, gl, page, repo_link


def learn_page(base):
    toc = [("shifts", "Radix shifts"), ("words", "Count words"), ("limits", "Infinite continuations"),
           ("recurrence", "Recurrence"), ("discrepancy", "Discrepancy"), ("proof", "Addition theorem")]
    body = f"""
<h1>What can eight digits tell us?</h1>
<p class="lede"><code>00101101</code> has four zeros and four ones. Now look for <code>101</code>.
It starts at positions 3 and 6. Is the sequence balanced?</p>

<h2 id="shifts">A shift moves the starting point</h2>
<p>Fix an integer base <i>b</i> ≥ 2. Write the fractional part of a real number <i>x</i> in base <i>b</i>,
using the expansion ending in zeros when there are two choices. Multiplying by <i>b</i> and taking
the fractional part drops the first digit. Repeat this <i>n</i> times to get the radix shift
{{<i>b</i><sup><i>n</i></sup><i>x</i>}}, where braces mean fractional part.</p>
<p>In binary, <code>0.00101101…</code> shifts to <code>0.0101101…</code> and then
<code>0.101101…</code>. A shift in [1/2, 1) starts with a one. A shift in [5/8, 6/8) starts with <code>101</code>.</p>

<h2 id="words">Count every overlapping word</h2>
<p>Start a three-digit window at every position where it fits. Counting
{gl("overlapping-and-aligned-words", "overlapping words", 1)} lets adjacent windows share two digits.</p>
<figure>
<pre aria-label="Complete triples at starts one through six">00101101
001
 010
  <strong>101</strong>
   011
    110
     <strong>101</strong></pre>
<figcaption>Eight single digits, six complete triples. The sample frequency of <code>101</code>
is 2/6 = 1/3. No window wraps around the right edge.</figcaption>
</figure>
<p><a href="../tools/index.html#tool-digits">Reproduce the counts and the five-shift discrepancy bounds</a>.</p>

<h2 id="limits">Choose an infinite continuation</h2>
<p>For a fixed word, count matches among the first <i>N</i> starts in the infinite expansion and divide by <i>N</i>.
A limiting frequency is the limit of those fractions as <i>N</i> grows. Here are three ways to continue the same eight bits.</p>
<ul>
<li><strong>Append zeros.</strong> The frequency of one tends to zero.</li>
<li><strong>Repeat the eight bits forever.</strong> Each digit has frequency 1/2. The two extra triples across a
period boundary are <code>010</code> and <code>100</code>. Thus <code>101</code> has frequency 2/8 = 1/4,
twice the uniform value 1/8.</li>
<li><strong>Append a normal binary expansion.</strong> Every fixed word keeps its limiting frequency from the tail.
Only finitely many starts precede the tail, so their contribution tends to zero.</li>
</ul>
<p>These examples distinguish {gl("normal-and-simply-normal", "three notions of normality", 1)}.</p>
<dl class="terms">
<dt>Simply normal</dt><dd>Each digit has limiting frequency 1/<i>b</i>.</dd>
<dt>Normal through order <i>k</i></dt><dd>Each length-<i>k</i> word has limiting frequency
<i>b</i><sup>−<i>k</i></sup>. Summing over extensions gives the shorter word laws too.</dd>
<dt>Normal</dt><dd>The word law holds for every fixed positive length in this base.</dd>
</dl>

<h2 id="recurrence">How often is infinitely often?</h2>
<p>A {gl("word-recurrence", "recurrent word", 1)} occurs infinitely often. For example, put ones at square positions
and zeros elsewhere. The first <i>N</i> places contain ⌊√<i>N</i>⌋ ones. They recur with frequency zero.
A {gl("lower-and-upper-word-frequency", "positive lower frequency", 1)} requires the proportion to stay above
some fixed positive number for all sufficiently large <i>N</i>.</p>
<p id="disjunctive">An expansion is {gl("disjunctive", "disjunctive", 1)} when every finite word occurs. To see how little that
requires, at stage <i>k</i> write 4<sup><i>k</i></sup> zeros followed by every binary word of length <i>k</i>.
Every word recurs. Even at the end of a stage, at most <i>k</i> · 2<sup><i>k</i>+1</sup> ones have appeared,
against at least 4<sup><i>k</i></sup> digits. During a zero block the proportion only drops. The one-frequency tends to zero.</p>

<h2 id="discrepancy">Compare an interval with its share of visits</h2>
<p>For each half-open interval [<i>u</i>, <i>v</i>) with 0 ≤ <i>u</i> &lt; <i>v</i> ≤ 1, take the fraction of shifts
with 0 ≤ <i>n</i> &lt; <i>N</i> in it. Subtract its length <i>v</i> − <i>u</i> and take the absolute value.
The supremum over all these intervals is the {gl("discrepancy", "extreme discrepancy", 1)} <i>D</i><sub><i>N</i></sub>.</p>
<p>For the periodic continuation, [5/8, 6/8) gets a quarter of the visits per period.
Its length is 1/8, so the discrepancy at every whole number of periods is at least 1/8.</p>
<p>The lower and upper limits <i>D</i><sup>−</sup> and <i>D</i><sup>+</sup> are the liminf and limsup
of these discrepancies. When they agree, the discrepancy converges.
Normality is equivalent to <i>D</i><sub><i>N</i></sub> → 0. At the opposite extreme the project writes
{gl("translation-kernel", "<i>K</i><sub><i>b</i></sub>", 1)} for the numbers with <i>D</i><sub><i>N</i></sub> → 1.</p>

<h2 id="proof">What happens when two normal numbers are added?</h2>
<p>{ev("lean")} Fix the base. For every <i>c</i> in [0, 1] there exist two numbers normal in that base
whose sum has limiting discrepancy <i>c</i>. The <a href="../results/op-01/index.html">addition spectrum (OP-01)</a>
gives both the restrictions and the constructions for arbitrary limiting discrepancies of the summands.
It does not assert that every individual sum has a limit.</p>
<p>{repo_link("notes/phase19/addition.md", "Read the proof")} ·
<a href="../search/index.html?q=exact_addition_spectrum">Find the Lean declaration</a></p>
<p>A {gl("finite-certificate", "finite certificate", 1)} settles just its stated finite claim.
Try the <a href="../tools/index.html#tool-frontier">log 2 enclosure</a> to see a seventh digit left undecided,
then see <a href="../open/index.html#limitations">why even a growing discrepancy gap can fall short</a>.</p>
<h2>Four research objectives</h2>
<dl class="objectives">
<dt id="normality">Establish normality</dt><dd><a href="../results/ls-01/index.html">Finite-prime support</a></dd>
<dt id="nonnormality">Establish nonnormality</dt><dd><a href="../results/gf-116/index.html">Squarefree Lambert digit bias</a></dd>
<dt id="distribution">Quantify distributions</dt><dd><a href="../results/op-01/index.html">The addition spectrum</a></dd>
<dt id="limitations">Establish limitations</dt><dd><a href="../results/ac-11/index.html">Undecidability for digit programs</a></dd>
</dl>
<p><a href="../glossary/index.html">Glossary</a> · <a href="../framework/index.html">Research framework</a> · <a href="../glossary/index.html#notation">Notation index</a></p>
"""
    return page(f"Learn · {SITE_TITLE}", body, depth=1, current="learn", toc=toc,
                description="Count overlapping words, distinguish recurrence from normality and follow discrepancy into the addition theorem.",
                canonical=f"{base}learn/")
