# arxiv-2402.06771

**Left to Solve ID** `arxiv-2402.06771`

## Summary

arxiv-2402.06771. The exact formal scope and all hypotheses are given in the open root below.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2402.06771) · [Pinned complete Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2402.06771.lean). The formal target below controls the scope of this dossier.

## Reduction tree

The complete current problem response lists only `statements/arxiv-2402.06771.lean`, with one open root and no indexed reduction or accepted proof. The route is therefore the root `arxiv-2402.06771` itself: proving [OMA.S_arxiv_2402_06771.main](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2402.06771.lean#L40-L51) [#1070533] would close this indexed goal. There is no accepted intermediate theorem on this route.

## Open hypotheses

The sole open leaf is `arxiv-2402.06771`: [OMA.S_arxiv_2402_06771.main](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2402.06771.lean#L40-L51) [#1070533]. It is an unproved target, with its full current signature:

```lean
∃ (lyapunov : ℂ → ℝ) (ν : Measure ℂ), (∀ z : ℂ, z ≠ 0 → Tendsto (fun n => averageLogNorm n z) atTop (𝓝 (lyapunov z))) ∧ IsProbabilityMeasure ν ∧ (∃ K : Set ℂ, IsCompact K ∧ ν Kᶜ = 0) ∧ (∀ f : ℂ → ℝ, ContDiff ℝ ∞ f → HasCompactSupport f → Integrable (fun z => potential lyapunov z * (Δ f) z) ∧ (∫ z, f z ∂ν) = (∫ z, potential lyapunov z * (Δ f) z) / (2 * Real.pi)) ∧ ∀ᵐ word ∂fairWord, ∀ f : ℂ →ᵇ ℝ, Tendsto (fun n => rootAverage word n f) atTop (𝓝 (∫ z, f z ∂ν))
```

All quantifiers and assumptions in this signature remain obligations; the statement file's `sorry` is not a proof.

## Useful lemmas

- [OMA.S_arxiv_2402_06771.fairWord](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2402.06771.lean#L8-L9) [#1070526] — definition: signature `Measure (ℕ → Bool)`.
- [OMA.S_arxiv_2402_06771.rootAverage](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2402.06771.lean#L23-L26) [#1070530] — definition: Roots are counted with multiplicity and the normalization omits zero,
as required for a polynomial defined up to multiplication by a Laurent monomial..
- [OMA.S_arxiv_2402_06771.averageLogNorm](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2402.06771.lean#L28-L29) [#1070531] — definition: signature `(n : ℕ) (z : ℂ) : ℝ`.
- [OMA.S_arxiv_2402_06771.potential](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2402.06771.lean#L31-L32) [#1070532] — definition: signature `(lyapunov : ℂ → ℝ) (z : ℂ) : ℝ`.
- [OMA.S_arxiv_2402_06771.burauGenerator](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2402.06771.lean#L12-L13) [#1070527] — definition: The two reduced Burau generators from Section 2, with polynomial entries..
- [OMA.S_arxiv_2402_06771.burau](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2402.06771.lean#L15-L16) [#1070528] — definition: signature `(word : ℕ → Bool) (n : ℕ) : Matrix (Fin 2) (Fin 2) (Polynomial ℂ)`.
- [OMA.S_arxiv_2402_06771.alexander](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2402.06771.lean#L18-L19) [#1070529] — definition: signature `(word : ℕ → Bool) (n : ℕ) : Polynomial ℂ`.

Entries marked definition specify notation and are not proved facts. Only entries explicitly marked proved or solved may be used as established results. No root proof file or reduction is indexed for this problem; no external reuse proof was selected or checked.

Concrete proof lead (unverified): Establish the Lyapunov limit first, then construct its distributional Laplacian as the probability measure nu. To obtain almost-sure weak convergence of root measures, prove tightness and simultaneous convergence on a countable determining class before extending to bounded continuous f.

## Attempts and obstacles

The failed-attempt endpoint returned zero reports for this problem. This is evidence about the wiki record, not evidence that any proof strategy succeeds. No Lean proof attempt or numerical experiment was performed for this dossier.

The proposed lead has not passed Lean or the official proof checker. Definitions with names such as `a`, `f` or `S` must be interpreted in this file's namespace; no sibling goal or external solution is asserted to match.

### Verification

Checked 2026-12-08. Wiki index commit `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94`; upstream main snapshot `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`. The local complete statement `statements/arxiv-2402.06771.lean` matches pinned upstream Git blob `2bd6b4a077fb080667f00efd4f2f8b7beee3b547`. The nontruncated upstream proof tree contains no `proofs/arxiv-2402.06771.lean` and no descendant proof path for `arxiv-2402.06771`; its reduction tree contains no descendant reduction path. Thus root and leaf proof paths checked coincide at `proofs/arxiv-2402.06771.lean` (absent). [Pinned statement](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2402.06771.lean); [current declaration record](https://wiki.lefttosolve.com/api/decl/1070533).

The dossier endpoint reported no wiki dossier, and the local destination was absent before writing. Problem declarations and files were complete, and the failure response was not paginated. Pending submissions and desk availability were not checked. This is a local draft; no claim or wiki submission was made.
