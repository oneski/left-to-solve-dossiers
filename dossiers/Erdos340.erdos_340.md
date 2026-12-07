# Erdős Problem 340

**Left to Solve ID** `Erdos340.erdos_340`

Let $A = \{1, 2, 4, 8, 13, 21, 31, 45, 66, 81, 97, \ldots\}$ be the greedy Sidon sequence:
we begin with $1$ and iteratively include the next smallest integer that preserves the
Sidon property (i.e. there are no non-trivial solutions to $a + b = c + d$). What is the
order of growth of $A$? Is it true that $|A \cap \{1, \ldots, N\}| \gg N^{1/2 - \varepsilon}$
for all $\varepsilon > 0$ and large $N$?

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/340.lean#L80) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos340.erdos_340)

## Reduction and accepted work

The batch frontier selects the following reduction route (each reduction is conditional on its hypotheses):

- [`Erdos340.erdos_340.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos340.erdos_340.R1.lean): `H1 → H2 → type_of% @Erdos340.erdos_340`.
- [`Erdos340.erdos_340.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos340.erdos_340.R1.H2.R1.lean): `H1 → H2 → OMA.R_Erdos340_erdos_340_R1.H2`.

Accepted sibling proof files on this route:

- [`Erdos340.erdos_340.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos340.erdos_340.R1.H1.lean) discharges this sibling obligation: `Prop := (∀ j : ℕ, ∃ C N₀ : ℕ, 1 ≤ C ∧ ∀ n ≥ N₀, n ^ j ≤ C * (Set.range Finset.greedySidon ∩ Set.Icc 1 n).ncard ^ (2 * j + 2)) → ∀ (ε : ℝ) (_ : ε > 0), (fun n : ℕ ↦ √n / n ^ ε) =O[atTop] fun n : ℕ ↦ ((Set.range Finset.greedySidon ∩ Set.Icc 1 n).ncard : ℝ)`.
- [`Erdos340.erdos_340.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos340.erdos_340.R1.H2.R1.H1.lean) discharges this sibling obligation: `Prop := ∀ N : ℕ, let m := (Set.range greedySidon ∩ Set.Icc 1 N).ncard 6*N ≤ m^3 + 5*m`.

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/900072)

Open leaf: [`Erdos340.erdos_340.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos340.erdos_340.R1.H2.R1.lean#L22-L29), declaration `OMA.R_Erdos340_erdos_340_R1_H2_R1.H2`. Its exact assumptions and conclusion are:

```lean
∀ j : ℕ, 3 ≤ j → ∃ N₀ : ℕ, ∀ N ≥ N₀, let T := Set.range greedySidon ∩ Set.Icc 1 N let A := ((Set.finite_Icc 1 N).subset (show T ⊆ Set.Icc 1 N from Set.inter_subset_right)).toFinset let B := (A ×ˢ A ×ˢ A).filter (fun t => t.1<t.2.1 ∧ t.2.1≤t.2.2) let values := fun x : ℕ => (B.filter (fun t => t.2.1+t.2.2-t.1=x)).card ∃ h : ℕ, A.card^(j-1) ≤ h^j ∧ N^j ≤ A.card * (((Icc 1 (2*N)).filter (fun x => h ≤ values x)).card)^j
```

The batch reports no ready reuse proof for this leaf. No adapted `OMA.solution` was downloaded or checked, and no namespace or sibling-goal equivalence is asserted.

## Proof lead

Prove a lower bound for the large-value level set of the triple representation function associated with greedySidon. Use a moment estimate to choose h satisfying both powered inequalities; the required distribution estimate is unverified. This is a proposed route; no new computation or Lean check was performed for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z). The wiki dossier endpoint returned no dossier, and the shared local destination was absent before writing. Upstream `main` proof-tree snapshot: `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`. Exact paths checked: `proofs/Erdos340.erdos_340.lean`, `proofs/Erdos340.erdos_340.R1.H2.R1.H2.lean`. All were absent in that snapshot. The problem record and batch frontier supply the declaration evidence; full Lean sources were not compiled. Pending submissions and live desk availability were not checked. No claim or submission was made.
