# arxiv-2501.12623

**Left to Solve ID** `arxiv-2501.12623`

[Lean source](https://github.com/lefttosolve2/open-math-agents/blob/e5c6d8d47d8de7949bd15a461b2c735d4046d485/statements/arxiv-2501.12623.lean#L18-L27) [#1070391] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2501.12623)

```lean
∀ (F : Type u) [Field F] [Fintype F] (n r d : ℕ), 0 < n → 0 < r → 0 < d → ∀ equations : Fin r → MvPolynomial (Fin n) F, (∀ j, (equations j).totalDegree ≤ d) → ∃ P Q : Polynomial ℚ, P.coeff 0 = 1 ∧ Q.coeff 0 = 1 ∧ IsCoprime P Q ∧ P.natDegree + Q.natDegree ≤ 3 ^ r * (n + r - 1).choose (r - 1) * (2 * d + 1) ^ n ∧ (P.derivative : PowerSeries ℚ) * (Q : PowerSeries ℚ) - (P : PowerSeries ℚ) * (Q.derivative : PowerSeries ℚ) = (P : PowerSeries ℚ) * (Q : PowerSeries ℚ) * pointCountSeries equations
```

## Reduction and accepted work

- [`arxiv-2501.12623.R1`](https://github.com/lefttosolve2/open-math-agents/blob/e5c6d8d47d8de7949bd15a461b2c735d4046d485/reductions/arxiv-2501.12623.R1.lean#L150-L181) [#2266787] derives `arxiv-2501.12623` from `H1`, `H2`.
  - [Accepted proof of `arxiv-2501.12623.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/e5c6d8d47d8de7949bd15a461b2c735d4046d485/proofs/arxiv-2501.12623.R1.H1.lean#L193-L354) [#2313326] supplies [#2266779]

    ```lean
    ∀ (F : Type) [Field F] [Fintype F] (r d : ℕ), 0 < r → 0 < d → ∀ equations : Fin r → Polynomial F, (∀ j, (equations j).natDegree ≤ d) → ∃ P Q : Polynomial ℚ, P.coeff 0 = 1 ∧ Q.coeff 0 = 1 ∧ IsCoprime P Q ∧ P.natDegree + Q.natDegree ≤ d ∧ (P.derivative : PowerSeries ℚ) * (Q : PowerSeries ℚ) - (P : PowerSeries ℚ) * (Q.derivative : PowerSeries ℚ) = (P : PowerSeries ℚ) * (Q : PowerSeries ℚ) * PowerSeries.mk fun m : ℕ => (Nat.card {x : AlgebraicClosure F // x ^ (Fintype.card F ^ (m + 1)) = x ∧ ∀ j : Fin r, Polynomial.eval₂ (algebraMap F (AlgebraicClosure F)) x (equations j) = 0} : ℚ)
    ```
- [`arxiv-2501.12623.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/e5c6d8d47d8de7949bd15a461b2c735d4046d485/reductions/arxiv-2501.12623.R1.H2.R2.lean#L727-L738) [#4223688] derives `arxiv-2501.12623.R1.H2` from `H1`, `H2`.
  - [Accepted proof of `arxiv-2501.12623.R1.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/e5c6d8d47d8de7949bd15a461b2c735d4046d485/proofs/arxiv-2501.12623.R1.H2.R2.H1.lean#L9061-L9083) [#4391693] supplies [#4223675]

    ```lean
    ∀ (F : Type) [Field F] [Fintype F] (n : ℕ) (p : MvPolynomial (Fin n) F), ∃ A B : Multiset (AlgebraicClosure ℚ), 0 ∉ A ∧ 0 ∉ B ∧ ∀ m : ℕ, let R := (Polynomial.X ^ (Fintype.card F ^ (m+1)) - Polynomial.X : Polynomial F) let N : ℚ := ∑ x : Fin n → ↥(R.rootSet (AlgebraicClosure F)), if MvPolynomial.eval₂ (algebraMap F (AlgebraicClosure F)) (fun i => (x i).val) p ≠ 0 then 1 else 0 algebraMap ℚ (AlgebraicClosure ℚ) N = (A.map (fun a => a ^ (m+1))).sum - (B.map (fun b => b ^ (m+1))).sum
    ```

## Remaining Lean goal

[`arxiv-2501.12623.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e5c6d8d47d8de7949bd15a461b2c735d4046d485/reductions/arxiv-2501.12623.R1.H2.R2.lean#L537-L555) [#4223676]

```lean
∀ (F : Type) [Field F] [Fintype F] (n r d : ℕ), 0 < d → ∀ f : Fin r → MvPolynomial (Fin n) F, (∀ j, (f j).totalDegree ≤ d) → ∀ (I : Finset (Fin n)) (J : Finset (Fin r)), J.Nonempty → ∀ V : ℕ, (∀ t : ℕ, (∑ k ∈ Finset.range (t+1), (k + J.card - 1).choose (J.card - 1) * (d*k + I.card).choose I.card) ≤ V * (t + (I.card + J.card)).choose (I.card + J.card)) → ∀ A B : Multiset (AlgebraicClosure ℚ), 0 ∉ A → 0 ∉ B → Disjoint A B → (∀ m : ℕ, let R := (Polynomial.X ^ (Fintype.card F ^ (m+1)) - Polynomial.X : Polynomial F) let S : ℚ := ∑ x : Fin n → ↥(R.rootSet (AlgebraicClosure F)), if (Finset.univ.filter fun i => (x i).val ≠ 0) = I then ∏ j ∈ J, ((if MvPolynomial.eval₂ (algebraMap F (AlgebraicClosure F)) (fun i => (x i).val) (f j) = 0 then (Fintype.card F : ℚ) ^ (m+1) else 0) - 1) else 0 algebraMap ℚ (AlgebraicClosure ℚ) S = (A.map (fun a => a ^ (m+1))).sum - (B.map (fun b => b ^ (m+1))).sum) → A.card + B.card ≤ 2 ^ (I.card + J.card) * V
```

## Proof lead

Write the signed power sums as a logarithmic derivative of the ratio of two products of linear factors. Cancel common entries first and compare multiplicities using all positive powers. To obtain the displayed bound, control the combined degrees through the index subsets before expanding the products. [#4223676]

## Verification

Reviewed 2026-12-31 at wiki index `e5c6d8d47d8de7949bd15a461b2c735d4046d485` against the [brief](https://wiki.lefttosolve.com/api/brief/arxiv-2501.12623) and [frontier](https://wiki.lefttosolve.com/api/frontier/arxiv-2501.12623). Source references use indexed Lean declarations and file records. The proposed argument is unverified. No Lean replay, upstream main, desk or pending submission check.
