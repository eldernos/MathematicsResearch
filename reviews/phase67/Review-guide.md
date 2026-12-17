# Human review guide

**Start with the unconditional result for actual digits.** [Doubling](Q/Doubling.md) proves that for both $\sqrt2$ and the golden ratio, each ternary window from $n+1$ through $2n-1$ contains a change when $n\ge3$. Check that the middle-trit case uses an odd numerator and twice the denominator. Reproduce the two finite modular cycles with [sieve.py](Q/sieve.py). The weakest link is coverage of all norm solutions by the descending maps. Testing 4,000 windows is only an indexing check.

**Check the general theorem.** In [General.lean](R/General.lean) compare lower_iff_all, proportional_density, quadratic_ceiling and density_of_rational_floor. Offsets count preceding digits. The function $r$ includes the length of the second copy. The allowance is prescribed before taking density. [The paper version](R/proof.md) explains the overlap extension. For the sharp constant in the stronger setting read [construction](Reviews/construction.md), especially the record ordering and final truncated interval. Its lag ceiling is an additional premise.

**Try to break the main limitation.** In [T2 §§5–7](T2/proof.md), check the sign in the determinant, the actual prior denominator in the resonance estimate, and injectivity of the enlarged frequency box. Check the nested intervals for one real, then ask whether any two windows overlap. The lower construction uses a complete Kloosterman bound. Examine [Dimension](T2/Dimension.md) separately. A surrogate can satisfy the finite tests without determining any omitted infinite tail.

**For a quick independent result**, inspect the [two-step matrix](Draft.md), multiply the pair balances, and check the six conditional branches and initial mixture in [Memory.lean](V/Memory.lean). The interval estimate is formal. Constructing and interpreting the stationary law is a paper argument.

**Reproduction.** The [verification record](Verification.md) gives the frozen inputs and commands. [Claims](Claims.md) resolves the discrepancies between workers. The finite experiments and internal AI reviews do not constitute independent human peer review.
