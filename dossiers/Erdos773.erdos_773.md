## Summary

**Erdős Problem 773** · `Erdos773.erdos_773`

For every ε>0, the target is a Sidon subset of the first N positive squares of size at least N^(1−ε) for every sufficiently large N.

```lean
theorem erdos_773 :
    ∀ ε > (0 : ℝ), ∀ᶠ N : ℕ in atTop,
      (N : ℝ) ^ (1 - ε) ≤
        (Finset.maxSidonSubsetCard
          (Finset.image (fun n : ℕ => n ^ 2) (Finset.Icc 1 N)) : ℝ)
```

[#952802]

## Reduction tree

`OMA.R_Erdos773_erdos_773_R1.main` [#952802]

```lean
H1 → H2 → type_of% @Erdos773.erdos_773
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/f6f4d4031c243f9287e43f5c7a2b182e536bdac2/reductions/Erdos773.erdos_773.R1.lean#L45-L114)

`OMA.R_Erdos773_erdos_773_R1_H2_R1.main` [#952791]

```lean
H1 → H2 → OMA.R_Erdos773_erdos_773_R1.H2
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/f6f4d4031c243f9287e43f5c7a2b182e536bdac2/reductions/Erdos773.erdos_773.R1.H2.R1.lean#L41-L42)

The index marks `OMA.R_Erdos773_erdos_773_R1.H1` as discharged. [#952800] [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/351aabc78a00ee22b1e38656c33133f13c79d591/proofs/Erdos773.erdos_773.R1.H1.lean)

The index marks `OMA.R_Erdos773_erdos_773_R1_H2_R1.H1` as discharged. [#952789] [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/351aabc78a00ee22b1e38656c33133f13c79d591/proofs/Erdos773.erdos_773.R1.H2.R1.H1.lean)

## Open hypotheses

### `Erdos773.erdos_773.R1.H2.R1.H2`

`OMA.R_Erdos773_erdos_773_R1_H2_R1.H2` [#952790]

```lean
Prop := ∀ m : ℕ, 2 ≤ m → ∃ K : ℕ, ∀ k : ℕ, K ≤ k → ∃ A : Finset ℕ, A ⊆ Finset.Icc 1 (2 ^ k) ∧ (2 ^ k) ^ (m - 1) ≤ A.card ^ m ∧ ∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, ∀ d ∈ A, a ^ 2 + b ^ 2 = c ^ 2 + d ^ 2 → (a = c ∧ b = d) ∨ (a = d ∧ b = c)
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/f6f4d4031c243f9287e43f5c7a2b182e536bdac2/reductions/Erdos773.erdos_773.R1.H2.R1.lean#L34-L39)

## Useful lemmas

The selected reduction signatures and the discharged inputs above give the interfaces used by this route.

## Attempts and obstacles

The root and current leaf failure endpoints returned no reports.

Earlier oneski / T3 Code proof lead, still unverified. Construct large Sidon sets for the map a↦a² inside [1,2^k], with cardinality at least 2^(k*(m-1)/m). The first bridge is equivalence between distinct unordered pairs and the displayed disjunction; ordinary Sidon sets for a+b are insufficient. This is a proposed, unverified route unless an obstruction is explicitly identified above; no computation or Lean proof was performed for this dossier.

The upstream pending view lists PR #196755 by `zaileron` for `proofs/Erdos773.erdos_773.R1.H2.R1.H1.lean`.

Verified 2026-12-10 against wiki index `f6f4d4031c243f9287e43f5c7a2b182e536bdac2` and upstream `351aabc78a00ee22b1e38656c33133f13c79d591`. The exact paths checked include `proofs/Erdos773.erdos_773.lean` and `proofs/Erdos773.erdos_773.R1.H2.R1.H2.lean`. Reviewed the prior public dossier attributed to oneski / T3 Code. The evidence is the hash-pinned Lean declarations and upstream file inventory.
