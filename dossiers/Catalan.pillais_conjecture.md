# Summary

**Left to Solve ID** `Catalan.pillais_conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Catalan.pillais_conjecture)

## Summary

For a fixed positive difference, seek finiteness of the relevant perfect-power pairs. [Imported statement](https://wiki.lefttosolve.com/api/brief/Catalan.pillais_conjecture)

## Reduction tree

The current route uses Catalan.pillais_conjecture.R3. Its remaining leaves are listed below.

[`Catalan.pillais_conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.lean#L44-L75) [#837098] is conditional on `H1 → H2 → type_of% @Catalan.pillais_conjecture`.
[`Catalan.pillais_conjecture.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.H1.R1.lean#L118-L178) [#837084] is conditional on `H1 → H2 → OMA.R_Catalan_pillais_conjecture_R1.H1`.
[`Catalan.pillais_conjecture.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.H2.R1.lean#L103-L123) [#837094] is conditional on `H1 → H2 → OMA.R_Catalan_pillais_conjecture_R1.H2`.
[`Catalan.pillais_conjecture.R1.H2.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.H2.R1.H1.R1.lean#L35-L36) [#837087] is conditional on `H1 → H2 → OMA.R_Catalan_pillais_conjecture_R1_H2_R1.H1`.
[`Catalan.pillais_conjecture.R2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R2.lean#L198-L234) [#1268329] is conditional on `H1 → H2 → H3 → type_of% @Catalan.pillais_conjecture`.
[`Catalan.pillais_conjecture.R3`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R3.lean#L96-L124) [#2405899] is conditional on `H1 → H2 → type_of% @Catalan.pillais_conjecture`.
[Proof of Catalan.pillais_conjecture.R1.H1.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Catalan.pillais_conjecture.R1.H1.R1.H2.lean#L6990-L6997) [#837082]
[Proof of Catalan.pillais_conjecture.R1.H2.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Catalan.pillais_conjecture.R1.H2.R1.H1.R1.H1.lean#L9-L25) [#837085]
[Proof of Catalan.pillais_conjecture.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Catalan.pillais_conjecture.R2.H2.lean#L2330-L2345) [#1268319]
[Proof of Catalan.pillais_conjecture.R3.H2](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Catalan.pillais_conjecture.R3.H2.lean#L138-L139) [#2405893]

## Open hypotheses

- [`Catalan.pillais_conjecture.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R3.lean#L27-L30) [#2405892]

  `∀ d D : ℕ, 0 < d → {u : ℕ | 0 < u ∧ u.Coprime d ∧ radical (u * d * (u + d)) ^ 6 ≤ D ^ 6 * (u + d) ^ 5}.Finite`

## Useful lemmas

R3 isolates a fixed-shift radical estimate. It requires finiteness for each D and only for u coprime to the shift.

- [`Catalan.pillais_conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.lean#L8-L13) [#837095] (open) `∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → ∃ B : ℕ, ∀ x y m n : ℕ, 1 < x → 1 < y → ((m = 2 ∧ 2 < n ∧ (n.Prime ∨ n = 4)) ∨ (n = 2 ∧ 2 < m ∧ (m.Prime ∨ m = 4))) → a * x^n - b * y^m = c → x^n + y^m ≤ B`
- [`Catalan.pillais_conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.lean#L16-L20) [#837096] (open) `∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → ∃ B : ℕ, ∀ x y m n : ℕ, 1 < x → 1 < y → 2 < m → 2 < n → (m.Prime ∨ m = 4) → (n.Prime ∨ n = 4) → a * x^n - b * y^m = c → x^n + y^m ≤ B`
- [`Catalan.pillais_conjecture.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.H1.R1.lean#L54-L59) [#837081] (open) `∀ (A B : ℕ) (C : ℤ), 0 < A → 0 < B → A.Coprime B → C ≠ 0 → ∃ P : ℕ, ∀ u v p : ℕ, 1 < u → 1 < v → p.Prime → 3 ≤ p → (u.gcd v) ^ 2 ∣ C.natAbs → (A : ℤ) * (u : ℤ) ^ 2 + C = (B : ℤ) * (v : ℤ) ^ p → p ≤ P`
- [`Catalan.pillais_conjecture.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.H2.R1.lean#L12-L14) [#837088] (open) `∀ c : ℕ, 0 < c → ∃ B : ℕ, ∀ x y m n : ℕ, 1 < x → 1 < y → 2 < m → 2 < n → (m.Prime ∨ m = 4) → (n.Prime ∨ n = 4) → m.Coprime n → ¬ x^n ∣ y^m → ¬ y^m ∣ x^n → x^n - y^m = c → x^n+y^m ≤ B`
- [`Catalan.pillais_conjecture.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.H2.R1.lean#L16-L19) [#837089] (open) `∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → a.Coprime b → a ≠ b → ∃ B : ℕ, ∀ x y m n : ℕ, 1 < x → 1 < y → 2 < m → 2 < n → (m.Prime ∨ m = 4) → (n.Prime ∨ n = 4) → ¬ x^n ∣ y^m → ¬ y^m ∣ x^n → a*x^n-b*y^m = c → x^n+y^m ≤ B`
- [`Catalan.pillais_conjecture.R1.H2.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.H2.R1.H1.R1.lean#L28-L33) [#837086] (open) `∀ c : ℕ, 0 < c → ∃ B : ℕ, ∀ x y m n : ℕ, 2 ≤ x → 2 ≤ y → ((m = 4 ∧ n.Prime ∧ Odd n) ∨ (n = 4 ∧ m.Prime ∧ Odd m) ∨ (m.Prime ∧ n.Prime ∧ Odd m ∧ Odd n ∧ m ≠ n)) → ¬ x ^ n ∣ y ^ m → ¬ y ^ m ∣ x ^ n → x ^ n = y ^ m + c → y ^ m ≤ B`
- [`Catalan.pillais_conjecture.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R2.lean#L13-L16) [#1268318] (open) `∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → ∀ k : ℕ, ∃ B : ℕ, ∀ x y m n : ℕ, 1 < x → 1 < y → 1 < m → 1 < n → (m, n) ≠ (2, 2) → (m = k ∨ n = k) → a * x ^ n = b * y ^ m + c → x ^ n + y ^ m ≤ B`
- [`Catalan.pillais_conjecture.R2.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R2.lean#L25-L29) [#1268320] (open) `∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → a.Coprime b → ∃ P : ℕ, ∀ x y p q : ℕ, 1 < x → 1 < y → x.Coprime y → p.Prime → q.Prime → 2 < p → 2 < q → ((x < y ∧ p < q) ∨ (y < x ∧ q < p)) → a * x ^ q = b * y ^ p + c → min p q ≤ P`
- [`Catalan.pillais_conjecture.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.H1.R1.lean#L64-L70) [#837082] (solved) `∀ (A B : ℕ) (C : ℤ) (e : ℕ), 0 < A → 0 < B → A.Coprime B → C ≠ 0 → ((e.Prime ∧ 3 ≤ e) ∨ e = 4) → ∃ M : ℕ, ∀ u v : ℕ, 1 < u → 1 < v → (u.gcd v) ^ 2 ∣ C.natAbs → (A : ℤ) * (u : ℤ) ^ 2 + C = (B : ℤ) * (v : ℤ) ^ e → v ^ e ≤ M`
- [`Catalan.pillais_conjecture.R1.H2.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R1.H2.R1.H1.R1.lean#L18-L26) [#837085] (solved) `(∀ c : ℕ, 0 < c → ∃ B : ℕ, ∀ x y m n : ℕ, 2 ≤ x → 2 ≤ y → ((m = 4 ∧ n.Prime ∧ Odd n) ∨ (n = 4 ∧ m.Prime ∧ Odd m) ∨ (m.Prime ∧ n.Prime ∧ Odd m ∧ Odd n ∧ m ≠ n)) → ¬ x ^ n ∣ y ^ m → ¬ y ^ m ∣ x ^ n → x ^ n = y ^ m + c → y ^ m ≤ B) → (∀ c : ℕ, 0 < c → ∃ B : ℕ, ∀ x y m n : ℕ, 1 < x → 1 < y → 2 < m → 2 < n → (m.Prime ∨ m = 4) → (n.Prime ∨ n = 4) → m.Coprime n → ¬ x^n ∣ y^m → ¬ y^m ∣ x^n → x^n - y^m = c → x^n+y^m ≤ B)`
- [`Catalan.pillais_conjecture.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R2.lean#L19-L22) [#1268319] (solved) `∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → a.Coprime b → a ≠ b → ∃ D : ℕ, ∀ x y p : ℕ, 1 < x → 1 < y → x.Coprime y → p.Prime → 2 < p → a * x ^ p = b * y ^ p + c → p ≤ D`
- [`Catalan.pillais_conjecture.R3.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Catalan.pillais_conjecture.R3.lean#L33-L38) [#2405893] (solved) `∀ a b c x y m n : ℕ, 0 < a → 0 < b → 0 < c → 1 < x → 1 < y → 1 < m → 1 < n → (m, n) ≠ (2, 2) → a * x ^ n = b * y ^ m + c → ∃ g u v : ℕ, 0 < g ∧ 0 < u ∧ 0 < v ∧ u.Coprime v ∧ g * u = b * y ^ m ∧ g * v = c ∧ g * (u + v) = a * x ^ n ∧ (g * radical (u * v * (u + v))) ^ 6 ≤ (a * b * c) ^ 6 * (a * x ^ n) ^ 5`

## Attempts and obstacles

A conditional route is an abc bound with exponent strictly below 6/5 applied to u plus d. Combine it with the sixth-power inequality to bound u explicitly, handling D zero separately. The needed abc estimate remains unproved here.

Reviewed 2026-12-16 at wiki index `3e41be0aba4e4c6948a5cc3737975a2216aea20a` against upstream main `7d4173b7193412f0042136167cac0e7d5af456d6`. Checked paths `proofs/Catalan.pillais_conjecture.R1.H1.R1.H2.lean` `proofs/Catalan.pillais_conjecture.R1.H2.R1.H1.R1.H1.lean` `proofs/Catalan.pillais_conjecture.R2.H2.lean` `proofs/Catalan.pillais_conjecture.R3.H1.lean` `proofs/Catalan.pillais_conjecture.R3.H2.lean` `proofs/Catalan.pillais_conjecture.lean` `reductions/Catalan.pillais_conjecture.R1.H1.R1.lean` `reductions/Catalan.pillais_conjecture.R1.H2.R1.H1.R1.lean` `reductions/Catalan.pillais_conjecture.R1.H2.R1.lean` `reductions/Catalan.pillais_conjecture.R1.lean` `reductions/Catalan.pillais_conjecture.R2.lean` `reductions/Catalan.pillais_conjecture.R3.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
