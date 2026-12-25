# A pointwise identity in the Camassa–Holm non-uniform dependence argument

**Left to Solve ID** `arxiv-2007.04501`

Li, Wu, Yu and Zhu (arXiv:2007.04501) prove non-uniform dependence on initial data for the Camassa–Holm equation in the critical Besov space. Their Lemma le4 computes, for `f_n = 2^{−3n/2}φ(x) sin(17/12·2ⁿx)` and `h_n = (12/17)2^{−n/2}φ(x)`, that `2^{3n/2} h_n² f_n' = (12/17)φ³ cos(17/12·2ⁿx) + (12/17)² 2^{−n} φ²φ' sin(17/12·2ⁿx)`. The indexed statement is that pointwise identity at points where `φ` is differentiable.
[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2007.04501) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/arxiv-2007.04501.lean#L35-L40) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/proofs/arxiv-2007.04501.lean#L6-L37)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_arxiv_2007_04501.main` [#3343431] is solved by `OMA.solution` [#3341210], a 30-line proof. It computes `deriv (f φ n) x` by the product and chain rules and simplifies the powers of 2.

## Remaining Lean goal

There is no open leaf. The frontier reports `openNeeded 0` and `settled true`. The identity is purely pointwise. The `L²` estimate (y4) that the paper derives from it is not stated.

## Proof lead

The algebraic step is closed. The next formal step toward the lemma is the `L²` bound: for Schwartz `φ`, `‖(12/17)φ³cos(λ_n x)‖_{L²}² → ½(12/17)²‖φ³‖_{L²}²` as `n → ∞`, by the Riemann–Lebesgue lemma applied to `φ⁶cos(2λ_n x)`. The `2^{−n}` term vanishes. Mathlib has the Riemann–Lebesgue lemma (`tendsto_integral_exp_inner_smul_cocompact`), so this is a realistic follow-up.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/arxiv-2007.04501`, `/api/problem/arxiv-2007.04501` (files: `statements/arxiv-2007.04501.lean`, `proofs/arxiv-2007.04501.lean`; 4 declarations; progress open 0, solved 1, closed true), `/api/frontier/arxiv-2007.04501` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3343431`, `/api/decl/3341210`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/arxiv-2007.04501` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
