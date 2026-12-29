# Phase 96 Package H · Independent formal and Hail review

**Verdict — request documentation corrections.** The Lean statements are proved as written. For positive horizons, a successful description gives a collision-safe trial deadline. Sparse requests give a permutation with a bounded inverse. The cost bounds and rate transfers hold under the stated machine, clock and measure hypotheses. The arbitrary-candidate A2 bound in the summary is correct only after restricting the cutoff.

**0 Blocker / 1 Major / 4 Minor.** All five findings concern the description of the results. No proof bypass, circular premise, hidden indexing shift or inconsistent finite hypothesis found.

Codex reviewed Gemini Carbon's work at commit `39e2f22028171f0799b41ae82126a284e21a9b87`, tree `920e0c247951d42905c08a89f2c00e534443a91b`, against dispatch §H. Below, S and D denote the Lean modules `NormalityChecker.Phase96SlotScheduler` and `NormalityChecker.Phase96DescriptionCost`. Formal, Resources, Description and BinarySearch denote the respective Phase 96 README files. Line numbers refer to this revision.

| Component | Verdict | Decisive check |
| --- | --- | --- |
| SlotScheduler | Pass | Positive slots, exact parser, all repair branches, unique trial, both failure conventions |
| LocalPerm | Pass | Rank and selection, cutoff agreement, both inverses, first and duplicate requests |
| DescriptionCost | Pass as stated | Exact finite images, extended minima, transfer hypotheses, strict and weak tails |
| Docs/Scope | Revise | H1–H5 below, including one false unrestricted bound |
| HailReplay | Pass | Fatal warnings, two separate kernel replays, exhaustive axiom and inventory checks |

## Findings and resolution tests

**H1 · Major — an arbitrary candidate set needs a nonnegative cutoff.** Formal lines 15, 89 and 328–329 versus D 1725–1757 and 1780–1838, Description §§4 and 8. Write θ = log₂ h − u. Both candidate lemmas require θ ≥ 0 in addition to the cardinality and measure bounds. For a unit point mass take h = C = 1, u = 2, no small bases, zero exception mass, S = {2} and G₂ the whole space. The natural floor truncates −2 to 0, so the displayed cap allows two elements. The per-base bound holds. The claimed union estimate would give 1 ≤ 1/2. The actual cost events are empty at negative θ, exactly as D proves.

**Resolution test.** State θ ≥ 0 for the arbitrary-set implication everywhere it is summarized. Keep the all-real-shift claim for the cost events. The singleton above must be excluded, and θ = 0 must still allow an empty program for the weak event only.

**H2 · Minor — the control shows failure of antitonicity.** Formal 12 and 306, D 43–45 and 914–939. The witness gives costs 0 then ⊤ at horizons 1 and 2. These values satisfy the nondecreasing inequality. The proof's machine is silent at every other horizon. The reversed example in the comment is absent from the proposition.

**Resolution test.** Describe this control as a possible increase, or check a theorem exhibiting a strict decrease at positive horizons to support failure of Lean's `Monotone`. To rule out both directions for one machine, exhibit both inequalities for that machine.

**H3 · Minor — distinguish decoder assumptions from a fixed bit layout and runtime.** Formal 13, 87 and 281–286, D 632–639 and 724–767, BinarySearch §2. The tail lemma proves length and reconstruction. `CompiledOrderDecoder` requires the right length and a successful run, with no equation tying `encodeTrial` to a common header followed by that tail. A Hail witness returning base 2 in two steps takes a one-bit prefix equal to the truth value of j = 1 followed by the tail. It satisfies the structure with codes `1` and `00` at trials 1 and 2, so there is no common one-bit header. Moreover the timed transfer assumes the decoder bound fits for every trial 1 through J. The literal sandwich requires the literal branch's own step bound to fit.

**Resolution test.** Identify the fixed-header construction as a paper implementation of the length/run interface, or require the concatenation identity. State the two budget premises in the correspondence table. A zero budget must give no timed upper bound for the two-step witness.

**H4 · Minor — cutoff locality leaves the operation count open.** Formal 18, 73 and 215, S 54–58, 1010–1011, 1054–1057 and 1543–1553, BinarySearch §4. “Zero global prefix scanning” is ambiguous. No earlier permutation outputs are needed. The executable definition builds the request prefix through ⌊V/4⌋ before filtering by slot, and rank and selection enumerate finite intervals. For slots 1024u and j = 1 it inspects request 1 even though no slot lies below cutoff 4.

**Resolution test.** Distinguish the indices read from the slots retained. Specify that no earlier outputs are computed and keep the efficient generator and binary search on paper. The 1024u example should yield an empty table after one request read.

**H5 · Minor — table separators hide the correspondence.** Formal 32, 81–82, 84, 86, 89, 120, 128–129, 138, 179, 181 and 326. A local markdown-it-py 4.0.0 table parse truncated 13 rows at unescaped vertical bars, even inside code spans. The third cell on line 89 contains only `S`, losing the declarations. This is a local rendering check.

**Resolution test.** Escape the inner bars or use length and cardinality names. Reparse and verify three intact cells per row, including the full B1 scope on line 32 and `measure_descCost_lower_tail_le` in the last cell of line 89.

## Statement audit and dependencies

- **B1, Resources §§2, 3 and 7, S 75–985.** The first zero fixes the unary length. The next field starts with one and has exactly that length. All remaining bits survive. Horizon zero is outside the round trip and maps to slot zero. For N = 1 the empty, one-zero and two-zero payloads give slots 5, 10, 20 and deadlines 10, 20, 40. For N = 2 the one-zero payload gives slot 52 and deadline 104. Doubling adds exactly one bit, giving program length plus 2⌊log₂ N⌋ + 4. The strict power bound follows.
- **Repair and first failure.** Phase95Scheduler 91–128 supplies the bounded least gap and positive-index scheduler. S uses the preceding repaired prefix, returns 0 at trial 0 and shifts by one only for the zero-based wrappers. Odd dummies ensure coverage through trial 2b − 3, including base 2 at trial 1. Fresh 100 at 10, its repeat at 20, invalid 0 at 22 and repeated filler 2 at 40 exercise the branches. S 926–930 only needs a lower bound on failing positions. A valid failing output supplies an actual position. S 937–945 and Phase95OrderIndex 82–112 apply the positive-trial infima, preserving M ≥ N and the same base.
- **C1, BinarySearch §4, S 1010–2128.** Positive free ranks invert selection. Even slots and the sorted 4u floor give the two count bounds. Targets are b − 1 and the forward map adds one. The inverse returns a positive trial for b ≥ 2 and zero below that domain. The two cutoff lemmas allow evaluation on a common larger table. The first occurrence settles all repeats, including equality 2t = s on the inactive side. Besides the source controls, a checked stream with slots 4u and targets 8, 8, 7, 7, … gives active pairs (4,8), (12,7) through slot 12 and inverse trials 4, 12, 1 for bases 9, 8, 2.
- **A1/A3, Description §§1–2, 7–8, Resources §§1 and 6, D 77–978.** Counting through length L includes the empty word, giving 2^(L+1) − 1. Images need no injectivity. Lists multiply the cap by k and the fixed-length union over inputs 1 through M by M. Invalid results drop out and the clock check is inclusive. The minimum counts bits from zero, with ⊤ for no success. A checked constant machine has cost zero. The literal machine prints base 2 from `010` at budget 4, fails at 3 and rejects `0010`. Simulation requires a translated witness for each budget. Identity translation with zero overhead satisfies it.
- **Rates, D 1018–1649.** Failure is strict, samples start at exponent zero, and persistence keeps the program input N. Persistent extreme is the least cost, instantaneous star the greatest. The repaired order is fixed before x. The log-rank loss divided by N vanishes, with infinite costs retained in `EReal`. The pointwise lower implication assumes the persistent extreme rank bound. The metric lower law uses Phase95OrderIndex 2380 onward for each fixed machine and probability measure satisfying the Fourier bound for every positive A. One measurable event works for every tolerance in (0,1) and every clock by domination. Uniform measure on the unit interval has zero nonzero integer Fourier coefficients.
- **Conditional upper law.** Natural rank J gives base J + 1, including the carry at powers of two. The finite upper log-rank hypothesis forces eventual finite winners, so adequacy cannot rely on their absence. Superlinear sufficiency uses the linear literal step bound and a positive finite rate ceiling. D 1558–1591 assumes a literal branch and the rational family of `UpperTaperTestHypothesis` for I(r) < q′ < q. Phase95OrderIndex 2578–2597 requests single-base polynomial, leakage and coefficient estimates. It assumes no cost law. Their analytic construction remains a paper input.
- **A2, Description §§4 and 8, D 1657–1838.** The small-set mass is charged once. Large-base measures are summed without independence. The cost theorem uses h > 0, nonnegative C and exception mass, and a bound for every valid base outside the small set. A strict event embeds in its weak event even at integer ties. H1 affects only the arbitrary-set summary.

Formal §§1 and 3 explicitly leave universal machine semantics, halting undecidability, primitive-recursive bounded simulation and repair coding, effective point selection, bit-time accounting, and the concrete Chernoff, Stirling and Gaussian estimates on paper. The Fourier decay premise and the additional upper taper input are distinct. No external paper premise was independently established in this audit.

## Independent Hail receipt

The isolated clone was advanced to the exact commit and tree above using local Git objects. Reused dependency caches contained neither target object. Only the staging Lake configuration changed among tracked files, adding both roots to `NormalityLogSeries`. Lean 4.36.0, revision `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, two threads, 10 GiB memory cap, swap disabled for the scope. The combined `lake build --wfail` completed 7,575 jobs in 85.47 s including prerequisites. The module build column uses Lake's displayed precision.

| Module | Build | Fatal warnings check | Individual replay | Source public | User-visible | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 3.5 s | 5.10 s | 5.36 s | 115 | 143 | 367 |
| D | 6.9 s | 7.75 s | 4.94 s | 83 | 144 | 263 |
| Combined | | | | 198 | 287 | 630 |

Each `lake env lean -j2 -DwarningAsError=true` source invocation exited 0 with empty output. Each of the following exited 0 and printed exactly its own replay line.

```sh
lake env leanchecker -v NormalityChecker.Phase96SlotScheduler
lake env leanchecker -v NormalityChecker.Phase96DescriptionCost
```

The independent Lean audit took 2.46 s. It checked every module constant before any visibility exclusion, rejected missing, duplicate, unsafe and axiom declarations, and collected dependencies per name. Of 630 declarations, 176 used no axioms, 42 used only `propext`, 171 used `propext` and `Quot.sound`, and 241 used both plus `Classical.choice`. Zero `sorryAx`, `Lean.ofReduceBool`, `Lean.trustCompiler` or custom axioms. The source scan found no placeholders, unsafe code, axioms or native decision bypasses. A separate inventory matched every public source name and kind to Formal §5 and checked its visibility in the environment. Independent Lean controls passed with fatal warnings in 2.24 s. The staging directory was deleted and absence verified independently by filesystem and shell checks.

| Artifact | Git blob or SHA-256 |
| --- | --- |
| S blob | `3a13fa1a2e927281caf1db24f230f55cbccbe6fd` |
| D blob | `2a0b2854d2299731e116bb1cd4138da983611b08` |
| S source | `e440284a21c850fbe3037833fccfe4385fa98b2214f1723064757469340410d0` |
| D source | `d1c5921319840797ec5990a07e197638251d631742eacda1a2fcd765159aade2` |
| S replay log | `7c661893b6b1c98bc2ab7b112222ff9b6da0a9418a63e0f2e5d703bd2881e4fd` |
| D replay log | `23c287c951369c666f11bebdd2db68c3d2a483864480580d31e312941ee1422f` |
| Audit script | `31ca23a6ac3e3f505080d751e681073ce691a6beac97ea8e13a0b41d99a48344` |
| Audit log, 633 lines, 92,988 bytes | `723accbb24636daac2a504b7c10f9c9260f8e3619a6453332b55611df6233188` |
| Inventory script | `7fdb89e62cd58629fe42d34696ddcbf542bdd2a49631c8fb420d6a5b2afd2074` |
| Additional Lean controls | `417327d55b44ba4f47a930f65022d85ac8e4f040a05272db895ace07df5e6484` |

<details>
<summary>Independent Lean audit, UTF-8 with final LF</summary>

```lean
import NormalityChecker.Phase96DescriptionCost
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let expected := #[`propext, `Classical.choice, `Quot.sound]
  let mut union : Array Name := #[]
  let mut allNames : NameSet := {}
  for (mod, visible, total) in [(`NormalityChecker.Phase96SlotScheduler,143,367),
      (`NormalityChecker.Phase96DescriptionCost,144,263)] do
    let some idx := env.getModuleIdx? mod | throwError "Not imported: {mod}"
    let data := env.header.moduleData[idx.toNat]!
    let mut num := 0
    for name in data.constNames do
      if allNames.contains name then throwError "Duplicate: {name}"
      allNames := allNames.insert name
      let some info := env.find? name | throwError "Not loaded: {name}"
      if info.isUnsafe then throwError "Unsafe: {name}"
      if let .axiomInfo _ := info then throwError "Axiom: {name}"
      let pub := !(isPrivateName name || name.isInternalDetail)
      if pub then num := num + 1
      let deps ← Lean.collectAxioms name
      for ax in deps do
        unless expected.contains ax do throwError "Unexpected: {name} uses {ax}"
        unless union.contains ax do union := union.push ax
      IO.println s!"{mod} {pub} {name} {deps}"
    unless num == visible && data.constNames.size == total do throwError "Count mismatch"
    IO.println s!"PASS {mod} {num}/{data.constNames.size}"
  unless union.size == expected.size do throwError "Axiom union mismatch"
  IO.println s!"UNION {union}"
```

</details>

**Evidence boundary.** Kernel-verified applies to the Lean implications with their explicit premises. The surrounding applications remain Lean-supported paper proofs, with the upper analytic input conditional in Lean. Finite certificates establish only the checked finite facts. No benchmark status or classical-constant conclusion changes. Cross-model review is not independent human peer review. AI Track screening is not peer review.
