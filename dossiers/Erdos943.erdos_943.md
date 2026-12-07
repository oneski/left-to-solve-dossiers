# Erdős Problem 943

**Left to Solve ID** `Erdos943.erdos_943`

Let $A$ be the set of powerful numbers. Is is true that $1_A\ast 1_A(n)=n^{o(1)}$ for every $n$? [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/943.lean#L36) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos943.erdos_943)

## Reduction and accepted work

The selected conditional route is shown below; its reduction theorems require the remaining inputs, rather than asserting them unconditionally. Accepted-input context: `Erdos943.erdos_943.R1.H1` supplies Prop := ( ∀ k : ℕ, 1 ≤ k → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ((Finset.range (n + 1)).filter fun x => (∀ p : ℕ, p.Prime → p ∣ x → p ^ 2 ∣ x) ∧ (∀ p : ℕ, p.Prime → p ∣ (n - x) → p ^ 2 ∣ (n - x))).card ^ k ≤ n ) → ∃ (o : ℕ → ℝ), o =o[atTop] (1 : ℕ → ℝ) ∧ ∀ᶠ n in atTop, (sumRep Powerful n) ≤ (n : ℝ)^(o n). [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos943.erdos_943.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos943.erdos_943.R1.H2.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/Erdos943.erdos_943.R1.H1.lean).

## Remaining Lean goal

- `Erdos943.erdos_943.R1.H2.R1.H1` · [Lean declaration 923950](https://wiki.lefttosolve.com/api/decl/923950). Uniform subpolynomial growth for the ordinary coprime powerful sum.

```lean
let P (x : ℕ) : Prop := ∀ p : ℕ, p.Prime → p ∣ x → p^2 ∣ x ∀ k : ℕ, 1 ≤ k → ∃ N : ℕ, ∀ n ≥ N, ∀ m ≤ n, ((range (m+1)).filter fun u => u.Coprime (m-u) ∧ P u ∧ P (m-u)).card ^ k ≤ n
```
- `Erdos943.erdos_943.R1.H2.R1.H2` · [Lean declaration 923951](https://wiki.lefttosolve.com/api/decl/923951). Uniform subpolynomial growth for primitive sums with nontrivial squarefree coefficients. The definition of weighted enforces that the scaled summands are coprime.

```lean
let P (x : ℕ) : Prop := ∀ p : ℕ, p.Prime → p ∣ x → p^2 ∣ x let weighted (m a b : ℕ) := (range (m+1)).filter fun u => u.Coprime (m-u) ∧ Squarefree a ∧ Squarefree b ∧ a.Coprime b ∧ ∃ i j : ℕ, u = a*i ∧ m-u = b*j ∧ a.Coprime i ∧ b.Coprime j ∧ P i ∧ P j ∀ k : ℕ, 1 ≤ k → ∃ N : ℕ, ∀ n ≥ N, ∀ m ≤ n, ∀ a b : ℕ, (a ≠ 1 ∨ b ≠ 1) → (weighted m a b).card ^ k ≤ n
```

## Proof lead

Represent powerful coprime summands by square-cube parameters and bound the resulting representation counts. The uniformity over every m<=n and arbitrary exponent k is essential; an average estimate alone does not prove the first leaf. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier. Upstream revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/Erdos943.erdos_943.lean`, `proofs/Erdos943.erdos_943.R1.H2.R1.H1.lean`, `proofs/Erdos943.erdos_943.R1.H2.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean source bodies were not downloaded for this dossier; the linked pinned declarations and indexed signatures supply the goal evidence. No Lean compilation, new numerical experiment, pending-submission audit, or desk-availability check was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos943.erdos_943)
