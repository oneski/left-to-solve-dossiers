# Tightness of the four finite-iteration DCA rates

**Left to Solve ID** `arxiv-2403.16864`

## Summary

The exact root statement below specifies the target.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2403.16864) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2403.16864.lean#L70-L80). The formal target below controls the scope where the source question is broader.

## Reduction tree

The complete current problem response has one file, `statements/arxiv-2403.16864.lean`, and one open public root theorem [#1070650]. There is no indexed reduction route or accepted proof contribution. The only remaining leaf is the root `arxiv-2403.16864` itself; the statement's `sorry` supplies no proof.

## Open hypotheses

Open node `arxiv-2403.16864`: [#1070650] [`OMA.S_arxiv_2403_16864.main`](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2403.16864.lean#L70-L80). Its full indexed signature is:

```lean
∀ (r : Regime) (μ₁ μ₂ l₁ l₂ : ℝ), 0 ≤ l₁ → 0 ≤ l₂ → 0 < l₁ + l₂ → μ₁ * l₁ < 1 → μ₂ * l₂ < 1 → (0 < μ₁ + μ₂ ∨ (μ₁ = 0 ∧ μ₂ = 0)) → domain r μ₁ μ₂ l₁ l₂ → ∀ N : ℕ, 0 < N → ∀ c : ℝ, rate r μ₁ μ₂ l₁ l₂ < c → ∃ (d : ℕ) (f₁ f₂ : Space d → ℝ) (x g₁ g₂ : ℕ → Space d), Curvature μ₁ l₁ f₁ ∧ Curvature μ₂ l₂ f₂ ∧ (∃ b : ℝ, ∀ z, b ≤ f₁ z - f₂ z) ∧ Trajectory μ₁ μ₂ l₁ l₂ f₁ f₂ N x g₁ g₂ ∧ ∀ k ≤ N, f₁ (x 0) - f₂ (x 0) - (f₁ (x N) - f₂ (x N)) < c * (N : ℝ) * (‖g₁ k - g₂ k‖ ^ 2 / 2)
```

## Useful lemmas

- [#1070638] `OMA.S_arxiv_2403_16864.Space` (definition): `(d : ℕ)`.
- [#1070639] `OMA.S_arxiv_2403_16864.Subgrad` (definition): `{d : ℕ} (μ l : ℝ) (f : Space d → ℝ) (x g : Space d) : Prop`.
- [#1070640] `OMA.S_arxiv_2403_16864.Curvature` (definition): `{d : ℕ} (μ l : ℝ) (f : Space d → ℝ) : Prop`.
- [#1070641] `OMA.S_arxiv_2403_16864.Regime` (definition): ``.
- [#1070642] `OMA.S_arxiv_2403_16864.threshold` (definition): `(μ₁ μ₂ l₂ : ℝ) : ℝ`.
- [#1070643] `OMA.S_arxiv_2403_16864.domainOne` (definition): `(μ₁ μ₂ l₁ l₂ : ℝ) : Prop`.
- [#1070644] `OMA.S_arxiv_2403_16864.domainThree` (definition): `(μ₁ μ₂ l₁ l₂ : ℝ) : Prop`.
- [#1070645] `OMA.S_arxiv_2403_16864.domain` (definition): `Regime → ℝ → ℝ → ℝ → ℝ → Prop`.
- [#1070646] `OMA.S_arxiv_2403_16864.rateOne` (definition): `(μ l₁ l₂ : ℝ) : ℝ`.
- [#1070647] `OMA.S_arxiv_2403_16864.rateThree` (definition): `(μ₁ μ₂ l₁ l₂ : ℝ) : ℝ`.
- [#1070648] `OMA.S_arxiv_2403_16864.rate` (definition): `Regime → ℝ → ℝ → ℝ → ℝ → ℝ`.
- [#1070649] `OMA.S_arxiv_2403_16864.Trajectory` (definition): `{d : ℕ} (μ₁ μ₂ l₁ l₂ : ℝ) (f₁ f₂ : Space d → ℝ) (N : ℕ) (x g₁ g₂ : ℕ → Space d) : Prop`.

Definitions fix the local namespace and are not proved helper theorems. No cross-problem reuse proof was checked or compiled.

Proposed proof lead (unverified): Build a finite-dimensional piecewise quadratic worst-case instance for each Regime and certify its curvature and subgradient trajectory inequalities. Keep the strict rate<c slack to absorb approximation errors; one quadratic example need not cover all four parameter domains. This is a route to investigate, not an accepted reduction or a Lean-checked result.

## Attempts and obstacles

The failures endpoint returned an empty `items` list. This is an absence of indexed failure reports, not evidence that previous approaches succeeded. No Lean proof attempt or numerical experiment was run for this dossier.

### Verification

Checked 2026-12-08 for `arxiv-2403.16864`. Wiki index source commit `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (from the pinned declaration URL); complete problem, absent dossier, and failures responses were read serially through the shared rate-limited reader. Current open declaration IDs are cited above.

The local complete source `statements/arxiv-2403.16864.lean` has Git blob `c0aa464bca01b44c66f811dd5c099aeac6d6ac04`, matching the statement tree at upstream revision `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`: [root source](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2403.16864.lean). The complete proof and reduction tree listings at that revision contain neither `proofs/arxiv-2403.16864.lean` nor root-prefixed descendant proof files, and no corresponding root-prefixed reduction file. Thus the exact root and leaf proof path checked is `proofs/arxiv-2403.16864.lean` (absent); there are no separate reduced leaves in this indexed route. No claim, desk availability, pending receipt or PR status was checked. No proof compilation or wiki submission was performed.

Declaration citations rechecked against wiki index `00f0eea3091f06a08d1e755cf318cd79a1cdbd85` after the index rebuild. Each citation retains the same declaration name, file, kind, signature and status.
