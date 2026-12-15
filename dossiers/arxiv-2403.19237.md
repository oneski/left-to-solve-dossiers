# Dossier for arxiv-2403.19237

**Left to Solve ID** `arxiv-2403.19237` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2403.19237) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5e20da29b1371604f55bb92c0075a6d45949d0bf/statements/arxiv-2403.19237.lean#L22-L24)

## Summary

Independent reference samples X and Z and an independent target from either class with equal prior. The accepted disproof [`OMA.disproof`](https://github.com/lefttosolve2/open-math-agents/blob/5e20da29b1371604f55bb92c0075a6d45949d0bf/proofs/arxiv-2403.19237.lean#L61) refutes the root proposition. [#1069305]

## Reduction tree

The root [`OMA.S_arxiv_2403_19237.main`](https://github.com/lefttosolve2/open-math-agents/blob/5e20da29b1371604f55bb92c0075a6d45949d0bf/statements/arxiv-2403.19237.lean#L22-L24) is refuted directly by the accepted [`OMA.disproof`](https://github.com/lefttosolve2/open-math-agents/blob/5e20da29b1371604f55bb92c0075a6d45949d0bf/proofs/arxiv-2403.19237.lean#L61-L68); there are no reduction files or intermediate leaves. [#1069305] [#298315]

## Open hypotheses

None. The exact root proposition is refuted. [#1069305] [#298315]

```lean
∀ (P Q : Measure ℝ), IsProbabilityMeasure P → IsProbabilityMeasure Q →
  P ≠ Q → 1/2 < accuracy P Q nearest ∧
    ∀ ψ : Rule, Measurable ψ → (∀ t, ψ t ∈ Set.Icc 0 1) → accuracy P Q ψ ≤ accuracy P Q nearest
```

## Useful lemmas

The accepted file's main steps use `norm_num`, `rw`. Its top-level auxiliary results are [`probP`](https://github.com/lefttosolve2/open-math-agents/blob/5e20da29b1371604f55bb92c0075a6d45949d0bf/proofs/arxiv-2403.19237.lean#L16), [`probQ`](https://github.com/lefttosolve2/open-math-agents/blob/5e20da29b1371604f55bb92c0075a6d45949d0bf/proofs/arxiv-2403.19237.lean#L20), [`expP`](https://github.com/lefttosolve2/open-math-agents/blob/5e20da29b1371604f55bb92c0075a6d45949d0bf/proofs/arxiv-2403.19237.lean#L23), [`expQ`](https://github.com/lefttosolve2/open-math-agents/blob/5e20da29b1371604f55bb92c0075a6d45949d0bf/proofs/arxiv-2403.19237.lean#L32). The refutation evaluates the claimed identity at an explicit witness and checks the resulting arithmetic. [#298315]

## Attempts and obstacles

A single counterexample settles the universal claim, but it does not describe the full failure set. A concrete next step is to vary the witness and record which neighbouring parameters also violate the claim, then repair the conjecture by excluding the identified family and testing the remainder. [#298315]

**Verification (2026-12-14).** Wiki index at selection `5e20da29b1371604f55bb92c0075a6d45949d0bf`, live index `d1322ab3029b7ec1f142f865d879220837c671f2`. Pinned Git blobs: `statements/arxiv-2403.19237.lean` sha1 `a279e7cfd97523c139f282f4fb47afb022e0b625` (sha256 `4903f1c8ebf4e92298dba3710ed07fc8099b81f652bce3f1c67cc749ec139941`) and `proofs/arxiv-2403.19237.lean` sha1 `dfd7c02fc00a46031638f5ec9abef14881d5d3d0` (sha256 `d916ab375a37ddb87c39b9b66ff392e9a892f2b468a1e5ec23866fd3f811f8ba`); both byte-identical at upstream `main` `ebffacd88c1fe37ff9a1a524a2d49506998cd38e`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1069305] [#298315]
