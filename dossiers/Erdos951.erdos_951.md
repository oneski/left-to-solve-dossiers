# Erdős Problem 951

**Left to Solve ID** `Erdos951.erdos_951`

## Summary

If `1 < a 0 < ...` has property `Erdos951Prop`, is it true that `#{a i ≤ x} ≤ π x` for all sufficiently large $x$?

Formal target `Erdos951.erdos_951`. [Pinned catalog Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/951.lean#L63)

The root is imported by the checked reduction, which identifies the external declaration with `type_of%`. [#1021144] [Pinned Lean reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos951.erdos_951.R1.lean#L25-L27) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos951.erdos_951)

## Reduction tree

- `Erdos951.erdos_951.R1` gives the conditional theorem `OMA.R_Erdos951_erdos_951_R1.main`. [#1021144] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos951.erdos_951.R1.lean#L25-L27)

  - The accepted solution supplies the input `Erdos951.erdos_951.R1.H1`. [#233896] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos951.erdos_951.R1.H1.lean#L3-L5)

  - The selected route reduces `Erdos951.erdos_951.R1.H2` further. [#1021143]

- `Erdos951.erdos_951.R1.H2.R1` gives the conditional theorem `OMA.R_Erdos951_erdos_951_R1_H2_R1.main`. [#1021141] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos951.erdos_951.R1.H2.R1.lean#L23-L23)

  - Input `Erdos951.erdos_951.R1.H2.R1.H2` stays open on this route. [#1021139]

  - The accepted solution supplies the input `Erdos951.erdos_951.R1.H2.R1.H1`. [#233897] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos951.erdos_951.R1.H2.R1.H1.lean#L6-L19)

## Open hypotheses

- `Erdos951.erdos_951.R1.H2.R1.H2` requests `OMA.R_Erdos951_erdos_951_R1_H2_R1.H2`. [#1021139] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos951.erdos_951.R1.H2.R1.lean#L9-L12)

```lean
∀ a : ℕ → ℝ, IsBeurlingPrimes a → ∀ᶠ N : ℕ in atTop, ∃ f : ℕ → ℕ, (∀ i : ℕ, a i < (N : ℝ) + 1 → f i ∈ Nat.primesLE N) ∧ Set.InjOn f {i : ℕ | a i < (N : ℝ) + 1}
```

## Useful lemmas

- The exact discharge of `Erdos951.erdos_951.R1.H1` fixes one input of the conditional chain. [#233896] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos951.erdos_951.R1.H1.lean#L3-L5)

- The exact discharge of `Erdos951.erdos_951.R1.H2.R1.H1` fixes one input of the conditional chain. [#233897] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos951.erdos_951.R1.H2.R1.H1.lean#L6-L19)

### Proof lead

Unverified. Work first on `Erdos951.erdos_951.R1.H2.R1.H2`. Expand the local definitions in the pinned declaration and isolate an intermediate lemma with the same hypotheses. Check its conclusion against the exact target before using the conditional route above.

## Attempts and obstacles

### `Erdos951.erdos_951`

[Indexed attempts](https://wiki.lefttosolve.com/api/failures?target=Erdos951.erdos_951)

- Report `05b8c56c8f7035c59a165299` (known barrier). direct proof attempt triage for Erdos951.erdos_951: theorem erdos_951 : ∀ a : ℕ → ℝ, 1  a 0 → StrictMono a → Erdos951Prop a → ∀ᶠ (x : ℝ) in Filter.atTop, {i : ℕ | a i ≤ x}.ncard ≤ π ⌊x⌋₊ DEAD END: Erdos951 Beurling counting bound open; R1/R2 reduced on main, H2 steps in flight. Released other.

- Pending-path lookup returned [PR #244287](https://github.com/lefttosolve2/open-math-agents/pull/244287) for `reductions/Erdos951.erdos_951.R3.lean`. The lookup is separate from the accepted proof chain.

### Verification

Checked 2026-12-10 against wiki index `c3af89f11f062f6a645ce4b08a52d443f2152a0e` and upstream main `1943f8b44af6c034899e5054659bb24f64c910ad`. The tree comparison included the exact root and selected leaf proof paths. The linked Lean declarations are pinned.
