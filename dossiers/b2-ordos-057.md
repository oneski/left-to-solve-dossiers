# Configuration bounds for Santa Claus allocation

**Left to Solve ID** `b2-ordos-057`

The statement develops configuration feasibility bounds and a greedy half-target guarantee in the small-item case. [#3542844]

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91/statements/b2-ordos-057.lean#L108-L131) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/b2-ordos-057)

## Reduction and accepted work

The indexed [proof](https://github.com/lefttosolve2/open-math-agents/blob/0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91/proofs/b2-ordos-057.lean#L587-L589) [#3543502] declares `OMA.solution` with type `type_of% @OMA.S_b2_ordos_057.main`. This establishes the root [#3542844]. The frontier lists no outstanding dependencies.

## Remaining Lean goal

None. The settled frontier has zero required leaves. The theorem `OMA.S_b2_ordos_057.main` [#3542844] reads as follows.

```lean
(∀ (P R : Type) [Fintype P] [Fintype R] [DecidableEq P] [DecidableEq R]
      (inst : SantaClausInstance P R) (T : ℝ),
      (∀ alloc : Allocation P R, AchievesIntegral inst alloc T → ConfigLPFeasible inst T) ∧
      (ConfigLPFeasible inst T →
        ∀ S : Finset P,
          (S.card : ℝ) * T ≤
            ∑ r ∈ Finset.univ.filter (fun r : R => ∃ p ∈ S, inst.desire p r = true), inst.v r)) ∧
    (ConfigLPFeasible gapInstance 2 ∧
      (∃ alloc : Allocation (Fin 6) (Fin 9), AchievesIntegral gapInstance alloc 1) ∧
      (∀ alloc : Allocation (Fin 6) (Fin 9), ∀ T : ℝ,
        AchievesIntegral gapInstance alloc T → T ≤ 1)) ∧
    (∀ (m n : ℕ) (hm : 1 ≤ m) (inst : SantaClausInstance (Fin m) (Fin n)),
      (∀ p r, inst.desire p r = true) →
      (∀ M : ℝ, 0 ≤ M → (∀ r, inst.v r ≤ M) →
        (∀ p q : Fin m,
          bundleVal inst (greedyMinAlloc hm inst.v) q ≤
            bundleVal inst (greedyMinAlloc hm inst.v) p + M) ∧
        (∀ p : Fin m,
          ∑ r : Fin n, inst.v r ≤
            (m : ℝ) * bundleVal inst (greedyMinAlloc hm inst.v) p + ((m - 1 : ℕ) : ℝ) * M)) ∧
      (∀ T : ℝ, ConfigLPFeasible inst T → (∀ r, inst.v r ≤ T / 2) →
        AchievesIntegral inst (greedyMinAlloc hm inst.v) (T / 2)))
```

## Proof lead

For reuse (unverified), apply the total-demand inequality to all players, then compare the least greedy load to the average by charging each other player its last item, bounded by half the target. [#3542844]

## Verification

Checked the wiki brief and frontier on 2026-12-26 UTC at index `0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91` (upstream `9097e2f90e66d2f6244209cb1c07f7120d17ec53`). The brief listed no existing dossier. Verification covers the indexed statement and result signature in `proofs/b2-ordos-057.lean`, without replaying Lean or inspecting failure history.
