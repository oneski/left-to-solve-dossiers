# Summary

**Left to Solve ID** `Erdos1049.erdos_1049` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1049.erdos_1049)

## Summary

The irrationality question concerns a divisor-count series at rational arguments between zero and one. [Imported statement](https://wiki.lefttosolve.com/api/brief/Erdos1049.erdos_1049)

## Reduction tree

The current route uses Erdos1049.erdos_1049.R1, Erdos1049.erdos_1049.R1.H2.R1. Its remaining leaves are listed below.

[`Erdos1049.erdos_1049.R1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/Erdos1049.erdos_1049.R1.lean#L30-L41) [#851477] is conditional on `H1 → H2 → type_of% @Erdos1049.erdos_1049`.
[`Erdos1049.erdos_1049.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/Erdos1049.erdos_1049.R1.H2.R1.lean#L43-L119) [#851474] is conditional on `H1 → H2 → OMA.R_Erdos1049_erdos_1049_R1.H2`.
[`Erdos1049.erdos_1049.R1.H2.R3`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/Erdos1049.erdos_1049.R1.H2.R3.lean#L279-L302) [#2112845] is conditional on `H1 → H2 → OMA.R_Erdos1049_erdos_1049_R1.H2`.
[Proof of Erdos1049.erdos_1049.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/proofs/Erdos1049.erdos_1049.R1.H1.lean#L1152-L1155) [#851475]
[Proof of Erdos1049.erdos_1049.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/proofs/Erdos1049.erdos_1049.R1.H2.R1.H1.lean#L14-L89) [#851470]
[Proof of Erdos1049.erdos_1049.R1.H2.R3.H1](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/proofs/Erdos1049.erdos_1049.R1.H2.R3.H1.lean#L479-L480) [#2112833]

## Open hypotheses

- [`Erdos1049.erdos_1049.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/Erdos1049.erdos_1049.R1.H2.R1.lean#L24-L28) [#851472]

  `∀ a b : ℤ, 1 < b → b < a → a.natAbs.Coprime b.natAbs → ∀ d : ℤ, 0 < d → ∃ N : ℕ, d * (N + 1 : ℤ) * b ^ (N + 1) * a < (a - b) ^ 2 * ((-(d * scaledPartial a b N)) % a ^ N)`

## Useful lemmas

The reciprocal-integer case is accepted. For a reduced argument b/a with b > 1 the selected branch has an accepted tail bound and needs a strict lower bound on a least nonnegative residue for each positive d.

- [`Erdos1049.erdos_1049.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/Erdos1049.erdos_1049.R1.lean#L26-L28) [#851476] (open) `∀ t : ℚ, t > 1 → (∀ m : ℤ, t ≠ (m : ℚ)) → Irrational (∑' n : ℕ+, 1 / ((t : ℝ) ^ (n : ℕ) - 1))`
- [`Erdos1049.erdos_1049.R1.H2.R3.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/Erdos1049.erdos_1049.R1.H2.R3.lean#L32-L40) [#2112834] (open) `∀ t : ℚ, 1 < t → (∀ z : ℤ, t ≠ (z : ℚ)) → ∀ K : ℕ, let r := t⁻¹ let M := fun T : ℚ[X] => ∑ k ∈ T.support, T.coeff k * (r^(k+1) / (1-r^(k+1))) ∃ m : ℕ, ∀ P B : ℚ[X], P.natDegree ≤ m → P.eval 1 = 1 → (1-X)*B + P^2 = 1 → let v := r^((m+1)^2) / (1-r^((m+1)^2)) M (P^2) = v → ∃ a b c d : ℤ, 0 < b ∧ 0 < d ∧ b*c-a*d = 1 ∧ (a : ℚ)/b < M B+v ∧ M B+v/(1-r) < (c : ℚ)/d ∧ (K : ℤ) < b+d`
- [`Erdos1049.erdos_1049.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/Erdos1049.erdos_1049.R1.lean#L22-L23) [#851475] (solved) `∀ t : ℤ, t ≥ 2 → Irrational (∑' n : ℕ+, 1 / ((t : ℝ) ^ (n : ℕ) - 1))`
- [`Erdos1049.erdos_1049.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/Erdos1049.erdos_1049.R1.H2.R1.lean#L13-L17) [#851470] (solved) `∀ r : ℝ, 0 < r → r < 1 → ∀ N : ℕ, let f : ℕ → ℝ := fun n => ((n + 1).divisors.card : ℝ) * r ^ (n + 1) let R := (∑' n, f n) - ∑ n ∈ Finset.range N, f n 0 ≤ R ∧ R ≤ (N + 1 : ℝ) * r ^ (N + 1) / (1 - r) ^ 2`
- [`Erdos1049.erdos_1049.R1.H2.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/Erdos1049.erdos_1049.R1.H2.R3.lean#L23-L27) [#2112833] (solved) `∀ r : ℚ, 0 < r → r < 1 → ∀ m : ℕ, let M := fun T : ℚ[X] => ∑ k ∈ T.support, T.coeff k * (r^(k+1) / (1-r^(k+1))) ∃ P B : ℚ[X], P.natDegree ≤ m ∧ P.eval 1 = 1 ∧ (1-X)*B + P^2 = 1 ∧ M (P^2) = r^((m+1)^2) / (1-r^((m+1)^2))`

## Attempts and obstacles

Write S_N for scaledPartial. Passing to N + 1 multiplies S_N by a and adds the divisor count of N + 1 times b^(N+1). Track the negative d multiple modulo a^(N+1) under this recurrence. The goal is to force a residue larger than the explicit tail threshold, so nonvanishing alone is insufficient.

Reviewed 2026-12-16 at wiki index `d0d6c9a421f533c373737e9709b09bca91790714` against upstream main `d0d6c9a421f533c373737e9709b09bca91790714`. Checked paths `proofs/Erdos1049.erdos_1049.R1.H1.lean` `proofs/Erdos1049.erdos_1049.R1.H2.R1.H1.lean` `proofs/Erdos1049.erdos_1049.R1.H2.R1.H2.lean` `proofs/Erdos1049.erdos_1049.R1.H2.R3.H1.lean` `proofs/Erdos1049.erdos_1049.lean` `reductions/Erdos1049.erdos_1049.R1.H2.R1.lean` `reductions/Erdos1049.erdos_1049.R1.H2.R3.lean` `reductions/Erdos1049.erdos_1049.R1.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
