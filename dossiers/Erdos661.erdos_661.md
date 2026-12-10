# Erdős Problem 661

**Left to Solve ID** `Erdos661.erdos_661`

## Summary

Are there, for all large $n$, some points $x_1,\ldots,x_n,y_1,\ldots,y_n\in \mathbb{R}^2$ such that the number of distinct distances $d(x_i,y_j)$ is $$o\left(\frac{n}{\sqrt{\log n}}\right)?$$

Formal target `Erdos661.erdos_661`. [Pinned catalog Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/661.lean#L74)

The root is imported by the checked reduction, which identifies the external declaration with `type_of%`. [#1011208] [Pinned Lean reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos661.erdos_661.R1.lean#L114-L132) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos661.erdos_661)

## Reduction tree

- `Erdos661.erdos_661.R1` gives the conditional theorem `OMA.R_Erdos661_erdos_661_R1.main`. [#1011208] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos661.erdos_661.R1.lean#L114-L132)

  - The selected route reduces `Erdos661.erdos_661.R1.H1` further. [#1011204]

  - The accepted solution supplies the input `Erdos661.erdos_661.R1.H2`. [#205726] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos661.erdos_661.R1.H2.lean#L72-L74)

- `Erdos661.erdos_661.R1.H1.R1` gives the conditional theorem `OMA.R_Erdos661_erdos_661_R1_H1_R1.main`. [#1011203] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos661.erdos_661.R1.H1.R1.lean#L29-L34)

  - The accepted solution supplies the input `Erdos661.erdos_661.R1.H1.R1.H1`. [#205723] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos661.erdos_661.R1.H1.R1.H1.lean#L11-L50)

  - Input `Erdos661.erdos_661.R1.H1.R1.H2` stays open on this route. [#1011202]

## Open hypotheses

- `Erdos661.erdos_661.R1.H1.R1.H2` requests `OMA.R_Erdos661_erdos_661_R1_H1_R1.H2`. [#1011202] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos661.erdos_661.R1.H1.R1.lean#L17-L27)

```lean
∀ k : ℕ, 0 < k → ∀ᶠ n : ℕ in atTop, let I := Fin (2 * n) ∃ (G : Matrix (I ⊕ I) (I ⊕ I) ℝ) (D : Finset ℝ), G.PosSemidef ∧ G.rank ≤ 2 ∧ (k * D.card) ^ 2 * (Nat.log 2 n + 1) ≤ n ^ 2 ∧ let q (i j : I ⊕ I) := G i i + G j j - 2 * G i j (∀ i j, i ≠ j → 0 < q i j) ∧ ∀ M : Finset (I × I), Set.InjOn Prod.fst (M : Set (I × I)) → Set.InjOn Prod.snd (M : Set (I × I)) → (∀ e ∈ M, q (.inl e.1) (.inr e.2) ∉ D) → M.card ≤ n
```

## Useful lemmas

- The exact discharge of `Erdos661.erdos_661.R1.H2` fixes one input of the conditional chain. [#205726] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos661.erdos_661.R1.H2.lean#L72-L74)

- The exact discharge of `Erdos661.erdos_661.R1.H1.R1.H1` fixes one input of the conditional chain. [#205723] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos661.erdos_661.R1.H1.R1.H1.lean#L11-L50)

### Proof lead

Unverified. Work first on `Erdos661.erdos_661.R1.H1.R1.H2`. Expand the local definitions in the pinned declaration and isolate an intermediate lemma with the same hypotheses. Check its conclusion against the exact target before using the conditional route above.

## Attempts and obstacles

The indexed failure queries returned no reports for the root or selected leaves.

### Verification

Checked 2026-12-10 against wiki index `c3af89f11f062f6a645ce4b08a52d443f2152a0e` and upstream main `1943f8b44af6c034899e5054659bb24f64c910ad`. The tree comparison included the exact root and selected leaf proof paths. The linked Lean declarations are pinned.
