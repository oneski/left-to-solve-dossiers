## Summary

**Ben Green's Open Problem 61** · Left to Solve ID `Green61.green_61` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Green61.green_61) · [`Lean reduction targeting the imported statement`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Green61.green_61.R1.lean#L36-L49) [#961884]

A sumset containing the first n positive squares should require almost n summands in the stated exponent sense. [#961884]

## Reduction tree

Frontier route [`Green61.green_61.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Green61.green_61.R1.lean#L36-L49) [#961884] derives `Green61.green_61` from H1, H2. [#961884]
Frontier route [`Green61.green_61.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Green61.green_61.R1.H1.R1.lean#L28-L29) [#961874] derives `Green61.green_61.R1.H1` from H1, H2. [#961882]
Additional reduction [`Green61.green_61.R2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Green61.green_61.R2.lean#L35-L35) [#961887] derives `Green61.green_61` from H1, H2. [#961884]
Additional reduction [`Green61.green_61.R1.H1.R2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Green61.green_61.R1.H1.R2.lean#L125-L171) [#961880] derives `Green61.green_61.R1.H1` from H1, H2. [#961882]
Additional reduction [`Green61.green_61.R1.H1.R2.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Green61.green_61.R1.H1.R2.H1.R1.lean#L874-L883) [#2465496] derives `Green61.green_61.R1.H1.R2.H1` from H1, H2. [#961878]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/Green61.green_61.R1.H2.lean#L3) establishes [`Green61.green_61.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Green61.green_61.R1.lean#L33-L34) [#961883]. Its target is `∀ n : ℕ, n ≥ 1 → ∀ (A : Finset ℕ), (Finset.Icc 1 n).image (· ^ 2) ⊆ A + A → (1 : ℝ) ≤ A.card`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/Green61.green_61.R2.H1.lean#L9) establishes [`Green61.green_61.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Green61.green_61.R2.lean#L22-L28) [#961885]. Its target is `(∀ j : ℕ, ∃ N₀ : ℕ, ∀ n ≥ N₀, ∀ A : Finset ℕ, (Finset.Icc 1 n).image (· ^ 2) ⊆ A + A → n ^ j ≤ A.card ^ (j + 1)) → ∃ f : ℕ → ℝ, Tendsto f atTop (𝓝 0) ∧ ∀ n : ℕ, n ≥ 1 → ∀ (A : Finset ℕ), (Finset.Icc 1 n).image (· ^ 2) ⊆ A + A → (n : ℝ) ^ (1 - f n) ≤ A.card`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/Green61.green_61.R1.H1.R1.H1.lean#L8) establishes [`Green61.green_61.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Green61.green_61.R1.H1.R1.lean#L18-L22) [#961872]. Its target is `(∀ k : ℕ, 2 ≤ k → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ (A : Finset ℕ), (Finset.Icc 1 n).image (· ^ 2) ⊆ A + A → n ^ (k - 1) ≤ A.card ^ k) → (∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, ∀ (A : Finset ℕ), (Finset.Icc 1 n).image (· ^ 2) ⊆ A + A → ((n : ℝ) ^ (1 - ε)) ≤ A.card)`.

## Open hypotheses

The following route has 1 open leaf. [#961884]

[`Green61.green_61.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Green61.green_61.R1.H1.R1.lean#L24-L26) [#961873]

```lean
∀ k : ℕ, 2 ≤ k → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ (A : Finset ℕ), (Finset.Icc 1 n).image (· ^ 2) ⊆ A + A → n ^ (k - 1) ≤ A.card ^ k
```

## Useful lemmas

Proposed approach, unverified in Lean — Choose a representation for every square and form a labeled graph on A. Count repeated short paths between endpoints by factoring differences of square labels, aiming for a bound on the number of edges. [#961873]

## Attempts and obstacles

Different paths can have the same alternating sum. Control multiplicities and degenerate repeated vertices before taking powers. [#961873]

Checked 2026-12-13 UTC at wiki index `dea2736a9d0db0c78c0012b7200f3ed937254fbd`. The reductions and proof paths (root referenced by name in the pinned reduction) agree with upstream main `1a7da267c6832efc90596caf961facdde943c15d`. Source review only, without a local Lean run. [#961884]

Pending work by proof path

- `proofs/Green61.green_61.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Green61.green_61.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Green61.green_61.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Green61.green_61.R2.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Green61.green_61.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Green61.green_61.R1.H1.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Green61.green_61.R1.H1.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Green61.green_61.R1.H1.R2.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Green61.green_61.R1.H1.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Green61.green_61.R1.H1.R2.H1.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Green61.green_61.R1.H1.R2.H1.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
