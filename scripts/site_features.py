"""Edited introductions and proof trails for the research reference."""

from site_theme import SOURCE_REF, esc, link, mathblock, page, repo_link


# Line references were read against this public tree. Keep them paired with it
# when a site build points at a newer source revision. Moved from 3a5340bc to main at the Phase 77
# review merge after every line reference was compared and found unchanged.
CLAIM_REV = "3e7324e948eb47626f6522404768c04f7a8e159d"
PAPER_S = "https://www.alphaxiv.org/abs/2612.radix-discrepancy-gap"
PAPER_X = "https://www.alphaxiv.org/abs/2611.arithmetic-of-extreme-discrepancy"
PI_DRIVER = "scripts/phase61_lean_compositions/pi_composition/Phase61PiComposition.lean#L13"
LOG_DRIVER = "scripts/phase61_lean_compositions/log_composition/Phase61LogComposition.lean#L850"
COMPOSITIONS = "scripts/phase61_lean_compositions/README.md"
COMPOSITION_RECEIPT = "notes/phase61/w1-f1-lean-compositions-sol.md"
QUAD = "NormalityChecker/Phase58AllRadixQuadratic.lean#L1320"
EXCESS = "NormalityChecker/Phase58SaturationEndpoint.lean#L1768"
E_FLOOR = "NormalityChecker/ComplementaryRadixBounds.lean#L2089"
JACOBI = "NormalityChecker/JacobiTripleProduct.lean#L2521"
COVERAGE = "NormalityChecker/JacobiTripleProduct.lean#L2544"
ADDITION = "NormalityChecker/AdditionSpectrum.lean#L1486"
SHARPNESS = "NormalityChecker/Phase61DiscrepancySharpness.lean#L1296"
BRIDGE = "NormalityChecker/Phase60AllRadixDiscrepancy.lean#L284"
DISCREPANCY = "NormalityChecker/BinaryDiscrepancy.lean#L11"
ADD_NOTE = "notes/phase19/addition.md"
QUAD_NOTE = "notes/phase58/w1-c-allradix-quad-sol.md"


def source(path, label):
    token = SOURCE_REF.set(CLAIM_REV)
    try:
        return repo_link(path, label)
    finally:
        SOURCE_REF.reset(token)


def result(rid, label=None, depth=2):
    return link("../" * depth + f"results/{rid.lower()}/index.html", label or rid)


def term(slug, label):
    return link(f"../../glossary/index.html#term-{slug}", label)


def trail(fragment, label):
    return link(f"../../verification/index.html#{fragment}", label)


def reading(*links):
    return '<p class="proof-links">' + "".join(links) + "</p>"


def section(title, body):
    return f"<section><h2>{esc(title)}</h2>{body}</section>"


def introduction(question, text, *links):
    return section(question, text + reading(*links))


GAP = "N(1 − D<sub>N</sub>)/(log N)<sup>2</sup>"
EVENTUAL = "√(23N/10)"
FREQUENT = "√(8N/π) + N<sup>1/10</sup>/480"
EULER_PRODUCT = "the product of (1 − b<sup>−n</sup>) over n ≥ 1"
DEFINITION = (
    'For the first N fractional parts {b<sup>n</sup>x}, 0 ≤ n &lt; N, '
    'D<sub>N</sub> is the supremum over half-open intervals [u, v) in [0, 1) '
    'of the absolute difference between their observed fraction and their length.'
)
ADDITION_FORMULA = mathblock(
    "<mi>max</mi><mo>(</mo><mn>0</mn><mo>,</mo><mi>a</mi><mo>+</mo><mi>b</mi>"
    "<mo>−</mo><mn>1</mn><mo>)</mo><mo>≤</mo><mi>c</mi><mo>≤</mo><mn>1</mn>"
    "<mo>−</mo><mo>|</mo><mi>a</mi><mo>−</mo><mi>b</mi><mo>|</mo>",
    "Possible limiting discrepancies of the sum")
GAP_FORMULA = mathblock(
    "<mfrac><mrow><mi>N</mi><mo>(</mo><mn>1</mn><mo>−</mo><msub><mi>D</mi><mi>N</mi>"
    "</msub><mo>)</mo></mrow><msup><mrow><mo>(</mo><mi>log</mi><mi>N</mi><mo>)</mo>"
    "</mrow><mn>2</mn></msup></mfrac><mo>→</mo><mo>+</mo><mi>∞</mi>",
    "Normalized discrepancy gap tends to positive infinity")
GAP_SCOPE = (
    "For each fixed radix, the gap from one eventually exceeds every constant multiple of "
    "(log N)<sup>2</sup>/N. That scale shrinks to zero, so D<sub>N</sub> can still tend "
    "to one. Even a single prescribed positive digit frequency requires further evidence."
)


FEATURES = {
    "OP-01": introduction(
        "What can the sum of two normal numbers look like?",
        "<p>Fix an integer radix r ≥ 2. Write a and b for the ordinary limiting "
        + term("discrepancy", "discrepancies") + " of two reals, and c for that of their sum, all measured in radix r. "
        "For any a, b in [0, 1], exactly the following values of c can occur.</p>"
        + ADDITION_FORMULA +
        "<p>Putting a = b = 0 gives two normal summands for every prescribed c in [0, 1]. "
        "The summands may depend on c. An individual pair need not give a limit for its sum.</p>"
        "<p><strong>Kernel-verified.</strong> The inequalities already hold at every positive "
        "sample length. Conversely, mixing five rational orbit types produces a pair with "
        "the three prescribed limits. Classical generic-point theorems also give qualitative "
        "realization. Bergelson and Downarowicz obtained related inequalities for entropy. "
        "The cubic error rate and the choice of computable, algebraically independent inputs "
        "for computable target data have separate written proofs.</p>",
        link(PAPER_X, "Paper X, Theorems B and 5.1"), source(ADDITION, "Exact Lean statement"),
        source(ADD_NOTE, "Proof and prior work"), result("OP-02", "Quantitative construction"),
        trail("op-01", "Verify the two directions")),
    "LS-01": introduction(
        "Which finite prime supports produce a normal number?",
        "<p>Fix integers b ≥ 2 and s ≥ 1. For a finite set P of primes, let M(P) contain "
        "1 and every positive integer whose prime factors all lie in P. Sum "
        "1/(m<sup>s</sup>b<sup>m</sup>) over <em>all</em> m in M(P) to obtain X. "
        "A single prime p in P with p ∤ b suffices for X to be normal in base b. If "
        "every prime in P divides b, its discrepancy tends to one. Both are ordinary "
        "limits along all prefix lengths.</p><p>For b = 2, s = 1 and P = {3}, the sum "
        "includes m = 1, 3, 9, … . Allowing every positive m instead gives log 2. "
        "The proof takes N to infinity with P fixed. It supplies no uniform estimate "
        "for passing to all primes, and binary normality of log 2 remains open.</p>"
        "<p><strong>Kernel-verified.</strong> An off-base prime supplies arbitrarily fine "
        "orbit grids. The certificate controls the mass lost at each fixed grid precision.</p>",
        source("NormalityChecker/UnsignedNormality.lean#L198", "Lean dichotomy"),
        source("notes/unsigned-finite-support.md", "Proof on a fixed support"),
        link("../../constants/log-2/index.html", "The whole logarithm")),
    "GF-524": introduction(
        "How close to maximal discrepancy can π and log 2 come?",
        f"<p>Take x = π or x = log 2 and fix any integer b ≥ 2. {DEFINITION} Then</p>"
        + GAP_FORMULA + f"<p>{GAP_SCOPE}</p>"
        "<p><strong>Kernel-verified.</strong> If approximation by denominators supported on "
        "a fixed set of primes obeys the required lower bounds for every such set, long "
        "intervals of missed orbit visits become impossible. Packing the resulting visits "
        "gives the displayed limit. <strong>External input.</strong> Yin-Kai Yu proves the "
        "approximation estimate for π, and Shawn Krisman proves it for rational-affine "
        "logarithms of positive rationals other than one. Their pinned, unrefereed results "
        "are imported in the closed Lean drivers in GF-530.</p>",
        source(BRIDGE, "Lean transfer"), source("notes/phase60/w1-a-allradix-logpi-sol.md", "Proof"),
        source(PI_DRIVER, "π in Lean 4.36.0"), source(LOG_DRIVER, "log 2 in Lean 4.34.1"),
        result("GF-530", "Sharpness and closed proofs"), link(PAPER_S, "Public preprint S")),
    "GF-530": introduction(
        "Can the normalized gap diverge while discrepancy tends to one?",
        f"<p>Yes. Write R<sub>N</sub> = {GAP}. Give any positive nondecreasing G(N) → ∞. "
        "There exists a transcendental sparse real y satisfying the same denominator "
        "approximation condition as π and log 2. For y, R<sub>N</sub> → ∞ in every fixed "
        "radix. In bases 2 and 16 simultaneously, D<sub>N</sub> → 1 and "
        "R<sub>N</sub>/G(N) → 0 along all prefixes.</p>"
        "<p><strong>Kernel-verified.</strong> Lean constructs this denominator-form witness. "
        "Separate closed proofs import Yu in Lean 4.36.0 for π and Krisman in Lean 4.34.1 "
        "for log 2. The sparse witness limits what their approximation estimates alone "
        "can imply about these named constants.</p>"
        "<p><strong>Paper proof.</strong> A measure on sparse binary expansions gives a witness "
        "satisfying two-sided finite-prime inequalities and the slow upper rate in every "
        "fixed power-of-two base simultaneously. The paper credits Yu’s prime-part grouping. "
        "<strong>Finite certificate.</strong> Exact checks accompany this extension.</p>",
        source(SHARPNESS, "Lean witness"), source("notes/phase61/w1-p1-sharpness-twosided-astra.md", "Power-of-two proof"),
        source(COMPOSITIONS, "Closed named-constant statements"), link(PAPER_S, "Public preprint S"),
        trail("s", "Verify the inputs and conclusion")),
    "GF-512": introduction(
        "How many binary ones must a quadratic irrational have?",
        f"<p>Let x be the larger real root of a monic irreducible integer quadratic. "
        f"Among the first N fractional binary digits of x, strictly more than {EVENTUAL} "
        "are ones for every sufficiently large N. At the same cuts the smaller conjugate "
        "has that many zeros. Both √2 and φ are larger roots.</p>"
        "<p><strong>Kernel-verified.</strong> Bounds on pairs of nonzero positions on "
        "every interval combine with a 23/20 convolution estimate. They give a "
        "square-root bound in each radix, with a radix-dependent constant. In binary "
        "this improves the eventual leading coefficient available from the elementary "
        "pair bound √2. Positive lower density would require a bound linear in N.</p>"
        "<p><strong>Paper proof</strong> with a <strong>Finite certificate.</strong> "
        "The 435-leaf refinement gives a binary liminf of the one-count divided by √N "
        "strictly above √(585561)/500. The stated Lean transfer uses 23/20.</p>",
        source(QUAD, "Lean eventual bound"), source(QUAD_NOTE, "Pair-count proof"),
        result("GF-496", "435-leaf certificate"), result("GF-513", "Larger counts at unbounded cuts")),
    "GF-513": introduction(
        "How far above the square-root leading term do the counts get?",
        f"<p>For every ordered pair of roots x &gt; x′ of an irreducible integer quadratic "
        f"with leading coefficient a power of two (including one), infinitely many N "
        f"give more than {FREQUENT} fractional binary ones of x and more than the same "
        "number of fractional binary zeros of x′, at the same N. For √2 the other root "
        "is −√2. For φ it is 1 − φ.</p>"
        "<p><strong>Kernel-verified.</strong> The endpoint proof shows that the deviation "
        "of the pair counts from their limiting profile must recur. This produces a "
        "growing additive excess above the √(8N/π) term appearing in earlier binary "
        "limsup bounds. The proof uses no external arithmetic hypothesis. The all-large-N "
        "estimate and the 435-leaf paper refinement have different quantifiers. "
        "A limiting proportion of binary ones remains open for √2 and φ.</p>",
        source(EXCESS, "Lean excess at common cuts"),
        source("NormalityChecker/Phase58SaturationEndpoint.lean#L1795", "Dyadic-leading root hypotheses"),
        source("notes/phase58/w3-lean-saturation-sol.md", "Endpoint proof"),
        result("GF-512", "Eventual bound")),
    "GF-482": introduction(
        "How well can a restricted denominator approximate e?",
        "<p>Fix a positive integer s and let q = s·2<sup>u</sup>3<sup>v</sup> with "
        "u, v nonnegative integers. Write ‖t‖ for distance to the nearest integer. For "
        "every ε &gt; 0, all sufficiently large such q satisfy q‖qe‖ &gt; 5/2 − ε. "
        "Only the powers of 2 and 3 may vary outside the fixed cofactor. The cutoff may "
        "depend on s and ε.</p>"
        "<p><strong>Kernel-verified.</strong> Congruences for Padé denominators exclude "
        "overly accurate approximations in this family. As a digit consequence, every "
        "sufficiently late ternary block from position n + 1 through 2n contains adjacent "
        "unequal digits. Two alternating symbols already give transitions, so recurrence "
        "of all three digits and their limiting frequencies remain separate questions.</p>",
        source(E_FLOOR, "Lean restricted-denominator bound"),
        source("NormalityChecker/ComplementaryRadixBounds.lean#L2215", "Lean ternary consequence"),
        source("notes/phase53/w1-e-limit-transitions-astra.md", "Proof via Padé approximants"),
        link("../../constants/e/index.html", "Euler’s number")),
    "GF-04": introduction(
        "Later formal status of the Euler cube",
        f"<p>Let E<sub>b</sub> be {EULER_PRODUCT}. The original proof expressed its cube as "
        "a signed series supported at triangular numbers. GF-450 now identifies this series "
        "with the product in Lean for every integer b ≥ 2. Together with the series theorem "
        "this gives D<sub>N</sub> → 1 for the product cube. The exact binary word-coverage "
        "threshold also applies directly to the product.</p>"
        "<p><strong>Paper proof.</strong> The refined deficit asymptotic and the "
        "run-frequency laws in the original note have their own written arguments. The "
        "square uses an additional eigenform input. The cube is disjunctive, yet for "
        "every fixed L ≥ 1 each of the two extreme words 0<sup>L</sup> and (b − 1)<sup>L</sup> has frequency 1/2.</p>",
        source(JACOBI, "Kernel-verified product identity"), source(COVERAGE, "Kernel-verified coverage"),
        source("NormalityChecker/EulerPentagonal.lean#L464", "Series discrepancy limit"),
        source("notes/phase20/euler-product.md", "Original proofs"), result("GF-450", "Later formalization")),
    "GF-442": introduction(
        "When has every binary word of a given length appeared?",
        f"<p>Cube {EULER_PRODUCT} at b = 2. For a length L, count a word only when all its "
        "digits lie inside the first N fractional digits. For instance the first prefix "
        "containing all 32 five-bit words ends at N = 251. For each L ≥ 5 an exact "
        "triangular-number threshold decides this question at every N.</p>"
        "<p><strong>Kernel-verified.</strong> Lean proves the cutoff, exhibits a missing "
        "word one digit before it and shows that the largest covered length divided by "
        "log₂ N tends to 1/2. GF-450 transfers coverage from the series to the product. "
        "<strong>Paper proof.</strong> Attainment of the ±1/2 oscillation limits and the "
        "density refinements use additional arguments. Coverage records the first appearance "
        "of every word. Many words here have limiting frequency zero.</p>",
        source(COVERAGE, "Lean product coverage"), source("NormalityChecker/EulerCubeCoverage.lean#L1369", "Series threshold"),
        source("notes/phase48/w1-a-euler-exact-audit-sonnet.md", "Classification and proof"), result("GF-04")),
    "GF-450": introduction(
        "Which product has the triangular coefficient series?",
        f"<p>For every integer b ≥ 2 let E<sub>b</sub> denote {EULER_PRODUCT}. With "
        "T<sub>k</sub> = k(k + 1)/2, its cube is the sum over k ≥ 0 of "
        "(−1)<sup>k</sup>(2k + 1)b<sup>−T<sub>k</sub></sup>. This is Jacobi’s classical "
        "cube identity at q = 1/b. The formalization supplies the equality needed to apply "
        "digit theorems about the coefficient series to the actual product.</p>"
        "<p><strong>Kernel-verified.</strong> The identity and the exact binary coverage "
        "theorem both refer to the product itself. Euler’s number e = exp(1) and the "
        "Erdős–Borwein Lambert sum E(4) are different constants. The oscillation and "
        "frequency refinements for the product have separate written proofs.</p>",
        source(JACOBI, "Lean identity"), source(COVERAGE, "Lean application"),
        source("notes/phase48/r-jacobi-review-opus.md", "Proof review"),
        source("notes/phase20/euler-product.md", "Product and digit arguments"), result("GF-442")),
    "GF-376": introduction(
        "How far below one is the upper discrepancy of the ordinary Lambert value E(4)?",
        "<p>Let E(4) be the sum of 1/(4<sup>n</sup> − 1) over n ≥ 1. For its "
        "binary radix shifts let D<sup>+</sup> = limsup D<sub>N</sub>. Then "
        "D<sup>+</sup> ≤ 40323763451149019791161558151<wbr>/46137344000000000000000000000 "
        "≤ 0.873994035096. The decimal is rounded upward.</p>"
        "<p><strong>Paper proof.</strong> Width-12 occupancy and bounds on incoming carries "
        "limit how much orbit mass can lie in an interval. <strong>Finite certificate.</strong> "
        "The rational arc sweep checks the last optimization. The bound concerns the "
        "ordinary series in radix 2. By itself it leaves the binary one-frequency unresolved and "
        "does not transfer to a signed or squarefree Lambert variant.</p>"
        "<p><strong>Subsequent result (14 December 2026).</strong> Using Stefan Ringer’s word law as an external input, "
        "the limiting binary discrepancy of E(4) lies in [0.133510888463, 0.135868337935] and its zero frequency exceeds 1/2. "
        "GF-376 itself is unchanged.</p>",
        source("notes/phase45/w1-fg-partitions-lambert-sol.md", "Theorem 10 and proof"),
        source("scripts/phase45_fg_partitions_lambert_sol.py", "Exact rational replay"),
        result("GF-164", "Earlier 0.94785 bound"), result("CC-53", "Later limiting enclosure")),
    "GF-87": introduction(
        "When can two approximations determine a digit frequency?",
        "<p>Use two nondecreasing approximation sequences A and B for the same real x. "
        "For each sequence require 0 ≤ x − A<sub>n</sub> ≤ 2<sup>−n−1</sup> (and likewise "
        "for B). Put P<sub>n</sub> = ⌊2<sup>n</sup>A<sub>n</sub>⌋. Its raw innovation "
        "is P<sub>n+1</sub> − 2P<sub>n</sub>. On A the lower frequency of innovation 2 "
        "must be at least 2/5. On B the combined upper frequency of overlapping raw triples "
        "020, 021, 100 and 101 must be at most 1/5.</p>"
        "<p><strong>Kernel-verified.</strong> These inequalities force ordinary limiting "
        "frequencies 1/5 for the output word 100 and 2/5 for the output digit 1. Thus x "
        "is simply nonnormal in binary. On the first observation alone x = 2/3 can "
        "repeat 10 forever. On the second alone x = 1 can output all zeros. Both miss 100. "
        "Applying the theorem to a classical target requires proving both inequalities "
        "for that same target.</p>",
        source("NormalityChecker/CoupledInnovationCertificate.lean#L264", "Lean implication"),
        source("notes/phase30/convergence-dynamics.md#the-binary-certificate", "Proof and sharp examples")),
}


def facts(rows):
    headings = ("Base", "Quantity", "Checked statement", "Source", "Next open question")
    header = "".join(f'<th scope="col">{h}</th>' for h in headings)
    body = "".join("<tr>" + "".join(f'<td data-label="{h}">{cell}</td>' for h, cell in zip(headings, row)) + "</tr>"
                   for row in rows)
    return ('<div class="scroll" role="region" aria-label="Bounds for the whole constant" tabindex="0">'
            f'<table class="records stack"><caption>Bounds for the whole constant</caption><thead><tr>{header}'
            f"</tr></thead><tbody>{body}</tbody></table></div>")


def gap_target(is_pi):
    name = "π" if is_pi else "log 2"
    author, driver, version = (("Yu", PI_DRIVER, "4.36.0") if is_pi
                               else ("Krisman", LOG_DRIVER, "4.34.1"))
    text = f"<p>{DEFINITION} With x = {name}, every fixed integer b ≥ 2 satisfies</p>"
    text += GAP_FORMULA + f"<p>{GAP_SCOPE}</p>"
    text += reading(link(PAPER_S, "Public preprint S and proof"),
                    source(driver, f"Lean {version} statement for {name}"),
                    trail("s", "Worked verification trail"))
    text += facts([("Every fixed b ≥ 2", "Normalized gap",
                    f"{GAP} → +∞. Kernel-verified with {author}’s External input.",
                    result("GF-524") + " · " + result("GF-530"),
                    ("Is liminf D<sub>N</sub> &lt; 1 in binary or hexadecimal?" if is_pi else
                     "Is liminf D<sub>N</sub> &lt; 1 in base 4?"))])
    if is_pi:
        extra = section("Finite prefixes and component series",
                        "<p><strong>Finite certificate.</strong> A rational enclosure gives "
                        "D<sub>128</sub>(π; 16) ≤ 74927/100000. It concerns precisely 128 shifts. "
                        "Residues of a BBP component can agree with a sparse control even when "
                        "their digit distributions differ. Recovering the unadjusted Machin "
                        "tail checks the origin of the representation.</p>"
                        + reading(result("GF-516", "Finite prefix enclosure"),
                                  result("GF-533", "BBP components and Machin comparison")))
        comparison = "uπ + v for rational u ≠ 0 and rational v"
    else:
        extra = section("A normal subsum of log 2",
                        "<p>The identity log 2 = Σ<sub>m≥1</sub> 1/(m·2<sup>m</sup>) uses "
                        "all positive integers. Keeping only m whose prime factors lie in a "
                        "fixed finite set containing 3 gives a binary normal subsum. The proof "
                        "has no uniformity in the growing support.</p>"
                        + reading(result("LS-01", "Full finite-support theorem")))
        extra += section("Finite prefixes and carry comparisons",
                         "<p><strong>Finite certificate.</strong> The first 169 base-four "
                         "shifts satisfy D<sub>169</sub>(log 2; 4) ≤ 74645/100000. An "
                         "asymptotic carry criterion also compares translated series on a "
                         "Stoneham clock. Obtaining positive density of the required visits "
                         "for log 2 remains open.</p>"
                         + reading(result("GF-516", "Finite enclosure"),
                                   result("GF-531", "Carry reduction and missing estimate")))
        comparison = "u log s + v for rational u, s, v with u ≠ 0, s &gt; 0 and s ≠ 1"
    return text + section("Rational-affine images",
                          f"<p>The same limit holds for {comparison}, in each fixed base. "
                          "The imported approximation theorem is used before the digit "
                          "transfer.</p>" + reading(source(driver.split("#")[0], "Composed declarations"))) + extra


def quadratic_target(is_sqrt):
    name, other, polynomial = (("√2", "−√2", "X² − 2") if is_sqrt else
                               ("φ = (1 + √5)/2", "1 − φ", "X² − X − 1"))
    text = (f"<p>Let x = {name}, the larger root of {polynomial}, and let C(N) count ones "
            "in the first N <em>fractional</em> binary digits of x. Two strict lower "
            "bounds give different information about these prefixes.</p>")
    text += facts([
        ("2", "C(N)", f"For every sufficiently large N, C(N) &gt; {EVENTUAL}. Kernel-verified.",
         result("GF-512"), "Does C(N)/N have positive lower limit?"),
        ("2", "C(N)", f"For infinitely many N, C(N) &gt; {FREQUENT}. Kernel-verified.",
         result("GF-513"), "Is the limiting one-frequency 1/2?"),
        ("2", "liminf C(N)/√N", "Strictly greater than √(585561)/500. Paper proof with a Finite certificate.",
         result("GF-496") + " · " + result("GF-512"), "Can the 435-leaf transfer be formalized?"),
    ])
    text += reading(source(QUAD_NOTE, "Proof of the eventual bound"), source(QUAD, "Lean eventual statement"),
                    source("notes/phase58/w3-lean-saturation-sol.md", "Proof of the excess"),
                    source(EXCESS, "Lean excess statement"))
    text += section("The conjugate and the digit being counted",
                    f"<p>The simultaneous count for the smaller root {other} is a count of "
                    "binary zeros. The two estimates use the order of the roots and their "
                    "integral trace and norm. The larger root's zeros require a separate "
                    "opposite-orientation argument. Neither square-root estimate gives a "
                    "positive lower density.</p>" + reading(result("GF-527", "Reflected carries")))
    if is_sqrt:
        return text + section("Finite reflected-carry check",
                              "<p>For 2 − √2 the exact scan through 32,768 carry indices found "
                              "zero carries at 1, 4, 6, 9 and 10. This tests the opposite "
                              "orientation on a bounded range.</p>" +
                              reading(result("GF-534", "Finite certificate and obstruction")))
    return text + section("Ternary observations",
                          "<p><strong>Finite certificate.</strong> An exact scan through "
                          "cut 4,096 found 583 runs in the studied ternary exit pattern. "
                          "A proof of infinitely many ternary ones in φ would need a "
                          "recurrence argument beyond these finite exits.</p>" +
                          reading(result("GF-532", "Ternary exit classification and counts")))


def e_target():
    return (
        "<p>Continued fractions and Padé approximants for e = exp(1) restrict the length "
        "of constant digit runs. For q ≥ 1 write ‖qe‖ for the distance from qe to the "
        "nearest integer. The best approximation with displayed denominator q has error "
        "‖qe‖/q.</p>" +
        facts([("2 and 3 in the denominator", "q‖qe‖", "For every fixed positive integer s, "
                "liminf q‖qe‖ ≥ 5/2 as q = s·2<sup>u</sup>3<sup>v</sup> → ∞, u, v ≥ 0 integers. "
                "Kernel-verified.", source(E_FLOOR, "Lean floor"), "How much larger can this floor be?"),
               ("3", "Digit transitions", "Every sufficiently late block [n + 1, 2n] contains two "
                "adjacent unequal fractional digits. Kernel-verified.", result("GF-482"),
                "Does each of the three digits recur infinitely often?"),
               ("2", "Pure dyadic floor", "For q = 2<sup>n</sup>, liminf q‖qe‖ ≥ 353/2 on paper "
                "with a finite sieve and Jacobi reciprocity as External input.", result("GF-503"),
                "Which bounded scaled errors actually recur?")]) +
        reading(source("notes/phase53/w1-e-limit-transitions-astra.md", "Proof of the cofactor bound and transitions"),
                source("NormalityChecker/ComplementaryRadixBounds.lean#L2215", "Lean ternary consequence")) +
        section("Restricted denominators and the whole number",
                "<p>The fixed factor s may carry other primes, with fixed multiplicities. "
                "The remaining denominator is supported on {2, 3}. For each ε &gt; 0 the "
                "lower bound 5/2 − ε holds eventually along this family. A varying cofactor "
                "would require a uniform estimate. Positive digit frequencies and normality "
                "of e in these radices remain open.</p>") +
        section("Finite observations and a sampling obstruction",
                "<p><strong>Finite certificate.</strong> On the complete binary horizon "
                "of 32,768 digits the exact check records 10,863 ordinary departures in "
                "the continued-fraction sampling argument. A constructed orbit can use "
                "the genuine denominator labels while missing every tested type of dyadic "
                "window. Positive asymptotic coverage needs extra information about the "
                "orbit of e.</p>" + reading(result("GF-534", "Sampling counterexample and finite counts"))) +
        section("Other constants with Euler’s name",
                "<p>Euler’s product, its cube and the ordinary Erdős–Borwein Lambert sums "
                "have their own digit theorems.</p>" +
                reading(result("GF-450", "Euler’s product"), result("GF-376", "Ordinary E(4)")))
    )


def targets(base):
    """Render five stable reference pages under the supplied site base URL."""
    pages = {}
    for slug, title, bid, body in (
            ("pi", "π", "BC-08", gap_target(True)),
            ("log-2", "Log 2", "BC-09", gap_target(False)),
            ("sqrt-2", "√2", "BC-01", quadratic_target(True)),
            ("phi", "The golden ratio φ", "BC-04", quadratic_target(False)),
            ("e", "Euler’s number e", "BC-16", e_target())):
        path = f"constants/{slug}/"
        navigation = reading(link("../../results/index.html#objectives",
                                  "Normality, nonnormality, distribution bounds and limitations"),
                             link("../../open-problems/index.html", "Open problems"),
                             link(f"../{bid.lower()}/index.html", f"Benchmark {bid}: statuses and results"))
        pages[path + "index.html"] = page(
            title, f"<h1>{esc(title)}</h1>" + body + navigation, depth=2, current="constants",
            description=f"Digit bounds, hypotheses, proofs and open questions for {title}.", crumbs=[("Constants", "../index.html"), (title, None)],
            canonical=base.rstrip("/") + "/" + path)
    return pages


def trails():
    """Inner HTML for the two anchored proof trails on verification/index.html."""
    return f"""
<section id="op-01"><h2>OP-01 · Verify the addition spectrum</h2>
<ol>
<li><strong>Read the statement.</strong> In one integer radix r ≥ 2 the set of ordinary
limiting discrepancies of x, y and x + y is exactly the region below, for 0 ≤ a, b ≤ 1.
{ADDITION_FORMULA} {link(PAPER_X, "Paper X, Theorems B and 5.1")} · {result("OP-01", depth=1)}</li>
<li><strong>Check the quantity and quantifiers.</strong> {DEFINITION.replace("b<sup>", "r<sup>")}
The Lean statement begins with an existential choice of two reals and requires convergence
at all prefix lengths for all three coordinates. {source(DISCREPANCY, "Definition of discrepancy")} ·
{source(ADDITION, "exact_addition_spectrum")}</li>
<li><strong>Follow both directions.</strong> The finite inequalities follow from the
sharp translation inequality. For existence, five periodic orbit types and a block schedule
realize every convex mixture. The module imports <code>SharpTranslation</code> and
<code>PrimePowerGrid</code>. Both directions are Kernel-verified.
{source("NormalityChecker/AdditionSpectrum.lean#L248", "Finite necessity")} ·
{source("NormalityChecker/AdditionSpectrum.lean#L1470", "Mixture realization")} ·
{source(ADD_NOTE, "Human-readable proof")}</li>
<li><strong>Reproduce.</strong> In the pinned checkout on Linux, build the module with
<pre><code>lake build NormalityChecker.AdditionSpectrum</code></pre>
For the full historical audit use a separate checkout at
<code>c2c9da683666b3b9368e5d4b5cb858caccf528f5</code> and run
<pre><code>bash scripts/verify.sh</code></pre>
The receipt records the axiom audit and kernel replay. Readers checking Theorem B’s cubic
rate, computability or algebraic independence should also inspect the written arguments for
Theorems 5.3 and 5.4. The qualitative declaration gives convergence without a rate.
{source("notes/phase19/verification.md", "Recorded Phase 19 audit")} ·
{source("papers/10-discrepancy-arithmetic/VERIFICATION.md", "Paper X verification map")}</li>
</ol></section>
<section id="s"><h2>S · Verify the discrepancy gap for π and log 2</h2>
<ol>
<li><strong>Read the named-constant theorem.</strong> For every fixed integer b ≥ 2,
{GAP} tends to positive infinity for x = π and x = log 2. It may do so while
D<sub>N</sub> tends to one. The affine version takes uπ + v or u log s + v with rational
u, v, s, u ≠ 0, s &gt; 0 and s ≠ 1 in the logarithmic case.
{link(PAPER_S, "Public preprint S")} · {result("GF-524", depth=1)}</li>
<li><strong>Match the definitions.</strong> {DEFINITION} The input called
<code>SmoothBound</code> says that for each fixed finite set of primes and each ε &gt; 0,
all sufficiently large denominators q supported there satisfy
|x − p/q| &gt; q<sup>−1−ε</sup> for every integer p. The transfer from that condition to the
limit is Kernel-verified. {source(DISCREPANCY, "Orbit discrepancy")} ·
{source("NormalityChecker/Phase60AllRadixDiscrepancy.lean#L24", "SmoothBound")} ·
{source(BRIDGE, "Transfer theorem")} · {source("notes/phase60/w1-a-allradix-logpi-sol.md", "Proof")}</li>
<li><strong>Inspect the imported arithmetic.</strong> For π, the Lean 4.36.0 driver uses
Yin-Kai Yu’s <code>PiPower.prime_support_bound</code> at <code>96ae451c</code>. For log 2,
the Lean 4.34.1 driver uses Shawn Krisman’s <code>MuBLog.theoremB</code> at
<code>7c531763</code> with the ported discrepancy transfer. Both arithmetic results are
External input from unrefereed preprints. Each closed driver is Kernel-verified and has no
remaining approximation premise. {source(PI_DRIVER, "Closed π theorem")} ·
{source(LOG_DRIVER, "Closed log 2 theorem")}</li>
<li><strong>Reproduce.</strong> Start with the pinned repository dependencies on Linux.
The short replay of the local implication is
<pre><code>lake build NormalityChecker.Phase60AllRadixDiscrepancy</code></pre>
For the full composition audit, build the three checkouts at the revisions and toolchains
in the replay guide. Supply absolute paths to a fresh work directory and those built trees.
<pre><code>bash scripts/phase61_lean_compositions/run_compositions.sh "$WORK_DIR" "$YU_DIR" "$KRISMAN_DIR" "$NORMALITY_DIR"</code></pre>
The runner checks pins, compares the ported definitions and replays both drivers with
<code>leanchecker</code>. The receipt records only <code>propext</code>,
<code>Classical.choice</code> and <code>Quot.sound</code> in the axiom reports.
{source(COMPOSITIONS, "Pinned setup and replay guide")} ·
{source(COMPOSITION_RECEIPT, "Composition replay receipt")}</li>
<li><strong>Check the scope of sharpness.</strong> Compare the two-sided prime-part
inequalities and the all-power-of-two sparse construction in the written proof with the
denominator-form witness in Lean for bases 2 and 16. Human checking includes this extension,
the identification of each formal statement with its paper counterpart and the literature
comparison. Cross-model review is not independent human peer review.
{source(SHARPNESS, "Formal sparse witness")} ·
{source("notes/phase61/w1-p1-sharpness-twosided-astra.md", "Written extension")} ·
{result("GF-530", depth=1)}</li>
</ol></section>"""
