# Bases of many weights

**Left to Solve ID** `opg-bases-of-many-weights`

Bound the number of distinct total weights of matroid bases in a finite abelian group. The hypotheses require independent weight fibers and a trivial stabilizer of the set of base weights. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/opg-bases-of-many-weights.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-bases-of-many-weights)

## Reduction and accepted work

The selected route is conditional: its reduction theorems derive the parent from the listed hypotheses; they do not prove those hypotheses. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/opg-bases-of-many-weights.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `opg-bases-of-many-weights.R1.H1` · [Lean declaration 1018640](https://wiki.lefttosolve.com/api/decl/1018640).

```lean
∀ (α G : Type) [Finite α] [AddCommGroup G] [Finite G] (M : Matroid α) (w : α → G), IsAddCyclic G → (∀ g : G, M.Indep (M.E ∩ {a | w a = g})) → AddAction.stabilizer G (baseWeights M w) = ⊥ → ((baseWeights M w).ncard : ℤ) ≥ 1 - (M.eRank.toNat : ℤ) + M.E.ncard
```
- `opg-bases-of-many-weights.R1.H2` · [Lean declaration 1018641](https://wiki.lefttosolve.com/api/decl/1018641).

```lean
∀ (α G : Type) [Finite α] [AddCommGroup G] [Finite G] (M : Matroid α) (w : α → G), ¬ IsAddCyclic G → (∀ g : G, M.Indep (M.E ∩ {a | w a = g})) → AddAction.stabilizer G (baseWeights M w) = ⊥ → ((baseWeights M w).ncard : ℤ) ≥ 1 - (M.eRank.toNat : ℤ) + M.E.ncard
```

## Proof lead

Attempt deletion-contraction induction on the matroid. Relate baseWeights after deletion and contraction to sumsets in G, then use trivial stabilizer to obtain a Kneser-type cardinality bound. The independence of every weight fiber must survive the induction; the cyclic and noncyclic leaves require separate treatment of quotient stabilizers. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/opg-bases-of-many-weights.lean`, `proofs/opg-bases-of-many-weights.R1.H1.lean`, `proofs/opg-bases-of-many-weights.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/opg-bases-of-many-weights)
