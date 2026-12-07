# The length of an $s$-increasing sequence of $r$-tuples — maximalLength le strong

**Left to Solve ID** `Arxiv.1609.08688.maximalLength_le_strong`

Bound lengths of two-increasing sequences of triples in [1,n] with two prescribed endpoint configurations. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/1609.08688/sIncreasingrTuples.lean#L299) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Arxiv.1609.08688.maximalLength_le_strong)

Indexed root goal: `theorem maximalLength_le_strong (n : ℕ) : F n ≤ Real.sqrt n ^ 3`.

## Reduction and accepted work

The linked reductions are conditional implications, not proofs of the root. Follow the branch labels below to the exact remaining inputs; solving all listed leaves would close this selected route. [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Arxiv.1609.08688.maximalLength_le_strong.R1.lean)

The selected route lists its open inputs below.

Indexed proved bridges in the reduction: [bound_sqrt_cube](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Arxiv.1609.08688.maximalLength_le_strong.R1.lean#L132-L139): Its indexed type is `{n : Nat} {k : Nat} (hk : k ^ 2 ≤ n ^ 3) : (k : ℝ) ≤ Real.sqrt n ^ 3`. [normalize_endpoints](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Arxiv.1609.08688.maximalLength_le_strong.R1.lean#L141-L220): Its indexed type is `{n : Nat} (hn : 3 ≤ n) (s : List (Fin 3 → Nat)) (hlarge : 4 ≤ s.length) (hrange : ∀ a ∈ s, Set.range a ⊆ Set.Icc 1 n) (hs : IsIncreasing₂ s) : ∃ middle : List (Fin 3 → Nat), s.length = middle.length + 4 ∧ (∀ a ∈ middle, Set.range a ⊆ Set.Icc 1 n) ∧ (IsIncreasing₂ (![1, 1, 1] :: ![1, 2, 2] :: (middle ++ [![n, n - 1, n - 1], ![n, n, n]])) ∨ IsIncreasing₂ (![1, 1, 1] :: ![1, 2, 2] :: (middle ++ [![n - 1, n - 1, n], ![n, n, n]])))`. These helpers do not discharge the open leaves.

## Remaining Lean goal

- `Arxiv.1609.08688.maximalLength_le_strong.R1.H1` · [Lean declaration 802802](https://wiki.lefttosolve.com/api/decl/802802).

```lean
∀ (n : Nat) (middle : List (Fin 3 → Nat)), 3 ≤ n → (∀ a ∈ middle, Set.range a ⊆ Set.Icc 1 n) → IsIncreasing₂ (![1, 1, 1] :: ![1, 2, 2] :: (middle ++ [![n, n - 1, n - 1], ![n, n, n]])) → ((middle.length + 4 : Nat) : ℝ) ≤ Real.sqrt n ^ 3
```
- `Arxiv.1609.08688.maximalLength_le_strong.R1.H2` · [Lean declaration 802803](https://wiki.lefttosolve.com/api/decl/802803).

```lean
∀ (n : Nat) (middle : List (Fin 3 → Nat)), 3 ≤ n → (∀ a ∈ middle, Set.range a ⊆ Set.Icc 1 n) → IsIncreasing₂ (![1, 1, 1] :: ![1, 2, 2] :: (middle ++ [![n - 1, n - 1, n], ![n, n, n]])) → ((middle.length + 4 : Nat) : ℝ) ≤ Real.sqrt n ^ 3
```

## Proof lead

Project each triple onto its coordinate pairs and count the comparable pairs forced by IsIncreasing₂. Seek an injection or weighted charging scheme giving length²≤n³, then translate it to length≤sqrt(n)^3. Check the two terminal triples separately; their different repeated coordinates can invalidate a symmetric argument. Any appeal to the paper requires matching its ordering convention to the list predicate. This is an unverified research lead.

## Verification

Checked 2026-12-07. Batch index baseline: `5f302851fdad06232e043f894cce5cc07b09bb80`; the fetched declaration records pin source revision(s) `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Arxiv.1609.08688.maximalLength_le_strong.lean`, `proofs/Arxiv.1609.08688.maximalLength_le_strong.R1.H1.lean`, `proofs/Arxiv.1609.08688.maximalLength_le_strong.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Arxiv.1609.08688.maximalLength_le_strong)

The declaration records and cached problem metadata were inspected; full Lean sources were not downloaded for this dossier. No Lean proof was run, no reuse proof is recommended, and pending submissions and desk availability were not checked. No computational range in the proof lead is claimed as tested.
