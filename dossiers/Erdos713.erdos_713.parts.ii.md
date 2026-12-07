# Erdős Problem 713 — ii

**Left to Solve ID** `Erdos713.erdos_713.parts.ii`

Must $\alpha$ be rational?

The same nondegeneracy condition on $G$ is used as in part (i). Rationality means that the real
number $\alpha$ lies in the image of the canonical embedding $\mathbb{Q}\to\mathbb{R}$.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/Erdos713.erdos_713.parts.ii.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos713.erdos_713.parts.ii).

## Reduction and accepted work

- [Erdos713.erdos_713.parts.ii.R2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos713.erdos_713.parts.ii.R2.lean) reduces its target to its named hypotheses: `H1 → H2 → type_of% @Erdos713.erdos_713.parts.ii`.
- Accepted sibling [Erdos713.erdos_713.parts.ii.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos713.erdos_713.parts.ii.R2.H1.lean) discharges that branch; its full target is recorded in the linked proof. It does not prove the remaining leaf.

## Remaining Lean goal

`Erdos713.erdos_713.parts.ii.R2.H2` — [pinned declaration source](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos713.erdos_713.parts.ii.R2.lean) · [declaration record](https://wiki.lefttosolve.com/api/decl/917440).

```lean
∀ (r : ℕ) (F : SimpleGraph (Fin r)), F.IsBipartite → (∀ v, 2 ≤ F.degree v) → ∀ α : ℝ, α ∈ Set.Ioo 1 2 → (fun n : ℕ => (extremalNumber n F : ℝ)) =O[atTop] (fun n : ℕ => (n : ℝ) ^ α) → ¬ (fun n : ℕ => (extremalNumber n F : ℝ)) =o[atTop] (fun n : ℕ => (n : ℝ) ^ α) → (∀ (s : ℕ) (J : SimpleGraph (Fin s)), J ⊑ F → s + J.edgeFinset.card < r + F.edgeFinset.card → (fun n : ℕ => (extremalNumber n J : ℝ)) =o[atTop] (fun n : ℕ => (n : ℝ) ^ α)) → (∀ (s : ℕ) (J : SimpleGraph (Fin s)), J ⊑ F → 2 ≤ J.edgeFinset.card → (2 : ℝ) - ((s - 2 : ℕ) : ℝ) / ((J.edgeFinset.card - 1 : ℕ) : ℝ) < α) → α ∈ Set.range ((↑) : ℚ → ℝ)
```

The frontier reports no ready reuse proof for this leaf. No `OMA.solution` candidate was downloaded or checked, and no `oma.sh check` was run.

## Proof lead

Isolate the minimal-subgraph hypothesis and show that the extremal exponent equals a rational density parameter of a subgraph. The strict inequality involving (s-2)/(e(J)-1) needs attention to natural subtraction and the exclusion e(J)<2; no rationality theorem is assumed available. This is a proposed, unverified route unless an obstruction is explicitly identified above; no computation or Lean proof was performed for this dossier.

## Verification

Checked 2026-12-07. Wiki index commit `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z). Read the wiki problem and dossier endpoints; the latter reported no dossier. The supplied upstream proof-tree snapshot at main revision `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95` contains none of these exact proof paths: `proofs/Erdos713.erdos_713.parts.ii.lean`, `proofs/Erdos713.erdos_713.parts.ii.R2.H2.lean`. This is a path-presence check, not a fresh checkout or proof compilation.

The leaf statement and route come from the supplied batch frontier; pinned links identify their full sources. The problem response may paginate files/declarations, so no exhaustive claim about all alternative reductions is made. Pending submissions and desk availability were not checked.
