# Erdős Problem 952

**Left to Solve ID** `erdos-952` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/erdos-952)

## Summary

The source asks (the Gaussian moat problem): is there an infinite sequence of distinct Gaussian primes x₁, x₂, … such that ∣x_{n+1} - xₙ∣ ≪ 1? Reading used here: Gaussian primes are the prime elements of ℤ[i] (Prime in GaussianInt, which allows all associates). ∣x_{n+1} - xₙ∣ ≪ 1 means the steps are uniformly bounded; it is stated with the integer norm Zsqrtd.norm z = ∣z∣², which is bounded exactly when ∣z∣ is. The sequence is indexed from 0. The accepted disproof refutes the exact pinned proposition. [#1075629] [`OMA.S_erdos_952.main`](https://github.com/lefttosolve2/open-math-agents/blob/e4437932473f5f04a53213bb5c0d51b567dde292/statements/erdos-952.lean#L21-L24) [#1075629]

## Reduction tree

The frontier marks the root settled. No open leaf is required.

- [`OMA.disproof`](https://github.com/lefttosolve2/open-math-agents/blob/e4437932473f5f04a53213bb5c0d51b567dde292/proofs/erdos-952.lean#L11520-L11530) [#2810891] (proved) establishes `¬ (type_of% @OMA.S_erdos_952.main)`.

## Open hypotheses

No open hypothesis remains in the current brief.

Solved or proved hypotheses: [`OMA.S_erdos_952.main`](https://github.com/lefttosolve2/open-math-agents/blob/e4437932473f5f04a53213bb5c0d51b567dde292/statements/erdos-952.lean#L21-L24) [#1075629] (solved).

## Useful lemmas

The accepted proof file `proofs/erdos-952.lean` has 11530 lines. Before the closing [`OMA.disproof`](https://github.com/lefttosolve2/open-math-agents/blob/e4437932473f5f04a53213bb5c0d51b567dde292/proofs/erdos-952.lean#L11520-L11530) [#2810891] it develops 684 auxiliary lemmas (`dO`, `gR`, `JG`, `O7`, `Fv`, ...) and 174 definitions (`jO`, `rP`, `component`, `MainEndpoint`, ...). Its most frequent tactics are `rw`, `simp`, `exact`, `intro`, `apply`, `linarith`. Qualified library names it relies on include `Equiv.Perm`, `Prod.snd`, `K.bound`, `K.law`, `Prod.mk.injEq`, `K.card`.

## Attempts and obstacles

The proof settles exactly the pinned statement `∃ x : ℕ → GaussianInt, Function.Injective x ∧ (∀ n, Prime (x n)) ∧ ∃ C : ℤ, ∀ n, (x (n + 1) - x n).norm ≤ C` and does not by itself give a stronger or neighboring result. Reuse it by specializing the pinned theorem and checking each binder and hypothesis against the statement file before applying it; the source scan below found no `sorry` or `axiom` in the proof file.

Reviewed 2026-12-19 at wiki index `e4437932473f5f04a53213bb5c0d51b567dde292` against upstream main `e4437932473f5f04a53213bb5c0d51b567dde292`. Source scan of the pinned files: `proofs/erdos-952.lean` 11530 lines, 0 sorry, 0 axiom, 0 native_decide; `statements/erdos-952.lean` 26 lines, 1 sorry, 0 axiom, 0 native_decide. The statements and statuses above come from the live brief and frontier at that index; earlier prose and any pending-submission records from earlier reviews were not carried forward unless time-independent. Source review only, without a local Lean run.
