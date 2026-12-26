# Aggregating matching approximation inequalities

**Left to Solve ID** `e-dyn-matching`

The arithmetic includes summing component inequalities and controlling an approximation bound under changes in counts. [#3520624]

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91/statements/e-dyn-matching.lean#L69-L83) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/e-dyn-matching)

## Reduction and accepted work

The indexed [proof](https://github.com/lefttosolve2/open-math-agents/blob/0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91/proofs/e-dyn-matching.lean#L59-L69) [#3563270] declares `OMA.solution` with type `type_of% @OMA.S_e_dyn_matching.main`. This establishes the root [#3520624]. The frontier lists no outstanding dependencies.

## Remaining Lean goal

None. The settled frontier has zero required leaves. The theorem `OMA.S_e_dyn_matching.main` [#3520624] reads as follows.

```lean
(∀ M : List Edge, (coveredVertices M).length = 2 * M.length) ∧
    (∀ (M M_star : List Edge),
      isDisjointPairs M_star →
      hitsEveryEdge M M_star →
      M_star.length ≤ 2 * M.length) ∧
    (∀ (k : Nat) (cs : List (Nat × Nat)),
      (∀ p ∈ cs, k * p.2 ≤ (k + 1) * p.1) →
      k * sumSnd cs ≤ (k + 1) * sumFst cs) ∧
    (∀ (num den m m_star δ m' m_star' : Nat),
      den * m ≥ num * m_star →
      m' + δ ≥ m →
      m_star' ≤ m_star + δ →
      den * m' + (den + num) * δ ≥ num * m_star')
```

## Proof lead

For reuse (unverified), induct on the component list and distribute the fixed multipliers over both sums. Keep changes as additive inequalities to avoid natural subtraction at zero. [#3520624]

## Verification

Checked the wiki brief and frontier on 2026-12-26 UTC at index `0d90fb4afeb5904c05970d6fd7ed4fbe1d143c91` (upstream `9097e2f90e66d2f6244209cb1c07f7120d17ec53`). The brief listed no existing dossier. Verification covers the indexed statement and result signature in `proofs/e-dyn-matching.lean`, without replaying Lean or inspecting failure history.
