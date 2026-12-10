# Erdős Problem 19

**Left to Solve ID** `Erdos19.erdos_19`

## Summary

The target formalizes the Erdős–Faber–Lovász coloring claim for the specified clique configuration.

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/19.lean#L195) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos19.erdos_19)

```lean
theorem erdos_19 :
    ∀ (V : Type) (n : ℕ) (C : EFLConfig V n), C.graph.chromaticNumber = n
```

## Reduction tree

The selected route uses linear set families that cover every pair of points. The displayed leaves split structural cases of the larger blocks and reductions involving partial colorings of the residual family.

- `Erdos19.erdos_19.R2` uses `H1 → H2 → type_of% @Erdos19.erdos_19`. [#988822] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.R2.lean#L5424-L5428)
- `Erdos19.erdos_19.R2.H1.R1` uses `H1 → H2 → H3 → OMA.R_Erdos19_erdos_19_R2.H1`. [#988748] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.R2.H1.R1.lean#L40-L48)
- `Erdos19.erdos_19.R2.H2.R1` uses `H1 → H2 → OMA.R_Erdos19_erdos_19_R2.H2`. [#1327337] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.R2.H2.R1.lean#L4051-L4151)
- `Erdos19.erdos_19.R2.H2.R1.H1.R1` uses `H1 → H2 → H3 → OMA.R_Erdos19_erdos_19_R2_H2_R1.H1`. [#1392768] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.R2.H2.R1.H1.R1.lean#L2001-L2101)
- `Erdos19.erdos_19.R2.H2.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos19_erdos_19_R2_H2_R1.H2`. [#1392793] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.R2.H2.R1.H2.R1.lean#L1971-L2108)

## Open hypotheses

- `Erdos19.erdos_19.R2.H2.R1.H1.R1.H1` is open. [#1392765] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.R2.H2.R1.H1.R1.lean#L1967-L1976)
- `Erdos19.erdos_19.R2.H2.R1.H1.R1.H2` is open. [#1392766] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.R2.H2.R1.H1.R1.lean#L1979-L1986)

```lean
∀ (n : ℕ) (L : Finset (Finset (Fin n))), (∀ a ∈ L, 2 ≤ a.card) → (∀ a ∈ L, ∀ b ∈ L, a ≠ b → (a ∩ b).card ≤ 1) → (∀ i j : Fin n, i ≠ j → ∃ e ∈ L, i ∈ e ∧ j ∈ e) → (∃ S ⊆ L, (∀ a ∈ L, 3 ≤ a.card → a ∈ S) ∧ ∀ a ∈ S, n ≤ ((S.erase a).filter fun b => (a ∩ b).Nonempty).card) → (∃ b ∈ L, n ≤ b.card + 6) → ∃ c : L → Fin n, ∀ A B : L, A ≠ B → (A.val ∩ B.val).Nonempty → c A ≠ c B
```
- `Erdos19.erdos_19.R2.H2.R1.H1.R1.H3` is open. [#1392767] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.R2.H2.R1.H1.R1.lean#L1989-L1999)
- `Erdos19.erdos_19.R2.H2.R1.H2.R1.H1` is open. [#1392791] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.R2.H2.R1.H2.R1.lean#L1913-L1946)
- `Erdos19.erdos_19.R2.H2.R1.H2.R1.H2` is open. [#1392792] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.R2.H2.R1.H2.R1.lean#L1951-L1969)

## Useful lemmas

- [Accepted proof of `Erdos19.erdos_19.R2.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos19.erdos_19.R2.H1.R1.H1.lean) establishes `OMA.R_Erdos19_erdos_19_R2_H1_R1.H1`.
- [Accepted proof of `Erdos19.erdos_19.R2.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos19.erdos_19.R2.H1.R1.H2.lean) establishes `OMA.R_Erdos19_erdos_19_R2_H1_R1.H2`.
- [Accepted proof of `Erdos19.erdos_19.R2.H1.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos19.erdos_19.R2.H1.R1.H3.lean) establishes `OMA.R_Erdos19_erdos_19_R2_H1_R1.H3`.

## Attempts and obstacles

Root reports point to the reduced paths and an earlier PR, without settling the exact displayed branches. The current exact path check distinguishes pending work from accepted discharges.

[Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos19.erdos_19)

### Proof lead

For the branch containing a block of size at least n−6, first color the residual family away from that block and formalize an extension step that respects intersecting pairs. The same extension proof does not automatically cover the remaining branches without such a block.

### Verification

Checked on 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36`. Exact proof paths checked on main and in the pending snapshot at 2026-12-10T17:46:21.098Z include `proofs/Erdos19.erdos_19.R2.H2.R1.H1.R1.H1.lean` `proofs/Erdos19.erdos_19.R2.H2.R1.H1.R1.H2.lean` `proofs/Erdos19.erdos_19.R2.H2.R1.H1.R1.H3.lean` `proofs/Erdos19.erdos_19.R2.H2.R1.H2.R1.H1.lean` `proofs/Erdos19.erdos_19.R2.H2.R1.H2.R1.H2.lean` `proofs/Erdos19.erdos_19.lean`. No new Lean proof or computation was run. The exact root, frontier and accepted certificate paths were rechecked on upstream main `cb23ffbe494c2c588e2edae94fef2b6e06cb25e7`.
