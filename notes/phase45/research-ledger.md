# Phase 45 research ledger

The branch `research/phase-45-discovery-integration` began at the Phase 44 full-gate receipt `fe02fa5f`, with full-gate commit `1dc85b9`, tree `e99bcbe`, and main pin `9a22456`. The Phase 44 Lean and manuscript CI receipts were 47232228515 and 47232025641. The [assignment manifest](assignment-manifest.toml) gives the integrated commit hashes, model and effort, and exact file inventory for the assignments and reviews.

Wave IV specifies 581 results and 184 barriers, up from 526 and 159. The graph grows from 477 nodes and 542 edges to 562 nodes and 589 edges, retaining 45 expansions. The EOP registry has 12 records. The 50 BC and 27 BF classifications are unchanged. The post-repair formal census is 61 authored discovery theorems, 72 audited public declarations in the discovery module, and 161 private or internal declarations there. Cross-provider AI review is not independent human peer review. [Integration blueprint](w4-synthesis-registry-blueprint-sol.md) · [Formal map](formal-phase45.md) · [Master checkpoint](README.md)

## Campaigns

### Stage 0 · Baseline and prior proof audit

The coordinator established the Phase 44 baseline and opened the ledgers at `cb88f6c`. Sol's audit at `dbfb348` recovered prior hypotheses and resolved three evidence and scope questions. GF-303's scaled Taylor congruence uses a written proof, with the protected odd-order lemma attributed to GF-318. GF-308 uses a kernel-checked integer obstruction and a written local reduction. GF-312 distinguishes signed affine dimension from the dimension of a probability polytope at degenerate marginals. [Stage 0 audit](s0-audit-phase44-sol.md) · [Exact registry repairs](w4-synthesis-registry-blueprint-sol.md#stage-0-registry-and-evidence-repairs)

### I · Classical arithmetic balance, Tracks A and B

The exit carry and clipped run laws recover both signed durations. Binary ln 2 gains a squared-logarithmic unwrapped bound, exact forcing conservation and odd-lcm guard arithmetic. The alternative argument identifies constant-block escape with an empirical atom test and a Fejér limit. Protected-prime residues permit every short cylinder, and the corrected mean and positive lower transition density are open. [Wrap and recurrence](w1-ab-wrap-recurrence-sol.md) · [Alternative attack](w1-abc-alternative-sonnet.md)

### II · Finite-family decomposition, Track C

Native rays are normal, and the isolated ternary ray has zero wrap. Weighted prime-ray resets overcome the unweighted obstruction with appropriate denominators and startup tests. Finite and countable carry identities control shifted-window transfers. Rough-seed height and the native aggregate seam remain open. [Collective carry and resets](w1-c-collective-carry-sol.md) · [Ternary pairing](w1-abc-alternative-sonnet.md)

### III · Order extension, Track D

Centered endpoint tests give the minimal extra coordinates after the lower uniform law, with binary Walsh masks as an alternative basis. Actual binary Stoneham correlations enjoy fixed-width cancellation, and multiplication by five lifts an explicit irrational from exact order two to three. Sparse polynomial perturbations provide further written constructions. [Order extension](w1-de-order-classical-sol.md) · [Lean witness](../../NormalityChecker/DiscoveryIntegration.lean#L673)

### IV · Named external problems, Track O and Wave III escalation

Track O established exact statement matches for Stoneham, Erdős #68, #264 and #406. Wave III adds power-saving windows in nondivisible observation radices, density-one rational reproduction in ternary with a two-pair criterion, adjustable factorial lookahead and computable full-support independent sums. Ternary lag exclusions constrain #406 and the bounded enumeration is a finite certificate. The original open propositions retain their statuses. [Named-problem audit](w1-o1-open-problems-sol.md) · [Escalations](w3-escalation-named-targets-sol.md) · [EOP registry](../../docs/benchmarks/open-problems.toml)

### V · Classical transfer beyond ln 2, Track E

Protected approximation windows and narrow box transfer apply to actual digits. The even-index factorial and odd-column Padé representations give different safe scales for e and 1/e. The Machin–BBP intersection is a finite π certificate. Absolute-error transfer from a polylogarithmic native logarithm head meets a proved cutoff barrier. [Approximation schedules and tests](w1-de-order-classical-sol.md)

### VI · Partitions and Lambert, Tracks F and G

An elementary colored-bank construction saves one power of log log N on the positive partition deadline, with the analytic GF-287 bound retained. Exact ordered flux and counterexamples isolate missing mean-carry and collision information. Ordinary E(4) gains a small strict binary discrepancy improvement, signed stretch thresholds stay open and factorial-period Lambert sums have all word frequencies. Absorbing factorial cuts and fixed-pole obstructions advance the reciprocal factorial problem family. [Banks, Lambert and factorial proofs](w1-fg-partitions-lambert-sol.md)

### VII · Phases, mixed clocks and chains, Tracks H and J

Phase laws give binary quadratic exceptions, exact ternary cubic order and an infinite prime-radix degree family. Oriented mixed-clock discrepancy is rational under the stated rational grid-mass hypothesis. Theta stable cores and Euler powers get stronger exact results. Divisibility-chain Lambert laws give simple nonnormality, effective frequencies, exact prefix counts and a tight reciprocal Fermat discrepancy enclosure. Three further dyadic retention degree families preserve Stoneham normality in every odd defining radix. [Clock and chain proofs](w1-hj-phases-chains-sol.md) · [Prime-radix family](w3-escalation-named-targets-sol.md)

### VIII · Protected wildcards, Track W

The two independent exploratory assignments established finite-cycle Markov rational extrema and discrepancies, irrational Bernoulli extremizers, sharp Borel and arithmetical discrepancy classes, and failure of uniform limit computation on two-value promises. Wave III produced further discoveries recorded in the separate ledger. [Wildcard ledger](opportunistic-ledger.md)

### IX · Shared agent research engine, Track T

The repo-local skill, exact multi-database catalogue and configurable CLI and HTTP API give read-only access to external problem, theorem and benchmark evidence. T6 retrieved and exported real examples, replayed six exports, independently rederived three, and queued three bounded proposals under opt-in. The two copied Hail databases and scratch fixtures define the production and configuration evidence scope. [Engine implementation](w1-t-engine-skill-api-sol.md) · [T6 workflow](w2-t6-agent-workflow-demo-sonnet.md)

### X · Arithmetic Research Explorer, Track U

The design and implementation provide six research routes, exact cards, download and replay, partial-source recovery and compatibility checks for frontier comparisons. R7 added executable hostile-markup and retry checks. The structured external obligation matrix, full screen-reader pass and simultaneous-load browser criterion remain open. [Design](w1-u-explorer-design-sonnet.md) · [Implementation and acceptance](w2-u-explorer-impl-sol.md)

### XI · Proof-driven search adapters, Track S

Six bounded adapters cover polynomial phases, Lambert chains, carry guards, Stoneham windows, factorial perturbations and weighted logarithms. A scratch suite has deterministic baseline and adaptive passes, checker-bound resume and resource-limit receipts. R7 corrected the rational-leading phase reduction and the strict Lambert tail test. [Adapter evidence](w2-s-search-adapters-sol.md) · [Suite and resume](../../docs/engine/phase45-suites.md)

### XII · External problem registry and public site, Tracks O2 and R

The 12 source-checked public cards distinguish historical wording, published and internal evidence, project status, and open parts. Public site builds and schema checks cover the R4 privacy and scope fixes. The Wave IV blueprint adds relevant registry and barrier pointers without status promotions. [Site implementation](w1-o2-op-registry-site-sonnet.md) · [Public prose](../../docs/open-problems.md) · [EOP registry](../../docs/benchmarks/open-problems.toml)

### XIII · Manuscripts and priority, Track P

Candidate L v2 adds the full strict-chain simple-nonnormality statement with a written treatment of the binary initial-period-two case. Candidate M covers polynomial phase order, including the binary quadratic exceptions and ternary cubic chamber calculation. R6 confirmed cap-two existence precedents and refined the provisional GF-101 priority assessment. Both repaired packages were built on Hail and their independent checkers ran in normal and optimized modes. The review ordering remains a specialist-reading order. [Track P report](w1-p-manuscripts-priority-sonnet.md) · [Candidate L v2](../../papers/candidate-l-divisibility-chain-v2/README.md) · [Candidate M](../../papers/candidate-m-polynomial-phase-v1/README.md)

### XIV · Verification and integration

Track T exercised the shared engine and storage boundaries. Wave III added and audited `DiscoveryIntegration`, with Hail build, axiom census and kernel replay. Wave IV repairs the scope labels, assigns theorem ownership and integrates the permanent inventories and prose in parallel assignments. The blueprint's isolated Hail gate passed for the repaired source, full registry, graph, barriers and EOP cards. The combined-branch gate belongs in `notes/phase45/verification.md`. [R9](r9-review-lean-sonnet.md) · [Formal map](formal-phase45.md) · [Blueprint verification](w4-synthesis-registry-blueprint-sol.md#blueprint-validation)

## Reviews and repairs

- **R1** (`611f636`), repaired in `d6d9586`. Distinguished the two logarithmic constants and their inputs, checked weighted packet startup and clarified finite enclosures. [Review](r1-review-abcde-sonnet.md)
- **R2** (`63700e7`), repaired in `d7d83cb`. Separated full-clearance nonnormality from partial uniformity, corrected the strict E(4) gain and scoped the exact replay. [Review](r2-review-ofghjw1-sonnet.md)
- **R3** (`4801382`), repaired with the T6 findings in `fe82224`. Exact filters, bounded proposals and provenance checks were strengthened, including EOP links and legacy incomplete counts. [Review](r3-review-t-skill-api-sonnet.md) · [T6](w2-t6-agent-workflow-demo-sonnet.md)
- **R4** (`18f335f`), repaired in `be09282`. Corrected scholarly scope and status sourcing and tightened the public schema and publication guard. [Review](r4-review-o2-site-sol.md)
- **R5** (`982b6ba`), repaired in `a3d6c3e`. Added explicit decaying-tail hypotheses, clipped run errors, common absolute correlation scope and the valid-output promise. [Review](r5-review-abc-w2-sol.md)
- **R6** (`53a3d9d`), repaired in `8467b58`. Added the binary period-two chain deduction, fixed rational-leading polynomial phase scope, credited and rechecked the priorities and rebuilt the packages. [Review](r6-review-p-manuscripts-sol.md) · [Rebuilt package records](w1-p-manuscripts-priority-sonnet.md)
- **R7** (`6c7b986`), repaired in `267c815`. Fixed the S1 rational leading part and S2 strict bound, and added browser renderer and retry regressions. [Review](r7-review-us-sonnet.md)
- **R8** (`b2dc569`), repaired in `c2de099`. The mathematical conclusions survived. The repair independently replays sampled arithmetic, fails closed under Python optimization and narrows six wording items. [Review](r8-review-w3-escalation-sonnet.md)
- **R9** (`d6b53a0`), repaired in `31b2dbb`. Distinguished abstract order-extension inputs from the written empirical instantiation and algebraic polynomial checks from the written cylinder-volume identification. The actual multiplier-five word law was directly verified. [Review](r9-review-lean-sonnet.md) · [Repaired ownership and receipts](formal-phase45.md)
