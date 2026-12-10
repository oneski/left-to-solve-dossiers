## Summary

**El Alaoui–Jordan Conjecture 1: Gaussian limit of log-likelihood in the spiked rectangular model on the interior of Γ**

**Left to Solve ID** `arxiv-1802.07309`

For admissible priors P_u, P_v (zero mean, unit variance, bounded support), for (α, β) in the interior of the replica-symmetric contiguity region Γ, and for any M:ℕ→ℕ with M(N)/N → α, the log likelihood ratio log L(Y;β) converges in distribution to N(¼ log(1−αβ²), −½ log(1−αβ²)) under the null and to N(−¼ log(1−αβ²), −½ log(1−αβ²)) under the alternative. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-1802.07309.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1802.07309)

The indexed root declaration is open. [#1137225]

## Reduction tree

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Open hypotheses

- `arxiv-1802.07309` · [Lean declaration 1137225](https://wiki.lefttosolve.com/api/decl/1137225) (`OMA.S_arxiv_1802_07309.main`). The full goal is in the [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-1802.07309.lean).

- `arxiv-1802.07309` remains open. [#1137225]

## Useful lemmas

The checked route and its accepted work are listed above.

## Attempts and obstacles

The current wiki failure history has no reports for the root or the open leaves.

### Proof lead

This is Conjecture 1 of El Alaoui–Jordan (arXiv:1802.07309); proving it in Lean requires a full second-moment / small subgraph conditioning argument. Start with a change of measure to rewrite `likelihoodRatio` as a planted-model partition function; expand `log L` as a quadratic form in the spike and reduce to CLT for U-statistics of i.i.d. bounded random variables. Mathlib has `ProbabilityTheory.tendsto_gaussian_of_cumulants` and `CLT` building blocks, but nothing on contiguity or RS variational formulas. For `φ_RS = 0` region membership, Lemma 9 of the paper gives `αβ² < 1`, which is needed to make `Real.toNNReal (-½ log(1-αβ²))` well-defined. Published proofs (Baik–Lee, Bandeira–Perry–Wein) cover special cases of P_u, P_v Gaussian; the general bounded-prior case likely requires new work. Conditional on the RS prediction, this remains out of reach of Mathlib today. This is an unverified research lead.

### Verification

Wiki index `2d5e8e9dd6e9dc422738ab483053f51ea866b372`. Exact root and leaf proof paths checked on upstream main `66699716ead8aea1aba013a02310239abdef0247`.
