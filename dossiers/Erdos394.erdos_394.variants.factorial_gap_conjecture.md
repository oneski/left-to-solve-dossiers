# Erdős Problem 394 — factorial gap conjecture

**Left to Solve ID** `Erdos394.erdos_394.variants.factorial_gap_conjecture`

The factorial-gap conjecture asks for arbitrarily large factorials with prescribed first divisibility occurrences in products of consecutive integers, simultaneously for all shorter lengths. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/394.lean#L122) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos394.erdos_394.variants.factorial_gap_conjecture)

## Reduction and accepted work

The selected route is conditional: its main declarations combine the hypotheses below with the accepted inputs described here. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos394.erdos_394.variants.factorial_gap_conjecture.R1.lean)

Accepted inputs (conclusions from the indexed proof declarations):

- [Erdos394.erdos_394.variants.factorial_gap_conjecture.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos394.erdos_394.variants.factorial_gap_conjecture.R1.H1.lean) discharges `(∀ N : ℕ, ∃ n ≥ N, ∀ k : ℕ, 2 ≤ k → k < n → ∃ m : ℕ, 0 < m ∧ (n ! ∣ ∏ i ∈ Finset.range k, (m + i)) ∧ ∀ u : ℕ, 0 < u → u ≤ m + 1 → ¬ (n ! ∣ ∏ i ∈ Finset.range (k - 1), (u + i))) → Set.Infinite { n : ℕ | ∀ k, 2 ≤ k → k < n → Erdos394.t k (n !) < Erdos394.t (k - 1) (n !) - 1 }`. This supplies that input only, not the remaining open goal.

## Remaining Lean goal

- `Erdos394.erdos_394.variants.factorial_gap_conjecture.R1.H2` · [Pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos394.erdos_394.variants.factorial_gap_conjecture.R1.lean#L30-L33) · [Lean declaration 901240](https://wiki.lefttosolve.com/api/decl/901240).

```lean
∀ N : ℕ, ∃ n ≥ N, ∀ k : ℕ, 2 ≤ k → k < n → ∃ m : ℕ, 0 < m ∧ (n ! ∣ ∏ i ∈ Finset.range k, (m + i)) ∧ ∀ u : ℕ, 0 < u → u ≤ m + 1 → ¬ (n ! ∣ ∏ i ∈ Finset.range (k - 1), (u + i))
```

## Proof lead

Express divisibility of consecutive products by n! in terms of p-adic valuations for every p≤n. Seek arbitrarily large n where each k has a first admissible product separated from all shorter products up to m+1; separate existence of m from the global minimality condition. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos394.erdos_394.variants.factorial_gap_conjecture.lean`, `proofs/Erdos394.erdos_394.variants.factorial_gap_conjecture.R1.H2.lean`. Source checks used the cached wiki problem records (including pinned declaration signatures and accepted `OMA.solution` conclusions) and the complete upstream proof-path tree; full Lean source bodies were not downloaded or compiled. No reuse proof is proposed or checked with `oma.sh check`. No new computation was run or Lean-checked. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos394.erdos_394.variants.factorial_gap_conjecture)
