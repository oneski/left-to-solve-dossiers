# Are the nim-sequences of all finite octal games eventually periodic?

**Left to Solve ID** `wp-are-the-nim-sequences-of-all-finite-octal-games-eventually-periodic`

Finite octal games are conjectured to have eventually periodic nim sequences. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/wp-are-the-nim-sequences-of-all-finite-octal-games-eventually-periodic.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-are-the-nim-sequences-of-all-finite-octal-games-eventually-periodic)

## Reduction and accepted work

The selected conditional route separates the root into the exact inputs listed below; all of these inputs are required. The reduction links give the pinned sources. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/wp-are-the-nim-sequences-of-all-finite-octal-games-eventually-periodic.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `wp-are-the-nim-sequences-of-all-finite-octal-games-eventually-periodic.R1.H1` · [Lean declaration 1021782](https://wiki.lefttosolve.com/api/decl/1021782).

```lean
∀ d : ℕ → ℕ, IsFiniteOctal d → d 0 = 0 → (∃ k : ℕ, 1 ≤ k ∧ (d k).testBit 2 = true) → ∃ p : ℕ, 0 < p ∧ ∃ N : ℕ, ∀ n : ℕ, N ≤ n → nimValue d (n + p) = nimValue d n
```
- `wp-are-the-nim-sequences-of-all-finite-octal-games-eventually-periodic.R1.H2` · [Lean declaration 1021783](https://wiki.lefttosolve.com/api/decl/1021783).

```lean
∀ d : ℕ → ℕ, IsFiniteOctal d → d 0 = 4 → ∃ p : ℕ, 0 < p ∧ ∃ N : ℕ, ∀ n : ℕ, N ≤ n → nimValue d (n + p) = nimValue d n
```

## Proof lead

Formalize a finite-window periodicity certificate based on the mex recurrence and the maximum nonzero octal digit. H1 includes a positive splitting move with d 0=0; H2 allows d 0=4. The certificate verifies a proposed period for a particular game, while these leaves also require existence of a certificate for every game in their class. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/wp-are-the-nim-sequences-of-all-finite-octal-games-eventually-periodic.lean`, `proofs/wp-are-the-nim-sequences-of-all-finite-octal-games-eventually-periodic.R1.H1.lean`, `proofs/wp-are-the-nim-sequences-of-all-finite-octal-games-eventually-periodic.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. No Lean compilation, witness search, pending-submission check, or desk-availability check was performed. Full source was not downloaded; the linked pinned declaration records supply the statement evidence. [Frontier](https://wiki.lefttosolve.com/api/frontier/wp-are-the-nim-sequences-of-all-finite-octal-games-eventually-periodic)
