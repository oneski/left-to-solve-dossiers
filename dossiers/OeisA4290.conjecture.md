# Record decimal multiples with digits zero and one

**Left to Solve ID** `OeisA4290.conjecture`

For n < 10ᵏ − 1, compare the least decimal 0–1 multiple of n to the corresponding value at 10ᵏ − 1. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/4290.lean#L129)

## Reduction and accepted work

The accepted benchmark is the repunit of length 9k. R2 eliminates large powers of 2 or 5 and leaves a coprime-to-10 core c with at most three reserved trailing zero positions. [R2](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/OeisA4290.conjecture.R2.lean)

Accepted proof files on this route include [R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/OeisA4290.conjecture.R2.H1.lean).

## Remaining Lean goal

The route has one unresolved hypothesis, `OeisA4290.conjecture.R2.H2`. The wiki index at `c7d5d21` supplies no ready proof for it. The upstream proof tree at `1b65106` has the same proof filenames for this problem. [Exact hypothesis](https://wiki.lefttosolve.com/api/decl/942151) · [Frontier](https://wiki.lefttosolve.com/api/frontier/OeisA4290.conjecture)

Find a nonempty subset of exponents below 9k − e whose powers of 10 sum to a multiple of c. When e = 0 the subset must be proper. The assumptions already exclude suitably short repunits, so a prefix-sum collision giving a contiguous block needs to account for that restriction. [OEIS A004290](https://oeis.org/A004290)
