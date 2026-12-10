# Erdős Problem 1201

**Left to Solve ID** `Erdos1201.erdos_1201`

## Summary

Prove the density assertion of Erdős Problem 1201. The selected leaf retains the difficult parameter range 0<epsilon<1/2 and asks for a choice of k giving lower density arbitrarily close to one.

Formal target `Erdos1201.erdos_1201`. [Pinned catalog Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1201.lean#L47)

The root is imported by the checked reduction, which identifies the external declaration with `type_of%`. [#975464] [Pinned Lean reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos1201.erdos_1201.R1.lean#L22-L26) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1201.erdos_1201)

## Reduction tree

- `Erdos1201.erdos_1201.R1` gives the conditional theorem `OMA.R_Erdos1201_erdos_1201_R1.main`. [#975464] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos1201.erdos_1201.R1.lean#L22-L26)

  - The accepted solution supplies the input `Erdos1201.erdos_1201.R1.H1`. [#136589] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos1201.erdos_1201.R1.H1.lean#L731-L731)

  - Input `Erdos1201.erdos_1201.R1.H2` stays open on this route. [#975463]

## Open hypotheses

- `Erdos1201.erdos_1201.R1.H2` requests `OMA.R_Erdos1201_erdos_1201_R1.H2`. [#975463] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos1201.erdos_1201.R1.lean#L16-L20)

```lean
∀ ε : ℝ, 0 < ε → ε < 1 / 2 → ∀ η > 0, ∃ k : ℕ, atTop.liminf (fun x : ℕ ↦ (((count (· ∈ Erdos1201Set ε k) x : ℝ) / (x : ℝ)) : EReal)) ≥ (1 - η : EReal)
```

## Useful lemmas

- The exact discharge of `Erdos1201.erdos_1201.R1.H1` fixes one input of the conditional chain. [#136589] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos1201.erdos_1201.R1.H1.lean#L731-L731)

### Proof lead

Unverified. Unfold Erdos1201Set and prove a density-one approximation by increasing k for each epsilon. Obtain a quantitative bound on the complement that yields the EReal liminf inequality for arbitrary eta>0. This is a proposed, unverified route. No new computational range or Lean proof was checked for this dossier.

## Attempts and obstacles

The indexed failure queries returned no reports for the root or selected leaves.

- Pending-path lookup returned [PR #113486](https://github.com/lefttosolve2/open-math-agents/pull/113486) for `reductions/Erdos1201.erdos_1201.R2.lean`. The lookup is separate from the accepted proof chain.

### Verification

Checked 2026-12-10 against wiki index `c3af89f11f062f6a645ce4b08a52d443f2152a0e` and upstream main `1943f8b44af6c034899e5054659bb24f64c910ad`. The tree comparison included the exact root and selected leaf proof paths. The linked Lean declarations are pinned.
