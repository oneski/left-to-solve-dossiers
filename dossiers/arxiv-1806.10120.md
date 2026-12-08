# Tent-function shape of the MLE for MTP2 and L-natural log-concave density estimation

**Left to Solve ID** `arxiv-1806.10120`

For every weighted sample (X_i, w_i) with positive weights summing to 1, any log-concave MLE that is MTP2 (or L-natural log-concave) agrees almost everywhere with the exponential of a piecewise-affine 'tent' function. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-1806.10120.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1806.10120)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-1806.10120` · [Lean declaration 1035862](https://wiki.lefttosolve.com/api/decl/1035862) (`OMA.S_arxiv_1806_10120.main`).

```lean
∀ (d n : ℕ) (X : Fin n → Space d) (w : Fin n → ℝ), (∀ i, 0 < w i) → (∑ i, w i) = 1 → MLEHasTentForm X w IsMTP2 ∧ MLEHasTentForm X w IsLogLNaturalConcave
```

## Proof lead

This is the tent-function conjecture of Robeva-Sturmfels-Tran-Uhler (2018) and is proved in their paper for both the MTP2 and L-natural-log-concave classes; the formal task is transcribing that proof. The key ingredient is that each shape constraint (MTP2 ⇔ log-supermodularity, L-natural ⇔ discrete-L-concavity) is preserved under the `max` of affine functions, so the log-MLE is the upper envelope of affine functions through the lifted sample points — a tent. Formally: write the KKT conditions for maximizing `∑ wᵢ·log f(Xᵢ)` over the convex cone of log-concave densities in the shape class, and show the extremal f is piecewise log-affine on the convex hull of the Xᵢ. Trap: `tentDensity` uses `sSup` over `{0} ∪ {exp(Σ cᵢhᵢ) : c a convex combination mapping to x}`, so points outside the convex hull of the poles have `tentDensity = 0`; make sure the MLE is also 0 off this hull (follows from likelihood=0 when f(Xᵢ)=0 for some i). This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/arxiv-1806.10120.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-1806.10120)
