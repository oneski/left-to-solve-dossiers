# Normality of Irrational Algebraic Numbers — irrational algebraic normal in some base

**Left to Solve ID** `AlgebraicNormality.irrational_algebraic_normal_in_some_base`

## Summary

Every irrational real algebraic number should have normal digits in some integer base. The route separates squarefree square roots, cubic algebraic integers, and algebraic integers of degree at least four. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/AlgebraicNormality.lean#L66) [Wiki problem](https://wiki.lefttosolve.com/api/problem/AlgebraicNormality.irrational_algebraic_normal_in_some_base)

```lean
theorem irrational_algebraic_normal_in_some_base :
    ∀ x : ℝ, IsIrrationalAlgebraic x → ∃ b : ℕ, 2 ≤ b ∧ IsNormalInBase b x
```

## Reduction tree

- `AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1` derives `AlgebraicNormality.irrational_algebraic_normal_in_some_base` from its inputs. [#830961] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.lean#L94-L116)
- `AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H2.R1` derives `AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H2` from its inputs. [#1303328] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H2.R1.lean#L234-L255)
- `AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H3.R1` derives `AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H3` from its inputs. [#830956] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H3.R1.lean#L46-L50)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/AlgebraicNormality.irrational_algebraic_normal_in_some_base)

- `AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H2.R1.H1` is indexed open. [#1303326] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H2.R1.lean#L218-L222) Read any fractional word of a real square root from one integer square root.

```lean
∀ (d b k : ℕ), 2 ≤ b → ∀ w : Fin k → ℕ, (∀ j, w j < b) → ∃ r < b ^ k, ∀ i : ℕ, (∀ j : Fin k, digitSeq b (Real.sqrt d) (i + j) = w j) ↔ Nat.sqrt (d * (b ^ (i + k)) ^ 2) % b ^ k = r
```
- `AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H2.R1.H2` is indexed open. [#1303327] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H2.R1.lean#L226-L231) At square sample sizes, count equal integer residues in ordered pairs
of starting positions. One limit per length suffices.

```lean
∀ d : ℕ, 2 ≤ d → Squarefree d → ∃ b : ℕ, 2 ≤ b ∧ ∀ k : ℕ, Tendsto (fun s : ℕ => ((((Finset.range (s^2)) ×ˢ (Finset.range (s^2))).filter (fun ij => Nat.sqrt (d * (b ^ (ij.1 + k)) ^ 2) % b ^ k = Nat.sqrt (d * (b ^ (ij.2 + k)) ^ 2) % b ^ k)).card : ℝ) / (s : ℝ)^4) atTop (𝓝 (1 / (b : ℝ) ^ k))
```
- `AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H3.R1.H1` is indexed open. [#830954] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H3.R1.lean#L36-L38) The cubic case: an irrational algebraic integer of minimal-polynomial
degree exactly three over `ℚ` is normal in some integer base.

```lean
∀ x : ℝ, IsIntegral ℤ x → Irrational x → (minpoly ℚ x).natDegree = 3 → ∃ b : ℕ, 2 ≤ b ∧ IsNormalInBase b x
```
- `AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H3.R1.H2` is indexed open. [#830955] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H3.R1.lean#L42-L44) The remaining case: an irrational algebraic integer of minimal-polynomial
degree at least four over `ℚ` is normal in some integer base.

```lean
∀ x : ℝ, IsIntegral ℤ x → Irrational x → 4 ≤ (minpoly ℚ x).natDegree → ∃ b : ℕ, 2 ≤ b ∧ IsNormalInBase b x
```

## Useful lemmas

- Accepted proof for `AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H1`. [#656] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H1.lean#L1070-L1072) `∀ (b : ℕ), 2 ≤ b → ∀ (x : ℝ) (r s : ℚ), r ≠ 0 → IsNormalInBase b x → IsNormalInBase b ((r : ℝ) * x + (s : ℝ))`

## Attempts and obstacles

- 2026-12-09 known barrier. reduction merged on main; open step remains [Failure history](https://wiki.lefttosolve.com/api/failures?target=AlgebraicNormality.irrational_algebraic_normal_in_some_base)

### Proof lead

Start with R1.H2.R1.H1. Prove that for natural N and positive integer q, the floor of q times the real square root of N equals the natural square root of N times q squared, using the two consecutive square inequalities that characterize Nat.sqrt. Then recover the k digits by a base-b Horner encoding and reduction modulo b^k. R1.H2.R1.H2 still needs a collision count asymptotic for the same base at every k. The cubic and degree-at-least-four branches still need separate digit-distribution input. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba` and upstream main `62f5512761de50b128033827dc9056b2fbf014c1`. The root and displayed frontier proof paths were absent on that main revision: `proofs/AlgebraicNormality.irrational_algebraic_normal_in_some_base.lean`, `proofs/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H2.R1.H1.lean`, `proofs/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H2.R1.H2.lean`, `proofs/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H3.R1.H1.lean`, `proofs/AlgebraicNormality.irrational_algebraic_normal_in_some_base.R1.H3.R1.H2.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof or computation was run.
