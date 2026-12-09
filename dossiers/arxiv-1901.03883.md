# On power bounded operators with holomorphic eigenvectors, II

**Left to Solve ID** `arxiv-1901.03883`

## Summary

A polynomially bounded operator that is intertwined with the unilateral shift by an injective dense map and satisfies the uniform holomorphic evaluation lower bound should be similar to the shift. [#1064429] [Pinned root](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-1901.03883.lean#L45-L53) [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1901.03883)

```lean
∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (T : H →L[ℂ] H) (X : H →L[ℂ] lp (fun _ : ℕ => ℂ) 2), PolyBounded T → Function.Injective X → DenseRange X → ShiftIntertwines T X → (∃ c : ℝ, 0 < c ∧ ∀ l : ℂ, ‖l‖ < 1 → ∃ x : H, ‖x‖ ≤ 1 ∧ c / Real.sqrt (1 - ‖l‖ ^ 2) ≤ ‖∑' n : ℕ, X x n * l ^ n‖) → ∃ Y : H ≃L[ℂ] lp (fun _ : ℕ => ℂ) 2, ShiftIntertwines T Y
```

## Reduction tree

The current frontier points directly to the root declaration.

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/arxiv-1901.03883)

- `arxiv-1901.03883` is indexed open. [#1064429] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-1901.03883.lean#L45-L53)

```lean
∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (T : H →L[ℂ] H) (X : H →L[ℂ] lp (fun _ : ℕ => ℂ) 2), PolyBounded T → Function.Injective X → DenseRange X → ShiftIntertwines T X → (∃ c : ℝ, 0 < c ∧ ∀ l : ℂ, ‖l‖ < 1 → ∃ x : H, ‖x‖ ≤ 1 ∧ c / Real.sqrt (1 - ‖l‖ ^ 2) ≤ ‖∑' n : ℕ, X x n * l ^ n‖) → ∃ Y : H ≃L[ℂ] lp (fun _ : ℕ => ℂ) 2, ShiftIntertwines T Y
```

## Useful lemmas

The linked reduction declarations give the exact interfaces for the proof route.

## Attempts and obstacles

The root and displayed leaf failure histories returned no reports. [Failure history](https://wiki.lefttosolve.com/api/failures?target=arxiv-1901.03883)

### Proof lead

Construct the evaluation vector with coordinates the conjugates of successive powers of the disk point, and prove its squared norm by the geometric-series identity. Transfer the lower bound to the adjoint of X on those vectors. The remaining bridge is the uniform lower bound for the similarity construction on the full Hilbert space. Use the operator theorem in the source paper only after matching its intertwining direction and evaluation normalization. [Source paper](https://arxiv.org/abs/1901.03883) This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba` and upstream main `62f5512761de50b128033827dc9056b2fbf014c1`. The root and displayed frontier proof paths were absent on that main revision: `proofs/arxiv-1901.03883.lean`, `proofs/arxiv-1901.03883.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof or computation was run.
