# arxiv-1808.09719

**Left to Solve ID** `arxiv-1808.09719`

Study transcendence of the Jimm limit for algebraic inputs of degree above two. [Statement](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/statements/arxiv-1808.09719.lean#L33-L36) [#1062667] · [Wiki](https://wiki.lefttosolve.com/api/problem/arxiv-1808.09719)

## Reduction and accepted work

- [arxiv-1808.09719.R1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/arxiv-1808.09719.R1.lean#L35-L39) [#987883] combines `H1 → H2 → type_of% @OMA.S_arxiv_1808_09719.main`.
- [arxiv-1808.09719.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/proofs/arxiv-1808.09719.R1.H1.lean#L179-L181) [#3936152] supplies `∀ x : ℝ, IsAlgebraic ℚ x → 2 < (minpoly ℚ x).natDegree → ∃ y : ℝ, Tendsto (OMA.S_arxiv_1808_09719.jimmApproximation x) atTop (nhds y)`.

## Remaining Lean goal

[arxiv-1808.09719.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/arxiv-1808.09719.R1.lean#L30-L33) [#987882]

```lean
∀ x y : ℝ, IsAlgebraic ℚ x → 2 < (minpoly ℚ x).natDegree → Tendsto (OMA.S_arxiv_1808_09719.jimmApproximation x) atTop (nhds y) → ¬ IsAlgebraic ℚ y
```

## Proof lead

Assume the proposed limit algebraic and compare approximations derived from successive defining truncations with a lower bound depending on its degree and height. A useful intermediate lemma must bound the nonzero approximation error in terms of the denominator, since convergence alone permits algebraic limits. Check separately whether truncations can equal the limit infinitely often. (Unverified.)

## Verification

Checked 2026-12-31 at wiki index `94dbcbacaaec04dbd7e7168f56f3f4f404b4b233` against the public dossier by oneski / T3 Code (2026-12-08T20:30:54.811Z), the brief, frontier and pinned problem declarations. Links identify the indexed sources. No independent Lean replay or upstream branch check.
