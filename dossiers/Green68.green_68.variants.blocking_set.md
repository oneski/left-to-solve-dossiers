# Ben Green's Open Problem 68 — blocking set

**Left to Solve ID** `Green68.green_68.variants.blocking_set`

## Summary

Rule out projective-plane blocking sets over all sufficiently large prime fields that meet each line in at most 1000 points. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/68.lean#L166) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Green68.green_68.variants.blocking_set)

```lean
theorem green_68.variants.blocking_set :
    ∃ p₀ : ℕ, ∀ (p : ℕ) [Fact p.Prime], p₀ ≤ p →
      ¬ ∃ B : Set (Projectivization (ZMod p) (Fin 3 → ZMod p)),
        ∀ W : Submodule (ZMod p) (Fin 3 → ZMod p), Module.finrank (ZMod p) W = 2 →
          1 ≤ Set.ncard {x ∈ B | x.submodule ≤ W} ∧ Set.ncard {x ∈ B | x.submodule ≤ W} ≤ 1000
```

## Reduction tree

- `Green68.green_68.variants.blocking_set.R1` derives `Green68.green_68.variants.blocking_set` from its inputs. [#962914] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Green68.green_68.variants.blocking_set.R1.lean#L48-L84)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/Green68.green_68.variants.blocking_set)

- `Green68.green_68.variants.blocking_set.R1.H1` is indexed open. [#962911] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Green68.green_68.variants.blocking_set.R1.lean#L13-L23) Approximate a bounded-secant point set by a curve of degree independent of the error.
Rational line components can be removed at a cost of at most 1000 points per component.

```lean
∃ d : ℕ, ∀ ε : ℝ, 0 < ε → ∃ p₀ : ℕ, ∀ (p : ℕ) [Fact p.Prime], p₀ ≤ p → ∀ B : Set (Projectivization (ZMod p) (Fin 3 → ZMod p)), (∀ W : Submodule (ZMod p) (Fin 3 → ZMod p), Module.finrank (ZMod p) W = 2 → Set.ncard {x ∈ B | x.submodule ≤ W} ≤ 1000) → ∃ (F : MvPolynomial (Fin 3) (ZMod p)) (e : ℕ), F ≠ 0 ∧ e ≤ d ∧ F.IsHomogeneous e ∧ (∀ W : Submodule (ZMod p) (Fin 3 → ZMod p), Module.finrank (ZMod p) W = 2 → ∃ x : Projectivization (ZMod p) (Fin 3 → ZMod p), x.submodule ≤ W ∧ MvPolynomial.eval x.rep F ≠ 0) ∧ (Set.ncard {x ∈ B | MvPolynomial.eval x.rep F ≠ 0} : ℝ) ≤ ε * p
```
- `Green68.green_68.variants.blocking_set.R1.H2` is indexed open. [#962912] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Green68.green_68.variants.blocking_set.R1.lean#L27-L38) Uniform skew-line bound from Asgarli, Ghioca and Yip, Theorem 3.1 and its proof.
The line condition excludes rational line components. Use the reduced curve with the same zeros.

```lean
∀ d : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∃ p₀ : ℕ, ∀ (p : ℕ) [Fact p.Prime], p₀ ≤ p → ∀ (F : MvPolynomial (Fin 3) (ZMod p)) (e : ℕ), F ≠ 0 → e ≤ d → F.IsHomogeneous e → (∀ W : Submodule (ZMod p) (Fin 3 → ZMod p), Module.finrank (ZMod p) W = 2 → ∃ x : Projectivization (ZMod p) (Fin 3 → ZMod p), x.submodule ≤ W ∧ MvPolynomial.eval x.rep F ≠ 0) → δ * (p : ℝ) ^ 2 ≤ (Set.ncard {W : Submodule (ZMod p) (Fin 3 → ZMod p) | Module.finrank (ZMod p) W = 2 ∧ ∀ x : Projectivization (ZMod p) (Fin 3 → ZMod p), x.submodule ≤ W → MvPolynomial.eval x.rep F ≠ 0} : ℝ)
```

## Useful lemmas

- Accepted proof for `Green68.green_68.variants.blocking_set.R1.H3`. [#231099] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/Green68.green_68.variants.blocking_set.R1.H3.lean#L6-L40) A point is in a pencil of p+1 lines. A union of pencils covers at most their total size.

## Attempts and obstacles

The root and displayed leaf failure histories returned no reports. [Failure history](https://wiki.lefttosolve.com/api/failures?target=Green68.green_68.variants.blocking_set)

### Proof lead

For H1, seek a bounded-degree homogeneous polynomial capturing all but εp points of the set while avoiding any full rational line component. Establish the interpolation or incidence estimate that gives degree independent of ε. For H2, count rational lines whose restriction of F has no rational projective zero. Separate tangent and singular directions, and seek a uniform positive fraction in the remaining family under the no-whole-line premise. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba` and upstream main `62f5512761de50b128033827dc9056b2fbf014c1`. The root and displayed frontier proof paths were absent on that main revision: `proofs/Green68.green_68.variants.blocking_set.lean`, `proofs/Green68.green_68.variants.blocking_set.R1.H1.lean`, `proofs/Green68.green_68.variants.blocking_set.R1.H2.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof was checked.
