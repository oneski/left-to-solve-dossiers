# Irrationality of odd zeta values

## Summary

`RiemannZetaValues.irrational_odd` has target `theorem irrational_odd (n : ℕ) (hn : 0 < n) :     ∃ x, Irrational x ∧ riemannZeta (2 * n + 1) = x`. [#1045695]

## Reduction tree

- `R1` takes `R1.H1` [#1045692], `R1.H2` [#1045693], `R1.H3` [#1045694] and derives the root. Its conditional conclusion is `H1 → H2 → H3 → type_of% @RiemannZetaValues.irrational_odd`. [#1045695]
- `R1.H2.R1` takes `R1.H2.R1.H1` [#1045686], `R1.H2.R1.H2` [#1045687] and derives `R1.H2`. Its conditional conclusion is `H1 → H2 → OMA.R_RiemannZetaValues_irrational_odd_R1.H2`. [#1045688]
- `R1.H3.R1` takes `R1.H3.R1.H1` [#1045689], `R1.H3.R1.H2` [#1045690] and derives `R1.H3`. Its conditional conclusion is `H1 → H2 → OMA.R_RiemannZetaValues_irrational_odd_R1.H3`. [#1045691]

## Open hypotheses

- `RiemannZetaValues.irrational_odd.R1.H2.R1.H2` asks for `∀ m : ℕ, ∃ p q : ℤ, 0 < |(q : ℝ) * (∑' n : ℕ, 1 / ((n : ℝ) + 1) ^ 5) - (p : ℝ)| ∧ |(q : ℝ) * (∑' n : ℕ, 1 / ((n : ℝ) + 1) ^ 5) - (p : ℝ)| < 1 / ((m : ℝ) + 1)`. [#1045687]
- `RiemannZetaValues.irrational_odd.R1.H3.R1.H2` asks for `∀ n : ℕ, 3 ≤ n → ∀ ε : ℝ, 0 < ε → ∃ p q : ℤ, 0 < |(q : ℝ) * (∑' k : ℕ, (1 : ℝ) / ((k : ℝ) + 1) ^ (2 * n + 1)) - (p : ℝ)| ∧ |(q : ℝ) * (∑' k : ℕ, (1 : ℝ) / ((k : ℝ) + 1) ^ (2 * n + 1)) - (p : ℝ)| < ε`. [#1045690]

## Useful lemmas

- The accepted discharge of `R1.H1` establishes `∃ x, Irrational x ∧ riemannZeta 3 = x`. [#1045692]
- The accepted discharge of `R1.H2.R1.H1` establishes `(∀ m : ℕ, ∃ p q : ℤ, 0 < |(q : ℝ) * (∑' n : ℕ, 1 / ((n : ℝ) + 1) ^ 5) - (p : ℝ)| ∧ |(q : ℝ) * (∑' n : ℕ, 1 / ((n : ℝ) + 1) ^ 5) - (p : ℝ)| < 1 / ((m : ℝ) + 1)) → (∃ x : ℝ, Irrational x ∧ riemannZeta 5 = x)`. [#1045686] [#287817]
- The accepted discharge of `R1.H3.R1.H1` establishes `(∀ n : ℕ, 1 ≤ n → riemannZeta (2 * (n : ℂ) + 1) = ((∑' k : ℕ, (1 : ℝ) / ((k : ℝ) + 1) ^ (2 * n + 1)) : ℂ)) ∧ (∀ α : ℝ, (∀ ε : ℝ, 0 < ε → ∃ p q : ℤ, 0 < |(q : ℝ) * α - (p : ℝ)| ∧ |(q : ℝ) * α - (p : ℝ)| < ε) → Irrational α)`. [#1045689] [#287818]

## Attempts and obstacles

For the exponent-five leaf, compare any external proof with the exact positive, arbitrarily small integer linear forms in the real series. For the second leaf, a result about some odd exponent does not supply the forms for each n≥3. The R2 denominator-grid route is an alternative and has its own residual work. [#1045687] [#1045690]

The failure history records work on the R2 denominator cutoff and reports an external exponent-five result. The chosen R1 route still has both exact Lean leaves open. [Failure history](https://wiki.lefttosolve.com/api/failures?target=RiemannZetaValues.irrational_odd)

Checked on 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `56085b25e5636d1e261abfb5b10a3f6bf842b463`. The root and listed leaves have no exact accepted proof file at that upstream revision.
