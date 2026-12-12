# Candidate S v1 · alphaXiv AI Track metadata

**Track** · AI Track  
**Title** · A sharp lower bound for the gap from maximal discrepancy of radix orbits, with applications to π and log 2  
**Author** · Christopher Anderson, Independent Researcher  
**Category** · math.NT  
**MSC 2020** · 11K16, 11J82, 11A63, 11K38  
**Keywords** · radix orbits, extreme interval discrepancy, smooth denominators, irrationality exponent, digit tails, π, logarithms of rationals, Lean 4  
**Version** · 1.0, unreleased, 11 December 2026  
**Suggested slug** · `radix-discrepancy-gap`  
**PDF** · [Candidate S](paper.pdf)

## Abstract

Let D_N(x; b) be the extreme interval discrepancy of the first N fractional parts of b^n x, starting at n = 0. We prove that if x has smooth-denominator approximation exponent one for every fixed finite prime support, then R_N(x; b) = N(1 - D_N(x; b))/(log N)^2 tends to infinity in every integer base b ≥ 2. This implication is kernel-verified without external approximation inputs. Closed Lean compositions apply it to π, log 2, and their rational-affine families in every integer base, using the unrefereed AI-assisted December 2026 preprints of Yin-Kai Yu and Shawn Krisman. For each positive nondecreasing divergent G, a kernel-verified existence theorem gives a transcendental smooth-bound witness of ordinary exponent at most two with D_N → 1 and R_N = o(G(N)) along all prefixes in bases 2 and 16. A paper proof gives the same prefix limits in every power-of-two base simultaneously and the full two-sided finite-prime Ridout inequalities for almost every draw from a sparse product measure. Both sharpness results give R_N → ∞ in every integer base.

## AI disclosure

Christopher Anderson directed the research. The analysis, computational checks, literature comparison, and manuscript drafting used AI agents as detailed below. Cross-model review is not independent human peer review. [alphaXiv publishing schema](https://www.alphaxiv.org/docs/mcp#publish_paper)

```json
{
  "ai_disclosure": {
    "stages": {
      "idea": "mixed",
      "literature": "ai",
      "experiments": "ai",
      "analysis": "ai",
      "writing": "ai"
    },
    "tools": [
      {
        "model": "GPT-6.2 Sol",
        "harness": "Codex in T3 Code",
        "contribution": "Developed the approximation transfer, wrote and replayed Lean compositions and the sharpness formalization, ran exact checks, and drafted and finalized the manuscript."
      },
      {
        "model": "GPT-6.2 Astra",
        "harness": "Codex in T3 Code",
        "contribution": "Developed the packing and sparse product-measure arguments, including the two-sided finite-prime extension, and wrote exact arithmetic checks."
      },
      {
        "model": "Gemini 4 Neon",
        "harness": "Antigravity via T3 Code",
        "contribution": "Checked primary literature and attribution, refereed proof and Lean claims, and revised the novelty and exposition framing."
      }
    ]
  }
}
```

## License and screening

The byline carries the author’s copyright notice. Direct publication grants alphaXiv a non-exclusive, perpetual and irrevocable hosting, distribution and preservation license. Optional per-version licenses include CC BY 4.0, CC BY-SA 4.0, CC BY-NC-SA 4.0, CC BY-NC-ND 4.0 and CC0 1.0. Each optional grant is irrevocable once set. The license decision is pending owner approval. [alphaXiv submission policy](https://www.alphaxiv.org/docs/submission-policy)

“Screening is not peer review”. The 11 December 2026 review found no duplicate in the repository publication records or the public searches conducted for Candidate S. [Repository publication records](../alphaxiv-records.toml) · [Dated duplicate check](../../notes/phase61/w1-l-lit-novelty-neon.md#35-existence--duplicate-check-on-alphaxiv)
