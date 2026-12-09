# Busy Beaver — BB 5

**Left to Solve ID** `BusyBeaver.BB_5`

## Summary

The value of the Busy Beaver function for 5 states is 47176870.

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/BusyBeaver.lean#L94) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/BusyBeaver.BB_5)

```lean
theorem BB_5 : BB 5 = 47176870
```

## Reduction tree

- `BusyBeaver.BB_5.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/BusyBeaver.BB_5.R1.lean#L610-L673) [#837634] `BusyBeaver.BB_5` from `H1`, `H2`.
  - `BusyBeaver.BB_5.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/BusyBeaver.BB_5.R1.H1.R1.lean#L242-L299) [#837600] `BusyBeaver.BB_5.R1.H1` from `H1`, `H2`, `H3`, `H4`.
    - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/BusyBeaver.BB_5.R1.H1.R1.H2.lean#L7-L29) [#1305223] supplies `BusyBeaver.BB_5.R1.H1.R1.H2`.
  - `BusyBeaver.BB_5.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/BusyBeaver.BB_5.R1.H2.R1.lean#L145-L196) [#837611] `BusyBeaver.BB_5.R1.H2` from `H1`, `H2`, `H3`, `H4`.

## Open hypotheses

- `BusyBeaver.BB_5.R1.H1.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/BusyBeaver.BB_5.R1.H1.R1.lean#L212-L217) [#837596]

```lean
∀ (M : Machine (Fin 2) (Fin 5)),
    M 0 0 = some (some 1, Stmt.write 0 Dir.right) →
    (M 1 0 = some (some 0, Stmt.write 1 Dir.right) ∨
     M 1 0 = some (some 0, Stmt.write 1 Dir.left)) →
    M.IsHalting → ∀ k : ℕ, M.haltingNumber = k → k ≤ 47176870
```

- `BusyBeaver.BB_5.R1.H1.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/BusyBeaver.BB_5.R1.H1.R1.lean#L227-L232) [#837598]

```lean
∀ (M : Machine (Fin 2) (Fin 5)),
    M 0 0 = some (some 1, Stmt.write 0 Dir.right) →
    (M 1 0 = some (some 2, Stmt.write 0 Dir.right) ∨
     M 1 0 = some (some 2, Stmt.write 1 Dir.right)) →
    M.IsHalting → ∀ k : ℕ, M.haltingNumber = k → k ≤ 47176870
```

- `BusyBeaver.BB_5.R1.H1.R1.H4` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/BusyBeaver.BB_5.R1.H1.R1.lean#L235-L240) [#837599]

```lean
∀ (M : Machine (Fin 2) (Fin 5)),
    M 0 0 = some (some 1, Stmt.write 0 Dir.right) →
    (M 1 0 = some (some 2, Stmt.write 0 Dir.left) ∨
     M 1 0 = some (some 2, Stmt.write 1 Dir.left)) →
    M.IsHalting → ∀ k : ℕ, M.haltingNumber = k → k ≤ 47176870
```

- `BusyBeaver.BB_5.R1.H2.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/BusyBeaver.BB_5.R1.H2.R1.lean#L115-L119) [#837607]

```lean
∀ (M : Machine (Fin 2) (Fin 5)),
    M 0 0 = some (some 1, Stmt.write 1 Dir.right) →
    (∃ b d, M 1 0 = some (some 0, Stmt.write b d)) →
    M.IsHalting → ∀ k : ℕ, M.haltingNumber = k → k ≤ 47176870
```

- `BusyBeaver.BB_5.R1.H2.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/BusyBeaver.BB_5.R1.H2.R1.lean#L122-L127) [#837608]

```lean
∀ (M : Machine (Fin 2) (Fin 5)),
    M 0 0 = some (some 1, Stmt.write 1 Dir.right) →
    (M 1 0 = some (some 1, Stmt.write 0 Dir.left) ∨
     M 1 0 = some (some 1, Stmt.write 1 Dir.left)) →
    M.IsHalting → ∀ k : ℕ, M.haltingNumber = k → k ≤ 47176870
```

- `BusyBeaver.BB_5.R1.H2.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/BusyBeaver.BB_5.R1.H2.R1.lean#L130-L135) [#837609]

```lean
∀ (M : Machine (Fin 2) (Fin 5)),
    M 0 0 = some (some 1, Stmt.write 1 Dir.right) →
    (M 1 0 = some (some 2, Stmt.write 0 Dir.right) ∨
     M 1 0 = some (some 2, Stmt.write 1 Dir.right)) →
    M.IsHalting → ∀ k : ℕ, M.haltingNumber = k → k ≤ 47176870
```

- `BusyBeaver.BB_5.R1.H2.R1.H4` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/BusyBeaver.BB_5.R1.H2.R1.lean#L138-L143) [#837610]

```lean
∀ (M : Machine (Fin 2) (Fin 5)),
    M 0 0 = some (some 1, Stmt.write 1 Dir.right) →
    (M 1 0 = some (some 2, Stmt.write 0 Dir.left) ∨
     M 1 0 = some (some 2, Stmt.write 1 Dir.left)) →
    M.IsHalting → ∀ k : ℕ, M.haltingNumber = k → k ≤ 47176870
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`BusyBeaver.BB_5.R1.H2.R1.H1`. Build a checker for the branch with the first transition writing 1 and going right, and the next transition returning to state 0. For this leaf the checker must cover both symbols and both directions at that transition and connect its step count to haltingNumber.

### Source checks

Verified 2026-12-09 against wiki index `9681a5ebe2166ef749bd06d97a618c3c0bc37ab1` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/adc09a23e6642f3916e3e81aecd289b2463d0dcc/proofs), revision `adc09a23e6642f3916e3e81aecd289b2463d0dcc`. Exact proof paths checked: `proofs/BusyBeaver.BB_5.R1.H1.R1.H1.lean`, `proofs/BusyBeaver.BB_5.R1.H1.R1.H3.lean`, `proofs/BusyBeaver.BB_5.R1.H1.R1.H4.lean`, `proofs/BusyBeaver.BB_5.R1.H2.R1.H1.lean`, `proofs/BusyBeaver.BB_5.R1.H2.R1.H2.lean`, `proofs/BusyBeaver.BB_5.R1.H2.R1.H3.lean`, `proofs/BusyBeaver.BB_5.R1.H2.R1.H4.lean`, `proofs/BusyBeaver.BB_5.lean`.
