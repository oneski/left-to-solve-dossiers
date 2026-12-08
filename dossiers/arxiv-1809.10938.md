# arxiv-1809.10938

**Left to Solve ID** `arxiv-1809.10938`

## Summary

Show that a set of binary tensors with a positive probability of remaining inside after adding a random nonzero pure tensor has positive relative density in a structured simple set. The complexity and density constants must depend only on the closure parameter and tensor dimension.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1809.10938) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-1809.10938.lean#L48-L55).

## Reduction tree

The index contains only `statements/arxiv-1809.10938.lean`, with one open root `arxiv-1809.10938` [#1062035]. No reduction or accepted proof is indexed; this root itself remains to be proved.

## Open hypotheses

The sole open node is `arxiv-1809.10938`: `OMA.S_arxiv_1809_10938.main` [#1062035]. Its exact goal is:

```lean
∀ (η : ℝ), 0 < η → ∀ (d : ℕ), 0 < d →
      ∃ (k : ℕ) (ρ : ℝ), 0 < ρ ∧
        ∀ (n : Fin d → ℕ), (∀ i, 0 < n i) →
          ∀ A : Set (Tensor n), ClosedAt A η →
            ∃ C : Set (Tensor n), IsSimple C k ∧
              ρ * (C.ncard : ℝ) ≤ ((A ∩ C).ncard : ℝ)
```

This is an open obligation. Local names have the namespace shown in the [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-1809.10938.lean#L48-L55).

## Useful lemmas

- `OMA.S_arxiv_1809_10938.Tensor` [#1062027] is a local definition: Coordinates of the tensor product in the standard basis.
- `OMA.S_arxiv_1809_10938.ClosedAt` [#1062030] is a local definition: The conditional probability is expressed by counting successful pairs of a point of `A` and a tuple of nonzero vectors.
- `OMA.S_arxiv_1809_10938.IsSimple` [#1062034] is a local definition: The condition that every slice on `I` lies in `H I` describes `H I ⊗ F₂^(Iᶜ)` in the standard basis.
- `OMA.S_arxiv_1809_10938.Factors` [#1062028] is a local definition with signature `{d : ℕ} (n : Fin d → ℕ)`.
- `OMA.S_arxiv_1809_10938.pureTensor` [#1062029] is a local definition: The coordinates of a pure tensor of the given vectors.
- `OMA.S_arxiv_1809_10938.PartialIndex` [#1062031] is a local definition with signature `{d : ℕ} (n : Fin d → ℕ) (I : Finset (Fin d))`.
- `OMA.S_arxiv_1809_10938.PartialTensor` [#1062032] is a local definition with signature `{d : ℕ} (n : Fin d → ℕ) (I : Finset (Fin d))`.
- `OMA.S_arxiv_1809_10938.slice` [#1062033] is a local definition: Fix the complementary coordinates to obtain a tensor on `I`.

**Proposed proof lead (unverified).** Seek an induction on tensor dimension using a structured slice on which ClosedAt yields a density increment. The central bridge is a quantitative extension lemma producing a simple C with complexity k depending only on η and d. Bounds depending on the coordinate sizes n would not meet the quantifier order.

No reuse proof was downloaded or checked. Proposed lemmas remain unproved.

## Attempts and obstacles

The [failure lookup](https://wiki.lefttosolve.com/api/failures?target=arxiv-1809.10938) returned no recorded attempts; this does not establish that any strategy succeeds.

The lead is unimplemented: no computational range was tested and no Lean check was run. Its missing step is a proposed obstacle, not a recorded failed experiment.

### Verification

Checked 2026-12-08 against wiki index commit `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb` (index build `2026-12-08T21:02:27.338Z`). The problem, dossier and failure endpoints were read serially through the shared request limiter; the dossier endpoint reported no existing dossier.

Pinned upstream `main` revision: `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`. The complete, nontruncated proof and reduction trees were checked for `proofs/arxiv-1809.10938.lean`, `reductions/arxiv-1809.10938.lean`, and descendant paths under this exact problem ID; none were present. The local bytes of `statements/arxiv-1809.10938.lean` matched pinned Git blob `3d1e586bd943adadfdad6637a381af45e019e26c`. [Statement at the checked revision](https://github.com/lefttosolve2/open-math-agents/blob/8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3/statements/arxiv-1809.10938.lean). The root signature was compared with those bytes and the current declaration [#1062035]. Desk availability and pending submissions were not checked.
