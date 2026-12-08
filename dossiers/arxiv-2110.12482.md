# arxiv-2110.12482

**Left to Solve ID** `arxiv-2110.12482`

## Summary

Prove the stated multilinear Fourier extension inequality for compact connected transverse caps on the paraboloid, throughout the encoded exponent region. The constant must be finite and uniform over all admissible input functions.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2110.12482) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2110.12482.lean#L40-L49)

## Reduction tree

The indexed route is the root `arxiv-2110.12482` itself: the complete problem response contains only `statements/arxiv-2110.12482.lean`, with no reduction file or accepted proof. Proving the open root [#1067622] closes this route; no sibling hypothesis is being substituted for it.

## Open hypotheses

The sole open node is `arxiv-2110.12482`, declaration `OMA.S_arxiv_2110_12482.main` [#1067622] ([full pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2110.12482.lean#L40-L49)). Its exact indexed signature is:

```lean
∀ (d k : ℕ), 2 ≤ k → k ≤ d + 1 → ∀ (U : Fin k → Set (Point d)), (∀ j, IsCompact (U j) ∧ IsConnected (U j)) → Transversal U → ∀ (p q : ℝ≥0∞), 1 ≤ p → 1 ≤ q → InConjecturedRange d k p q → ∃ C : ℝ≥0∞, C < ⊤ ∧ ∀ g : Fin k → Point d → ℂ, (∀ j, MemLp (g j) p (volume.restrict (U j))) → eLpNorm (fun x => ∏ j, extendCap (U j) (g j) x) (q / k) volume ≤ C * ∏ j, eLpNorm (g j) p (volume.restrict (U j))
```

This is an open obligation, not an available theorem. Quantifiers, coercions, index conventions, and local names are those of the pinned source.

## Useful lemmas

The statement-only index contains no accepted proof or proved helper for this problem. The local definitions to unfold first are:

- `OMA.S_arxiv_2110_12482.Point` [#1067618] ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2110.12482.lean#L8-L8)): (d : ℕ)
- `OMA.S_arxiv_2110_12482.extendCap` [#1067619] ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2110.12482.lean#L11-L15)): Fourier extension from the cap parametrized by `U` on the paraboloid.
- `OMA.S_arxiv_2110_12482.Transversal` [#1067620] ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2110.12482.lean#L20-L23)): Transversality of compact caps: every selection of one normal per cap
is linearly independent. Compactness then gives a uniform positive lower bound
on the volume spanned by the unit normals.
- `OMA.S_arxiv_2110_12482.InConjecturedRange` [#1067621] ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2110.12482.lean#L27-L35)): The exponent region of Conjecture 1.11. Here `1 - 1/p` is the reciprocal
of the Hölder conjugate of `p`, including the cases `p = 1` and `p = ∞`.

The hash-matched local defining context is:

```lean
namespace OMA.S_arxiv_2110_12482

open MeasureTheory
open scoped BigOperators ENNReal

abbrev Point (d : ℕ) := Fin d → ℝ


noncomputable def extendCap {d : ℕ} (U : Set (Point d)) (g : Point d → ℂ)
    (x : Point d × ℝ) : ℂ :=
  ∫ ξ in U, g ξ * Complex.exp
    ((-2 * Real.pi * ((∑ j, x.1 j * ξ j) + x.2 * (∑ j, (ξ j)^2)) : ℝ) *
      Complex.I)


def Transversal {d k : ℕ} (U : Fin k → Set (Point d)) : Prop :=
  ∀ ξ : Fin k → Point d, (∀ i, ξ i ∈ U i) →
    LinearIndependent ℝ
      (fun i : Fin k => (fun j => -2 * ξ i j, 1) : Fin k → Point d × ℝ)


def InConjecturedRange (d k : ℕ) (p q : ℝ≥0∞) : Prop :=
  let dR : ℝ := d
  let kR : ℝ := k
  let invPConj := 1 - (p⁻¹).toReal
  let invQ := (q⁻¹).toReal
  invQ < dR / (2 * (dR + 1)) ∧
    invQ ≤ (dR + kR - 1) / (dR + kR + 1) * invPConj ∧
    invQ ≤ (dR - kR + 1) / (dR + kR + 1) * invPConj +
      (kR - 1) / (dR + kR + 1)
```

**Concrete proof lead (unverified).** Prove a compact-cap transversality estimate giving a uniform lower bound on the normal determinant, then formulate the multilinear restriction estimate with exactly the stated exponent region. The analytic estimate remains unverified. This is a proposed route, with no Lean compilation or proof certificate claimed.

## Attempts and obstacles

The failures endpoint returned no recorded attempts for this problem. This is evidence about the report registry, not evidence that no one has tried the problem.

The open root remains the obstacle described by the proof lead. No reuse proof is proposed or certified, and no external numerical experiment or source comment is being counted as a Lean proof.

### Verification

Checked 2026-12-08. Wiki source/index revision `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (from the indexed declaration URL); the current declaration citation above comes from the cached problem GET. The dossier GET reported no dossier, and the failures GET was read. The complete response has 1 file and 5 declarations.

The local `statements/arxiv-2110.12482.lean` was matched byte-for-byte by Git blob SHA-1 against the nontruncated pinned statement tree at upstream revision `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6` (blob `e98c868e067219e902c68ec8ce64f8cfe10bc9ec`). [Pinned root](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2110.12482.lean). The exact root/leaf proof path `proofs/arxiv-2110.12482.lean` is absent from that revision's complete proof tree; this direct route has no other leaf proof path. No live desk availability or pending-submission status was checked. No claim, submission, or Lean check was performed.

Declaration citations rechecked against wiki index `00f0eea3091f06a08d1e755cf318cd79a1cdbd85` after the index rebuild. Each citation retains the same declaration name, file, kind, signature and status.
