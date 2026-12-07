# The unique maximum of the generalized Glasby–Paseman sequence

**Left to Solve ID** `arxiv-2604.14639`

The formal root asks for unimodality, eventual log-concavity, a unique maximizing index in an explicit window, and a maximum-value asymptotic. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/statements/arxiv-2604.14639.lean)

## Reduction and accepted work

On the chosen route, the first, second and fourth components are accepted. The maximum component is reduced to strict comparison inside a three-index window and the small rows m = 2, 3, 4 are accepted. [R1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/arxiv-2604.14639.R1.lean) · [R1.H3.R2](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/arxiv-2604.14639.R1.H3.R2.lean) · [R1.H3.R2.H2.R2](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/arxiv-2604.14639.R1.H3.R2.H2.R2.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/arxiv-2604.14639.R1.H1.lean), [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/arxiv-2604.14639.R1.H2.lean), [R1.H3.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/arxiv-2604.14639.R1.H3.R2.H1.lean), [R1.H3.R2.H2.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/arxiv-2604.14639.R1.H3.R2.H2.R2.H1.lean), [R1.H4](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/arxiv-2604.14639.R1.H4.lean).

## Remaining Lean goal

The route has one unresolved hypothesis, `arxiv-2604.14639.R1.H3.R2.H2.R2.H2`. The wiki index at `c7d5d21` supplies no ready proof for it. The upstream proof tree at `1b65106` has the same proof filenames for this problem. [Exact hypothesis](https://wiki.lefttosolve.com/api/decl/957579) · [Frontier](https://wiki.lefttosolve.com/api/frontier/arxiv-2604.14639)

For m ≥ 5 and positive integral a and l, set q = ⌊(am + a + 2)/(2a + 1)⌋. Compare the exact weighted binomial-power ratios at q − 1, q and q + 1. Exact rational arithmetic found a unique maximum in all 1,344 cases with 5 ≤ m ≤ 32, 1 ≤ a ≤ 8 and 1 ≤ l ≤ 6. The unbounded step needs strict comparison, including possible ties after cross multiplication. [Original preprint](https://arxiv.org/abs/2604.14639)
