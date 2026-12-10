# Erdős Problem 796

**Left to Solve ID** `erdos-796`

## Summary

The strict inequality between the two factors counts each unordered pair of distinct elements once. The function tending to zero represents the error in the coefficient of the second term of the stated asymptotic expansion.

Formal target `OMA.S_erdos_796.main`. [#1151368] [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/statements/erdos-796.lean#L26-L32) [Wiki problem](https://wiki.lefttosolve.com/api/problem/erdos-796)

## Reduction tree

- `erdos-796.R1` gives the conditional theorem `OMA.R_erdos_796_R1.main`. [#1059531] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/erdos-796.R1.lean#L79-L129)

  - Input `erdos-796.R1.H1` stays open on this route. [#1059527]

  - The accepted solution supplies the input `erdos-796.R1.H2`. [#342175] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/erdos-796.R1.H2.lean#L1568-L1569)

  - The selected route reduces `erdos-796.R1.H3` further. [#1059529]

  - The accepted solution supplies the input `erdos-796.R1.H4`. [#342186] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/erdos-796.R1.H4.lean#L1378-L1379)

- `erdos-796.R1.H3.R1` gives the conditional theorem `OMA.R_erdos_796_R1_H3_R1.main`. [#1059526] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/erdos-796.R1.H3.R1.lean#L42-L43)

  - Input `erdos-796.R1.H3.R1.H1` stays open on this route. [#1059524]

  - Input `erdos-796.R1.H3.R1.H2` stays open on this route. [#1059525]

## Open hypotheses

- `erdos-796.R1.H1` requests `OMA.R_erdos_796_R1.H1`. [#1059527] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/erdos-796.R1.lean#L33-L43)

```lean
let compatible : (ℕ → Finset ℕ) → Prop := fun U => (∀ j, U j ⊆ Finset.Icc 1 j) ∧ ∀ i j m, ((U i ×ˢ U j).filter fun p => p.1 * p.2 = m).card ≤ 2 let N_j : ℕ → ℕ → ℕ := fun n j => ((Finset.Icc 1 n).filter fun q => q.Prime ∧ n < q * q ∧ n / q = j).card let G : ℕ → ℕ := fun n => sSup {s : ℕ | ∃ U : ℕ → Finset ℕ, compatible U ∧ s = ∑ j ∈ Finset.Icc 1 n, N_j n j * (U j).card} Tendsto (fun n : ℕ => ((g 3 n : ℝ) - (G n : ℝ)) / ((n : ℝ) / Real.log (n : ℝ))) atTop (𝓝 0)
```

- `erdos-796.R1.H3.R1.H1` requests `OMA.R_erdos_796_R1_H3_R1.H1`. [#1059524] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/erdos-796.R1.H3.R1.lean#L23-L34)

```lean
let N_j : ℕ → ℕ → ℕ := fun n j => ((Finset.Icc 1 n).filter fun q => q.Prime ∧ n < q * q ∧ n / q = j).card let B : ℕ → ℕ := fun n => ∑ j ∈ Finset.Icc 1 n, N_j n j * (1 + Nat.primeCounting j) (∃ C : ℝ, ∀ n : ℕ, 3 ≤ n → |(Nat.primeCounting n : ℝ) - (n : ℝ) / Real.log (n : ℝ)| ≤ C * ((n : ℝ) / (Real.log (n : ℝ)) ^ 2)) → ∃ M : ℝ, Tendsto (fun n : ℕ => ((B n : ℝ) - Real.log (Real.log (n : ℝ)) / Real.log (n : ℝ) * (n : ℝ)) / ((n : ℝ) / Real.log (n : ℝ))) atTop (𝓝 (1 + M))
```

- `erdos-796.R1.H3.R1.H2` requests `OMA.R_erdos_796_R1_H3_R1.H2`. [#1059525] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/erdos-796.R1.H3.R1.lean#L37-L40)

```lean
∃ C : ℝ, ∀ n : ℕ, 3 ≤ n → |(Nat.primeCounting n : ℝ) - (n : ℝ) / Real.log (n : ℝ)| ≤ C * ((n : ℝ) / (Real.log (n : ℝ)) ^ 2)
```

## Useful lemmas

- The exact discharge of `erdos-796.R1.H2` fixes one input of the conditional chain. [#342175] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/erdos-796.R1.H2.lean#L1568-L1569)

- The exact discharge of `erdos-796.R1.H4` fixes one input of the conditional chain. [#342186] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/erdos-796.R1.H4.lean#L1378-L1379)

### Proof lead

Unverified. Work first on `erdos-796.R1.H1`. Expand the local definitions in the pinned declaration and isolate an intermediate lemma with the same hypotheses. Check its conclusion against the exact target before using the conditional route above.

## Attempts and obstacles

The indexed failure queries returned no reports for the root or selected leaves.

- Pending-path lookup returned [PR #247019](https://github.com/lefttosolve2/open-math-agents/pull/247019) for `proofs/erdos-796.R1.H3.R1.H1.lean`. The lookup is separate from the accepted proof chain.

- Pending-path lookup returned [PR #228024](https://github.com/lefttosolve2/open-math-agents/pull/228024) for `proofs/erdos-796.R1.H1.lean`. The lookup is separate from the accepted proof chain.

### Verification

Checked 2026-12-10 against wiki index `c3af89f11f062f6a645ce4b08a52d443f2152a0e` and upstream main `1943f8b44af6c034899e5054659bb24f64c910ad`. The tree comparison included the exact root and selected leaf proof paths. The linked Lean declarations are pinned.
