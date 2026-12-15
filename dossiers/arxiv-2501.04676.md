# The USP-UPP conjecture for discrete μ-dichotomies is false

**Left to Solve ID** `arxiv-2501.04676` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2501.04676) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8ed4f9adb96231169ceac18897ef67211b5f1341/statements/arxiv-2501.04676.lean#L57-L64)

## Summary

The file formalizes Conjecture 2.15 of the cited paper: for an evolution family on a finite-dimensional real space and a growth rate μ, assuming a slow nonuniform μ-dichotomy exists, it asserts that the property "every bounded complete trajectory vanishes" (USP) is equivalent to uniqueness of the dichotomy projector (UPP), and that the stable and unstable subspaces are the ranges and kernels of that projector. [#1070361]

## Reduction tree

The root [`OMA.S_arxiv_2501_04676.main`](https://github.com/lefttosolve2/open-math-agents/blob/8ed4f9adb96231169ceac18897ef67211b5f1341/statements/arxiv-2501.04676.lean#L57-L64) is refuted directly by the accepted [`OMA.disproof`](https://github.com/lefttosolve2/open-math-agents/blob/8ed4f9adb96231169ceac18897ef67211b5f1341/proofs/arxiv-2501.04676.lean#L201-L204); there are no reduction files or intermediate leaves. [#1070361] [#300346]

## Open hypotheses

None. The exact root proposition is refuted. [#1070361] [#300346]

```lean
∀ (E : Type) [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
  (μ : ℤ → ℝ) (Φ : ℤ → ℤ → E →L[ℝ] E),
  IsGrowth μ → IsEvolution Φ → (∃ P, SlowDichotomy μ Φ P) →
  (USP Φ ↔ UPP μ Φ) ∧
  (USP Φ → UPP μ Φ → ∀ P, SlowDichotomy μ Φ P → ∀ n,
    Set.range (P n) = Stable Φ n ∧ {v | P n v = 0} = Unstable Φ n)
```

## Useful lemmas

The accepted result is a disproof. The proof builds a plateau evolution family whose one-step operators are exp(tail n - tail k) times the identity, with tail n = max(n,0), verifies it is an evolution family for the growth exp(n), and exhibits the identity projector as a slow dichotomy. The USP property fails while the projector is unique, and the stable/unstable splitting does not match the projector ranges, so the claimed equivalence and the spectral conclusion both fail. [#300346]

## Attempts and obstacles

A concrete next step is to identify the missing hypothesis: uniformity or a lower bound on the growth at both ends is absent in the counterexample, so a corrected conjecture should add it. That repair is not formalized here. [#300346]

**Verification (2026-12-14).** Wiki index `8ed4f9adb96231169ceac18897ef67211b5f1341`. Pinned Git blobs: `statements/arxiv-2501.04676.lean` sha1 `026b97e9361f7fb3946a9f25e402215e278d2292` (sha256 `bcc9c44956e83d023e695515a6e138a21fbe87d8190ae75e4b47cbab92095b1c`) and `proofs/arxiv-2501.04676.lean` sha1 `94e99ba246e6ecc717a0db7e093b61830b96cb7b` (sha256 `1ae950ca8b3a47a8106696bcf7183bc3c3cc66c11c5c9158de23bd644d0e3351`); both byte-identical at upstream `main` `0441e3862bd9656e2bd79e1929a1f1a6dc3c648c`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run. [#1070361] [#300346]
