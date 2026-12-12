# Phase 44 Wave III · Synthesis, benchmark audit and registry blueprint

Assignment `W3-Synthesis-Registry-Blueprint-Sol` on `research/phase-44-arithmetic-balance` at `e67b1b9`. **Cross-provider AI review is not independent human peer review.** The machine-readable draft follows the [Phase 43 blueprint](../phase43/w3-synthesis-registry-blueprint-gemini.md). Every registry, atlas, inventory, graph, topic, survey and benchmark edit below is applied to the clean export only.

## 0. Summary

- The draft adds 47 results (`GF-300`–`GF-346`) and 16 barriers (`BA-144`–`BA-159`). The result inventory goes from 479 to 526 and the graph from 411 to 477 nodes and from 516 to 542 edges.
- Each of the 77 authored public Lean theorems appears in exactly one proposed result. The 25 generated equations have audit entries and no registry assignment. Kernel verification covers the statement with its Lean hypotheses. Additional infinite deductions are credited to the written proofs.
- Every BC and BF record appears in the audit with its exact scope, seven status/evidence fields and per-radix records. The draft makes zero status changes.
- Binary ones have frequency 0.53701074643456627… in the increment-doubling number R_(2,2), and 0.46298925356543373… in its reciprocal Fermat complement F = 1 − R_(2,2). Their limiting extreme discrepancy is shared by reflection. [Stage 0 audit](s0-audit-phase43-sol.md) · [Phase 44 increment laws](w1-general-discovery-sol.md#3-increment-clocks-affine-maps-and-substitutions)

## 1. Mathematical and review inventory

The exact binary Taylor carry recovers digits by scanning to a non-neutral symbol. The formal episode bounds separate positive wraps, and the prime-pole and raw-budget obstructions restrict two approaches to a balance proof. The aggregate signed seam and carry limit for the native four-family decompositions remain open. R3 limits the phase criterion to its explicit hypotheses. The repaired R5 pairing theorem says that pair-type repeats must have density zero for order two. Its signed-digit proof uses the repaired head, and the orbit set overlaps GF-44. [A](w1-arithmetic-balance-sol.md) · [B](w1-finite-family-sol.md) · [AB](w1-balance-families-sonnet.md) · [R3](r3-review-abc-w1-sonnet.md) · [R5](r5-review-sonnet-tracks-sol.md)

The order-extension proof gives stationary endpoint coordinates, exact rational certificates, and sharp phase-sensitive radix transfer. Track D gives guarded classical windows and an equivalent transition criterion for strict upper discrepancy. The shift from a local result to a classical digit law needs positive lower density. [C](w1-order-extension-sol.md) · [D](w1-classical-intrinsic-sol.md)

The broad elementary scalar banks have maximum cofactor of order (log p)^6 times a log-log factor. The global deadline is O(N(log N)^6(log log N)^5). R4 checks the coloring, the finite one-bit depth-drop witness and the effective but large stage ratio. The same review separates the exact Lambert flux, finite packet thresholds and unresolved arithmetic means. E-m5 is implemented by registry proof pointers and the Phase 44 survey insertion. The delayed correction for actual Euler-square tails and the passed Stoneham retention cases have different scopes. The latter use inherited Lean transfer with the 582-cell finite certificate and two residue orbits. [E/F](w1-partitions-lambert-sol.md) · [G/H/J](w1-general-discovery-sol.md) · [R4](r4-review-defghj-sonnet.md)

W1 gives the single-relation digit test, a prime-power lower bound and exact ternary cubic order four. W2 gives the reflected chain prefix, polylogarithmic occurrence error, sparse measures, and universal defining-radix nonnormality caps. The separately registered discrepancy enclosures use the corrected R5 outward rounding. Priority statements in the notes are provisional. [W1](w1-wildcard-sol.md) · [W2](w1-wildcard-sonnet.md) · [R5](r5-review-sonnet-tracks-sol.md)

The computational entries cover proof accessibility, resource recovery, the two targeted theta evaluations and the dependency-aware Hail gate. R1 separated full release validation from narrow tier and cache issues. R2 found SQLite, attribution, recovery and throughput issues in the production checkpoint, and the handoff records the scoped recovery evidence. R6 found five Moderate issues in Track T, including the attribution of submitted carry models and finite arithmetic checks. Its receipt supports the stated regressions, while repair and adapter synchronization were separate work at this baseline. These records carry Finite certificate evidence. [R1](r1-review-infra-sonnet.md) · [R2](r2-review-engine-sonnet.md) · [R6](r6-review-track-t-sonnet.md) · [Track T](w1-engine-proof-accessibility-sol.md) · [Resource operations](engine-resource-ops.md) · [Handoff](computational-research-handoff.md) · [Verification architecture](dependency-aware-verification.md)

The 85-term glossary and manuscript package reconciliation are editorial deliverables. The P1 re-review calls for copy and proof-package repairs, including explicit bridges in signed Lambert Paper D. Commit `6219ed4` records the subsequent A–D manuscript revisions. The [publication preparation record](w1-publication-glossary-sonnet.md) and [P1 re-review](w1-p1-manuscript-rereview-sol.md) distinguish those packages from mathematical registration and release decisions.

## 2. Stage 0 precision edits

Each operation records the exact old and new string with a file or GF record guard. Generated pages pick up registry wording from the portal build. The archive summary and representation graph identify both binary ones frequencies explicitly. Stage 0's proof details on the Laurent head, real radical tower, oscillator endpoint induction and the corrected Mephisto update are documented in the [audit](s0-audit-phase43-sol.md). The precision block applies the corresponding historical proof-note errata. The Candidate H maximum-depth convention is already present in the repaired manuscript at this baseline. The formal topic link and Phase 44 survey connect the R4 E-m5 source notes to their proposed registrations.

### 2.1 Block `precision-edits`


~~~~json precision-edits
[
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-282",
    "old": "GF-269 keeps its stronger N (log N)^4 (log log N)^20 deadline",
    "new": "the Candidate H manuscript proves the coarser analytic N (log N)^4 (log log N)^20 estimate for the same least-successful-width construction, and GF-287 gives the sharper Track D full-interval analytic estimate N (log N)^4 (log log N)^14/(log log log N)^9",
    "source": "Stage 0 §3.1, GF.toml:4355"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-282",
    "old": "the elementary test allows H = 2^180 at 1024-bit scalar primes, far outside exhaustive search",
    "new": "H = 2^180 at 1024-bit scalar primes illustrates a sufficient width, not a lower bound on resources",
    "source": "Stage 0 §3.1, GF.toml:4358"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-288",
    "old": "Sharp reduced-depth cancellation with M_G − R_G",
    "new": "Sharp reduced-depth cancellation with E_G − R_G",
    "source": "Stage 0 §3.6, GF.toml:4491"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-288",
    "old": "For a positive dyadic group G let M_G = max f(n) with f(n) = n + v_2(n), 2^(R_G) the reduced binary denominator and E_G − R_G the binary depth drop.",
    "new": "For a finite positive dyadic group G let M_G = max G be its closing index, E_G = max_{n ∈ G}(n + v_2(n)) its maximum native binary depth, and R_G = v_2(den(Σ_{n ∈ G} 1/(n 2^n))) its reduced binary depth. The binary depth drop is E_G − R_G.",
    "source": "Stage 0 §3.6, GF.toml:4495"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-288",
    "old": "there are positive dyadic groups with M_G − R_G = log_2 M_G",
    "new": "there are positive dyadic groups with M_G = E_G and E_G − R_G = log_2 M_G",
    "source": "Stage 0 §3.6, GF.toml:4495"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-288",
    "old": "gives a 29-atom packet with denominator 2^699031, that is, a drop of 20",
    "new": "gives a 29-atom packet with M_G = E_G = 699051 and reduced denominator 2^699031, so R_G = 699031 and E_G − R_G = 20",
    "source": "Stage 0 §3.6, GF.toml:4495"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-289",
    "old": "proved here by Kummer theory and cyclotomic ramification",
    "new": "proved here by odd-primary Kummer theory and the real quadratic tower",
    "source": "Stage 0 §3.2, GF.toml:4519"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-289",
    "old": "every nonconstant word has a frequency in the radical field and order-by-order normality is decidable",
    "new": "every word other than the two extreme constant words has rational frequency. All frequencies lie in the lowest surviving degree’s ratio field. Order-by-order normality is decidable",
    "source": "Stage 0 §3.2, GF.toml:4519"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-289",
    "old": "Hence every integer algebraic degree D ≥ 2 is attained by exactly two clocks, and power spectra r^k are realized.",
    "new": "The least number of clocks needed to realize each algebraic degree D ≥ 2 is two. The separate power-spectrum construction realizes r^k using an unramified-prime argument.",
    "source": "Stage 0 §3.2, GF.toml:4519"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-289",
    "old": "standard Kummer radical-subgroup correspondence and unramifiedness of primes not dividing r in ℚ(ζ_r) (linear independence of real r-th roots), Bertrand's postulate (Eisenstein irreducibility of X^r − r! only).",
    "new": "standard Kummer radical-subgroup correspondence for the odd-primary part of real radical independence, completed by a real quadratic tower. Unramifiedness away from r in ℚ(ζ_r) enters the separate power-spectrum construction. Bertrand's postulate enters the Eisenstein proof for X^r − r! only.",
    "source": "Stage 0 §3.2, GF.toml:4522"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-289",
    "old": "linear independence of real radicals via Kummer theory and cyclotomic ramification.",
    "new": "linear independence of real radicals. The proof uses Kummer theory and a real quadratic tower. Cyclotomic unramifiedness is used for the separate power-spectrum construction.",
    "source": "Stage 0 §3.2, external input wording"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-290",
    "old": "among all 1 ≤ d ≤ 200,000 there is a unique denominator of binary normality order at least 2, namely d = 164365",
    "new": "the least denominator of binary normality order at least 2 for the numerator-one undilated quotient is d = 164365",
    "source": "Stage 0 §3.3, GF.toml:4543"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-290",
    "old": "both pass, with the unique order-two hit d = 164365 and no order-three denominator",
    "new": "both pass. The extended scan through one million has one order-two closed surviving core, 164365, and excludes order at least three for every denominator in the range by binary shift and drift reduction",
    "source": "Stage 0 §3.3, GF.toml:4546"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-290",
    "old": "an infinite family of order-2 denominators follows from the same half-period mechanism",
    "new": "binary shifts and drift-equivalent lifts give further order-two denominators, including 328730 and 821825. The family 2^j·5^a·71·463·M has order two for j ≥ 0, a ≥ 1 and M supported on even-order primes at least 13",
    "source": "Stage 0 §3.3, GF.toml:4543"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-290",
    "old": "the head cycle of P(D)E(1/b)/d and P(D)E(1/b)^3/d closes modulo d",
    "new": "the head cycle of P(D)E(1/b)/d and P(D)E(1/b)^3/d closes modulo d over L branch indices, with 2L event rows for E and L for E³",
    "source": "Stage 0 §3.3, Euler branch-index convention"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-291",
    "old": "with L_0 effectively computable",
    "new": "with a proposed L_0 certified by a finite seed range and explicit bounds verifying the eventual preimage and amplification inequalities",
    "source": "Stage 0 §3.4, endpoint hypothesis"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-292",
    "old": "including the odd divisors of b ± 1",
    "new": "including odd divisors of b + 1 and odd prime divisors of b − 1",
    "source": "Stage 0 §3.4, GF.toml:4582"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-292",
    "old": "then for every d coprime to b the carry",
    "new": "then for each coprime d satisfying these hypotheses the carry",
    "source": "Stage 0 §3.4, GF.toml:4586"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-292",
    "old": "1/2 − 1/(6d) for every odd d.",
    "new": "1/2 − 1/(6d) for every odd d coprime to b.",
    "source": "Stage 0 §3.4, GF.toml:4586"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-292",
    "old": "and every odd prime p dividing b − 1, D_∞(M_b/d; b)",
    "new": "and for d an odd prime dividing b − 1, D_∞(M_b/d; b)",
    "source": "Stage 0 §3.4, GF.toml:4586"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-293",
    "old": "the density of H_G(n) ≡ r mod d exists with power saving; for odd d",
    "new": "the density of H_G(n) ≡ r mod d exists with power saving for odd and twice-odd moduli. For 4 dividing d the full residue law does not converge. For odd d",
    "source": "Stage 0 §3.4, GF.toml:4608"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-297",
    "old": "the actual numerator of the partial sum before the unit is added",
    "new": "the common-denominator numerator of the partial sum plus one",
    "source": "Stage 0 §3.5, GF.toml:4700"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-297",
    "old": "at (2, 2) the digit-1 frequency is p_1",
    "new": "for R_(2,2) specifically the binary ones frequency is p_1",
    "source": "Stage 0 §3.5, GF.toml:4700"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-298",
    "old": "Reciprocal Fermat constant 1 − R_(2,2): simple nonnormality with binary digit frequency 0.53701…, disjunctivity with positive limiting frequency of every word, atomless orbit measure and uniform d-fold quotient tiling with discrepancy D_∞/d",
    "new": "Reciprocal Fermat constant 1 − R_(2,2): simple nonnormality with binary ones frequency 0.462989…, disjunctivity with positive limiting frequency of every word, atomless orbit measure and uniform d-fold quotient tiling with discrepancy D_∞/d",
    "source": "Stage 0 §3.5, GF.toml:4721"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-298",
    "old": "and at (2, 2) the digit-1 frequency 0.53701074643456627… differs from 1/2. The reciprocal Fermat constant Σ_{n ≥ 0} 1/(2^(2^n) + 1) = 1 − R_(2,2) has the bitwise-complementary expansion, so its ones-frequency is 1 − p_1 = 0.46298925356543372528…",
    "new": "and R_(2,2) has binary ones frequency p_1 = 0.53701074643456627…, strictly above 1/2. The reciprocal Fermat constant F = Σ_{n ≥ 0} 1/(2^(2^n) + 1) = 1 − R_(2,2) has the bitwise-complementary expansion and binary ones frequency 1 − p_1 = 0.46298925356543372528…",
    "source": "Stage 0 §3.5, GF.toml:4725"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-298",
    "old": "the first occurrence of a word of length L ends by c^(s + b^L − 1) after any scan start, and successive certified start positions have ratio at most c",
    "new": "for any scan start N and word length L, choose a starting level s with c^s ≥ N + L. The level counter certifies an occurrence ending by c^(s + b^L − 1). Once an occurrence is known, the copied occurrences at sufficiently late levels have successive certified start positions of ratio at most c",
    "source": "Stage 0 §3.5, GF.toml:4725"
  },
  {
    "path": "notes/phase38/representation-graph.json",
    "record": null,
    "old": "Increment-doubling prefix and counter laws give the digit-1 frequency 0.53701074643456627... and simple nonnormality of R_(b,c) and its complement 1 − R_(2,2)",
    "new": "The increment-doubling law gives binary ones frequency 0.53701074643456627… for R_(2,2) and 0.46298925356543373… for the reciprocal Fermat constant 1 − R_(2,2). Both are simply nonnormal.",
    "source": "Stage 0 §3.5, graph description"
  },
  {
    "path": "notes/phase43/w3-synthesis-registry-blueprint-gemini.md",
    "record": null,
    "old": "Increment-doubling prefix and counter laws give the digit-1 frequency 0.53701074643456627... and simple nonnormality of R_(b,c) and its complement 1 − R_(2,2)",
    "new": "The increment-doubling law gives binary ones frequency 0.53701074643456627… for R_(2,2) and 0.46298925356543373… for the reciprocal Fermat constant 1 − R_(2,2). Both are simply nonnormal.",
    "source": "Stage 0 §3.5, historical blueprint graph description"
  },
  {
    "path": "notes/phase43/w3-synthesis-registry-blueprint-gemini.md",
    "record": null,
    "old": "Reciprocal Fermat constant 1 − R_(2,2): simple nonnormality with binary digit frequency 0.53701…, disjunctivity with positive limiting frequency of every word, atomless orbit measure and uniform d-fold quotient tiling with discrepancy D_∞/d",
    "new": "Reciprocal Fermat constant 1 − R_(2,2): simple nonnormality with binary ones frequency 0.462989…, disjunctivity with positive limiting frequency of every word, atomless orbit measure and uniform d-fold quotient tiling with discrepancy D_∞/d",
    "source": "Stage 0 §3.5, historical blueprint title"
  },
  {
    "path": "notes/phase43/w3-synthesis-registry-blueprint-gemini.md",
    "record": null,
    "old": "Increment-doubling words: simple nonnormality with frequency 0.53701…, disjunctivity, atomless orbit measure, uniform *d*-fold quotient tiling",
    "new": "Increment-doubling words: binary ones frequency 0.537010… for R_(2,2) and 0.462989… for the reciprocal Fermat complement. Both are simply nonnormal and disjunctive, with atomless orbit measures and uniform *d*-fold quotient tiling",
    "source": "Stage 0 §3.5, historical blueprint summary"
  },
  {
    "path": "notes/phase43/w1-wildcard-sonnet.md",
    "record": null,
    "old": "Computing the binary digits of Σ<sub>*n*≥0</sub>",
    "new": "Computing the binary digits of R_(2,2) = Σ<sub>*n*≥1</sub>",
    "source": "Stage 0 §3.5, minus-denominator series starts at 1"
  },
  {
    "path": "notes/phase43/w1-wildcard-sonnet.md",
    "record": null,
    "old": "or the value 0.53701… The searches",
    "new": "or the binary ones frequency 0.53701… for R_(2,2). The searches",
    "source": "Stage 0 §3.5, historical priority wording"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-282",
    "old": "proof = [\"notes/phase43/s0-audit-banks-automata-cm-sol.md\", \"notes/phase43/r1-review-wildcards-s0-gemini.md\"]",
    "new": "proof = [\"notes/phase43/s0-audit-banks-automata-cm-sol.md\", \"notes/phase43/r1-review-wildcards-s0-gemini.md\", \"notes/phase44/s0-audit-phase43-sol.md\"]",
    "source": "Stage 0 proof link"
  },
  {
    "path": "docs/data/topics.toml",
    "record": null,
    "old": "  \"IntrinsicDiscovery\",",
    "new": "  \"IntrinsicDiscovery\", \"ArithmeticBalance\",",
    "source": "ArithmeticBalance theorem-directory topic"
  },
  {
    "path": "docs/survey.md",
    "record": null,
    "old": "75-entry glossary",
    "new": "85-entry glossary",
    "source": "P5 public glossary"
  },
  {
    "path": "docs/atlas/barriers.toml",
    "record": null,
    "old": "status_as_of = \"Phase 43\"",
    "new": "status_as_of = \"Phase 44\"",
    "source": "Barrier atlas phase"
  },
  {
    "path": "docs/atlas/BARRIERS_SCHEMA.md",
    "record": null,
    "old": "| `status_as_of` | `string` | `Phase 43` |",
    "new": "| `status_as_of` | `string` | `Phase 44` |",
    "source": "Barrier atlas phase enum"
  },
  {
    "path": "docs/atlas/barriers.toml",
    "record": null,
    "old": "record_count = 143",
    "new": "record_count = 159",
    "source": "Barrier atlas count"
  },
  {
    "path": "docs/atlas/barriers.toml",
    "record": null,
    "old": "while d = 164365 = 5·71·463 is the unique order-two denominator up to 200,000.",
    "new": "while d = 164365 = 5·71·463 is the least order-two denominator and the unique order-two closed surviving core in the finite scan through 10^6.",
    "source": "Stage 0 §3.3, BA-143 synchronizes core wording"
  },
  {
    "path": "docs/survey.md",
    "record": null,
    "old": "## Phase 43 additions",
    "new": "## Phase 44 additions\n\nThe binary digit mean equals the mean doubling phase. Taylor wrap starts are separated at late shifts, and two independent completed-mass budgets control the ones frequency. A finite native logarithm partition and a local transition test isolate the remaining carry and density questions. [Arithmetic balance](../notes/phase44/w1-arithmetic-balance-sol.md) · [Native families](../notes/phase44/w1-finite-family-sol.md) · [Wrap and signed-digit models](../notes/phase44/w1-balance-families-sonnet.md) · [Classical windows](../notes/phase44/w1-classical-intrinsic-sol.md)\n\nStationary word laws have explicit endpoint contrasts. Polynomial phases and the stated Kempner clocks give exact finite orders. The positive partition paper improves the elementary deadline to sixth log-power, and the Lambert flux formulas identify the carry averages needed for bias. [Word-order extension](../notes/phase44/w1-order-extension-sol.md) · [Polynomial phases](../notes/phase44/w1-wildcard-sol.md) · [Partitions and Lambert flux](../notes/phase44/w1-partitions-lambert-sol.md)\n\nDivisibility-chain Lambert numbers have exact word frequencies with polylogarithmic counting error and are nonnormal in their defining radix. Binary ones have frequency 0.53701074643456627… in the increment-doubling number R_(2,2) and 0.46298925356543373… in its reciprocal Fermat complement. The phase also gives exact Gould discrepancy and additional Stoneham polynomial degrees. [Divisibility chains](../notes/phase44/w1-wildcard-sonnet.md) · [Arithmetic clocks and Stoneham](../notes/phase44/w1-general-discovery-sol.md)\n\nThe 77 authored Lean theorems support the formal statements in GF-300–GF-346. The engine and theta tables have finite verification receipts. All 77 benchmark records retain their status fields. [Lean module](../NormalityChecker/ArithmeticBalance.lean) · [Proof accessibility](../notes/phase44/w1-engine-proof-accessibility-sol.md) · [Theta replay](../notes/phase44/computational-research-handoff.md) · [Verification](../notes/phase44/dependency-aware-verification.md)\n\n## Phase 43 additions",
    "source": "R4 E-m5 survey and proof links"
  },
  {
    "path": "notes/phase38/coverage-manifest.toml",
    "record": null,
    "old": "total = 479",
    "new": "total = 526",
    "source": "Phase 38 inventory total"
  },
  {
    "path": "notes/phase38/coverage-manifest.toml",
    "record": null,
    "old": "count_cancellation_rationalization = 65",
    "new": "count_cancellation_rationalization = 68",
    "source": "Phase 38 inventory category count"
  },
  {
    "path": "notes/phase38/coverage-manifest.toml",
    "record": null,
    "old": "count_limitation = 69",
    "new": "count_limitation = 77",
    "source": "Phase 38 inventory category count"
  },
  {
    "path": "notes/phase38/coverage-manifest.toml",
    "record": null,
    "old": "count_representation_synthesis = 132",
    "new": "count_representation_synthesis = 146",
    "source": "Phase 38 inventory category count"
  },
  {
    "path": "notes/phase38/coverage-manifest.toml",
    "record": null,
    "old": "count_target_constant = 119",
    "new": "count_target_constant = 127",
    "source": "Phase 38 inventory category count"
  },
  {
    "path": "notes/phase38/coverage-manifest.toml",
    "record": null,
    "old": "count_transfer_tool = 90",
    "new": "count_transfer_tool = 104",
    "source": "Phase 38 inventory category count"
  },
  {
    "path": "scripts/phase38_validate_inventory.py",
    "record": null,
    "old": "if len(reg) != 479:",
    "new": "if len(reg) != 526:",
    "source": "Phase 38 inventory guard"
  },
  {
    "path": "scripts/phase38_validate_inventory.py",
    "record": null,
    "old": "the Phase 42 inventory expects 479",
    "new": "the Phase 44 inventory expects 526",
    "source": "Phase 38 inventory guard"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-290",
    "old": "every denominator of binary normality order 3 for φ(−1/2)/d, if one exists, is greater than 10^6",
    "new": "every denominator giving binary normality order at least 3 for the numerator-one undilated φ(−1/2)/d, if one exists, is greater than 10^6",
    "source": "Stage 0 §3.3, scan scope"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-293",
    "old": "(4) Gould: for g(n)",
    "new": "(4) Gould: with shifts 0 ≤ n < N, the residue-one proportions modulo 4 at N = 2^(2k) and N = 2^(2k+1) are 2(4^k−1)/(3·4^k) and (2·4^k+1)/(6·4^k), with cluster interval [1/3,2/3]. For g(n)",
    "source": "Stage 0 §3.4, Gould prefix convention"
  },
  {
    "path": "docs/registry/GF.toml",
    "record": "GF-298",
    "old": "together with binary_increment_frequency_enclosure as a Lean-supported paper proof (the enclosure 133/256 ≤ p ≤ 69/128 of the digit-one frequency)",
    "new": "together with the kernel-verified partial-sum implication binary_increment_frequency_enclosure under its run-length hypothesis. The unconditional interval 133/256 ≤ p_1(R_(2,2)) ≤ 69/128 uses the paper run bound, giving a Lean-supported paper proof. The sharper decimals are Finite certificates",
    "source": "Stage 0 §3.5, finite and infinite evidence boundary"
  },
  {
    "path": "notes/phase43/w1-partitions-sol.md",
    "record": null,
    "old": "These positive dyadic groups have \\(M_G=\\max_{n\\in G}f(n)=E\\)",
    "new": "These positive dyadic groups have \\(M_G=E_G=E\\)",
    "source": "Stage 0 §3.6, Phase 43 partition note:135"
  },
  {
    "path": "notes/phase43/w1-partitions-sol.md",
    "record": null,
    "old": "The resulting 29-atom packet has denominator \\(2^{699031}\\), a drop of 20.",
    "new": "The resulting 29-atom packet has \\(M_G=E_G=699051\\) and denominator \\(2^{699031}\\), so \\(R_G=699031\\) and the depth drop is 20.",
    "source": "Stage 0 §3.6, Phase 43 partition note:146"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "\\qquad A_0 \\in \\mathbb{Z},\\quad \\gcd(b, d) = 1.",
    "new": "\\qquad A_0 \\in \\mathbb{Z}[1/b],\\quad \\gcd(b, d) = 1.",
    "source": "Stage 0 §3.2, E/F:74–78 finite Laurent head"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "Accumulate **all** terms with $m < m_{\\mathrm{base}}$ into the finite head $A_0 \\bmod d$",
    "new": "Accumulate **all** terms with $m < m_{\\mathrm{base}}$ into the finite Laurent head, evaluated modulo $d$ using the unit $b$",
    "source": "Stage 0 §3.2, E/F:97 modular accumulator"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "$Y$ equals a rational number $A_{\\mathrm{tot}}/d$ and the theorem reduces to the periodic base-$b$ orbit of $A_{\\mathrm{tot}} \\bmod d$.",
    "new": "$Y\\in (1/d)\\mathbb{Z}[1/b]$. Its eventual periodic base-$b$ orbit uses the full Laurent head reduced modulo $d$.",
    "source": "Stage 0 §3.2, E/F:98 all-cancelled case"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "every pairwise difference $P^{(u)}(m) - P^{(v)}(m)$ (via Cauchy's rational root bound).",
    "new": "every full pairwise exponent difference, including $P^{(u)}(m)-P^{(v)}(m)+\\gamma^{(u)}-\\gamma^{(v)}$ (via Cauchy's rational root bound).",
    "source": "Stage 0 §3.2, E/F:96 full exponent difference cutoff"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "For each residue class $m \\bmod P_{\\mathrm{res}}$:",
    "new": "In the residue-quotient variable, a common multiple of the exponent polynomial denominator times $o$ and the coefficient polynomial denominator times $d$ preserves both modular values. If a period is first found in a stream index, multiply it by the stream's activity stride to use it in the phase variable. For each residue class $m \\bmod P_{\\mathrm{res}}$:",
    "source": "Stage 0 §3.2, E/F:93 phase period"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "To realize any irrational algebraic digit frequency of degree $D \\ge 2$ via polynomial clocks, the **minimal clock count is $2$**",
    "new": "The least number of clocks needed to realize each algebraic **degree** $D \\ge 2$ is **two**",
    "source": "Stage 0 §3.2, E/F:150 degree wording"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "The modular head cycle of period $L = 2\\,\\mathrm{lcm}(d, o)$ closes",
    "new": "The modular head cycle of forcing period $L = 2\\,\\mathrm{lcm}(d, o)$ in the branch index closes",
    "source": "Stage 0 §3.3, E/F:244"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "where $L_0$ is effectively computable from any finite threshold $L_* \\ge L_1$ satisfying:",
    "new": "where a proposed $L_0$ is certified by a finite seed range and explicit bounds verifying the two eventual inequalities past a threshold $L_* \\ge L_1$:",
    "source": "Stage 0 §3.4, E/F:315"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "; by strict order-preservation of $\\sigma_{\\mathrm{MW}}$, minimizing $\\omega \\in K_1$ gives $m \\le_{\\mathrm{lex}} \\Psi(m) \\implies m = \\min K_1 = m_{\\mathrm{MW}}$.",
    "new": ". Since $0\\sigma_{\\mathrm{MW}}(K_1)\\subset K_1$, this gives $m\\in K_1$ and hence $m=\\min K_1$. Order preservation gives $m=0\\sigma_{\\mathrm{MW}}(m)=m_{\\mathrm{MW}}$.",
    "source": "Stage 0 §3.4, E/F:378"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "an intervening letter (`0` or `2`), whose image (`01` or `0`) together with `02` places at least three symbols before the next `2`",
    "new": "an intervening `0`, since no two nonzero parent letters are adjacent. Its image `01` together with `02` gives the required spacing",
    "source": "Stage 0 §3.4, E/F:401"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "—equivalently, that the pure-translation subgroup at $s_0$",
    "new": ". A sufficient way to prove this is to show that the pure-translation subgroup at $s_0$",
    "source": "Stage 0 §3.4, E/F:455"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "Under Hypothesis (2), conjugating the surjective translation subgroup at $s_0$ by a transport path whose linear map respects $\\Pi$ with an invertible $r \\times r$ block on the projected coordinates produces translations at $s$ that still surject under $\\Pi$ onto $(\\mathbb{Z}/d\\mathbb{Z})^r$ (avoiding any coordinate-swap invisibility).",
    "new": "Hypothesis (2) gives the projected surjectivity at each $s$, either directly or by the sufficient transport criterion. Translation invariance then gives equal fiber sizes over each projected coordinate.",
    "source": "Stage 0 §3.4, E/F:465"
  },
  {
    "path": "notes/phase43/w1-automata-discrepancy-gemini.md",
    "record": null,
    "old": "(attaining $\\frac{2 \\cdot 2^k + 1}{3 \\cdot 2^k} \\to 2/3$ at $N = 2^{2k}$ and $\\frac{2^k + 2}{3 \\cdot 2^k} \\to 1/3$ at $N = 2^{2k+1}$)",
    "new": "(with the convention $0\\le n<N$, attaining $2(4^k-1)/(3\\cdot4^k)\\to1/3$ at $N=2^{2k}$ and $(2\\cdot4^k+1)/(6\\cdot4^k)\\to2/3$ at $N=2^{2k+1}$)",
    "source": "Stage 0 §3.4, E/F:630"
  },
  {
    "path": "notes/phase43/w1-rays-remainders-gemini.md",
    "record": null,
    "old": "Positivity of $\\nu$ on every cylinder yields",
    "new": "The Haar component assigns at least w_min · 2^(−|v|) to every cylinder of word v, which yields",
    "source": "Stage 0 §3.7, Phase 43 ray proof:431"
  }
]
~~~~

## 3. Benchmark audit

The fixed roster is BC-01 through BC-50 and BF-01 through BF-27. The families and constants are audited individually below against the schema. None of the new results settles a currently open distributional status at a benchmark's stated scope or a new per-radix benchmark property. The extra parameter-two Stoneham cases are genuine unconditional instances within an already partial family. The native BC-26 and ln 10 rate mismatch is a restriction of a same-index representation grammar. It does not classify the target expansions. Structural links record both advances. No finite computation entry is linked in the benchmark registry identifier fields. Existing control provenance, radix records, target identity and classifications are preserved.

### 3.1 Block `bench-edits`

The status snapshots are preconditions and are also checked after patching. A nonempty metadata operation may append exactly one sentence sequence and its verified registry links. An empty link list means the corresponding target is audited without an edit.


~~~~json bench-edits
[
  {
    "id": "BC-01",
    "name": "√2",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Odd Pell sections and a Padé model give guarded windows for √2. Whole-orbit statistics remain open.",
    "add_registry_ids": [
      "GF-320",
      "GF-322"
    ],
    "metadata_field": "notes",
    "metadata_append": "Odd Pell sections and a Padé model give guarded windows for √2. Whole-orbit statistics remain open."
  },
  {
    "id": "BC-02",
    "name": "√3",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The √3−1 Sturmian slope concerns a mechanical word constructed from the slope. It supplies no digit law of √3.",
    "add_registry_ids": []
  },
  {
    "id": "BC-03",
    "name": "√5",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Odd Pell denominators give a guarded schedule for √5. The transition-density condition is unresolved.",
    "add_registry_ids": [
      "GF-320",
      "GF-322"
    ],
    "metadata_field": "notes",
    "metadata_append": "Odd Pell denominators give a guarded schedule for √5. The transition-density condition is unresolved."
  },
  {
    "id": "BC-04",
    "name": "Golden ratio φ",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The golden-ratio appearance in reciprocal Fibonacci approximation is an error scale. The golden ratio itself is unchanged.",
    "add_registry_ids": []
  },
  {
    "id": "BC-05",
    "name": "∛2",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Irrational leading coefficients of polynomial phases produce separate digit-coded reals. No law for the real cube root of two follows.",
    "add_registry_ids": []
  },
  {
    "id": "BC-06",
    "name": "Plastic number ρ",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The radical fields and polynomial phase algorithms do not analyze the plastic number orbit.",
    "add_registry_ids": []
  },
  {
    "id": "BC-07",
    "name": "√2 + √3",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Real-radical independence concerns clock coefficients. It yields no whole-orbit law of this radical sum.",
    "add_registry_ids": []
  },
  {
    "id": "BC-08",
    "name": "π",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "A protected Gaussian-leg combination and the native BBP coverage restriction are structural. Moving windows do not decide any scope-radix digit property.",
    "add_registry_ids": [
      "GF-306",
      "GF-320"
    ],
    "metadata_field": "notes",
    "metadata_append": "A protected Gaussian-leg combination and the native BBP coverage restriction are structural. Moving windows do not decide any scope-radix digit property."
  },
  {
    "id": "BC-09",
    "name": "ln 2",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The exact Taylor recurrence, wrap obstructions, growing heads, native partitions and deadlines concern local windows, subseries or proof criteria. The complete binary and ternary logarithm laws are still open.",
    "add_registry_ids": [
      "GF-300",
      "GF-301",
      "GF-302",
      "GF-303",
      "GF-304",
      "GF-305",
      "GF-306",
      "GF-307",
      "GF-308",
      "GF-318",
      "GF-319",
      "GF-321",
      "GF-322",
      "GF-323",
      "GF-324",
      "GF-325",
      "GF-326"
    ],
    "metadata_field": "notes",
    "metadata_append": "The exact Taylor recurrence, wrap obstructions, growing heads, native partitions and deadlines concern local windows, subseries or proof criteria. The complete binary and ternary logarithm laws are still open."
  },
  {
    "id": "BC-10",
    "name": "ln 3",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Tagged binary and protected prime log combinations supply representations and local windows. The complete logarithm digit laws stay open.",
    "add_registry_ids": [
      "GF-306",
      "GF-320"
    ],
    "metadata_field": "notes",
    "metadata_append": "Tagged binary and protected prime log combinations supply representations and local windows. The complete logarithm digit laws stay open."
  },
  {
    "id": "BC-11",
    "name": "ln 10",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The 3/8 correction row is incompatible with the stated same-index integer-radix grammar. The protected combined Legendre windows are local. The row-format restriction is recorded as a structural note.",
    "add_registry_ids": [
      "GF-320",
      "GF-327"
    ],
    "metadata_field": "notes",
    "metadata_append": "The 3/8 correction row is incompatible with the stated same-index integer-radix grammar. The protected combined Legendre windows are local. The row-format restriction is recorded as a structural note."
  },
  {
    "id": "BC-12",
    "name": "π²",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The Apéry recurrence protects a prime in a moving word window. No scope-radix digit limit follows.",
    "add_registry_ids": [
      "GF-320"
    ],
    "metadata_field": "notes",
    "metadata_append": "The Apéry recurrence protects a prime in a moving word window. No scope-radix digit limit follows."
  },
  {
    "id": "BC-13",
    "name": "arctan(1/2)",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Protected quadratic Legendre sections supply local words. The stronger irrationality-grade result for the arctan of 1/3 is a different target.",
    "add_registry_ids": [
      "GF-320"
    ],
    "metadata_field": "notes",
    "metadata_append": "Protected quadratic Legendre sections supply local words. The stronger irrationality-grade result for the arctan of 1/3 is a different target."
  },
  {
    "id": "BC-14",
    "name": "Gelfond's constant e^π",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "No orbit result for e^π occurs in the new clock, logarithm or signed families.",
    "add_registry_ids": []
  },
  {
    "id": "BC-15",
    "name": "Gelfond–Schneider constant 2^√2",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "A radical parameter in a clock law supplies no digit law for the corresponding exponential.",
    "add_registry_ids": []
  },
  {
    "id": "BC-16",
    "name": "e",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The reduced odd Padé sections and guarded transition criterion leave the needed whole-orbit lower density open.",
    "add_registry_ids": [
      "GF-320",
      "GF-322"
    ],
    "metadata_field": "notes",
    "metadata_append": "The reduced odd Padé sections and guarded transition criterion leave the needed whole-orbit lower density open."
  },
  {
    "id": "BC-17",
    "name": "1/e",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The reciprocal Padé sections give local constraints. A positive lower transition density has not been established.",
    "add_registry_ids": [
      "GF-320",
      "GF-322"
    ],
    "metadata_field": "notes",
    "metadata_append": "The reciprocal Padé sections give local constraints. A positive lower transition density has not been established."
  },
  {
    "id": "BC-18",
    "name": "e²",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The Padé analysis concerns e and 1/e. The Euler square is also a different constant.",
    "add_registry_ids": []
  },
  {
    "id": "BC-19",
    "name": "Γ(1/4)",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "No Phase 44 theorem identifies the digit law of Γ(1/4).",
    "add_registry_ids": []
  },
  {
    "id": "BC-20",
    "name": "Γ(1/3)",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "No Phase 44 theorem identifies the digit law of Γ(1/3).",
    "add_registry_ids": []
  },
  {
    "id": "BC-21",
    "name": "Continued-fraction constant [0; 1, 2, 3, …]",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The cap-M measure requires a specified Bernoulli continued-fraction input. This fixed increasing continued fraction does not satisfy that premise.",
    "add_registry_ids": []
  },
  {
    "id": "BC-22",
    "name": "Apéry's constant ζ(3)",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Protected Apéry denominators yield local moving words for ζ(3). They do not decide an asymptotic digit property.",
    "add_registry_ids": [
      "GF-320"
    ],
    "metadata_field": "notes",
    "metadata_append": "Protected Apéry denominators yield local moving words for ζ(3). They do not decide an asymptotic digit property."
  },
  {
    "id": "BC-23",
    "name": "L(1, χ_4) = π/4",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The protected same-index arctangent combination supplies local evidence for π/4 via a binary shift. No distributional status follows.",
    "add_registry_ids": [
      "GF-320"
    ],
    "metadata_field": "notes",
    "metadata_append": "The protected same-index arctangent combination supplies local evidence for π/4 via a binary shift. No distributional status follows."
  },
  {
    "id": "BC-24",
    "name": "L(1, χ_{−3}) = π/(3√3)",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Prime-index Legendre sections and the exact guarded transition criterion concern moving windows or a reduction. The required lower density remains open.",
    "add_registry_ids": [
      "GF-318",
      "GF-320",
      "GF-322"
    ],
    "metadata_field": "notes",
    "metadata_append": "Prime-index Legendre sections and the exact guarded transition criterion concern moving windows or a reduction. The required lower density remains open."
  },
  {
    "id": "BC-25",
    "name": "L(1, χ_8) = ln(1 + √2)/√2",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The protected quadratic Legendre residue and dissection-versus-unsplit distinction are structural. The binary and all-base digit laws remain open.",
    "add_registry_ids": [
      "GF-320",
      "GF-327"
    ],
    "metadata_field": "notes",
    "metadata_append": "The protected quadratic Legendre residue and dissection-versus-unsplit distinction are structural. The binary and all-base digit laws remain open."
  },
  {
    "id": "BC-26",
    "name": "L(1, χ_{12}) = ln(2 + √3)/√3",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The ternary low-clearing schedule and the distinction between the 3/4 and 1/3 rows are representation results. The same-index format obstruction is recorded structurally. No intrinsic digit law follows.",
    "add_registry_ids": [
      "GF-320",
      "GF-327"
    ],
    "metadata_field": "notes",
    "metadata_append": "The ternary low-clearing schedule and the distinction between the 3/4 and 1/3 rows are representation results. The same-index format obstruction is recorded structurally. No intrinsic digit law follows."
  },
  {
    "id": "BC-27",
    "name": "Euler's product E_2",
    "scope": "base 2",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_simply_normal",
      "disjunctivity": "proved_non_disjunctive",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The existing order-one classification concerns E₂ itself. The primitive-root obstruction concerns polynomial operators on quotients.",
    "add_registry_ids": []
  },
  {
    "id": "BC-28",
    "name": "Euler's product E_3",
    "scope": "base 3",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_not_simply_normal",
      "disjunctivity": "proved_non_disjunctive",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The existing ternary law concerns E₃ itself. The new operator mixture requires an odd prime-power denominator.",
    "add_registry_ids": []
  },
  {
    "id": "BC-29",
    "name": "Euler's square E_2²",
    "scope": "base 2",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "nontrivial_bound",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [
      {
        "radix": "base 2",
        "property": "full_normality",
        "status": "proved_nonnormal",
        "evidence": "lean+paper",
        "source": "GF-04 and GF-12: E_2² ∈ K_2 (the Lean width-law core is in GF-12; the steps specific to E_2² are paper proofs in GF-04)"
      },
      {
        "radix": "base 2",
        "property": "discrepancy_status",
        "status": "maximal_K_b",
        "evidence": "lean+paper",
        "source": "GF-04 (order of 1 − D_N) and GF-12 (exact constant 3 C_η/(4 log 2))"
      },
      {
        "radix": "base 2",
        "property": "digit_frequency_status",
        "status": "nontrivial_bound",
        "evidence": "paper",
        "source": "GF-20 part (4) with GF-27 (0^L and 1^L have positive lower frequency), GF-29 (1/40000), GF-37 (1/26), GF-43 (1/(3π) ≈ 0.106103), and GF-74 (unconditional explicit lower frequency ≥ c_∗ ∈ [0.114825295084, 0.114825295086] and upper frequency ≤ 1 − c_∗ for each binary digit 0 and 1 and constant word 0^L, 1^L via GF-43 linear remainder + primary-verified Iwaniec 1980 Acta Arith. 36 Thm 1 at κ = 3/4, s = 1 + M = 8 Boole/Cauchy zero-float certificate)"
      }
    ],
    "disposition": "retain",
    "rationale": "The completed-tail transfer leaves a signed preceding-gap limit open. Existing discrepancy and nontrivial-frequency evidence remains in force.",
    "add_registry_ids": [
      "GF-334"
    ],
    "metadata_field": "notes",
    "metadata_append": "The completed-tail transfer leaves a signed preceding-gap limit open. Existing discrepancy and nontrivial-frequency evidence remains in force."
  },
  {
    "id": "BC-30",
    "name": "Euler's cube E_2³",
    "scope": "base 2",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_simply_normal",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The operator restrictions concern rational quotients of E₂³. They do not change the existing law of the undivided cube.",
    "add_registry_ids": []
  },
  {
    "id": "BC-31",
    "name": "Euler's fourth power E_2⁴",
    "scope": "base 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The higher CM-power completed-digit implication remains open. Euler-square reductions do not settle the fourth power.",
    "add_registry_ids": []
  },
  {
    "id": "BC-32",
    "name": "Partition constant P_2",
    "scope": "base 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "A finite-order engine or the Lambert-chain technique supplies no theorem for the partition generating value.",
    "add_registry_ids": []
  },
  {
    "id": "BC-33",
    "name": "Jacobi theta value Θ_3(1/2)",
    "scope": "base 2",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_not_simply_normal",
      "disjunctivity": "proved_non_disjunctive",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The fixed search uses φ(−1/2)/d and the cited numerator/dilation. The unscaled Θ₃(1/2) control keeps its original law.",
    "add_registry_ids": []
  },
  {
    "id": "BC-34",
    "name": "Squared theta value Θ_3(1/2)²",
    "scope": "base 2",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_not_simply_normal",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [
      {
        "radix": "base 2",
        "property": "simple_normality",
        "status": "proved_not_simply_normal",
        "evidence": "lean+paper",
        "source": "CC-46 (χ = χ_4): the binary digit 1 of L_{χ_4}(2) has frequency 0, with at most O(N/√(log N)) ones among the first N digits; Θ_3(1/2)² = 1 + 4 L_{χ_4}(2) has the same fractional digits shifted by two places"
      }
    ],
    "disposition": "retain",
    "rationale": "Neither undilated negative-theta quotients nor Euler-square tails replace the published squared-theta asymptotic.",
    "add_registry_ids": []
  },
  {
    "id": "BC-35",
    "name": "Cubed theta value Θ_3(1/2)³",
    "scope": "base 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "No completed-digit conclusion for the cubed theta value follows from the quotient drift theorem.",
    "add_registry_ids": []
  },
  {
    "id": "BC-36",
    "name": "Eisenstein value E_4(1/2)",
    "scope": "base 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "No primitive-root or polynomial-clock law in these notes identifies the Eisenstein value orbit.",
    "add_registry_ids": []
  },
  {
    "id": "BC-37",
    "name": "Erdős–Borwein constant E",
    "scope": "base 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "strict_upper_bound",
      "digit_frequency_status": "nontrivial_bound",
      "barrier_status": "barrier_proved",
      "evidence": "paper"
    },
    "radix_results": [
      {
        "radix": "base 2",
        "property": "discrepancy_status",
        "status": "strict_upper_bound",
        "evidence": "paper",
        "source": "GF-127: completed transition words have positive lower frequencies"
      },
      {
        "radix": "base 2",
        "property": "digit_frequency_status",
        "status": "nontrivial_bound",
        "evidence": "paper",
        "source": "GF-127: each of 0 and 1 has positive lower frequency"
      },
      {
        "radix": "base 2",
        "property": "disjunctivity",
        "status": "proved_disjunctive",
        "evidence": "lean",
        "source": "GF-57 (NormalityChecker.LambertDisjunctivity.bc37_erdosBorwein_disjunctive): kernel-verified zero-external-input base-2 (and every base-2^s) disjunctivity of E(2), complementing Captain Sude 2026's external Lean 4 release"
      }
    ],
    "disposition": "retain",
    "rationale": "Carry flux for E(4) concerns a different argument of the Lambert function. Existing strict discrepancy and disjunctivity for E remain.",
    "add_registry_ids": []
  },
  {
    "id": "BC-38",
    "name": "Odd Erdős–Borwein constant E_odd",
    "scope": "base 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "strict_upper_bound",
      "digit_frequency_status": "nontrivial_bound",
      "barrier_status": "barrier_proved",
      "evidence": "paper"
    },
    "radix_results": [
      {
        "radix": "base 2",
        "property": "discrepancy_status",
        "status": "strict_upper_bound",
        "evidence": "paper",
        "source": "GF-134: period-breaking words have positive lower frequency"
      },
      {
        "radix": "base 2",
        "property": "digit_frequency_status",
        "status": "nontrivial_bound",
        "evidence": "paper",
        "source": "GF-134: each binary digit, and every fixed word, has positive lower frequency"
      },
      {
        "radix": "base 2",
        "property": "disjunctivity",
        "status": "proved_disjunctive",
        "evidence": "lean",
        "source": "GF-57 (NormalityChecker.LambertDisjunctivity.bc38_erdosBorweinOdd_disjunctive): kernel-verified zero-external-input base-2 (and every base-2^s) disjunctivity of E_odd(2)"
      }
    ],
    "disposition": "retain",
    "rationale": "No new mean limit for the odd Erdős–Borwein orbit is proved. Existing bounds remain.",
    "add_registry_ids": []
  },
  {
    "id": "BC-39",
    "name": "Plus Erdős–Borwein constant E_+",
    "scope": "base 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "strict_upper_bound",
      "digit_frequency_status": "nontrivial_bound",
      "barrier_status": "barrier_proved",
      "evidence": "paper"
    },
    "radix_results": [
      {
        "radix": "base 2",
        "property": "discrepancy_status",
        "status": "strict_upper_bound",
        "evidence": "paper",
        "source": "GF-134: period-breaking words have positive lower frequency"
      },
      {
        "radix": "base 2",
        "property": "digit_frequency_status",
        "status": "nontrivial_bound",
        "evidence": "paper",
        "source": "GF-134: each binary digit, and every fixed word, has positive lower frequency"
      },
      {
        "radix": "base 2",
        "property": "disjunctivity",
        "status": "proved_disjunctive",
        "evidence": "lean",
        "source": "GF-57 (NormalityChecker.LambertDisjunctivity.bc39_erdosBorweinPlus_disjunctive): kernel-verified zero-external-input base-2 (and every base-2^s) disjunctivity of E_+(2)"
      }
    ],
    "disposition": "retain",
    "rationale": "The octal obstruction concerns signed stretches and a specified source packing. It leaves the benchmark binary first-order classification open.",
    "add_registry_ids": []
  },
  {
    "id": "BC-40",
    "name": "Multiplicative Lambert series L_{χ_4}(2)",
    "scope": "base 2",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_not_simply_normal",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [
      {
        "radix": "base 2",
        "property": "simple_normality",
        "status": "proved_not_simply_normal",
        "evidence": "lean+paper",
        "source": "CC-46 (χ = χ_4): the binary digit 1 of L_{χ_4}(2) has frequency 0, with at most O(N/√(log N)) ones among the first N digits"
      }
    ],
    "disposition": "retain",
    "rationale": "The published squared-theta transfer already gives this law. No new scope-radix conclusion changes it.",
    "add_registry_ids": []
  },
  {
    "id": "BC-41",
    "name": "Multiplicative Lambert series L_{χ_{−3}}(2)",
    "scope": "base 2",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_not_simply_normal",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The fixed character Lambert digit law is distinct from the BC-24 L-value and remains unchanged.",
    "add_registry_ids": []
  },
  {
    "id": "BC-42",
    "name": "Reciprocal Fibonacci constant ψ",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Quadratic precision windows and the continuous transition criterion do not establish positive lower transition density.",
    "add_registry_ids": [
      "GF-320",
      "GF-322"
    ],
    "metadata_field": "notes",
    "metadata_append": "Quadratic precision windows and the continuous transition criterion do not establish positive lower transition density."
  },
  {
    "id": "BC-43",
    "name": "Divisor-sum Lambert value Σ σ(n) 2^{−n}",
    "scope": "base 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "no_barrier_recorded",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The flux examples are for different divisor weights. They do not settle the displayed σ(n) series.",
    "add_registry_ids": []
  },
  {
    "id": "BC-44",
    "name": "Cahen's constant",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Cahen's protected odd schedule is lacunary and its observed words are local. The needed actual-orbit transition density remains open.",
    "add_registry_ids": [
      "GF-320",
      "GF-322"
    ],
    "metadata_field": "notes",
    "metadata_append": "Cahen's protected odd schedule is lacunary and its observed words are local. The needed actual-orbit transition density remains open."
  },
  {
    "id": "BC-45",
    "name": "Kempner–Fredholm number",
    "scope": "base 2",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_not_simply_normal",
      "disjunctivity": "proved_non_disjunctive",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Order-lifting Kempner results concern different radices, clocks or quotients, not this binary unscaled control.",
    "add_registry_ids": []
  },
  {
    "id": "BC-46",
    "name": "Liouville's constant",
    "scope": "base 10",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_not_simply_normal",
      "disjunctivity": "proved_non_disjunctive",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The factorial simply normal construction adds a balanced background in radix four. Liouville's decimal control is a different value.",
    "add_registry_ids": []
  },
  {
    "id": "BC-47",
    "name": "Champernowne's constant",
    "scope": "base 10",
    "statuses": {
      "full_normality": "proved_normal",
      "simple_normality": "proved_simply_normal",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "zero_normal",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "external"
    },
    "radix_results": [
      {
        "radix": "base 10",
        "property": "full_normality",
        "status": "proved_normal",
        "evidence": "external",
        "source": "Champernowne 1933: normality in base 10"
      }
    ],
    "disposition": "retain",
    "rationale": "None of the new arithmetic constructions changes Champernowne's published decimal classification.",
    "add_registry_ids": []
  },
  {
    "id": "BC-48",
    "name": "Copeland–Erdős constant",
    "scope": "base 10",
    "statuses": {
      "full_normality": "proved_normal",
      "simple_normality": "proved_simply_normal",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "zero_normal",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "external"
    },
    "radix_results": [
      {
        "radix": "base 10",
        "property": "full_normality",
        "status": "proved_normal",
        "evidence": "external",
        "source": "Copeland–Erdős 1946: normality in base 10 of the concatenated primes"
      }
    ],
    "disposition": "retain",
    "rationale": "No Phase 44 theorem addresses the Copeland–Erdős digit sequence in a new radix.",
    "add_registry_ids": []
  },
  {
    "id": "BC-49",
    "name": "Binary Stoneham constant α(2, 3)",
    "scope": "base 2",
    "statuses": {
      "full_normality": "proved_normal",
      "simple_normality": "proved_simply_normal",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "zero_normal",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean"
    },
    "radix_results": [
      {
        "radix": "base 2",
        "property": "full_normality",
        "status": "proved_normal",
        "evidence": "lean",
        "source": "ST-01 and ST-11 with P(x) = x: α(2, 3) is normal in base 2"
      }
    ],
    "disposition": "retain",
    "rationale": "Binary native ray cores use the established Stoneham theorem. The new parameter-two degrees do not reclassify α(2,3).",
    "add_registry_ids": []
  },
  {
    "id": "BC-50",
    "name": "Stoneham product α(2, 3) α(2, 5)",
    "scope": "base 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "strict_upper_bound",
      "digit_frequency_status": "nontrivial_bound",
      "barrier_status": "barrier_proved",
      "evidence": "paper"
    },
    "radix_results": [
      {
        "radix": "base 2",
        "property": "disjunctivity",
        "status": "proved_disjunctive",
        "evidence": "paper",
        "source": "Written one-line deduction from D⁻ = 0, which follows from the vanishing logarithmic mean of D_N in ST-27 and from the sparsity bound of ST-32: along a subsequence of prefix lengths every binary word of length L has frequency tending to 2^{−L} > 0"
      },
      {
        "radix": "base 2",
        "property": "discrepancy_status",
        "status": "strict_upper_bound",
        "evidence": "lean",
        "source": "ST-06 (D⁺ ≤ 43/45), sharpened in Lean by ST-14 (27/40) and ST-25 (143881/250000); the smaller Lean bound 4631/12500 sits inside a Lean-supported paper proof and is described in notes"
      },
      {
        "radix": "base 2",
        "property": "digit_frequency_status",
        "status": "nontrivial_bound",
        "evidence": "paper",
        "source": "ST-32 (D⁺ ≤ 4/11 + 2.85 × 10⁻¹⁰ < 1/2) applied to the interval [1/2, 1) in a written step: the upper limit of the distance between f_N(1) and 1/2 is at most D⁺, so each binary digit has lower frequency at least 0.136 and upper frequency at most 0.864"
      }
    ],
    "disposition": "retain",
    "rationale": "The new Stoneham results are for odd radix and parameter two polynomial powers. They give no new classification of the binary mixed-prime product.",
    "add_registry_ids": []
  },
  {
    "id": "BF-01",
    "name": "Stoneham numbers and their polynomial images",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "proved_normal",
      "simple_normality": "proved_simply_normal",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "zero_normal",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Normality of the existing Stoneham family is established. The parameter-two advance belongs to BF-02.",
    "add_registry_ids": []
  },
  {
    "id": "BF-02",
    "name": "Parameter-two Stoneham polynomials",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "partial",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "partial",
      "digit_frequency_status": "partial",
      "barrier_status": "no_barrier_recorded",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Odd-radix parameter-two normality now includes degree 256 and two degree-four descents. The general family remains partial.",
    "add_registry_ids": [
      "GF-338"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "Odd-radix parameter-two normality now includes degree 256 and two degree-four descents. The general family remains partial."
  },
  {
    "id": "BF-03",
    "name": "Mixed-prime Stoneham products",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "partial",
      "discrepancy_status": "strict_upper_bound",
      "digit_frequency_status": "partial",
      "barrier_status": "barrier_proved",
      "evidence": "paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Neither the parameter-two power transfer nor the reciprocal Weyl counterexample decides the mixed-prime product family.",
    "add_registry_ids": []
  },
  {
    "id": "BF-04",
    "name": "Signed Stoneham shells",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "classified",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "classified",
      "digit_frequency_status": "partial",
      "barrier_status": "resolved",
      "evidence": "lean"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Carry transfer for native logarithm families is distinct from the signed Stoneham shell hypotheses.",
    "add_registry_ids": []
  },
  {
    "id": "BF-05",
    "name": "Finite combinations of Stoneham-type components",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "classified",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "partial",
      "digit_frequency_status": "partial",
      "barrier_status": "no_barrier_recorded",
      "evidence": "lean"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The collective identities refine the carry mechanism for finite combinations and identify missing seam information. No new whole-family classification follows.",
    "add_registry_ids": [
      "GF-307"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "The collective identities refine the carry mechanism for finite combinations and identify missing seam information. No new whole-family classification follows."
  },
  {
    "id": "BF-06",
    "name": "Localized logarithms and polylogarithms",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "classified",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "classified",
      "digit_frequency_status": "partial",
      "barrier_status": "resolved",
      "evidence": "lean"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Smooth and Stoneham core laws and hybrid heads concern specified restricted subseries. The whole-family status remains as recorded.",
    "add_registry_ids": [
      "GF-306",
      "GF-321"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "Smooth and Stoneham core laws and hybrid heads concern specified restricted subseries. The whole-family status remains as recorded."
  },
  {
    "id": "BF-07",
    "name": "Masked supports and polynomial weights",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "partial",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "partial",
      "digit_frequency_status": "partial",
      "barrier_status": "no_barrier_recorded",
      "evidence": "lean"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Polynomial-clock degree and weight mechanisms do not extend the stated Stoneham mask classifications.",
    "add_registry_ids": []
  },
  {
    "id": "BF-08",
    "name": "Powers of Euler's product",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "partial",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "partial",
      "digit_frequency_status": "partial",
      "barrier_status": "barrier_proved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The Euler-square signed-gap reduction leaves the remaining power laws open.",
    "add_registry_ids": [
      "GF-334"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "The Euler-square signed-gap reduction leaves the remaining power laws open."
  },
  {
    "id": "BF-09",
    "name": "Rational scalings of Euler powers",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "partial",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "partial",
      "digit_frequency_status": "partial",
      "barrier_status": "no_barrier_recorded",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The all-degree prime-power quotient obstruction improves selected subcases. General scalings still have only partial conclusions.",
    "add_registry_ids": [
      "GF-334"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "The all-degree prime-power quotient obstruction improves selected subcases. General scalings still have only partial conclusions."
  },
  {
    "id": "BF-10",
    "name": "Normal reciprocals of kernel elements",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "classified",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "partial",
      "digit_frequency_status": "partial",
      "barrier_status": "barrier_proved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Distinct 6t packet residues alone do not give Weyl cancellation. The actual reciprocal start remains open.",
    "add_registry_ids": [
      "GF-339"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "Distinct 6t packet residues alone do not give Weyl cancellation. The actual reciprocal start remains open."
  },
  {
    "id": "BF-11",
    "name": "Binary quadratic-form theta values",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_not_simply_normal",
      "disjunctivity": "partial",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The quotient core and lift law concerns a numerator-one undilated negative-theta family. The two added evaluations are finite. The original binary quadratic-form classifications remain.",
    "add_registry_ids": [
      "GF-333"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "The quotient core and lift law concerns a numerator-one undilated negative-theta family. The two added evaluations are finite. The original binary quadratic-form classifications remain."
  },
  {
    "id": "BF-12",
    "name": "Integer-coefficient weight-one modular forms",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "partial",
      "disjunctivity": "open",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "partial",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "No theorem adds a completed digit law for the integer-coefficient weight-one modular family.",
    "add_registry_ids": []
  },
  {
    "id": "BF-13",
    "name": "Higher-weight modular values and theta powers",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Order-three theta quotient and higher completed CM-power laws remain open. The quotient drift test is a different question.",
    "add_registry_ids": []
  },
  {
    "id": "BF-14",
    "name": "Partition generating function",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The positive partitions here group Taylor atoms. They do not analyze the partition generating function.",
    "add_registry_ids": []
  },
  {
    "id": "BF-15",
    "name": "Multiplicative Lambert series",
    "scope": "base 2",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_not_simply_normal",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The Gould and Stern recurrences and the Lambert chains concern different coefficient laws from this family.",
    "add_registry_ids": []
  },
  {
    "id": "BF-16",
    "name": "Even-order character Lambert series and q-digamma reflections",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "partial",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Tagged Lambert-pair ownership supplies no new whole-family conclusion for even-order character Lambert values.",
    "add_registry_ids": []
  },
  {
    "id": "BF-17",
    "name": "Odd-order character Lambert series",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "partial",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "partial",
      "digit_frequency_status": "partial",
      "barrier_status": "barrier_proved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The signed flux and Fejér tests leave actual threshold estimates open and do not classify the odd-order character family.",
    "add_registry_ids": []
  },
  {
    "id": "BF-18",
    "name": "Erdős–Borwein-type divisor series",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "partial",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "partial",
      "digit_frequency_status": "partial",
      "barrier_status": "barrier_proved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Exact carry flux and physical packet barriers refine methods. The arithmetic first-order thresholds remain open.",
    "add_registry_ids": [
      "GF-328",
      "GF-329",
      "GF-330"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "Exact carry flux and physical packet barriers refine methods. The arithmetic first-order thresholds remain open."
  },
  {
    "id": "BF-19",
    "name": "Valuation-weighted power schedules",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "partial",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "partial",
      "digit_frequency_status": "partial",
      "barrier_status": "barrier_proved",
      "evidence": "paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The geometric ruler and general chain log-count laws describe specified increment sums. The valuation-weighted family retains its partial status.",
    "add_registry_ids": []
  },
  {
    "id": "BF-20",
    "name": "All-prime protected-pole algebras",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "proved_normal",
      "simple_normality": "proved_simply_normal",
      "disjunctivity": "proved_disjunctive",
      "discrepancy_status": "zero_normal",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The existing protected-pole algebra classification is separate from isolated prime poles in moving Legendre and Taylor windows.",
    "add_registry_ids": []
  },
  {
    "id": "BF-21",
    "name": "Lacunary 0–1 series",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_not_simply_normal",
      "disjunctivity": "proved_non_disjunctive",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "A Lambert sum with raw multiplicities is not the original lacunary 0–1 series. The existing scope-radix frequency law remains.",
    "add_registry_ids": []
  },
  {
    "id": "BF-22",
    "name": "Algebraic irrationals",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Polynomial-phase outputs differ from the algebraic inputs. The guarded Pell schedules give local approximation criteria only.",
    "add_registry_ids": [
      "GF-320",
      "GF-322"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "Polynomial-phase outputs differ from the algebraic inputs. The guarded Pell schedules give local approximation criteria only."
  },
  {
    "id": "BF-23",
    "name": "Logarithms of rationals",
    "scope": "all integer bases b ≥ 2",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Native partitions, guarded Taylor windows, deadline, mismatch and fixed-offset restrictions refine methods. They leave all-radix rational-log laws open.",
    "add_registry_ids": [
      "GF-303",
      "GF-304",
      "GF-306",
      "GF-307",
      "GF-308",
      "GF-318",
      "GF-319",
      "GF-320",
      "GF-321",
      "GF-322",
      "GF-323",
      "GF-324",
      "GF-325",
      "GF-327"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "Native partitions, guarded Taylor windows, deadline, mismatch and fixed-offset restrictions refine methods. They leave all-radix rational-log laws open."
  },
  {
    "id": "BF-24",
    "name": "BBP-type polylogarithmic constants",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "open",
      "simple_normality": "open",
      "disjunctivity": "open",
      "discrepancy_status": "open",
      "digit_frequency_status": "open",
      "barrier_status": "barrier_proved",
      "evidence": "open"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "A clean-helper theorem gives structural unsplit localization under a particular pole cap. Arbitrary BBP and polylogarithm digit laws are unchanged.",
    "add_registry_ids": [
      "GF-327"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "A clean-helper theorem gives structural unsplit localization under a particular pole cap. Arbitrary BBP and polylogarithm digit laws are unchanged."
  },
  {
    "id": "BF-25",
    "name": "Prescribed-discrepancy synthetic expansions",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "classified",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "classified",
      "digit_frequency_status": "partial",
      "barrier_status": "resolved",
      "evidence": "paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The new increment and polynomial-phase examples have exact laws. They do not enlarge the existing classification of prescribed-discrepancy systems.",
    "add_registry_ids": []
  },
  {
    "id": "BF-26",
    "name": "Dense arithmetic Lambert series in power-of-two and aligned bases",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "partial",
      "simple_normality": "partial",
      "disjunctivity": "partial",
      "discrepancy_status": "partial",
      "digit_frequency_status": "partial",
      "barrier_status": "barrier_proved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "Weighted flux, octal displacement, Fejér and collision transfer sharpen reductions for specified Lambert series. They do not obtain the open arithmetic comparisons.",
    "add_registry_ids": [
      "GF-328",
      "GF-329",
      "GF-330",
      "GF-331"
    ],
    "metadata_field": "open_frontier",
    "metadata_append": "Weighted flux, octal displacement, Fejér and collision transfer sharpen reductions for specified Lambert series. They do not obtain the open arithmetic comparisons."
  },
  {
    "id": "BF-27",
    "name": "Mahler m-ary partition reciprocals Y_{b,m} (m ≥ 3)",
    "scope": "construction radix b",
    "statuses": {
      "full_normality": "proved_nonnormal",
      "simple_normality": "proved_not_simply_normal",
      "disjunctivity": "open",
      "discrepancy_status": "maximal_K_b",
      "digit_frequency_status": "exact_law",
      "barrier_status": "resolved",
      "evidence": "lean+paper"
    },
    "radix_results": [],
    "disposition": "retain",
    "rationale": "The chain Lambert reflection uses sums of reciprocal repunits. The Mahler partition reciprocal classification rests on a different construction.",
    "add_registry_ids": []
  }
]
~~~~

## 4. Draft registry and Phase 38 inventory

### 4.1 Theorem partition

The public theorem names below are assigned by the `lean` arrays of the TOML. The source and audit partitions are checked independently by the harness.


- **GF-300** (4) — `greedy_digit_step`, `radix_digit_sum`, `binary_one_freq_balance`, `binary_simply_normal_iff_mean`
- **GF-301** (8) — `log_prefix_sum`, `log_tail_step`, `log_wrap_identity`, `log_wrap_iff`, `log_wrap_forces_zero`, `log_rational_carry`, `log_carry_symbols`, `log_carry_run_recovery`
- **GF-302** (3) — `positive_wrap_starts_separated`, `positive_wrap_episode_bound`, `positive_wrap_total_bound`
- **GF-303** (1) — `protected_prime_excludes_reflection`
- **GF-304** (3) — `complemented_digit_counts`, `two_sided_digit_mass`, `binary_simply_normal_of_two_mass_budgets`
- **GF-305** (3) — `block_coverage`, `local_model_frequency_bounds`, `local_model_mismatch_budget`
- **GF-306** (5) — `prime_ray_unique`, `binary_three_free_rays`, `ternary_odd_five_free_rays`, `seven_ray_diagonal`, `seven_ray_pole_clearing`
- **GF-307** (8) — `collective_carry_state`, `two_component_carry`, `collective_binary_digit_balance`, `reflected_carry_defect`, `pair_complement_block`, `pair_complement_prefix`, `pair_complement_simply_normal`, `complement_involution_pairing`
- **GF-308** (1) — `large_prime_seed_obstruction`
- **GF-309** (3) — `odd_period_bias`, `cyclotomic_half_turn`, `cyclotomic_period_balance`
- **GF-310** (4) — `naf_orbit_set`, `naf_nonadjacent`, `naf_digit_charges`, `naf_charging_bound`
- **GF-311** (1) — `complement_bias_direction_barrier`
- **GF-312** (7) — `sliding_marginal_identity`, `sliding_marginal_bound`, `sliding_marginal_tendsto_zero`, `complete_table_marginals`, `complete_table_unique`, `independent_order_extension_dimension`, `endpoint_contrast_stability`
- **GF-313** (6) — `walsh_duality`, `walsh_inversion`, `anchored_walsh_count`, `anchored_walsh_reconstruction`, `binary_transition_correlation`, `binary_correlation_zero_iff`
- **GF-314** (3) — `digit_contrast_zero_mean`, `zero_mean_contrast_reconstruction`, `contrast_eliminates_marginals`
- **GF-316** (2) — `multiplier_thirteen_block`, `multiplier_thirteen_pairs`
- **GF-318** (1) — `protected_grid_word_step`
- **GF-319** (2) — `odd_taylor_residue_update`, `taylor_transition_cylinder`
- **GF-324** (1) — `variable_overlap_record_bound`
- **GF-325** (2) — `four_tied_atoms_depth_drop`, `simultaneous_four_atom_seed_drop`
- **GF-326** (1) — `cap_two_popcounts_insufficient`
- **GF-337** (2) — `gould_height_divisibility`, `gould_discrepancy_cell`
- **GF-341** (3) — `polynomial_phase_relation`, `relation_geometric_factor`, `relation_fourier_divisibility`
- **GF-342** (3) — `lambert_chain_reflection`, `lambert_chain_cleared_prefix`, `lambert_chain_prefix_from_tail`

### 4.2 Block `gf-draft`

~~~~toml gf-draft
[[result]]
id = "GF-300"
title = "Radix digit mass and the binary orbit mean"
topic = "discrepancy"
status = "lean"
statement = "Finite radix digit mass is (b − 1) times the sum of the orbit phases plus initial phase minus terminal phase. Binary simple normality is equivalent to convergence of the phase mean to 1/2."
scope = "Kernel-verified for the canonical greedy digits. The binary equivalence is a criterion. Balance for ln 2 is Open. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.greedy_digit_step", "NormalityChecker.ArithmeticBalance.radix_digit_sum", "NormalityChecker.ArithmeticBalance.binary_one_freq_balance", "NormalityChecker.ArithmeticBalance.binary_simply_normal_iff_mean"]
proof = ["notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_arithmetic_balance_sol.py"]
related = ["GF-283"]

[[result]]
id = "GF-301"
title = "Exact Taylor wraps and integer carries for the binary logarithm"
topic = "discrepancy"
status = "lean"
statement = "For r_n the fractional part of the scaled Taylor head and e_n its scaled tail, the orbit equals r_n + e_n minus the positive wrap. The wrap occurs exactly when the actual phase is less than e_n and then forces a zero digit for n > 0. Rational carry symbols give an exact run-recovery rule."
scope = "Kernel-verified for the listed Taylor identities, wrap criterion and run ending at a non-neutral symbol. Counting a prefix by this procedure may require inspecting beyond its endpoint. The wrap and carry averages are Open. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.log_prefix_sum", "NormalityChecker.ArithmeticBalance.log_tail_step", "NormalityChecker.ArithmeticBalance.log_wrap_identity", "NormalityChecker.ArithmeticBalance.log_wrap_iff", "NormalityChecker.ArithmeticBalance.log_wrap_forces_zero", "NormalityChecker.ArithmeticBalance.log_rational_carry", "NormalityChecker.ArithmeticBalance.log_carry_symbols", "NormalityChecker.ArithmeticBalance.log_carry_run_recovery"]
proof = ["notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_arithmetic_balance_sol.py"]

[[result]]
id = "GF-302"
title = "Separation and abundance bounds for positive Taylor-wrap starts"
topic = "counterexamples"
status = "lean"
statement = "If 2^H ≤ M + 1, positive wrap starts from M onward are separated by at least H + 1. On a finite interval at or beyond M the episode and total bounds count starts with the stated endpoint allowance."
scope = "Kernel-verified for positive starts. The duration-weighted mean needed for binary ln 2 is Open. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.positive_wrap_starts_separated", "NormalityChecker.ArithmeticBalance.positive_wrap_episode_bound", "NormalityChecker.ArithmeticBalance.positive_wrap_total_bound"]
proof = ["notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_arithmetic_balance_sol.py"]

[[result]]
id = "GF-303"
title = "Protected primes exclude short-offset Taylor reflection"
topic = "counterexamples"
status = "lean+paper"
statement = "Choose a prime p in (n/2,n] with p > 4 + 5·2^h. The two scaled Taylor heads at n and n+h have a protected p-pole in their sum. Bertrand's postulate gives simultaneous exclusion for all h ≥ 1 with 4 + 5·2^h ≤ n/2 eventually."
scope = "Kernel-verified protected-prime modular contradiction. Paper proof identifies the uncancelled Taylor terms. Approximate pairing and digit-only pairing remain possible. Finite certificate covers the Padé and Pell half-turn examples and their guarded prefixes. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.protected_prime_excludes_reflection"]
proof = ["notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/w1-classical-intrinsic-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
inputs = ["Bertrand's postulate"]
computation = ["scripts/phase44_arithmetic_balance_sol.py"]

[[result]]
id = "GF-304"
title = "Two independent complement budgets and arithmetic digit-frequency examples"
topic = "discrepancy"
status = "lean+paper"
statement = "Independent upper budgets for completed binary mass on the two sides of x + (1 − x) = 1 yield the interval [1 − U⁻/N,U⁺/N]. Half budgets imply simple normality. A factorial base-four construction is simply normal and nonnormal. Square-index octal digits give binary ones frequency 1/3."
scope = "Kernel-verified complement counts and frequency bounds. Paper proof deduction gives the packet construction, both arithmetic examples and divergence of both uncompressed Taylor budgets without carry deductions. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.complemented_digit_counts", "NormalityChecker.ArithmeticBalance.two_sided_digit_mass", "NormalityChecker.ArithmeticBalance.binary_simply_normal_of_two_mass_budgets"]
proof = ["notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_arithmetic_balance_sol.py"]

[[result]]
id = "GF-305"
title = "Digit transfer from guarded local models"
topic = "discrepancy"
status = "lean+paper"
statement = "For covered length C, model balance error B and indicator mismatch bound E, the digit count lies between C/b − B − E and C/b + B + E + N − C. Full coverage and sublinear errors suffice for balance. Boundary visits and total circle error bound mismatches."
scope = "Kernel-verified finite coverage and mismatch inequalities. Paper proof deduction gives the guard and sharp coverage examples. Overlap rigidity for phase models requires the distinct AC-03 hypotheses. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.block_coverage", "NormalityChecker.ArithmeticBalance.local_model_frequency_bounds", "NormalityChecker.ArithmeticBalance.local_model_mismatch_budget"]
proof = ["notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_arithmetic_balance_sol.py"]
related = ["AC-03"]

[[result]]
id = "GF-306"
title = "Finite native logarithm partitions and tagged source families"
topic = "classical"
status = "lean+paper"
statement = "Factor each native index uniquely by its chosen prime axis and restrict layers by the lane congruence. Binary and ternary ln 2 each split into four infinite families, including a Stoneham core. The binary partition has a second normal smooth family and includes staggered seven-ray packets on a positive-density set of seeds."
scope = "Kernel-verified ray ownership and the seven-ray diagonal and local pole clearing. Paper proof deduction for packing and restrictions to tagged log, polylogarithm and Lambert rows. The binary smooth-family result is inherited Paper proof. Aggregate carry balance for the whole logarithm is Open. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.prime_ray_unique", "NormalityChecker.ArithmeticBalance.binary_three_free_rays", "NormalityChecker.ArithmeticBalance.ternary_odd_five_free_rays", "NormalityChecker.ArithmeticBalance.seven_ray_diagonal", "NormalityChecker.ArithmeticBalance.seven_ray_pole_clearing"]
proof = ["notes/phase44/w1-finite-family-sol.md", "notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_finite_family_sol.py"]
related = ["GF-285", "GF-286"]

[[result]]
id = "GF-307"
title = "Collective carry, reflected seams and pair-complement sums"
topic = "classical"
status = "lean+paper"
statement = "The exact collective carry is the floor of the sum of component phases. Binary balance subtracts the average of that carry. Under reflection-invariance the seam correction is the signed difference between the two boundary masses. Pair-complement words are simply normal and have order two exactly when pair-type repeats have zero density."
scope = "Kernel-verified finite carry identities, pair-complement first-order balance and the abstract reflection pairing. Paper proof deduction for the infinite second-order criterion. Reflection and the seam condition for the native logarithm partition are Conditional, and its balance is Open. The verified repeat criterion incorporates R5 AB-1. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.collective_carry_state", "NormalityChecker.ArithmeticBalance.two_component_carry", "NormalityChecker.ArithmeticBalance.collective_binary_digit_balance", "NormalityChecker.ArithmeticBalance.reflected_carry_defect", "NormalityChecker.ArithmeticBalance.pair_complement_block", "NormalityChecker.ArithmeticBalance.pair_complement_prefix", "NormalityChecker.ArithmeticBalance.pair_complement_simply_normal", "NormalityChecker.ArithmeticBalance.complement_involution_pairing"]
proof = ["notes/phase44/w1-finite-family-sol.md", "notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/r5-review-sonnet-tracks-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_finite_family_sol.py"]

[[result]]
id = "GF-308"
title = "A bounded-offset prime-seed obstruction for unweighted packets"
topic = "counterexamples"
status = "lean+paper"
statement = "A fixed layer-offset cap and normalized spread strictly below three exclude all sufficiently large prime seeds from exact unweighted binary logarithm reset packets. The highest local pole in the q-part cannot cancel."
scope = "Kernel-verified rational-denominator obstruction with the stated unique-divisibility hypothesis. Paper proof deduction gives the explicit cutoff and the geometric reduction. Weighted and wider-offset schemes are outside these hypotheses. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.large_prime_seed_obstruction"]
proof = ["notes/phase44/w1-finite-family-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_finite_family_sol.py"]
related = ["GF-286"]

[[result]]
id = "GF-309"
title = "Odd-period bias and cyclotomic balance of periodic models"
topic = "discrepancy"
status = "lean+paper"
statement = "An odd period T has bias at least 1/(2T). An even binary period has complementary halves exactly when its half-turn is −1 modulo the reduced odd denominator. The local order valuations give a prime-power criterion."
scope = "Kernel-verified odd-period inequality and sufficiency of the modular half-turn. Paper proof gives the converse and CRT tests, the binary two-block Midy criterion. First-order balance alone leaves order two Open for a given application. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.odd_period_bias", "NormalityChecker.ArithmeticBalance.cyclotomic_half_turn", "NormalityChecker.ArithmeticBalance.cyclotomic_period_balance"]
proof = ["notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/r5-review-sonnet-tracks-sol.md", "NormalityChecker/ArithmeticBalance.lean"]
inputs = ["Hasse's prime density result for the optional density comparison"]
computation = ["scripts/phase44_balance_families_sonnet.py"]

[[result]]
id = "GF-310"
title = "Signed-digit orbit events and independent binary charges"
topic = "discrepancy"
status = "lean+paper"
statement = "With the repaired signed head, the nonzero signed digits are controlled by the half-open phase set [1/6,1/3) ∪ [2/3,5/6). Events are nonadjacent and can be charged separately to zeros and ones, giving a two-sided bound from an event-density lower bound."
scope = "Kernel-verified local orbit membership and separate zero and one charges under their stated hypotheses. Paper proof deduction explains the repaired finite head and the resulting interval. The orbit set overlaps GF-44. Event density alone permits exact balance. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.naf_orbit_set", "NormalityChecker.ArithmeticBalance.naf_nonadjacent", "NormalityChecker.ArithmeticBalance.naf_digit_charges", "NormalityChecker.ArithmeticBalance.naf_charging_bound"]
proof = ["notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/r5-review-sonnet-tracks-sol.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_balance_families_sonnet.py"]
related = ["GF-44"]

[[result]]
id = "GF-311"
title = "Boundary wraps can defeat balanced circle models"
topic = "counterexamples"
status = "lean+paper"
statement = "For each rational 0 < κ < 1/2, SB-04 constructs a target with binary ones frequency 1/2−κ and perfectly balanced limiting dyadic model means. The positive error is below 1/(n+1), model denominators are at most 4(n+1), and the wrap frequency tends to κ. Complement-invariant data cannot choose a sign of bias."
scope = "Paper proof deduction for the sharp family and its wrap accounting. Kernel-verified complement-bias direction obstruction is a separate implication. Boundary occupancy remains an independent input even when the model mean is exact. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.complement_bias_direction_barrier"]
proof = ["notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/r5-review-sonnet-tracks-sol.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_balance_families_sonnet.py"]

[[result]]
id = "GF-312"
title = "Stationary order extension as an endpoint contrast table"
topic = "discrepancy"
status = "lean+paper"
statement = "The two sliding lower marginals differ by at most an endpoint term. With fixed compatible lower marginals the next-order affine dimension is b^(k−2)(b−1)^2 for k ≥ 2. The nonlast endpoint cells reconstruct the entire table, with explicit error amplification."
scope = "Kernel-verified finite identities, unique zero-marginal completion, dimension count and stability. Paper proof deduction identifies the stationary-law extension space and its feasible probability polytope. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.sliding_marginal_identity", "NormalityChecker.ArithmeticBalance.sliding_marginal_bound", "NormalityChecker.ArithmeticBalance.sliding_marginal_tendsto_zero", "NormalityChecker.ArithmeticBalance.complete_table_marginals", "NormalityChecker.ArithmeticBalance.complete_table_unique", "NormalityChecker.ArithmeticBalance.independent_order_extension_dimension", "NormalityChecker.ArithmeticBalance.endpoint_contrast_stability"]
proof = ["notes/phase44/w1-order-extension-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_order_extension_sol.py"]

[[result]]
id = "GF-313"
title = "Anchored binary Walsh coordinates and order-two correlation"
topic = "discrepancy"
status = "lean"
statement = "After fixing both lower marginals, the binary Walsh coefficients using both endpoints reconstruct the remaining word law. At order two, uniform lower marginals and zero endpoint correlation characterize the uniform table."
scope = "Kernel-verified duality, inversion, cardinality and reconstruction for the displayed rational tables. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.walsh_duality", "NormalityChecker.ArithmeticBalance.walsh_inversion", "NormalityChecker.ArithmeticBalance.anchored_walsh_count", "NormalityChecker.ArithmeticBalance.anchored_walsh_reconstruction", "NormalityChecker.ArithmeticBalance.binary_transition_correlation", "NormalityChecker.ArithmeticBalance.binary_correlation_zero_iff"]
proof = ["notes/phase44/w1-order-extension-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_order_extension_sol.py"]

[[result]]
id = "GF-314"
title = "Conditional zero-mean contrasts for arbitrary radix"
topic = "discrepancy"
status = "lean+paper"
statement = "Tensor products of zero-mean endpoint contrasts reconstruct the free cells of a stationary extension after the lower marginals are fixed."
scope = "Kernel-verified the rational contrast basis, reconstruction of a mean-zero vector and removal of marginal terms. Paper proof deduction supplies the finite-order extension criterion. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.digit_contrast_zero_mean", "NormalityChecker.ArithmeticBalance.zero_mean_contrast_reconstruction", "NormalityChecker.ArithmeticBalance.contrast_eliminates_marginals"]
proof = ["notes/phase44/w1-order-extension-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_order_extension_sol.py"]
related = ["GF-312", "GF-313"]

[[result]]
id = "GF-315"
title = "Finite-order transfer through powers, affine maps and quotient tiling"
topic = "discrepancy"
status = "paper"
statement = "Uniformity at sufficiently many overlapping positions and all starting phases gives lower-order power-radix laws. In the original radix integer affine maps admit guarded finite-order estimates. Uniform independent quotient carry gives exact order preservation under the stated coprimality."
scope = "Paper proof. Fixed finite-order normality does not in general pass through multiplication. The guarded bounds require their stated horizon, phase coverage and carry hypotheses. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-order-extension-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md"]
computation = ["scripts/phase44_order_extension_sol.py"]
related = ["GF-292", "GF-298"]

[[result]]
id = "GF-316"
title = "An irrational automatic example upgraded by multiplication by thirteen"
topic = "discrepancy"
status = "lean+paper"
statement = "Concatenate twelve-bit blocks spelling the integers 63 and 126 according to the Thue–Morse sequence. Multiplying by thirteen gives a uniform binary pair law. The preimage has exact order one and the image exact order two."
scope = "Kernel-verified block values and cyclic pair counts. Paper proof deduction handles seams, irrationality and the limiting triple obstruction. The rational 1/65 example is a separate control. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.multiplier_thirteen_block", "NormalityChecker.ArithmeticBalance.multiplier_thirteen_pairs"]
proof = ["notes/phase44/w1-order-extension-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_order_extension_sol.py"]

[[result]]
id = "GF-317"
title = "Exact order steps at every order and linear decision certificates"
topic = "discrepancy"
status = "paper"
statement = "For k ≥ 2, two rotations of a de Bruijn word with a common nonzero seam vertex give exact order k under Thue–Morse block selection, with prefix frequency error at most b^k/N. The finite stationary-law decision procedure returns a rational witness, a dual certificate or an infeasibility certificate."
scope = "Paper proof for the order construction and the rational procedure. Resource limits may interrupt search. Premises of the feasible polytope must be justified for the target. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-order-extension-sol.md", "notes/phase44/w1-engine-proof-accessibility-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md"]
computation = ["scripts/phase44_order_extension_sol.py"]

[[result]]
id = "GF-318"
title = "Protected prime sections of actual classical digit windows"
topic = "classical"
status = "lean+paper"
statement = "For ln 2 and L(1, χ₋₃), the prime-index Legendre quotients have a protected pole. Guarded post-clearing blocks contain linearly many distinct words in log₂ q with no complementary pair, where q is the odd reduced denominator after clearing."
scope = "Kernel-verified one-step residue and word-grid arithmetic. Paper proof uses the Legendre congruences, protected orders and approximation slopes. These are moving windows. Whole-orbit transition density is Open. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.protected_grid_word_step"]
proof = ["notes/phase44/w1-classical-intrinsic-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
inputs = ["Prime number theorem in arithmetic progressions for the specified prime class"]
computation = ["scripts/phase44_classical_intrinsic_sol.py"]
related = ["GF-284"]

[[result]]
id = "GF-319"
title = "Actual logarithm transition windows from an odd-denominator Taylor recurrence"
topic = "classical"
status = "lean+paper"
statement = "A recurrence for the exact odd residue of an adaptively truncated Taylor head supplies signed enclosures for actual binary transitions. The short guard certifies an infinite schedule at bounded multiplicative scales. Absolute Taylor enclosures also restrict the high pre-clearing residues of other heads."
scope = "Kernel-verified one-step residue and guarded cylinder implications. Paper proof supplies the error and recurrence schedule. Finite certificate counts 1,044 of 1,049 reference transitions on the specified prefix. Positive lower transition density is Open. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.odd_taylor_residue_update", "NormalityChecker.ArithmeticBalance.taylor_transition_cylinder"]
proof = ["notes/phase44/w1-classical-intrinsic-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
inputs = ["Finite irrationality exponent of ln 2, as cited in Track D"]
computation = ["scripts/phase44_classical_intrinsic_sol.py"]
related = ["GF-283", "GF-284"]

[[result]]
id = "GF-320"
title = "Protected quadratic, logarithmic, Padé, Apéry and Cahen schedules"
topic = "classical"
status = "paper"
statement = "Prime-index quadratic forms protect several log and arctangent combinations. A ternary BC-26 schedule clears logarithmic depth. Odd exponential Padé sections have precision-to-log-denominator ratio tending to two. Apéry and Cahen recurrences supply separate protected prime sections, and Pell and reciprocal Fibonacci sections give guarded approximation inputs."
scope = "Paper proof for the local arithmetic and guarded windows. The Gaussian arctan(1/3) leg reaches irrationality grade independently. Distributional limits for these named targets are Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-classical-intrinsic-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
inputs = ["Phase 43 Legendre and Apéry approximation bounds", "Arndt corrected Gosper series for reciprocal Fibonacci"]
computation = ["scripts/phase44_classical_intrinsic_sol.py"]
related = ["GF-283", "GF-284"]

[[result]]
id = "GF-321"
title = "Hybrid full and smooth growing logarithm heads"
topic = "classical"
status = "paper"
statement = "For the binary and ternary native logarithm families, adding any subset of smooth seeds through (log N)^A to the admissible consecutive head preserves discrepancy O((log N)^(−δ)) for fixed A > 1 and 0 < δ < 1/4. Taking all eligible seeds gives positive limiting retention at this scale."
scope = "Paper proof for growing subseries. A translated half-interval bound uniform in the endpoint already controls all harmonics by doubling invariance. Full consecutive heads beyond the old cutoff and the actual completed logarithm remain Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-classical-intrinsic-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
inputs = ["GF-285 active-prefix and sieved differencing estimates", "Erdős–Turán inequality, prime number theorem, Selberg sieve and Dickman–de Bruijn law"]
computation = ["scripts/phase44_classical_intrinsic_sol.py"]
related = ["GF-285"]

[[result]]
id = "GF-322"
title = "Strict binary upper discrepancy is equivalent to positive lower transition density"
topic = "classical"
status = "paper"
statement = "For any binary orbit, D⁺ < 1 holds exactly when the lower transition density is positive, equivalently when the lower mean of the distance to the nearest integer is positive. The same positivity can be tested through guarded rational windows of comparable successive lengths and negligible clearing."
scope = "Paper proof of the criterion. Its logarithm instance reduces to one explicit odd-residue interval-count theorem. That density estimate and the corresponding named-constant discrepancy conclusions are Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-classical-intrinsic-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_classical_intrinsic_sol.py"]
related = ["GF-284", "GF-319", "GF-320"]

[[result]]
id = "GF-323"
title = "Elementary sixth-power subset-sum banks and positive partition deadlines"
topic = "classical"
status = "paper"
statement = "A short extrapolation and prime-divisor count give twisted scalar banks of maximum cofactor O((log p)^6(log log p)^2) on a wider multiplicative interval. Colored allocation yields a positive dyadic ln 2 partition closing by O(N(log N)^6(log log N)^5)."
scope = "Paper proof. Ordinary banks treat primes below 2^85 as exceptional. An effective sufficient stage ratio R is greater than 2^(2^85). The narrower elementary bank and the stronger analytic GF-287 deadline have distinct bounds. The N log N deadline is Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_partitions_lambert_sol.py"]
related = ["GF-282", "GF-287"]

[[result]]
id = "GF-324"
title = "Variable overlap needed for near-logarithmic deadlines"
topic = "counterexamples"
status = "lean+paper"
statement = "For L+1 active consecutive records whose minima grow by at most a factor R per step, their first and last minima differ by at most a factor R^L. If M_N ≤ A N log₂ N (log₂ log₂ N)^β eventually, the liminf of Ω(N)(log A + β log(log₂ log₂ N))/log log N is at least one."
scope = "Kernel-verified finite record bound. Paper proof deduction supplies the deadline implication using the inherited lower bound. No uniform sharp overlap schedule is asserted. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.variable_overlap_record_bound"]
proof = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_partitions_lambert_sol.py"]
related = ["GF-287"]

[[result]]
id = "GF-325"
title = "Simultaneous depth drops with any fixed even number of tied atoms"
topic = "discrepancy"
status = "lean+paper"
statement = "For any fixed even number of deepest atoms and any fixed number of disjoint packets, CRT and shallower completion realize prescribed binary depth drops. With four tied deepest atoms, a 17-atom completed witness has native depth 2059 and reduced depth 2058."
scope = "Kernel-verified for the displayed four-atom seeds and completed finite depth-drop witness. Paper proof deduction for the general completion and simultaneous construction. R4 E-m2 distinguishes the finite one-bit drop from the general family. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.four_tied_atoms_depth_drop", "NormalityChecker.ArithmeticBalance.simultaneous_four_atom_seed_drop"]
proof = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_partitions_lambert_sol.py"]
related = ["GF-288"]

[[result]]
id = "GF-326"
title = "Cap-two profiles and packet popcounts allow opposite digit bias"
topic = "counterexamples"
status = "lean+paper"
statement = "The positive dyadic patterns (2,1^a,0,1^b) with a,b ≥ 1 have the same support profile and packet popcounts for a fixed a+b. Their completed one-frequency is (a+1)/(a+b+2). Swapping a and b reverses a strict bias when a ≠ b."
scope = "Kernel-verified finite periodic counterexample. Paper proof deduction gives the carry telescope and the full extremizing family. Realizability by the native logarithm atoms is Open. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.cap_two_popcounts_insufficient"]
proof = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_partitions_lambert_sol.py"]
related = ["GF-304", "GF-307"]

[[result]]
id = "GF-327"
title = "Selective unsplit localization and the BC-26 radix distinction"
topic = "classical"
status = "paper"
statement = "An original clean helper row u b^(−dn)/n with the specified units permits whole-row localization for a positive alphabet whose remaining unretained primary denominators are O(N). A different BC-26 Taylor row of rate 3/4 cannot be a finite catalogue of same-index integer-radix lanes with positive rational slopes. Its rate 1/3 representation fits."
scope = "Paper proof for the helper-row theorem and elementary rational-base mismatch. Positive dissection and addition of an auxiliary stream yield different localization assertions. Pure unsplit localization in the remaining radices and intrinsic digit laws are Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "notes/phase44/s0-audit-phase43-sol.md", "notes/phase43/w1-partitions-sol.md", "notes/phase44/w1-finite-family-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md"]
computation = ["scripts/phase44_partitions_lambert_sol.py"]
related = ["GF-288", "GF-323"]

[[result]]
id = "GF-328"
title = "Genuine binary Lambert carries from weighted boundary flux"
topic = "discrepancy"
status = "paper"
statement = "For leftward transports of binary units, the actual column count equals the nominal count plus the first difference of boundary flux. The carry is the floor of the geometric nominal tail plus one half of the geometric flux tail minus one half of the present flux. A linear flux envelope gives exact finite floor brackets."
scope = "Paper proof for ordinary E(4) and critical E∗(2) carry formulas. The required mean comparisons with their first-order thresholds are Open. Finite certificates verify flux identities only in the replayed ranges. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_partitions_lambert_sol.py"]
related = ["GF-294"]

[[result]]
id = "GF-329"
title = "Physical displacement and supply obstructions for the seven-unit octal packet"
topic = "counterexamples"
status = "paper"
statement = "A negative mark-one packet of length parameter L at stretch k needs displacement spread at least 4k(L+3)−(3L+2), including 8k for the top triple. At stretch three, a source-disjoint packing using L ≥ 11 earns at most 7/60 per octal digit."
scope = "Paper proof for the grid and counting obstructions. Grid sharpness leaves arithmetic realization Open. Finite certificates evaluate exact single-source thresholds. The octal credit has no proved direct transfer to the binary signed margins. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_partitions_lambert_sol.py"]
related = ["GF-295"]

[[result]]
id = "GF-330"
title = "One Fejér-weighted Fourier projection tests signed binary first-order balance"
topic = "discrepancy"
status = "paper"
statement = "Under the inherited seam and absolute mark estimates, one iterated Fejér-weighted imaginary projection gives a necessary and sufficient test for convergence of the one-frequency and for simple normality. True aliases are retained inside the finite arithmetic tail."
scope = "Paper proof for the equivalences. Bounds on the projected arithmetic estimates at open stretches are Conditional, and those estimates themselves are Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_partitions_lambert_sol.py"]
related = ["GF-294"]

[[result]]
id = "GF-331"
title = "Raw collisions control fixed-order completed binary entropy"
topic = "discrepancy"
status = "paper"
statement = "A two-way collision comparison with a carry cutoff bounds every fixed-order completed entropy defect for a stationary joint prefix law of critical E∗(2). A raw log collision deficit o(w) along unbounded widths forces a fair completed cluster law, and fairness gives an O(log w) raw deficit."
scope = "Paper proof for the entropy bound with the inherited carry-tail estimate. Normality of the actual series would require the deficit condition for every cluster law. The arithmetic assertion is Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
inputs = ["GF-294 exponential carry tail"]
computation = ["scripts/phase44_partitions_lambert_sol.py"]
related = ["GF-294"]

[[result]]
id = "GF-332"
title = "Minimal polynomials and joint laws of mixed-clock frequencies"
topic = "discrepancy"
status = "paper"
statement = "A finite linear-dependence algorithm computes the minimal polynomial of each algebraic word frequency. Rationality of one oriented zero-site mass tests rationality of all frequencies. Two least-degree clocks with prescribed rational sign densities and an independently uniform higher-degree head realize explicit families."
scope = "Paper proof in the mixed polynomial-clock hypotheses of GF-289. Simple normality is decidable within this class. The term realization refers to the displayed family. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_general_discovery_sol.py"]
related = ["GF-289"]

[[result]]
id = "GF-333"
title = "Prime-power drift reduction for fixed undilated theta quotients"
topic = "discrepancy"
status = "paper"
statement = "A descending-prime pass computes the drift core. At 3^a with a ≥ 2 the local drift vanishes. The order-two core 164365 supports the specified order-preserving lifts."
scope = "Paper proof for the drift and reduction. The existence of an order-three or a second order-two core is Open. Bounded scans and two additional evaluations are separate Finite certificates. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_general_discovery_sol.py"]
related = ["GF-290", "GF-345"]

[[result]]
id = "GF-334"
title = "Euler prime-power obstructions and completed-tail balance reduction"
topic = "discrepancy"
status = "paper"
statement = "If b generates the units modulo an odd prime power p^a and b^k divides p−1, each Euler or Euler-cube polynomial operator has the length-k uniform word law mixed with positive mass on the two constant words. Binary simple normality is equivalent to equality of the two oriented zero masses. Signed polygonal subsequences realize rational splits, and actual Euler-square balance reduces to a signed preceding-gap limit."
scope = "Paper proof for the obstruction and reduction. The ordinary completed first-order balance of Euler square and corresponding higher CM powers is Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_general_discovery_sol.py"]
related = ["GF-289", "GF-290"]

[[result]]
id = "GF-335"
title = "Increment-clock histograms, affine and joint laws"
topic = "discrepancy"
status = "paper"
statement = "Local edit sums determine all word frequencies and approximate limiting discrepancy at arbitrary precision. Rational affine transformations and aligned or coprime increment clocks have the stated marginal or joint laws. The substitution endpoint test uses a certified cylinder floor."
scope = "Paper proof for the laws with their denominator and clock conditions. Finite certificate for the 24-place outward enclosure of reciprocal Fermat discrepancy. In binary the ones frequency of R_(2,2) is 0.53701074643456627… and that of its complement F is 0.46298925356543373…. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_general_discovery_sol.py"]
related = ["GF-291", "GF-297", "GF-298", "GF-343"]

[[result]]
id = "GF-336"
title = "Composite Kempner ladders and periodic Stern or Gould weights"
topic = "discrepancy"
status = "paper"
statement = "For every a ≥ 1, K_(3,2)/(2·163^a) has exact ternary order four, and K_(3,8)/(2·487^a) has exact order five in radix 3 and order one in radix 243. Dyadic periodic weights of arbitrary period for the Stern and Gould clocks admit an exact criterion at moduli coprime to six."
scope = "Paper proof with Finite certificates for the core tables and recurrence weights. The order results concern the displayed clocks and denominators. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_general_discovery_sol.py"]
related = ["GF-293"]

[[result]]
id = "GF-337"
title = "Exact discrepancy of the positive Gould clock at every odd denominator"
topic = "discrepancy"
status = "lean+paper"
statement = "At odd d=3^e m with 3 coprime to m, the limiting extreme discrepancy is 1/(2^e m), and the binary zero-frequency is 1/2 + 1/(2^(e+1)m)."
scope = "Kernel-verified valuation and local discrepancy cell. Paper proof deduction uses the inherited residue law and its positive orientation at zero. Exact finite evaluation is a separate check. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.gould_height_divisibility", "NormalityChecker.ArithmeticBalance.gould_discrepancy_cell"]
proof = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_general_discovery_sol.py"]
related = ["GF-293"]

[[result]]
id = "GF-338"
title = "Stoneham retention in degree 256 and two infinite degree-four descents"
topic = "discrepancy"
status = "paper"
statement = "For odd construction radix and parameter two, degree 256 and degrees 4p^r for r ≥ 0 and p in {616318177,164511353} meet the retained-denominator criterion. The generic transfer then gives normality of every rational polynomial of each listed degree evaluated at the Stoneham number."
scope = "Paper proof reduces retention to nonvanishing on the stated domains. Finite certificates give two closed residue orbits and a 582-cell degree-256 partition at working budget 2050. The normality deduction is a Lean-supported paper proof using the existing rational_sum_normal_of_retention theorem. The first-order degree-two cyclic descent has zero residue on some cuts, so that method cannot certify every degree 2p^r. Remaining degrees beyond the earlier classifications and the present cases are Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "NormalityChecker/StonehamPolynomialRetention.lean#L161"]
inputs = ["Phase 16 and 17 generic Stoneham retention transfer"]
computation = ["scripts/phase44_general_discovery_sol.py"]
related = ["ST-12", "ST-13", "ST-23"]

[[result]]
id = "GF-339"
title = "Distinct reciprocal packet residues can have Weyl means tending to one"
topic = "counterexamples"
status = "paper"
statement = "There are abstract admissible reciprocal packet starts with all 6t residues distinct whose Weyl mean tends to one. Pairwise distinct shadows cannot by themselves imply cancellation."
scope = "Paper proof for the explicit counterexample orbit. The actual reciprocal start and its cancellation remain Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_general_discovery_sol.py"]
related = ["GF-338"]

[[result]]
id = "GF-340"
title = "Rationally related cap-M clocks and an almost-sure rate"
topic = "discrepancy"
status = "paper"
statement = "Under the cap-M continued-fraction measure assumptions, simultaneous analytic observables sampled at floor(λ_i n)+h_i for positive rational λ_i are jointly uniform if each same-effective-base group has no nonzero constant rational combination. Fixed nonzero Weyl frequencies decay almost surely as O(N^(−1/2+ε))."
scope = "Paper proof under the cap-M hypotheses. The almost-sure assertion concerns the random model. An explicit arithmetic construction rate and growing-shift ordinary estimates are Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]
computation = ["scripts/phase44_general_discovery_sol.py"]
related = ["GF-294"]

[[result]]
id = "GF-341"
title = "Exact digit laws of polynomial phases and ternary cubic order four"
topic = "discrepancy"
status = "lean+paper"
statement = "For an irrational leading coefficient α and degree d, the limiting digit law depends only on b,d and the fractional part of d!α. At d+1 distinct offsets, uniformity holds exactly when a primitive relation coefficient is divisible by b. Degree p^a in radix p gives uniformity through at least d+⌊d/2⌋. Every such ternary cubic has exact order four. The limiting orbit measure has an exact polytope formula and its discrepancy is computable by radix-grid enclosures under the algebraic input hypothesis."
scope = "Kernel-verified finite-difference relation and Fourier factor divisibility. Paper proof applies Weyl and computes the exact order by a terminating polytope algorithm for algebraic phase. The prime-power uniformity lower bound may be strict. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.polynomial_phase_relation", "NormalityChecker.ArithmeticBalance.relation_geometric_factor", "NormalityChecker.ArithmeticBalance.relation_fourier_divisibility"]
proof = ["notes/phase44/w1-wildcard-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]
inputs = ["Weyl polynomial equidistribution"]
computation = ["scripts/phase44_wildcard_sol.py"]

[[result]]
id = "GF-342"
title = "Divisibility-chain Lambert reflection, sparse word laws and nonnormality"
topic = "discrepancy"
status = "lean+paper"
statement = "For 2 ≤ a_1 and a_(j+1)/a_j an integer ≥ 2, the Lambert sum of 1/(b^a_j−1) has a reflected prefix controlled by its b-adic ruler column series and the level counter. Local corrections give exact word frequencies with O_L(log² N) counting error. The limit has a full-measure set of Hausdorff dimension zero. Universal finite-order caps imply nonnormality in the defining radix."
scope = "Kernel-verified finite reflection and a prefix identity given its strict tail enclosure. Paper proof deduction supplies the enclosure for the actual infinite series, recurrence, correction law and caps. The O(K+L) digit count covers correction data only. The geometric binary increment series R has ones frequency 0.53701074643456627…, and its reciprocal Fermat complement F has 0.46298925356543373…. Cross-provider AI review is not independent human peer review."
lean = ["NormalityChecker.ArithmeticBalance.lambert_chain_reflection", "NormalityChecker.ArithmeticBalance.lambert_chain_cleared_prefix", "NormalityChecker.ArithmeticBalance.lambert_chain_prefix_from_tail"]
proof = ["notes/phase44/w1-wildcard-sonnet.md", "notes/phase44/r5-review-sonnet-tracks-sol.md", "NormalityChecker/ArithmeticBalance.lean"]
computation = ["scripts/phase44_wildcard_sonnet.py"]
related = ["GF-297", "GF-298", "GF-335"]

[[result]]
id = "GF-343"
title = "Outward exact discrepancies for divisibility-chain Lambert examples"
topic = "discrepancy"
status = "computation"
statement = "At word depth 120 and correction cutoff 105, the finite rational enclosure of D_∞(R_(2,2);2) is [0.211806683357029269532497753, 0.211806683357029269532497755]. The same discrepancy holds for the reflected reciprocal Fermat orbit by GF-298. Four other outward enclosures are in the proof note."
scope = "Finite certificate for the rational endpoint evaluation using the separate Paper proof grid and tail bound. This is discrepancy, distinct from either binary ones frequency. The repaired outward rounding incorporates R5 W-1. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-wildcard-sonnet.md", "notes/phase44/r5-review-sonnet-tracks-sol.md"]
computation = ["scripts/phase44_wildcard_sonnet.py"]
related = ["GF-298", "GF-335", "GF-342"]

[[result]]
id = "GF-344"
title = "Offline proof-accessibility frontiers, exact adapters and resource recovery"
topic = "certificates"
status = "computation"
statement = "Finite regression fixtures cover stationary order constraints and dual replay, balance/phase and native source checks, exact nullspace enumeration, bounded resumable work, private SQLite snapshots and loopback reporting."
scope = "Finite certificate and operational regression evidence. R6 reports 1,658 tamper rejections and leaves M1–M5 open at this baseline, including evidence attribution and deployment. A submitted carry model or finite digit check stays within its evaluated scope. No classical digit law follows. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/w1-engine-proof-accessibility-sol.md", "notes/phase44/engine-resource-ops.md", "notes/phase44/computational-research-handoff.md", "notes/phase44/r2-review-engine-sonnet.md", "notes/phase44/r6-review-track-t-sonnet.md"]
computation = ["scripts/test_arithmetic_phase44.py", "scripts/arithmetic_engine/phase44.py", "scripts/arithmetic_engine/phase44_balance.py"]
related = ["GF-299", "GF-317"]

[[result]]
id = "GF-345"
title = "Exact undilated theta tables at 1001155 and 1001755"
topic = "certificates"
status = "computation"
statement = "Exact half-period replays at cap 250000 give zero drift, equal one-bit counts and unequal two-bit counts for both denominators. The two-bit counts are (20046186636,20045866264,20045866264,20046186636) and (20070421884,20069700616,20069700616,20070421884), respectively."
scope = "Finite certificate for these two reconstructed tables. GF-290 supplies the Paper proof interpreting each as exact binary order one. This is a targeted two-case retry. The gap beyond one million has no new exhaustive claim. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/computational-research-handoff.md", "notes/phase44/r2-review-engine-sonnet.md", "notes/phase44/theta-extension-receipt.json"]
computation = ["scripts/phase44_theta_extension_sol.py"]
related = ["GF-290", "GF-333"]

[[result]]
id = "GF-346"
title = "Dependency-aware verification and Hail execution receipts"
topic = "certificates"
status = "computation"
statement = "The verifier inventories reverse Lean and script dependencies, reuses trusted receipts under conservative keys, and exposes dev, integration and full tiers. The documented Hail trials report exact executed and reused check counts and Linux process-group timeout cleanup."
scope = "Finite certificate for the stated runs and regression fixtures. The recorded durations are host-specific measurements. R1 distinguishes the full release gate from narrower accelerated tiers. This evidence does not certify an arithmetic digit limit. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase44/dependency-aware-verification.md", "notes/phase44/r1-review-infra-sonnet.md"]
computation = ["scripts/verify.sh"]
related = ["GF-299"]
~~~~

### 4.3 Block `ba-draft`

~~~~toml ba-draft
[[barrier]]
id = "BA-144"
name = "Short-offset Taylor reflection fails at protected primes"
category = "proof_mechanism_limitation"
registry_ids = ["GF-303"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Obtaining binary balance of ln 2 by exact reflection of bounded-offset Taylor remainders."
blocked_mechanism = "Pairing the scaled rational Taylor heads at n and n+h with exact complementary phases."
statement = "A prime p in (n/2,n] with p > 4+5·2^h survives in the denominator of the sum. Thus no such pair has integral sum."
witness_or_bound = "The excluded offsets eventually include every h ≥ 1 with 4+5·2^h ≤ n/2."
bypass_conditions = "Use other approximants, approximate pairings with guards, or digit-only reflection."
evidence_level = "Lean-supported paper proof"
lean_scope = "Kernel-verified ingredient NormalityChecker.ArithmeticBalance.protected_prime_excludes_reflection. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/w1-classical-intrinsic-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]

[[barrier]]
id = "BA-145"
name = "Raw Taylor digit-mass budgets diverge on both complement sides"
category = "proof_mechanism_limitation"
registry_ids = ["GF-304"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Bounded binary digit mass for ln 2 or its complement via raw budgets."
blocked_mechanism = "Separate packet popcounts without grouping or carry subtraction."
statement = "The raw mass divided by the prefix length tends to infinity for each of the two positive Taylor representations."
witness_or_bound = "For any K use K fixed packets with asymptotic slope 1/2 each (indices 3^k or 2^k, respectively)."
bypass_conditions = "Group packets or prove substantial carry deductions."
evidence_level = "Paper proof"
lean_scope = "Paper proof. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]

[[barrier]]
id = "BA-146"
name = "Vanishing circle error does not transfer first-order balance"
category = "transfer_counterexample"
registry_ids = ["GF-311"]
expansion_ids = []
benchmarks = []
target_property = "Transfer of one-digit balance from circle approximations."
blocked_mechanism = "Perfectly balanced rational models of polynomial denominator with vanishing circle error alone."
statement = "For every rational 0 < κ < 1/2, SB-04 has a target with binary ones frequency 1/2−κ, balanced limiting model mean and wrap frequency κ."
witness_or_bound = "Concatenate blocks with a bounded-run mixed part and a deliberate zero block. The positive approximation error is below 1/(n+1), with model denominators at most 4(n+1)."
bypass_conditions = "Control the signed seam contribution or the boundary visits in addition to circle error."
evidence_level = "Paper proof"
lean_scope = "Paper proof. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/r5-review-sonnet-tracks-sol.md", "NormalityChecker/ArithmeticBalance.lean"]

[[barrier]]
id = "BA-147"
name = "Bounded-offset unweighted packets miss large prime seeds"
category = "proof_mechanism_limitation"
registry_ids = ["GF-308"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Covering all native seeds by exact unweighted pole resets."
blocked_mechanism = "A fixed layer-offset cap and normalized spread below the prime-axis radix factor."
statement = "A binary packet with a prime seed q at offset d requires q ≤ K·K!, K=3^(d+1)−1. The analogous odd ternary packet uses K=5^(d+1)−1."
witness_or_bound = "The q-part after clearing has nonzero highest local pole. With zero binary offset every q ≥ 5 is excluded."
bypass_conditions = "Use weights or permit unbounded offsets or changed spread."
evidence_level = "Lean-supported paper proof"
lean_scope = "Kernel-verified ingredient NormalityChecker.ArithmeticBalance.large_prime_seed_obstruction. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-finite-family-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]

[[barrier]]
id = "BA-148"
name = "The BC-26 factor 3/4 is incompatible with same-index integer-radix lanes"
category = "proof_mechanism_limitation"
registry_ids = ["GF-327"]
expansion_ids = []
benchmarks = ["BC-11", "BC-26", "BF-23"]
target_property = "Same-index native representation of the 3/4 Taylor row for L(1, χ₁₂)."
blocked_mechanism = "Finite lanes of rational-function weights times integer-base exponential factors with positive rational slopes."
statement = "On an unbounded partition cell the slowest surviving exponential forces 3/4=b^(−r), impossible by its positive 3-adic valuation. The specified ln 10 correction with ratio 3/8 has the same obstruction."
witness_or_bound = "The coefficient of the slowest rate has logarithm O(log j). Taking j-th roots identifies that rate."
bypass_conditions = "Use the separate 1/3 representation of BC-26, or change the indexing or representation class."
evidence_level = "Paper proof"
lean_scope = "Paper proof. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "notes/phase44/s0-audit-phase43-sol.md", "notes/phase43/w1-partitions-sol.md"]

[[barrier]]
id = "BA-149"
name = "Cap-two interval profiles and popcounts do not determine completed bias"
category = "information_limitation"
registry_ids = ["GF-326"]
expansion_ids = []
benchmarks = []
target_property = "Determining the binary bias of a positive dyadic group sum."
blocked_mechanism = "Using the overlap profile and individual group popcounts alone."
statement = "The patterns (2,1^a,0,1^b) and (2,1^b,0,1^a) give opposite biases for a ≠ b and identical profiles and popcounts."
witness_or_bound = "The frequencies are (a+1)/(a+b+2) and (b+1)/(a+b+2)."
bypass_conditions = "Track the true carry at cuts or retain the column ordering."
evidence_level = "Lean-supported paper proof"
lean_scope = "Kernel-verified ingredient NormalityChecker.ArithmeticBalance.cap_two_popcounts_insufficient. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]

[[barrier]]
id = "BA-150"
name = "Seven-unit octal packets require wide negative-source displacement"
category = "proof_mechanism_limitation"
registry_ids = ["GF-329"]
expansion_ids = ["EA-15"]
benchmarks = ["BC-39", "BF-18", "BF-26"]
target_property = "Obtaining the required octal saving from negative mark-one packets of every length."
blocked_mechanism = "A common bounded valuation-displacement band or a packing restricted to long packets."
statement = "The necessary spread is at least 4k(L+3)−(3L+2), and the top triple alone needs 8k. At k=3 and L≥11 the density credit is at most 7/60, below the inherited budget."
witness_or_bound = "Consecutive nominal sites give the sharp grid span. Single-source thresholds at stretch three are B(24) and B∗(25)."
bypass_conditions = "Establish an arithmetic supply of shorter or other packets. A binary threshold also needs a binary transfer."
evidence_level = "Paper proof"
lean_scope = "Paper proof. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]

[[barrier]]
id = "BA-151"
name = "Distinct reciprocal packet residues permit Weyl mean one"
category = "information_limitation"
registry_ids = ["GF-339"]
expansion_ids = []
benchmarks = ["BF-10"]
target_property = "Cancellation of a reciprocal packet Weyl mean."
blocked_mechanism = "Using the distinctness of the 6t residue shadows as the sole cancellation input."
statement = "The explicit abstract starts have all 6t residues distinct and Weyl mean tending to one."
witness_or_bound = "Take Q=2^(3t)+1 and start 1. The first and second halves are the positive and negative powers of two below 2^(3t), with total circle distance less than two."
bypass_conditions = "Prove spread or cancellation for the actual starting residues."
evidence_level = "Paper proof"
lean_scope = "Paper proof. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]

[[barrier]]
id = "BA-152"
name = "Divisibility-chain Lambert constants have universal finite-order caps"
category = "actual_restriction"
registry_ids = ["GF-342"]
expansion_ids = []
benchmarks = []
target_property = "Normality in the defining radix of a divisibility-chain Lambert sum."
blocked_mechanism = "Any choice of chain with every successive quotient an integer at least two."
statement = "The sparse correction law uniformly precludes L-normality for L≥10 in radix 2, L≥6 in radix 3, L≥5 in radix 4 and L≥3 in radix 10, and precludes full normality for every defining radix."
witness_or_bound = "The explicit cylinder counts have polylogarithmic prefix errors and doubly-exponential waiting lower bounds."
bypass_conditions = "The obstruction uses the divisible chain and defining radix. Other radices and families are outside its scope."
evidence_level = "Paper proof"
lean_scope = "Paper proof. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-wildcard-sonnet.md", "notes/phase44/r5-review-sonnet-tracks-sol.md", "NormalityChecker/ArithmeticBalance.lean"]

[[barrier]]
id = "BA-153"
name = "Fixed-prime native catalogues cannot cover infinitely many new prime indices"
category = "proof_mechanism_limitation"
registry_ids = ["GF-306"]
expansion_ids = ["EA-01", "EA-04", "EA-15"]
benchmarks = ["BC-08", "BC-09", "BC-24", "BC-26", "BF-23", "BF-24"]
target_property = "Exact source coverage by a finite native catalogue."
blocked_mechanism = "Fixed-prime-support lanes and finitely many exceptional indices."
statement = "If infinitely many primes divide native indices, some such prime lies outside the finite union of all lane supports and exceptional index factors."
witness_or_bound = "The 4 mod 8 BBP lane contains 4q for every odd prime q. The log, Dirichlet and Lambert rows give the other examples."
bypass_conditions = "Admit varying prime support, use a different source, or change the coverage relation."
evidence_level = "Paper proof"
lean_scope = "Paper proof. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-finite-family-sol.md", "notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]

[[barrier]]
id = "BA-154"
name = "First-order Stoneham cyclic descent vanishes on a degree-two slice"
category = "proof_mechanism_limitation"
registry_ids = ["GF-338"]
expansion_ids = []
benchmarks = ["BF-02"]
target_property = "Proving retained denominators for every degree 2p^r at parameter two."
blocked_mechanism = "First-order cyclic reduction to the degree-two mass modulo p."
statement = "The degree-two mass M_2(y) vanishes on 3/2 ≤ y < 2. The normalized cuts for degree 2p^r range over the entire octave, so the first-order residue test encounters zero."
witness_or_bound = "The unrestricted degree-two mass is one, and on that interval only the zero-deficit tuple of weight one is omitted."
bypass_conditions = "Use higher congruences or a direct dyadic nonvanishing proof."
evidence_level = "Paper proof"
lean_scope = "Paper proof for the vanishing obstruction. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "NormalityChecker/StonehamPolynomialRetention.lean", "notes/phase16/dyadic-stoneham.md", "notes/phase17/dyadic-stoneham-classification.md"]

[[barrier]]
id = "BA-155"
name = "Finite-order radix-power transfer requires a phase hypothesis"
category = "transfer_counterexample"
registry_ids = ["GF-315"]
expansion_ids = []
benchmarks = []
target_property = "Transferring fixed finite-order laws between b and b^m for m ≥ 2."
blocked_mechanism = "Treating arbitrary overlapping frequencies as the phase-zero aligned law, or claiming more than the sharp downwards order."
statement = "Order k in b^m forces base-b overlapping uniformity through (k−1)m+1, and this guarantee is sharp. No fixed base-b overlapping order forces simple normality in b^m."
witness_or_bound = "A delayed copy biases the first window spanning the last phase across k+1 blocks. In the opposite direction a phase-tagged Euler circuit has uniform pooled words with a biased phase-zero first digit."
bypass_conditions = "Control the necessary aligned phase law, or use the stated sharp transfer length."
evidence_level = "Paper proof"
lean_scope = "Paper proof. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-order-extension-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md"]

[[barrier]]
id = "BA-156"
name = "Short dyadic partition deadlines force growing open-group overlap"
category = "actual_restriction"
registry_ids = ["GF-324"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Near-logarithmic positive partition deadlines under finite overlap."
blocked_mechanism = "Uniformly bounded open-group capacity at every cut."
statement = "For L+1 active consecutive records whose minima grow by at most a factor R per step, their first and last minima differ by at most a factor R^L. If M_N ≤ A N log₂ N (log₂ log₂ N)^β eventually, the liminf of Ω(N)(log A + β log(log₂ log₂ N))/log log N is at least one."
witness_or_bound = "Use the maximum closing-record bound over the cut interval and the fixed-support lower bound from GF-287."
bypass_conditions = "Allow growing capacity or a longer closing deadline."
evidence_level = "Lean-supported paper proof"
lean_scope = "Kernel-verified ingredient NormalityChecker.ArithmeticBalance.variable_overlap_record_bound. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-partitions-lambert-sol.md", "notes/phase44/r4-review-defghj-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]

[[barrier]]
id = "BA-157"
name = "Primitive-root Euler prime-power quotient obstruction"
category = "actual_restriction"
registry_ids = ["GF-334"]
expansion_ids = ["EA-18", "EA-20"]
benchmarks = ["BF-08", "BF-09"]
target_property = "Second-order normality of binary Euler polynomial-operator quotients."
blocked_mechanism = "Using primitive-root prime-power denominators to make every binary cylinder uniform."
statement = "For binary primitive-root prime powers p^a with p ≡ 1 mod 4, every nonzero polynomial operator on Euler or Euler cube has a strict length-two interior-word deficit."
witness_or_bound = "The prime-power grid formula and the zero-row weight give an explicit strict deficiency in the stated range."
bypass_conditions = "Use denominators with a compensating nonzero-head contribution or a different clock."
evidence_level = "Paper proof"
lean_scope = "Paper proof. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-general-discovery-sol.md", "notes/phase44/r4-review-defghj-sonnet.md"]

[[barrier]]
id = "BA-158"
name = "A reflection-invariant circle law can retain an integer-seam defect"
category = "transfer_counterexample"
registry_ids = ["GF-307"]
expansion_ids = []
benchmarks = []
target_property = "Concluding collective mean carry balance from joint reflection symmetry."
blocked_mechanism = "Testing only continuous reflection on the circle and exact seam hits."
statement = "A normal component together with a sparse irrational lacunary component can give a reflection-invariant joint circle law, with no exact seam hits and carry defect mean −1/2."
witness_or_bound = "Use X=Σ 2^(−2^k) and a normal A. The limiting joint law is Haar times the point mass at zero."
bypass_conditions = "Control the signed seam neighborhood or its vanishing visitation density."
evidence_level = "Paper proof"
lean_scope = "Paper proof. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-finite-family-sol.md", "notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/r5-review-sonnet-tracks-sol.md", "notes/phase44/r3-review-abc-w1-sonnet.md", "NormalityChecker/ArithmeticBalance.lean"]

[[barrier]]
id = "BA-159"
name = "Complement-invariant data cannot identify the sign of binary bias"
category = "information_limitation"
registry_ids = ["GF-311"]
expansion_ids = []
benchmarks = []
target_property = "Inferring a directed binary frequency bias."
blocked_mechanism = "A data map identical on a target and its complement."
statement = "The two binary frequencies sum to one for complementary non-dyadic inputs. The same data therefore cannot distinguish the two bias directions whenever a biased example is admitted."
witness_or_bound = "The kernel implication supplies the contradiction for any proposed directed conclusion invariant under complementation."
bypass_conditions = "Include a complement-sensitive observable or conclude a bias magnitude."
evidence_level = "Kernel-verified"
lean_scope = "Kernel-verified ingredient NormalityChecker.ArithmeticBalance.complement_bias_direction_barrier. Cross-provider AI review is not independent human peer review."
sources = ["notes/phase44/w1-balance-families-sonnet.md", "notes/phase44/w1-arithmetic-balance-sol.md", "notes/phase44/r5-review-sonnet-tracks-sol.md", "NormalityChecker/ArithmeticBalance.lean"]
~~~~

### 4.4 Block `manifest-rows`

~~~~toml manifest-rows
[[entry]]
id = "GF-300"
category = "transfer_tool"
reason = "A: Radix digit mass and the binary orbit mean. Finite radix digit mass is (b − 1) times the sum of the orbit phases plus initial phase minus terminal phase. Binary simple normality is equivalent to convergence of the phase mean to 1/2."

[[entry]]
id = "GF-301"
category = "transfer_tool"
reason = "A: Exact Taylor wraps and integer carries for the binary logarithm. For r_n the fractional part of the scaled Taylor head and e_n its scaled tail, the orbit equals r_n + e_n minus the positive wrap. The wrap occurs exactly when the actual phase is less than e_n and then forces a zero digit for n > 0. Rational carry symbols give an exact run-recovery rule."

[[entry]]
id = "GF-302"
category = "limitation"
reason = "A: Separation and abundance bounds for positive Taylor-wrap starts. If 2^H ≤ M + 1, positive wrap starts from M onward are separated by at least H + 1. On a finite interval at or beyond M the episode and total bounds count starts with the stated endpoint allowance."

[[entry]]
id = "GF-303"
category = "limitation"
reason = "A: Protected primes exclude short-offset Taylor reflection. Choose a prime p in (n/2,n] with p > 4 + 5·2^h. The two scaled Taylor heads at n and n+h have a protected p-pole in their sum. Bertrand's postulate gives simultaneous exclusion for all h ≥ 1 with 4 + 5·2^h ≤ n/2 eventually."

[[entry]]
id = "GF-304"
category = "cancellation_rationalization"
reason = "A: Two independent complement budgets and arithmetic digit-frequency examples. Independent upper budgets for completed binary mass on the two sides of x + (1 − x) = 1 yield the interval [1 − U⁻/N,U⁺/N]. Half budgets imply simple normality. A factorial base-four construction is simply normal and nonnormal. Square-index octal digits give binary ones frequency 1/3."

[[entry]]
id = "GF-305"
category = "transfer_tool"
reason = "A: Digit transfer from guarded local models. For covered length C, model balance error B and indicator mismatch bound E, the digit count lies between C/b − B − E and C/b + B + E + N − C. Full coverage and sublinear errors suffice for balance. Boundary visits and total circle error bound mismatches."

[[entry]]
id = "GF-306"
category = "representation_synthesis"
reason = "B: Finite native logarithm partitions and tagged source families. Factor each native index uniquely by its chosen prime axis and restrict layers by the lane congruence. Binary and ternary ln 2 each split into four infinite families, including a Stoneham core. The binary partition has a second normal smooth family and includes staggered seven-ray packets on a positive-density set of seeds."

[[entry]]
id = "GF-307"
category = "cancellation_rationalization"
reason = "B: Collective carry, reflected seams and pair-complement sums. The exact collective carry is the floor of the sum of component phases. Binary balance subtracts the average of that carry. Under reflection-invariance the seam correction is the signed difference between the two boundary masses. Pair-complement words are simply normal and have order two exactly when pair-type repeats have zero density."

[[entry]]
id = "GF-308"
category = "limitation"
reason = "A bounded-offset prime-seed obstruction for unweighted packets. A fixed layer-offset cap and normalized spread strictly below three exclude all sufficiently large prime seeds from exact unweighted binary logarithm reset packets. The highest local pole in the q-part cannot cancel."

[[entry]]
id = "GF-309"
category = "transfer_tool"
reason = "AB: Odd-period bias and cyclotomic balance of periodic models. An odd period T has bias at least 1/(2T). An even binary period has complementary halves exactly when its half-turn is −1 modulo the reduced odd denominator. The local order valuations give a prime-power criterion."

[[entry]]
id = "GF-310"
category = "transfer_tool"
reason = "Signed-digit orbit events and independent binary charges. With the repaired signed head, the nonzero signed digits are controlled by the half-open phase set [1/6,1/3) ∪ [2/3,5/6). Events are nonadjacent and can be charged separately to zeros and ones, giving a two-sided bound from an event-density lower bound."

[[entry]]
id = "GF-311"
category = "limitation"
reason = "Boundary wraps can defeat balanced circle models. For each rational 0 < κ < 1/2, SB-04 constructs a target with binary ones frequency 1/2−κ and perfectly balanced limiting dyadic model means. The positive error is below 1/(n+1), model denominators are at most 4(n+1), and the wrap frequency tends to κ. Complement-invariant data cannot choose a sign of bias."

[[entry]]
id = "GF-312"
category = "transfer_tool"
reason = "C: Stationary order extension as an endpoint contrast table. The two sliding lower marginals differ by at most an endpoint term. With fixed compatible lower marginals the next-order affine dimension is b^(k−2)(b−1)^2 for k ≥ 2. The nonlast endpoint cells reconstruct the entire table, with explicit error amplification."

[[entry]]
id = "GF-313"
category = "transfer_tool"
reason = "C: Anchored binary Walsh coordinates and order-two correlation. After fixing both lower marginals, the binary Walsh coefficients using both endpoints reconstruct the remaining word law. At order two, uniform lower marginals and zero endpoint correlation characterize the uniform table."

[[entry]]
id = "GF-314"
category = "transfer_tool"
reason = "C: Conditional zero-mean contrasts for arbitrary radix. Tensor products of zero-mean endpoint contrasts reconstruct the free cells of a stationary extension after the lower marginals are fixed."

[[entry]]
id = "GF-315"
category = "transfer_tool"
reason = "C: Finite-order transfer through powers, affine maps and quotient tiling. Uniformity at sufficiently many overlapping positions and all starting phases gives lower-order power-radix laws. In the original radix integer affine maps admit guarded finite-order estimates. Uniform independent quotient carry gives exact order preservation under the stated coprimality."

[[entry]]
id = "GF-316"
category = "representation_synthesis"
reason = "An irrational automatic example upgraded by multiplication by thirteen. Concatenate twelve-bit blocks spelling the integers 63 and 126 according to the Thue–Morse sequence. Multiplying by thirteen gives a uniform binary pair law. The preimage has exact order one and the image exact order two."

[[entry]]
id = "GF-317"
category = "representation_synthesis"
reason = "Exact order steps at every order and linear decision certificates. For k ≥ 2, two rotations of a de Bruijn word with a common nonzero seam vertex give exact order k under Thue–Morse block selection, with prefix frequency error at most b^k/N. The finite stationary-law decision procedure returns a rational witness, a dual certificate or an infeasibility certificate."

[[entry]]
id = "GF-318"
category = "target_constant"
reason = "D: Protected prime sections of actual classical digit windows. For ln 2 and L(1, χ₋₃), the prime-index Legendre quotients have a protected pole. Guarded post-clearing blocks contain linearly many distinct words in log₂ q with no complementary pair, where q is the odd reduced denominator after clearing."

[[entry]]
id = "GF-319"
category = "target_constant"
reason = "D: Actual logarithm transition windows from an odd-denominator Taylor recurrence. A recurrence for the exact odd residue of an adaptively truncated Taylor head supplies signed enclosures for actual binary transitions. The short guard certifies an infinite schedule at bounded multiplicative scales. Absolute Taylor enclosures also restrict the high pre-clearing residues of other heads."

[[entry]]
id = "GF-320"
category = "target_constant"
reason = "D: Protected quadratic, logarithmic, Padé, Apéry and Cahen schedules. Prime-index quadratic forms protect several log and arctangent combinations. A ternary BC-26 schedule clears logarithmic depth. Odd exponential Padé sections have precision-to-log-denominator ratio tending to two. Apéry and Cahen recurrences supply separate protected prime sections, and Pell and reciprocal Fibonacci sections give guarded approximation inputs."

[[entry]]
id = "GF-321"
category = "target_constant"
reason = "D: Hybrid full and smooth growing logarithm heads. For the binary and ternary native logarithm families, adding any subset of smooth seeds through (log N)^A to the admissible consecutive head preserves discrepancy O((log N)^(−δ)) for fixed A > 1 and 0 < δ < 1/4. Taking all eligible seeds gives positive limiting retention at this scale."

[[entry]]
id = "GF-322"
category = "target_constant"
reason = "D: Strict binary upper discrepancy is equivalent to positive lower transition density. For any binary orbit, D⁺ < 1 holds exactly when the lower transition density is positive, equivalently when the lower mean of the distance to the nearest integer is positive. The same positivity can be tested through guarded rational windows of comparable successive lengths and negligible clearing."

[[entry]]
id = "GF-323"
category = "representation_synthesis"
reason = "Elementary sixth-power subset-sum banks and positive partition deadlines. A short extrapolation and prime-divisor count give twisted scalar banks of maximum cofactor O((log p)^6(log log p)^2) on a wider multiplicative interval. Colored allocation yields a positive dyadic ln 2 partition closing by O(N(log N)^6(log log N)^5)."

[[entry]]
id = "GF-324"
category = "limitation"
reason = "Variable overlap needed for near-logarithmic deadlines. For L+1 active consecutive records whose minima grow by at most a factor R per step, their first and last minima differ by at most a factor R^L. If M_N ≤ A N log₂ N (log₂ log₂ N)^β eventually, the liminf of Ω(N)(log A + β log(log₂ log₂ N))/log log N is at least one."

[[entry]]
id = "GF-325"
category = "cancellation_rationalization"
reason = "EF: Simultaneous depth drops with any fixed even number of tied atoms. For any fixed even number of deepest atoms and any fixed number of disjoint packets, CRT and shallower completion realize prescribed binary depth drops. With four tied deepest atoms, a 17-atom completed witness has native depth 2059 and reduced depth 2058."

[[entry]]
id = "GF-326"
category = "limitation"
reason = "EF: Cap-two profiles and packet popcounts allow opposite digit bias. The positive dyadic patterns (2,1^a,0,1^b) with a,b ≥ 1 have the same support profile and packet popcounts for a fixed a+b. Their completed one-frequency is (a+1)/(a+b+2). Swapping a and b reverses a strict bias when a ≠ b."

[[entry]]
id = "GF-327"
category = "representation_synthesis"
reason = "Selective unsplit localization and the BC-26 radix distinction. An original clean helper row u b^(−dn)/n with the specified units permits whole-row localization for a positive alphabet whose remaining unretained primary denominators are O(N). A different BC-26 Taylor row of rate 3/4 cannot be a finite catalogue of same-index integer-radix lanes with positive rational slopes. Its rate 1/3 representation fits."

[[entry]]
id = "GF-328"
category = "transfer_tool"
reason = "EF: Genuine binary Lambert carries from weighted boundary flux. For leftward transports of binary units, the actual column count equals the nominal count plus the first difference of boundary flux. The carry is the floor of the geometric nominal tail plus one half of the geometric flux tail minus one half of the present flux. A linear flux envelope gives exact finite floor brackets."

[[entry]]
id = "GF-329"
category = "limitation"
reason = "EF: Physical displacement and supply obstructions for the seven-unit octal packet. A negative mark-one packet of length parameter L at stretch k needs displacement spread at least 4k(L+3)−(3L+2), including 8k for the top triple. At stretch three, a source-disjoint packing using L ≥ 11 earns at most 7/60 per octal digit."

[[entry]]
id = "GF-330"
category = "transfer_tool"
reason = "EF: One Fejér-weighted Fourier projection tests signed binary first-order balance. Under the inherited seam and absolute mark estimates, one iterated Fejér-weighted imaginary projection gives a necessary and sufficient test for convergence of the one-frequency and for simple normality. True aliases are retained inside the finite arithmetic tail."

[[entry]]
id = "GF-331"
category = "transfer_tool"
reason = "EF: Raw collisions control fixed-order completed binary entropy. A two-way collision comparison with a carry cutoff bounds every fixed-order completed entropy defect for a stationary joint prefix law of critical E∗(2). A raw log collision deficit o(w) along unbounded widths forces a fair completed cluster law, and fairness gives an O(log w) raw deficit."

[[entry]]
id = "GF-332"
category = "representation_synthesis"
reason = "GHJ: Minimal polynomials and joint laws of mixed-clock frequencies. A finite linear-dependence algorithm computes the minimal polynomial of each algebraic word frequency. Rationality of one oriented zero-site mass tests rationality of all frequencies. Two least-degree clocks with prescribed rational sign densities and an independently uniform higher-degree head realize explicit families."

[[entry]]
id = "GF-333"
category = "representation_synthesis"
reason = "GHJ: Prime-power drift reduction for fixed undilated theta quotients. A descending-prime pass computes the drift core. At 3^a with a ≥ 2 the local drift vanishes. The order-two core 164365 supports the specified order-preserving lifts."

[[entry]]
id = "GF-334"
category = "target_constant"
reason = "Euler prime-power obstructions and completed-tail balance reduction. If b generates the units modulo an odd prime power p^a and b^k divides p−1, each Euler or Euler-cube polynomial operator has the length-k uniform word law mixed with positive mass on the two constant words. Binary simple normality is equivalent to equality of the two oriented zero masses. Signed polygonal subsequences realize rational splits, and actual Euler-square balance reduces to a signed preceding-gap limit."

[[entry]]
id = "GF-335"
category = "transfer_tool"
reason = "GHJ: Increment-clock histograms, affine and joint laws. Local edit sums determine all word frequencies and approximate limiting discrepancy at arbitrary precision. Rational affine transformations and aligned or coprime increment clocks have the stated marginal or joint laws. The substitution endpoint test uses a certified cylinder floor."

[[entry]]
id = "GF-336"
category = "representation_synthesis"
reason = "GHJ: Composite Kempner ladders and periodic Stern or Gould weights. For every a ≥ 1, K_(3,2)/(2·163^a) has exact ternary order four, and K_(3,8)/(2·487^a) has exact order five in radix 3 and order one in radix 243. Dyadic periodic weights of arbitrary period for the Stern and Gould clocks admit an exact criterion at moduli coprime to six."

[[entry]]
id = "GF-337"
category = "representation_synthesis"
reason = "GHJ: Exact discrepancy of the positive Gould clock at every odd denominator. At odd d=3^e m with 3 coprime to m, the limiting extreme discrepancy is 1/(2^e m), and the binary zero-frequency is 1/2 + 1/(2^(e+1)m)."

[[entry]]
id = "GF-338"
category = "representation_synthesis"
reason = "Stoneham retention in degree 256 and two infinite degree-four descents. For odd construction radix and parameter two, degree 256 and degrees 4p^r for r ≥ 0 and p in {616318177,164511353} meet the retained-denominator criterion. The generic transfer then gives normality of every rational polynomial of each listed degree evaluated at the Stoneham number."

[[entry]]
id = "GF-339"
category = "limitation"
reason = "GHJ: Distinct reciprocal packet residues can have Weyl means tending to one. There are abstract admissible reciprocal packet starts with all 6t residues distinct whose Weyl mean tends to one. Pairwise distinct shadows cannot by themselves imply cancellation."

[[entry]]
id = "GF-340"
category = "transfer_tool"
reason = "Rationally related cap-M clocks and an almost-sure rate. Under the cap-M continued-fraction measure assumptions, simultaneous analytic observables sampled at floor(λ_i n)+h_i for positive rational λ_i are jointly uniform if each same-effective-base group has no nonzero constant rational combination. Fixed nonzero Weyl frequencies decay almost surely as O(N^(−1/2+ε))."

[[entry]]
id = "GF-341"
category = "representation_synthesis"
reason = "Exact digit laws of polynomial phases and ternary cubic order four. For an irrational leading coefficient α and degree d, the limiting digit law depends only on b,d and the fractional part of d!α. At d+1 distinct offsets, uniformity holds exactly when a primitive relation coefficient is divisible by b. Degree p^a in radix p gives uniformity through at least d+⌊d/2⌋. Every such ternary cubic has exact order four. The limiting orbit measure has an exact polytope formula and its discrepancy is computable by radix-grid enclosures under the algebraic input hypothesis."

[[entry]]
id = "GF-342"
category = "representation_synthesis"
reason = "W2: Divisibility-chain Lambert reflection, sparse word laws and nonnormality. For 2 ≤ a_1 and a_(j+1)/a_j an integer ≥ 2, the Lambert sum of 1/(b^a_j−1) has a reflected prefix controlled by its b-adic ruler column series and the level counter. Local corrections give exact word frequencies with O_L(log² N) counting error. The limit has a full-measure set of Hausdorff dimension zero. Universal finite-order caps imply nonnormality in the defining radix."

[[entry]]
id = "GF-343"
category = "target_constant"
reason = "W2: Outward exact discrepancies for divisibility-chain Lambert examples. At word depth 120 and correction cutoff 105, the finite rational enclosure of D_∞(R_(2,2);2) is [0.211806683357029269532497753, 0.211806683357029269532497755]. The same discrepancy holds for the reflected reciprocal Fermat orbit by GF-298. Four other outward enclosures are in the proof note."

[[entry]]
id = "GF-344"
category = "representation_synthesis"
reason = "T: Offline proof-accessibility frontiers, exact adapters and resource recovery. Finite regression fixtures cover stationary order constraints and dual replay, balance/phase and native source checks, exact nullspace enumeration, bounded resumable work, private SQLite snapshots and loopback reporting."

[[entry]]
id = "GF-345"
category = "target_constant"
reason = "X: Exact undilated theta tables at 1001155 and 1001755. Exact half-period replays at cap 250000 give zero drift, equal one-bit counts and unequal two-bit counts for both denominators. The two-bit counts are (20046186636,20045866264,20045866264,20046186636) and (20070421884,20069700616,20069700616,20070421884), respectively."

[[entry]]
id = "GF-346"
category = "representation_synthesis"
reason = "V: Dependency-aware verification and Hail execution receipts. The verifier inventories reverse Lean and script dependencies, reuses trusted receipts under conservative keys, and exposes dev, integration and full tiers. The documented Hail trials report exact executed and reused check counts and Linux process-group timeout cleanup."
~~~~

### 4.5 Block `graph-patch`

Append the nodes and edges in this block. No new template kind is introduced. The obstruction edges cite the atlas record and inherit its evidence level.

~~~~json graph-patch
{
  "nodes": [
    {
      "id": "TT-P44-300",
      "kind": "transfer_theorem",
      "label": "Radix digit mass and the binary orbit mean",
      "registry_ids": [
        "GF-300"
      ],
      "statement": "Finite radix digit mass is (b − 1) times the sum of the orbit phases plus initial phase minus terminal phase. Binary simple normality is equivalent to convergence of the phase mean to 1/2.",
      "evidence_level": "Kernel-verified"
    },
    {
      "id": "TT-P44-301",
      "kind": "transfer_theorem",
      "label": "Exact Taylor wraps and integer carries for the binary logarithm",
      "registry_ids": [
        "GF-301"
      ],
      "statement": "For r_n the fractional part of the scaled Taylor head and e_n its scaled tail, the orbit equals r_n + e_n minus the positive wrap. The wrap occurs exactly when the actual phase is less than e_n and then forces a zero digit for n > 0. Rational carry symbols give an exact run-recovery rule.",
      "evidence_level": "Kernel-verified"
    },
    {
      "id": "TT-P44-302",
      "kind": "transfer_theorem",
      "label": "Separation and abundance bounds for positive Taylor-wrap starts",
      "registry_ids": [
        "GF-302"
      ],
      "statement": "If 2^H ≤ M + 1, positive wrap starts from M onward are separated by at least H + 1. On a finite interval at or beyond M the episode and total bounds count starts with the stated endpoint allowance.",
      "evidence_level": "Kernel-verified"
    },
    {
      "id": "TT-P44-303",
      "kind": "transfer_theorem",
      "label": "Protected primes exclude short-offset Taylor reflection",
      "registry_ids": [
        "GF-303"
      ],
      "statement": "Choose a prime p in (n/2,n] with p > 4 + 5·2^h. The two scaled Taylor heads at n and n+h have a protected p-pole in their sum. Bertrand's postulate gives simultaneous exclusion for all h ≥ 1 with 4 + 5·2^h ≤ n/2 eventually.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-304",
      "kind": "transfer_theorem",
      "label": "Two independent complement budgets and arithmetic digit-frequency examples",
      "registry_ids": [
        "GF-304"
      ],
      "statement": "Independent upper budgets for completed binary mass on the two sides of x + (1 − x) = 1 yield the interval [1 − U⁻/N,U⁺/N]. Half budgets imply simple normality. A factorial base-four construction is simply normal and nonnormal. Square-index octal digits give binary ones frequency 1/3.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-305",
      "kind": "transfer_theorem",
      "label": "Digit transfer from guarded local models",
      "registry_ids": [
        "GF-305"
      ],
      "statement": "For covered length C, model balance error B and indicator mismatch bound E, the digit count lies between C/b − B − E and C/b + B + E + N − C. Full coverage and sublinear errors suffice for balance. Boundary visits and total circle error bound mismatches.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-306",
      "kind": "transfer_theorem",
      "label": "Finite native logarithm partitions and tagged source families",
      "registry_ids": [
        "GF-306"
      ],
      "statement": "Factor each native index uniquely by its chosen prime axis and restrict layers by the lane congruence. Binary and ternary ln 2 each split into four infinite families, including a Stoneham core. The binary partition has a second normal smooth family and includes staggered seven-ray packets on a positive-density set of seeds.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-307",
      "kind": "transfer_theorem",
      "label": "Collective carry, reflected seams and pair-complement sums",
      "registry_ids": [
        "GF-307"
      ],
      "statement": "The exact collective carry is the floor of the sum of component phases. Binary balance subtracts the average of that carry. Under reflection-invariance the seam correction is the signed difference between the two boundary masses. Pair-complement words are simply normal and have order two exactly when pair-type repeats have zero density.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-308",
      "kind": "transfer_theorem",
      "label": "A bounded-offset prime-seed obstruction for unweighted packets",
      "registry_ids": [
        "GF-308"
      ],
      "statement": "A fixed layer-offset cap and normalized spread strictly below three exclude all sufficiently large prime seeds from exact unweighted binary logarithm reset packets. The highest local pole in the q-part cannot cancel.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-309",
      "kind": "transfer_theorem",
      "label": "Odd-period bias and cyclotomic balance of periodic models",
      "registry_ids": [
        "GF-309"
      ],
      "statement": "An odd period T has bias at least 1/(2T). An even binary period has complementary halves exactly when its half-turn is −1 modulo the reduced odd denominator. The local order valuations give a prime-power criterion.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-310",
      "kind": "transfer_theorem",
      "label": "Signed-digit orbit events and independent binary charges",
      "registry_ids": [
        "GF-310"
      ],
      "statement": "With the repaired signed head, the nonzero signed digits are controlled by the half-open phase set [1/6,1/3) ∪ [2/3,5/6). Events are nonadjacent and can be charged separately to zeros and ones, giving a two-sided bound from an event-density lower bound.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-311",
      "kind": "transfer_theorem",
      "label": "Boundary wraps can defeat balanced circle models",
      "registry_ids": [
        "GF-311"
      ],
      "statement": "For each rational 0 < κ < 1/2, SB-04 constructs a target with binary ones frequency 1/2−κ and perfectly balanced limiting dyadic model means. The positive error is below 1/(n+1), model denominators are at most 4(n+1), and the wrap frequency tends to κ. Complement-invariant data cannot choose a sign of bias.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-312",
      "kind": "transfer_theorem",
      "label": "Stationary order extension as an endpoint contrast table",
      "registry_ids": [
        "GF-312"
      ],
      "statement": "The two sliding lower marginals differ by at most an endpoint term. With fixed compatible lower marginals the next-order affine dimension is b^(k−2)(b−1)^2 for k ≥ 2. The nonlast endpoint cells reconstruct the entire table, with explicit error amplification.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-313",
      "kind": "transfer_theorem",
      "label": "Anchored binary Walsh coordinates and order-two correlation",
      "registry_ids": [
        "GF-313"
      ],
      "statement": "After fixing both lower marginals, the binary Walsh coefficients using both endpoints reconstruct the remaining word law. At order two, uniform lower marginals and zero endpoint correlation characterize the uniform table.",
      "evidence_level": "Kernel-verified"
    },
    {
      "id": "TT-P44-314",
      "kind": "transfer_theorem",
      "label": "Conditional zero-mean contrasts for arbitrary radix",
      "registry_ids": [
        "GF-314"
      ],
      "statement": "Tensor products of zero-mean endpoint contrasts reconstruct the free cells of a stationary extension after the lower marginals are fixed.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-315",
      "kind": "transfer_theorem",
      "label": "Finite-order transfer through powers, affine maps and quotient tiling",
      "registry_ids": [
        "GF-315"
      ],
      "statement": "Uniformity at sufficiently many overlapping positions and all starting phases gives lower-order power-radix laws. In the original radix integer affine maps admit guarded finite-order estimates. Uniform independent quotient carry gives exact order preservation under the stated coprimality.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-316",
      "kind": "transfer_theorem",
      "label": "An irrational automatic example upgraded by multiplication by thirteen",
      "registry_ids": [
        "GF-316"
      ],
      "statement": "Concatenate twelve-bit blocks spelling the integers 63 and 126 according to the Thue–Morse sequence. Multiplying by thirteen gives a uniform binary pair law. The preimage has exact order one and the image exact order two.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-317",
      "kind": "transfer_theorem",
      "label": "Exact order steps at every order and linear decision certificates",
      "registry_ids": [
        "GF-317"
      ],
      "statement": "For k ≥ 2, two rotations of a de Bruijn word with a common nonzero seam vertex give exact order k under Thue–Morse block selection, with prefix frequency error at most b^k/N. The finite stationary-law decision procedure returns a rational witness, a dual certificate or an infeasibility certificate.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-318",
      "kind": "transfer_theorem",
      "label": "Protected prime sections of actual classical digit windows",
      "registry_ids": [
        "GF-318"
      ],
      "statement": "For ln 2 and L(1, χ₋₃), the prime-index Legendre quotients have a protected pole. Guarded post-clearing blocks contain linearly many distinct words in log₂ q with no complementary pair, where q is the odd reduced denominator after clearing.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-319",
      "kind": "transfer_theorem",
      "label": "Actual logarithm transition windows from an odd-denominator Taylor recurrence",
      "registry_ids": [
        "GF-319"
      ],
      "statement": "A recurrence for the exact odd residue of an adaptively truncated Taylor head supplies signed enclosures for actual binary transitions. The short guard certifies an infinite schedule at bounded multiplicative scales. Absolute Taylor enclosures also restrict the high pre-clearing residues of other heads.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-320",
      "kind": "transfer_theorem",
      "label": "Protected quadratic, logarithmic, Padé, Apéry and Cahen schedules",
      "registry_ids": [
        "GF-320"
      ],
      "statement": "Prime-index quadratic forms protect several log and arctangent combinations. A ternary BC-26 schedule clears logarithmic depth. Odd exponential Padé sections have precision-to-log-denominator ratio tending to two. Apéry and Cahen recurrences supply separate protected prime sections, and Pell and reciprocal Fibonacci sections give guarded approximation inputs.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-321",
      "kind": "transfer_theorem",
      "label": "Hybrid full and smooth growing logarithm heads",
      "registry_ids": [
        "GF-321"
      ],
      "statement": "For the binary and ternary native logarithm families, adding any subset of smooth seeds through (log N)^A to the admissible consecutive head preserves discrepancy O((log N)^(−δ)) for fixed A > 1 and 0 < δ < 1/4. Taking all eligible seeds gives positive limiting retention at this scale.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-322",
      "kind": "transfer_theorem",
      "label": "Strict binary upper discrepancy is equivalent to positive lower transition density",
      "registry_ids": [
        "GF-322"
      ],
      "statement": "For any binary orbit, D⁺ < 1 holds exactly when the lower transition density is positive, equivalently when the lower mean of the distance to the nearest integer is positive. The same positivity can be tested through guarded rational windows of comparable successive lengths and negligible clearing.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-323",
      "kind": "transfer_theorem",
      "label": "Elementary sixth-power subset-sum banks and positive partition deadlines",
      "registry_ids": [
        "GF-323"
      ],
      "statement": "A short extrapolation and prime-divisor count give twisted scalar banks of maximum cofactor O((log p)^6(log log p)^2) on a wider multiplicative interval. Colored allocation yields a positive dyadic ln 2 partition closing by O(N(log N)^6(log log N)^5).",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-324",
      "kind": "transfer_theorem",
      "label": "Variable overlap needed for near-logarithmic deadlines",
      "registry_ids": [
        "GF-324"
      ],
      "statement": "For L+1 active consecutive records whose minima grow by at most a factor R per step, their first and last minima differ by at most a factor R^L. If M_N ≤ A N log₂ N (log₂ log₂ N)^β eventually, the liminf of Ω(N)(log A + β log(log₂ log₂ N))/log log N is at least one.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-325",
      "kind": "transfer_theorem",
      "label": "Simultaneous depth drops with any fixed even number of tied atoms",
      "registry_ids": [
        "GF-325"
      ],
      "statement": "For any fixed even number of deepest atoms and any fixed number of disjoint packets, CRT and shallower completion realize prescribed binary depth drops. With four tied deepest atoms, a 17-atom completed witness has native depth 2059 and reduced depth 2058.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-326",
      "kind": "transfer_theorem",
      "label": "Cap-two profiles and packet popcounts allow opposite digit bias",
      "registry_ids": [
        "GF-326"
      ],
      "statement": "The positive dyadic patterns (2,1^a,0,1^b) with a,b ≥ 1 have the same support profile and packet popcounts for a fixed a+b. Their completed one-frequency is (a+1)/(a+b+2). Swapping a and b reverses a strict bias when a ≠ b.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-327",
      "kind": "transfer_theorem",
      "label": "Selective unsplit localization and the BC-26 radix distinction",
      "registry_ids": [
        "GF-327"
      ],
      "statement": "An original clean helper row u b^(−dn)/n with the specified units permits whole-row localization for a positive alphabet whose remaining unretained primary denominators are O(N). A different BC-26 Taylor row of rate 3/4 cannot be a finite catalogue of same-index integer-radix lanes with positive rational slopes. Its rate 1/3 representation fits.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-328",
      "kind": "transfer_theorem",
      "label": "Genuine binary Lambert carries from weighted boundary flux",
      "registry_ids": [
        "GF-328"
      ],
      "statement": "For leftward transports of binary units, the actual column count equals the nominal count plus the first difference of boundary flux. The carry is the floor of the geometric nominal tail plus one half of the geometric flux tail minus one half of the present flux. A linear flux envelope gives exact finite floor brackets.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-329",
      "kind": "transfer_theorem",
      "label": "Physical displacement and supply obstructions for the seven-unit octal packet",
      "registry_ids": [
        "GF-329"
      ],
      "statement": "A negative mark-one packet of length parameter L at stretch k needs displacement spread at least 4k(L+3)−(3L+2), including 8k for the top triple. At stretch three, a source-disjoint packing using L ≥ 11 earns at most 7/60 per octal digit.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-330",
      "kind": "transfer_theorem",
      "label": "One Fejér-weighted Fourier projection tests signed binary first-order balance",
      "registry_ids": [
        "GF-330"
      ],
      "statement": "Under the inherited seam and absolute mark estimates, one iterated Fejér-weighted imaginary projection gives a necessary and sufficient test for convergence of the one-frequency and for simple normality. True aliases are retained inside the finite arithmetic tail.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-331",
      "kind": "transfer_theorem",
      "label": "Raw collisions control fixed-order completed binary entropy",
      "registry_ids": [
        "GF-331"
      ],
      "statement": "A two-way collision comparison with a carry cutoff bounds every fixed-order completed entropy defect for a stationary joint prefix law of critical E∗(2). A raw log collision deficit o(w) along unbounded widths forces a fair completed cluster law, and fairness gives an O(log w) raw deficit.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-332",
      "kind": "transfer_theorem",
      "label": "Minimal polynomials and joint laws of mixed-clock frequencies",
      "registry_ids": [
        "GF-332"
      ],
      "statement": "A finite linear-dependence algorithm computes the minimal polynomial of each algebraic word frequency. Rationality of one oriented zero-site mass tests rationality of all frequencies. Two least-degree clocks with prescribed rational sign densities and an independently uniform higher-degree head realize explicit families.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-333",
      "kind": "transfer_theorem",
      "label": "Prime-power drift reduction for fixed undilated theta quotients",
      "registry_ids": [
        "GF-333"
      ],
      "statement": "A descending-prime pass computes the drift core. At 3^a with a ≥ 2 the local drift vanishes. The order-two core 164365 supports the specified order-preserving lifts.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-334",
      "kind": "transfer_theorem",
      "label": "Euler prime-power obstructions and completed-tail balance reduction",
      "registry_ids": [
        "GF-334"
      ],
      "statement": "If b generates the units modulo an odd prime power p^a and b^k divides p−1, each Euler or Euler-cube polynomial operator has the length-k uniform word law mixed with positive mass on the two constant words. Binary simple normality is equivalent to equality of the two oriented zero masses. Signed polygonal subsequences realize rational splits, and actual Euler-square balance reduces to a signed preceding-gap limit.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-335",
      "kind": "transfer_theorem",
      "label": "Increment-clock histograms, affine and joint laws",
      "registry_ids": [
        "GF-335"
      ],
      "statement": "Local edit sums determine all word frequencies and approximate limiting discrepancy at arbitrary precision. Rational affine transformations and aligned or coprime increment clocks have the stated marginal or joint laws. The substitution endpoint test uses a certified cylinder floor.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-336",
      "kind": "transfer_theorem",
      "label": "Composite Kempner ladders and periodic Stern or Gould weights",
      "registry_ids": [
        "GF-336"
      ],
      "statement": "For every a ≥ 1, K_(3,2)/(2·163^a) has exact ternary order four, and K_(3,8)/(2·487^a) has exact order five in radix 3 and order one in radix 243. Dyadic periodic weights of arbitrary period for the Stern and Gould clocks admit an exact criterion at moduli coprime to six.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-337",
      "kind": "transfer_theorem",
      "label": "Exact discrepancy of the positive Gould clock at every odd denominator",
      "registry_ids": [
        "GF-337"
      ],
      "statement": "At odd d=3^e m with 3 coprime to m, the limiting extreme discrepancy is 1/(2^e m), and the binary zero-frequency is 1/2 + 1/(2^(e+1)m).",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-338",
      "kind": "transfer_theorem",
      "label": "Stoneham retention in degree 256 and two infinite degree-four descents",
      "registry_ids": [
        "GF-338"
      ],
      "statement": "For odd construction radix and parameter two, degree 256 and degrees 4p^r for r ≥ 0 and p in {616318177,164511353} meet the retained-denominator criterion. The generic transfer then gives normality of every rational polynomial of each listed degree evaluated at the Stoneham number.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-339",
      "kind": "transfer_theorem",
      "label": "Distinct reciprocal packet residues can have Weyl means tending to one",
      "registry_ids": [
        "GF-339"
      ],
      "statement": "There are abstract admissible reciprocal packet starts with all 6t residues distinct whose Weyl mean tends to one. Pairwise distinct shadows cannot by themselves imply cancellation.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-340",
      "kind": "transfer_theorem",
      "label": "Rationally related cap-M clocks and an almost-sure rate",
      "registry_ids": [
        "GF-340"
      ],
      "statement": "Under the cap-M continued-fraction measure assumptions, simultaneous analytic observables sampled at floor(λ_i n)+h_i for positive rational λ_i are jointly uniform if each same-effective-base group has no nonzero constant rational combination. Fixed nonzero Weyl frequencies decay almost surely as O(N^(−1/2+ε)).",
      "evidence_level": "Paper proof"
    },
    {
      "id": "TT-P44-341",
      "kind": "transfer_theorem",
      "label": "Exact digit laws of polynomial phases and ternary cubic order four",
      "registry_ids": [
        "GF-341"
      ],
      "statement": "For an irrational leading coefficient α and degree d, the limiting digit law depends only on b,d and the fractional part of d!α. At d+1 distinct offsets, uniformity holds exactly when a primitive relation coefficient is divisible by b. Degree p^a in radix p gives uniformity through at least d+⌊d/2⌋. Every such ternary cubic has exact order four. The limiting orbit measure has an exact polytope formula and its discrepancy is computable by radix-grid enclosures under the algebraic input hypothesis.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-342",
      "kind": "transfer_theorem",
      "label": "Divisibility-chain Lambert reflection, sparse word laws and nonnormality",
      "registry_ids": [
        "GF-342"
      ],
      "statement": "For 2 ≤ a_1 and a_(j+1)/a_j an integer ≥ 2, the Lambert sum of 1/(b^a_j−1) has a reflected prefix controlled by its b-adic ruler column series and the level counter. Local corrections give exact word frequencies with O_L(log² N) counting error. The limit has a full-measure set of Hausdorff dimension zero. Universal finite-order caps imply nonnormality in the defining radix.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "TT-P44-343",
      "kind": "transfer_theorem",
      "label": "Outward exact discrepancies for divisibility-chain Lambert examples",
      "registry_ids": [
        "GF-343"
      ],
      "statement": "At word depth 120 and correction cutoff 105, the finite rational enclosure of D_∞(R_(2,2);2) is [0.211806683357029269532497753, 0.211806683357029269532497755]. The same discrepancy holds for the reflected reciprocal Fermat orbit by GF-298. Four other outward enclosures are in the proof note.",
      "evidence_level": "Finite certificate"
    },
    {
      "id": "TT-P44-344",
      "kind": "transfer_theorem",
      "label": "Offline proof-accessibility frontiers, exact adapters and resource recovery",
      "registry_ids": [
        "GF-344"
      ],
      "statement": "Finite regression fixtures cover stationary order constraints and dual replay, balance/phase and native source checks, exact nullspace enumeration, bounded resumable work, private SQLite snapshots and loopback reporting.",
      "evidence_level": "Finite certificate"
    },
    {
      "id": "TT-P44-345",
      "kind": "transfer_theorem",
      "label": "Exact undilated theta tables at 1001155 and 1001755",
      "registry_ids": [
        "GF-345"
      ],
      "statement": "Exact half-period replays at cap 250000 give zero drift, equal one-bit counts and unequal two-bit counts for both denominators. The two-bit counts are (20046186636,20045866264,20045866264,20046186636) and (20070421884,20069700616,20069700616,20070421884), respectively.",
      "evidence_level": "Finite certificate"
    },
    {
      "id": "TT-P44-346",
      "kind": "transfer_theorem",
      "label": "Dependency-aware verification and Hail execution receipts",
      "registry_ids": [
        "GF-346"
      ],
      "statement": "The verifier inventories reverse Lean and script dependencies, reuses trusted receipts under conservative keys, and exposes dev, integration and full tiers. The documented Hail trials report exact executed and reused check counts and Linux process-group timeout cleanup.",
      "evidence_level": "Finite certificate"
    },
    {
      "id": "H-OPEN-P44-TAYLOR-DENSITY",
      "kind": "hypothesis",
      "label": "A positive lower density of Taylor odd-residue enclosures wholly contained in the transition interval is open.",
      "status": "open",
      "statement": "A positive lower density of Taylor odd-residue enclosures wholly contained in the transition interval is open."
    },
    {
      "id": "H-OPEN-P44-COLLECTIVE-SEAM",
      "kind": "hypothesis",
      "label": "The joint reflection and signed carry seam balance for the native logarithm decomposition remain open.",
      "status": "open",
      "statement": "The joint reflection and signed carry seam balance for the native logarithm decomposition remain open."
    },
    {
      "id": "H-OPEN-P44-LAMBERT-COLLISION",
      "kind": "hypothesis",
      "label": "Raw full-rate collision entropy along unbounded widths for every critical Lambert cluster law is open.",
      "status": "open",
      "statement": "Raw full-rate collision entropy along unbounded widths for every critical Lambert cluster law is open."
    },
    {
      "id": "BA-144",
      "kind": "barrier",
      "atlas_id": "BA-144",
      "label": "Short-offset Taylor reflection fails at protected primes",
      "registry_ids": [
        "GF-303"
      ],
      "expansion_ids": [
        "EA-01"
      ],
      "benchmarks": [
        "BC-09",
        "BF-23"
      ],
      "statement": "A prime p in (n/2,n] with p > 4+5·2^h survives in the denominator of the sum. Thus no such pair has integral sum."
    },
    {
      "id": "BA-145",
      "kind": "barrier",
      "atlas_id": "BA-145",
      "label": "Raw Taylor digit-mass budgets diverge on both complement sides",
      "registry_ids": [
        "GF-304"
      ],
      "expansion_ids": [
        "EA-01"
      ],
      "benchmarks": [
        "BC-09",
        "BF-23"
      ],
      "statement": "The raw mass divided by the prefix length tends to infinity for each of the two positive Taylor representations."
    },
    {
      "id": "BA-146",
      "kind": "barrier",
      "atlas_id": "BA-146",
      "label": "Vanishing circle error does not transfer first-order balance",
      "registry_ids": [
        "GF-311"
      ],
      "expansion_ids": [],
      "benchmarks": [],
      "statement": "For every rational 0 < κ < 1/2, SB-04 has a target with binary ones frequency 1/2−κ, balanced limiting model mean and wrap frequency κ."
    },
    {
      "id": "BA-147",
      "kind": "barrier",
      "atlas_id": "BA-147",
      "label": "Bounded-offset unweighted packets miss large prime seeds",
      "registry_ids": [
        "GF-308"
      ],
      "expansion_ids": [
        "EA-01"
      ],
      "benchmarks": [
        "BC-09",
        "BF-23"
      ],
      "statement": "A binary packet with a prime seed q at offset d requires q ≤ K·K!, K=3^(d+1)−1. The analogous odd ternary packet uses K=5^(d+1)−1."
    },
    {
      "id": "BA-148",
      "kind": "barrier",
      "atlas_id": "BA-148",
      "label": "The BC-26 factor 3/4 is incompatible with same-index integer-radix lanes",
      "registry_ids": [
        "GF-327"
      ],
      "expansion_ids": [],
      "benchmarks": [
        "BC-11",
        "BC-26",
        "BF-23"
      ],
      "statement": "On an unbounded partition cell the slowest surviving exponential forces 3/4=b^(−r), impossible by its positive 3-adic valuation. The specified ln 10 correction with ratio 3/8 has the same obstruction."
    },
    {
      "id": "BA-149",
      "kind": "barrier",
      "atlas_id": "BA-149",
      "label": "Cap-two interval profiles and popcounts do not determine completed bias",
      "registry_ids": [
        "GF-326"
      ],
      "expansion_ids": [],
      "benchmarks": [],
      "statement": "The patterns (2,1^a,0,1^b) and (2,1^b,0,1^a) give opposite biases for a ≠ b and identical profiles and popcounts."
    },
    {
      "id": "BA-150",
      "kind": "barrier",
      "atlas_id": "BA-150",
      "label": "Seven-unit octal packets require wide negative-source displacement",
      "registry_ids": [
        "GF-329"
      ],
      "expansion_ids": [
        "EA-15"
      ],
      "benchmarks": [
        "BC-39",
        "BF-18",
        "BF-26"
      ],
      "statement": "The necessary spread is at least 4k(L+3)−(3L+2), and the top triple alone needs 8k. At k=3 and L≥11 the density credit is at most 7/60, below the inherited budget."
    },
    {
      "id": "BA-151",
      "kind": "barrier",
      "atlas_id": "BA-151",
      "label": "Distinct reciprocal packet residues permit Weyl mean one",
      "registry_ids": [
        "GF-339"
      ],
      "expansion_ids": [],
      "benchmarks": [
        "BF-10"
      ],
      "statement": "The explicit abstract starts have all 6t residues distinct and Weyl mean tending to one."
    },
    {
      "id": "BA-152",
      "kind": "barrier",
      "atlas_id": "BA-152",
      "label": "Divisibility-chain Lambert constants have universal finite-order caps",
      "registry_ids": [
        "GF-342"
      ],
      "expansion_ids": [],
      "benchmarks": [],
      "statement": "The sparse correction law uniformly precludes L-normality for L≥10 in radix 2, L≥6 in radix 3, L≥5 in radix 4 and L≥3 in radix 10, and precludes full normality for every defining radix."
    },
    {
      "id": "BA-153",
      "kind": "barrier",
      "atlas_id": "BA-153",
      "label": "Fixed-prime native catalogues cannot cover infinitely many new prime indices",
      "registry_ids": [
        "GF-306"
      ],
      "expansion_ids": [
        "EA-01",
        "EA-04",
        "EA-15"
      ],
      "benchmarks": [
        "BC-08",
        "BC-09",
        "BC-24",
        "BC-26",
        "BF-23",
        "BF-24"
      ],
      "statement": "If infinitely many primes divide native indices, some such prime lies outside the finite union of all lane supports and exceptional index factors."
    },
    {
      "id": "BA-154",
      "kind": "barrier",
      "atlas_id": "BA-154",
      "label": "First-order Stoneham cyclic descent vanishes on a degree-two slice",
      "registry_ids": [
        "GF-338"
      ],
      "expansion_ids": [],
      "benchmarks": [
        "BF-02"
      ],
      "statement": "The degree-two mass M_2(y) vanishes on 3/2 ≤ y < 2. The normalized cuts for degree 2p^r range over the entire octave, so the first-order residue test encounters zero."
    },
    {
      "id": "BA-155",
      "kind": "barrier",
      "atlas_id": "BA-155",
      "label": "Finite-order radix-power transfer requires a phase hypothesis",
      "registry_ids": [
        "GF-315"
      ],
      "expansion_ids": [],
      "benchmarks": [],
      "statement": "Order k in b^m forces base-b overlapping uniformity through (k−1)m+1, and this guarantee is sharp. No fixed base-b overlapping order forces simple normality in b^m."
    },
    {
      "id": "BA-156",
      "kind": "barrier",
      "atlas_id": "BA-156",
      "label": "Short dyadic partition deadlines force growing open-group overlap",
      "registry_ids": [
        "GF-324"
      ],
      "expansion_ids": [
        "EA-01"
      ],
      "benchmarks": [
        "BC-09",
        "BF-23"
      ],
      "statement": "For L+1 active consecutive records whose minima grow by at most a factor R per step, their first and last minima differ by at most a factor R^L. If M_N ≤ A N log₂ N (log₂ log₂ N)^β eventually, the liminf of Ω(N)(log A + β log(log₂ log₂ N))/log log N is at least one."
    },
    {
      "id": "BA-157",
      "kind": "barrier",
      "atlas_id": "BA-157",
      "label": "Primitive-root Euler prime-power quotient obstruction",
      "registry_ids": [
        "GF-334"
      ],
      "expansion_ids": [
        "EA-18",
        "EA-20"
      ],
      "benchmarks": [
        "BF-08",
        "BF-09"
      ],
      "statement": "For binary primitive-root prime powers p^a with p ≡ 1 mod 4, every nonzero polynomial operator on Euler or Euler cube has a strict length-two interior-word deficit."
    },
    {
      "id": "BA-158",
      "kind": "barrier",
      "atlas_id": "BA-158",
      "label": "A reflection-invariant circle law can retain an integer-seam defect",
      "registry_ids": [
        "GF-307"
      ],
      "expansion_ids": [],
      "benchmarks": [],
      "statement": "A normal component together with a sparse irrational lacunary component can give a reflection-invariant joint circle law, with no exact seam hits and carry defect mean −1/2."
    },
    {
      "id": "BA-159",
      "kind": "barrier",
      "atlas_id": "BA-159",
      "label": "Complement-invariant data cannot identify the sign of binary bias",
      "registry_ids": [
        "GF-311"
      ],
      "expansion_ids": [],
      "benchmarks": [],
      "statement": "The two binary frequencies sum to one for complementary non-dyadic inputs. The same data therefore cannot distinguish the two bias directions whenever a biased example is admitted."
    }
  ],
  "edges": [
    {
      "id": "E-0517",
      "source": "K-LN2",
      "target": "TT-P44-322",
      "edge_type": "conditional_implication",
      "property": "discrepancy_lt1",
      "source_ids": [
        "GF-319",
        "GF-322"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [
        "H-OPEN-P44-TAYLOR-DENSITY"
      ],
      "status": "route_gap",
      "evidence_level": "Open",
      "description": "Guarded Taylor transition counts would imply strict upper discrepancy if their lower density were positive."
    },
    {
      "id": "E-0518",
      "source": "K-LN2",
      "target": "TT-P44-307",
      "edge_type": "conditional_implication",
      "property": "simple_normality",
      "source_ids": [
        "GF-306",
        "GF-307"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [
        "H-OPEN-P44-COLLECTIVE-SEAM"
      ],
      "status": "route_gap",
      "evidence_level": "Open",
      "description": "The native partition would give first-order balance with the required signed seam and carry limit."
    },
    {
      "id": "E-0519",
      "source": "TT-P44-328",
      "target": "TT-P44-331",
      "edge_type": "conditional_implication",
      "property": "normality",
      "source_ids": [
        "GF-328",
        "GF-331"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [
        "H-OPEN-P44-LAMBERT-COLLISION"
      ],
      "status": "route_gap",
      "evidence_level": "Open",
      "description": "The critical squarefree Lambert series would be normal if every completed cluster law met the raw full-rate collision criterion."
    },
    {
      "id": "E-0520",
      "source": "K-RECIP-FERMAT",
      "target": "TT-P44-335",
      "edge_type": "exact_identity",
      "property": "word_frequency",
      "source_ids": [
        "GF-335"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "The binary reciprocal Fermat digit law is computed by reflecting the increment-clock histogram."
    },
    {
      "id": "E-0521",
      "source": "TT-P44-335",
      "target": "TT-P44-342",
      "edge_type": "distributional_equivalence",
      "property": "word_frequency",
      "source_ids": [
        "GF-335",
        "GF-342"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "For geometric chains the correction law computes the same stationary word frequencies as the increment-clock histogram."
    },
    {
      "id": "E-0522",
      "source": "TT-P44-312",
      "target": "TT-P44-313",
      "edge_type": "exact_identity",
      "property": "word_frequency",
      "source_ids": [
        "GF-312",
        "GF-313"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Lean-supported paper proof",
      "description": "For binary stationary extensions, the nonlast endpoint coordinates and the anchored Walsh coordinates reconstruct the same free table."
    },
    {
      "id": "E-0523",
      "source": "TT-P44-312",
      "target": "TT-P44-314",
      "edge_type": "exact_identity",
      "property": "word_frequency",
      "source_ids": [
        "GF-312",
        "GF-314"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Lean-supported paper proof",
      "description": "The arbitrary-radix zero-mean contrast basis and the endpoint-cell coordinates describe the same fixed-marginal extension."
    },
    {
      "id": "E-0524",
      "source": "TT-P44-318",
      "target": "TT-P43-LEGENDRE-WINDOW",
      "edge_type": "asymptotic_comparison",
      "property": "word_frequency",
      "source_ids": [
        "GF-318"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Lean-supported paper proof",
      "description": "Protected primes refine the moving Legendre window with exclusion of complementary pairs at the prescribed length."
    },
    {
      "id": "E-0525",
      "source": "TT-P44-321",
      "target": "TT-P43-GROWING-HEAD",
      "edge_type": "asymptotic_comparison",
      "property": "effective_rate",
      "source_ids": [
        "GF-321"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "The hybrid bank keeps the consecutive-head cutoff and allows smooth additions beyond it."
    },
    {
      "id": "E-0526",
      "source": "TT-P44-333",
      "target": "TT-P44-345",
      "edge_type": "asymptotic_comparison",
      "property": "word_frequency",
      "source_ids": [
        "GF-333",
        "GF-345"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Finite certificate",
      "description": "The finite tables supply two order-one controls for the undilated quotient method."
    },
    {
      "id": "E-0527",
      "source": "BA-144",
      "target": "H-OPEN-LN2-COMPLEMENT",
      "edge_type": "obstruction",
      "property": "simple_normality",
      "source_ids": [
        "GF-303",
        "BA-144"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Lean-supported paper proof",
      "description": "Short-offset Taylor reflection fails at protected primes",
      "blocked_property": "Obtaining binary balance of ln 2 by exact reflection of bounded-offset Taylor remainders."
    },
    {
      "id": "E-0528",
      "source": "BA-145",
      "target": "TT-P44-304",
      "edge_type": "obstruction",
      "property": "simple_normality",
      "source_ids": [
        "GF-304",
        "BA-145"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "Raw Taylor digit-mass budgets diverge on both complement sides",
      "blocked_property": "Bounded binary digit mass for ln 2 or its complement via raw budgets."
    },
    {
      "id": "E-0529",
      "source": "BA-146",
      "target": "TT-P44-311",
      "edge_type": "obstruction",
      "property": "simple_normality",
      "source_ids": [
        "GF-311",
        "BA-146"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "Vanishing circle error does not transfer first-order balance",
      "blocked_property": "Transfer of one-digit balance from circle approximations."
    },
    {
      "id": "E-0530",
      "source": "BA-147",
      "target": "TT-P44-308",
      "edge_type": "obstruction",
      "property": "any",
      "source_ids": [
        "GF-308",
        "BA-147"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Lean-supported paper proof",
      "description": "Bounded-offset unweighted packets miss large prime seeds",
      "blocked_property": "Covering all native seeds by exact unweighted pole resets."
    },
    {
      "id": "E-0531",
      "source": "BA-148",
      "target": "TT-P44-327",
      "edge_type": "obstruction",
      "property": "any",
      "source_ids": [
        "GF-327",
        "BA-148"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "The BC-26 factor 3/4 is incompatible with same-index integer-radix lanes",
      "blocked_property": "Same-index native representation of the 3/4 Taylor row for L(1, χ₁₂)."
    },
    {
      "id": "E-0532",
      "source": "BA-149",
      "target": "TT-P44-326",
      "edge_type": "obstruction",
      "property": "word_frequency",
      "source_ids": [
        "GF-326",
        "BA-149"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Lean-supported paper proof",
      "description": "Cap-two interval profiles and popcounts do not determine completed bias",
      "blocked_property": "Determining the binary bias of a positive dyadic group sum."
    },
    {
      "id": "E-0533",
      "source": "BA-150",
      "target": "TT-P44-329",
      "edge_type": "obstruction",
      "property": "any",
      "source_ids": [
        "GF-329",
        "BA-150"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "Seven-unit octal packets require wide negative-source displacement",
      "blocked_property": "Obtaining the required octal saving from negative mark-one packets of every length."
    },
    {
      "id": "E-0534",
      "source": "BA-151",
      "target": "TT-P44-339",
      "edge_type": "obstruction",
      "property": "any",
      "source_ids": [
        "GF-339",
        "BA-151"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "Distinct reciprocal packet residues permit Weyl mean one",
      "blocked_property": "Cancellation of a reciprocal packet Weyl mean."
    },
    {
      "id": "E-0535",
      "source": "BA-152",
      "target": "TT-P44-342",
      "edge_type": "obstruction",
      "property": "normality",
      "source_ids": [
        "GF-342",
        "BA-152"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "Divisibility-chain Lambert constants have universal finite-order caps",
      "blocked_property": "Normality in the defining radix of a divisibility-chain Lambert sum."
    },
    {
      "id": "E-0536",
      "source": "BA-153",
      "target": "TT-P44-306",
      "edge_type": "obstruction",
      "property": "any",
      "source_ids": [
        "GF-306",
        "BA-153"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "Fixed-prime native catalogues cannot cover infinitely many new prime indices",
      "blocked_property": "Exact source coverage by a finite native catalogue."
    },
    {
      "id": "E-0537",
      "source": "BA-154",
      "target": "TT-P44-338",
      "edge_type": "obstruction",
      "property": "normality",
      "source_ids": [
        "GF-338",
        "BA-154"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "First-order Stoneham cyclic descent vanishes on a degree-two slice",
      "blocked_property": "Proving retained denominators for every degree 2p^r at parameter two."
    },
    {
      "id": "E-0538",
      "source": "BA-155",
      "target": "TT-P44-315",
      "edge_type": "obstruction",
      "property": "word_frequency",
      "source_ids": [
        "GF-315",
        "BA-155"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "Finite-order radix-power transfer requires a phase hypothesis",
      "blocked_property": "Transferring fixed finite-order laws between b and b^m for m ≥ 2."
    },
    {
      "id": "E-0539",
      "source": "BA-156",
      "target": "TT-P44-324",
      "edge_type": "obstruction",
      "property": "effective_rate",
      "source_ids": [
        "GF-324",
        "BA-156"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Lean-supported paper proof",
      "description": "Short dyadic partition deadlines force growing open-group overlap",
      "blocked_property": "Near-logarithmic positive partition deadlines under finite overlap."
    },
    {
      "id": "E-0540",
      "source": "BA-157",
      "target": "TT-P44-334",
      "edge_type": "obstruction",
      "property": "word_frequency",
      "source_ids": [
        "GF-334",
        "BA-157"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "Primitive-root Euler prime-power quotient obstruction",
      "blocked_property": "Second-order normality of binary Euler polynomial-operator quotients."
    },
    {
      "id": "E-0541",
      "source": "BA-158",
      "target": "TT-P44-307",
      "edge_type": "obstruction",
      "property": "simple_normality",
      "source_ids": [
        "GF-307",
        "BA-158"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "A reflection-invariant circle law can retain an integer-seam defect",
      "blocked_property": "Concluding collective mean carry balance from joint reflection symmetry."
    },
    {
      "id": "E-0542",
      "source": "BA-159",
      "target": "TT-P44-311",
      "edge_type": "obstruction",
      "property": "simple_normality",
      "source_ids": [
        "GF-311",
        "BA-159"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Kernel-verified",
      "description": "Complement-invariant data cannot identify the sign of binary bias",
      "blocked_property": "Inferring a directed binary frequency bias."
    }
  ]
}
~~~~

### 4.6 Application and verification order

Apply the guarded precision replacements, append the GF and BA drafts, apply the benchmark metadata and add the manifest and graph records. The precision block updates the matching atlas and inventory schema counters. Rebuild the portal, figures and site. During integration, refresh the declaration index on Hail after `lake build` to resolve the 77 expected warnings below.

## 5. Verification

Save the embedded `python harness` block as `verify_blueprint.py` and run the command below on Hail. It exports committed `HEAD` outside the checkout, patches the copy, runs the validators and removes the export with a context-managed temporary directory. The note path can be outside the repository. Its source is validated against either the base commit or a commit changed only by adding this note relative to the base.

```sh
python3 -B verify_blueprint.py /path/to/w3-synthesis-registry-blueprint-sol.md /path/to/checkout
```


~~~~python harness
#!/usr/bin/env python3
"""Apply and verify the complete Phase 44 blueprint in a clean git archive."""
from collections import Counter
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tarfile
import tempfile
import tomllib

BASE = "e67b1b9c0ce97ddcebdf6757e85073caf7192761"
NOTE = "notes/phase44/w3-synthesis-registry-blueprint-sol.md"
GF = "docs/registry/GF.toml"
BA = "docs/atlas/barriers.toml"
MANIFEST = "notes/phase38/coverage-manifest.toml"
GRAPH = "notes/phase38/representation-graph.json"
MODULE = "NormalityChecker/ArithmeticBalance.lean"
PREFIX = "NormalityChecker.ArithmeticBalance."
CAVEAT = "Cross-provider AI review is not independent human peer review."
STATUS = ("full_normality", "simple_normality", "disjunctivity", "discrepancy_status",
          "digit_frequency_status", "barrier_status", "evidence")


def check(condition, label, detail=""):
    if not condition:
        raise SystemExit(f"FAIL  {label}" + (f"  {detail}" if detail else ""))
    print(f"PASS  {label}" + (f"  {detail}" if detail else ""), flush=True)


def read(root, path):
    return (root / path).read_text(encoding="utf-8")


def write(root, path, content):
    (root / path).write_text(content, encoding="utf-8", newline="\n")


def block(note, lang, name):
    chunks = re.findall(rf"(?ms)^~~~~{lang} {name}\n(.*?)^~~~~$", note)
    check(len(chunks) == 1, f"one {name} block")
    return chunks[0]


def no_float(_):
    raise ValueError("floating-point literal in the representation graph")


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)
    elif isinstance(value, dict):
        for key, item in value.items():
            yield key
            yield from strings(item)


def record(content, table, ident):
    matches = list(re.finditer(
        rf'(?ms)^\[\[{table}\]\]\nid = "{re.escape(ident)}"\n.*?(?=^\[\[{table}\]\]|\Z)',
        content,
    ))
    if len(matches) != 1:
        raise ValueError(f"{ident}: expected exactly one {table} record")
    return matches[0]


def replace_once(content, old, new, label):
    if content.count(old) != 1:
        raise ValueError(f"{label}: {old!r} occurs {content.count(old)} times")
    return content.replace(old, new, 1)


def apply_precision(root, ops):
    for op in ops:
        path, ident, old, new = (op[key] for key in ("path", "record", "old", "new"))
        data = read(root, path)
        if ident is None:
            updated = replace_once(data, old, new, path)
        else:
            match = record(data, "result", ident)
            updated = data[:match.start()] + replace_once(
                match[0], old, new, ident
            ) + data[match.end():]
        write(root, path, updated)


def apply_benchmarks(root, audits, registry):
    fields = ("notes", "open_frontier")
    groups = (
        ("BC", 50, "constant", "classical-constants.toml"),
        ("BF", 27, "family", "arithmetic-families.toml"),
    )
    total_edited = 0
    total_links = 0
    for prefix, count, table, filename in groups:
        path = f"docs/benchmarks/{filename}"
        source = read(root, path)
        old = tomllib.loads(source)
        rows = [item for item in audits if item["id"].startswith(prefix+"-")]
        expected = [f"{prefix}-{i:02}" for i in range(1, count+1)]
        check([row["id"] for row in rows] == expected == [r["id"] for r in old[table]],
              f"{prefix} roster and audit order ({count}/{count})")
        target = source
        wanted = {}
        for audit, original in zip(rows, old[table], strict=True):
            ident = audit["id"]
            assert audit["name"] == original["name"]
            assert audit["scope"] == original["radices_scope"]
            assert audit["statuses"] == {field: original[field] for field in STATUS}
            assert audit["radix_results"] == original.get("radix_results", [])
            assert audit["disposition"] == "retain" and audit["rationale"]
            additions = audit["add_registry_ids"]
            assert len(set(additions)) == len(additions)
            assert all(registry[key]["status"] != "computation" for key in additions)
            if not additions:
                assert "metadata_field" not in audit and "metadata_append" not in audit
                wanted[ident] = original
                continue
            field, append = audit["metadata_field"], audit["metadata_append"]
            assert field in fields and append == audit["rationale"]
            ids = list(dict.fromkeys(original["registry_ids"] + additions))
            match = record(target, table, ident)
            patch = match[0]
            for key, value in (("registry_ids", ids), (field, original[field]+" "+append)):
                line = re.search(rf"(?m)^{key} = [^\n]*$", patch)
                assert line, (ident, key)
                before = tomllib.loads(line[0])[key]
                assert before == original[key], (ident, key)
                patch = replace_once(patch, line[0], f"{key} = {json.dumps(value, ensure_ascii=False)}", ident)
            target = target[:match.start()] + patch + target[match.end():]
            wanted[ident] = dict(original, registry_ids=ids, **{field: original[field]+" "+append})
            total_edited += 1
            total_links += len(ids) - len(original["registry_ids"])
        new = tomllib.loads(target)
        assert new["meta"] == old["meta"]
        assert new[table] == [wanted[i] for i in expected]
        forbidden = "\\$`*|"
        bad = [r["id"] for r in new[table]
               if any(set(s) & set(forbidden) for s in strings(r))]
        check(not bad, f"{prefix} status, scope and bounded metadata edits", str(bad))
        write(root, path, target)
    check(True, "77 benchmark audits, zero status changes and zero computation links",
          f"{total_edited} edited records, {total_links} added structural links")


def validate_theorems(root, gf):
    module = read(root, MODULE)
    theorem_names = re.findall(r"(?m)^theorem (\w+)", module)
    audited = re.findall(r"(?m)^#print axioms NormalityChecker\.ArithmeticBalance\.(\S+)", read(root, "Audit.lean"))
    authored = [name for name in audited if not re.search(r"\.eq_\d+$", name)]
    generated = [name for name in audited if re.search(r"\.eq_\d+$", name)]
    check(len(audited) == len(set(audited)) == 102 and len(generated) == 25 and len(authored) == 77,
          "Audit.lean contains 77 authored and 25 generated declarations")
    check(Counter(authored) == Counter(theorem_names) and len(theorem_names) == 77,
          "module theorem inventory equals the authored audit set")
    assigned = Counter(name for result in gf for name in result.get("lean", []))
    expected = {PREFIX+name for name in theorem_names}
    check(assigned == Counter(expected), "exactly one GF assignment per authored theorem (77/77)")
    prohibited = re.findall(r"(?m)^\s*(?:axiom\s+\w+|sorry\b|admit\b)|\bnative_decide\b", module)
    check(not prohibited, "static proof-source scan for prohibited escapes", str(prohibited))
    return expected


def run(root, label, *args, receipt=None):
    done = subprocess.run((sys.executable, "-B", *args), cwd=root,
                          encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if done.returncode:
        print(done.stdout, flush=True)
    detail = ""
    if receipt:
        detail = next((line.strip() for line in reversed(done.stdout.splitlines())
                       if line.strip().startswith(receipt)), "")
    check(done.returncode == 0 and (receipt is None or bool(detail)), label,
          detail if done.returncode == 0 else f"exit {done.returncode}")
    return done.stdout


def main():
    note_path, repository = map(Path, sys.argv[1:])
    note = note_path.read_text(encoding="utf-8")
    ops = json.loads(block(note, "json", "precision-edits"))
    benchmarks = json.loads(block(note, "json", "bench-edits"))
    gf_src = block(note, "toml", "gf-draft")
    ba_src = block(note, "toml", "ba-draft")
    man_src = block(note, "toml", "manifest-rows")
    graph = json.loads(block(note, "json", "graph-patch"), parse_float=no_float)
    block(note, "python", "harness")
    gf = tomllib.loads(gf_src)["result"]
    ba = tomllib.loads(ba_src)["barrier"]
    inventory = tomllib.loads(man_src)["entry"]
    ids = [r["id"] for r in gf]
    check(ids == [f"GF-{i}" for i in range(300,347)], "GF draft parses and is sequential (GF-300..GF-346)")
    check([r["id"] for r in ba] == [f"BA-{i}" for i in range(144,160)],
          "BA draft parses and is sequential (BA-144..BA-159)")
    check([r["id"] for r in inventory] == ids, "manifest draft parses and covers all 47 GF additions")
    check(all("\\" not in s for s in strings(gf+ba)) and all(CAVEAT in r["scope"] for r in gf),
          "GF/BA decoded strings contain no backslashes and GF scopes carry the review caveat")
    check(len(benchmarks) == 77 and len({r["id"] for r in benchmarks}) == 77,
          "bench-edits contains 77 distinct audit rows")

    head = subprocess.check_output(("git", "rev-parse", "HEAD"), cwd=repository, text=True).strip()
    if head == BASE:
        base_ok = True
    else:
        changed = subprocess.check_output(("git", "diff", "--name-status", BASE, head), cwd=repository, text=True)
        base_ok = changed.strip() == f"A\t{NOTE}"
    check(base_ok, "HEAD is the stated base or differs only by the added blueprint")
    archive = subprocess.check_output(("git", "archive", "--format=tar", "HEAD"), cwd=repository)
    with tempfile.TemporaryDirectory(prefix="phase44_w3_blueprint_", dir=tempfile.gettempdir()) as name:
        export = Path(name).resolve()
        check(not export.is_relative_to(repository.resolve()), "clean export directory is outside the checkout")
        with tarfile.open(fileobj=io.BytesIO(archive)) as source:
            source.extractall(export, filter="data")
        apply_precision(export, ops)
        for path, suffix in ((GF,gf_src),(BA,ba_src),(MANIFEST,man_src)):
            write(export, path, read(export, path).rstrip()+"\n\n"+suffix)
            tomllib.loads(read(export, path))
        for path in {op["path"] for op in ops if op["path"].endswith(".toml")}:
            tomllib.loads(read(export, path))
        registry = {}
        for path in sorted((export / "docs/registry").glob("*.toml")):
            for result in tomllib.loads(path.read_text(encoding="utf-8")).get("result", []):
                assert result["id"] not in registry
                registry[result["id"]] = result
        check(len(registry) == 526, "all registry TOML parses with 526 distinct IDs")
        apply_benchmarks(export, benchmarks, registry)
        graph_base = json.loads(read(export, GRAPH), parse_float=no_float)
        before = (len(graph_base["nodes"]), len(graph_base["edges"]))
        check(before == (411,516) and len(graph["nodes"]) == 66 and len(graph["edges"]) == 26
              and [edge["id"] for edge in graph["edges"]] == [f"E-{i:04}" for i in range(517,543)]
              and all(not node["kind"].endswith("_template") for node in graph["nodes"]),
              "66 graph nodes and E-0517..E-0542, with no new template kinds")
        for key in ("nodes","edges"):
            graph_base[key].extend(graph[key])
        write(export, GRAPH, json.dumps(graph_base, ensure_ascii=False, indent=2)+"\n")
        corrected_title = registry["GF-298"]["title"]
        check("0.462989" in corrected_title and "0.53701" not in corrected_title
              and "R_(2,2) specifically" in registry["GF-297"]["statement"]
              and "F = Σ" in registry["GF-298"]["statement"]
              and "1 − p_1 = 0.462989" in registry["GF-298"]["statement"],
              "correct R_(2,2) and reciprocal Fermat F frequency referents")
        check(True, "every machine-readable block applied to the clean export")
        expected = validate_theorems(export, gf)

        run(export, "portal build", "scripts/portal.py", "build", receipt="wrote")
        run(export, "figure build", "scripts/figures/build.py")
        run(export, "figure build --check", "scripts/figures/build.py", "--check")
        output = run(export, "portal check --strict", "scripts/portal.py", "check", "--strict", receipt="Portal verified")
        warnings = [line for line in output.splitlines() if line.startswith("warning:")]
        errors = [line for line in output.splitlines() if line.startswith("error:")]
        warned_names = Counter(match[1] for line in warnings if (match := re.search(
            r"(NormalityChecker\.ArithmeticBalance\.\w+) found at .* but not in the manifest", line
        )))
        check(not errors and len(warnings) == 77 and warned_names == Counter(expected)
              and "526 registered results" in output,
              "strict portal returned zero errors and only the expected declaration-index warnings (77/77)")
        run(export, "Phase 29 barrier atlas and constraint synthesis", "scripts/phase29_constraint_synthesis.py",
            receipt="TOTAL")
        inventory_log = run(export, "Phase 38 inventory validator", "scripts/phase38_validate_inventory.py",
                            receipt="OK: coverage")
        check("coverage 526/526" in inventory_log and "477 nodes, 542 edges" in inventory_log,
              "inventory covers 526/526 results and validates 477 nodes, 542 edges")
        run(export, "representation synthesis tests", "scripts/test_representation_synthesis.py", receipt="OK")
        run(export, "benchmark tests", "scripts/test_benchmarks.py", receipt="OK")
        run(export, "site glossary-doc --check", "scripts/site.py", "glossary-doc", "--check", receipt="docs/glossary.md")
        run(export, "site tools-doc --check", "scripts/site.py", "tools-doc", "--check", receipt="docs/tools.md")
        run(export, "site bib --check", "scripts/site.py", "bib", "--check", receipt="papers/BIBLIOGRAPHY.bib")
        run(export, "site build --strict", "scripts/site.py", "build", "--strict", "--out", "_site_out",
            receipt="Wrote")
    check(not export.exists(), "clean export removed")
    print("RESULT: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
~~~~

### 5.1 Results

Hail Linux, clean export of `e67b1b9`. The following receipt is the verbatim standard output of the embedded harness.

```text
PASS  one precision-edits block
PASS  one bench-edits block
PASS  one gf-draft block
PASS  one ba-draft block
PASS  one manifest-rows block
PASS  one graph-patch block
PASS  one harness block
PASS  GF draft parses and is sequential (GF-300..GF-346)
PASS  BA draft parses and is sequential (BA-144..BA-159)
PASS  manifest draft parses and covers all 47 GF additions
PASS  GF/BA decoded strings contain no backslashes and GF scopes carry the review caveat
PASS  bench-edits contains 77 distinct audit rows
PASS  HEAD is the stated base or differs only by the added blueprint
PASS  clean export directory is outside the checkout
PASS  all registry TOML parses with 526 distinct IDs
PASS  BC roster and audit order (50/50)
PASS  BC status, scope and bounded metadata edits  []
PASS  BF roster and audit order (27/27)
PASS  BF status, scope and bounded metadata edits  []
PASS  77 benchmark audits, zero status changes and zero computation links  30 edited records, 79 added structural links
PASS  66 graph nodes and E-0517..E-0542, with no new template kinds
PASS  correct R_(2,2) and reciprocal Fermat F frequency referents
PASS  every machine-readable block applied to the clean export
PASS  Audit.lean contains 77 authored and 25 generated declarations
PASS  module theorem inventory equals the authored audit set
PASS  exactly one GF assignment per authored theorem (77/77)
PASS  static proof-source scan for prohibited escapes  []
PASS  portal build  wrote README.md
PASS  figure build
PASS  figure build --check
PASS  portal check --strict  Portal verified: 526 registered results, 389 Markdown files, links, anchors, identifiers, topics and figures.
PASS  strict portal returned zero errors and only the expected declaration-index warnings (77/77)
PASS  Phase 29 barrier atlas and constraint synthesis  TOTAL [exact] assertions: 12601 (0 floats, 0 failures, elapsed 428 ms)
PASS  Phase 38 inventory validator  OK: coverage 526/526, graph schema (477 nodes, 542 edges), identifier existence and composition checks all pass
PASS  inventory covers 526/526 results and validates 477 nodes, 542 edges
PASS  representation synthesis tests  OK
PASS  benchmark tests  OK
PASS  site glossary-doc --check  docs/glossary.md is current
PASS  site tools-doc --check  docs/tools.md is current
PASS  site bib --check  papers/BIBLIOGRAPHY.bib is current
PASS  site build --strict  Wrote 37 files to _site_out
PASS  clean export removed
RESULT: ALL CHECKS PASSED
```

### 5.2 Verification scope

The harness checks the mechanically applied blueprint. The Phase 44 Lean kernel build, axiom audit and replay were reported by Wave II for formalization commit `e67b1b9`. Refreshing the declaration index is the integration step that changes the expected warning set.
