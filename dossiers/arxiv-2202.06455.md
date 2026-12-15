# On boundedness of singularities and minimal log discrepancies of Kollár components

**Left to Solve ID** `arxiv-2202.06455` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2202.06455) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-2202.06455.lean#L303-L313)

## Summary

Formalizes Conjecture 1.6 (BDD for `mld^K`) of Ziquan Zhuang, On boundedness of singularities and minimal log discrepancies of Kollár components* (arXiv:2202.06455): for every positive integer `n` and every DCC subset `I ⊆ [0, 1]`, there exists a constant `A` depending only on `n` and `I` such that every klt pair `(X, Δ)` over an algebraically closed field of characteristic `0` with `Coef(Δ) ⊆ I` and every point `η ∈ X` of codimension `n` has minimal log discrepancy of Kollár components `mld^K(η, X, Δ) ≤ A`. Formally the root is a conditional implication, and it is **open**: no accepted proof or reduction closes it. The pinned statement is `∀ (n : ℕ), 1 ≤ n → ∀ (I : Set ℝ), I ⊆ Set.Icc 0 1 → I.IsWF → ∃ A : ℝ, ∀ (k : Type u) [Field k] [IsAlgClosed k] [CharZero k] (V : NormalVariety k) (Δ : V.X → ℝ), IsKlt V Δ → (∀ z : V.X, Δ z ≠ 0 → Δ z ∈ I) → ∀ (η : V.X), Order.coheight η = (n : ℕ∞) → ∃ a : ℝ, HasKollarComponentWithLogDiscrepancy V Δ η a ∧ a ≤ A`. The frontier records the root itself as the only needed leaf. [#2314407]

## Reduction tree

The root [`OMA.S_arxiv_2202_06455.main`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-2202.06455.lean#L303-L313) in [statements/arxiv-2202.06455.lean](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-2202.06455.lean#L303-L313) has status **open** and is the exact formal target of this problem [#2314407].

## Open hypotheses

- [`OMA.S_arxiv_2202_06455.main`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-2202.06455.lean#L303-L313) [#2314407] in `statements/arxiv-2202.06455.lean` is **open** and is a needed leaf of the current frontier. Its statement is `∀ (n : ℕ), 1 ≤ n → ∀ (I : Set ℝ), I ⊆ Set.Icc 0 1 → I.IsWF → ∃ A : ℝ, ∀ (k : Type u) [Field k] [IsAlgClosed k] [CharZero k] (V : NormalVariety k) (Δ : V.X → ℝ), IsKlt V Δ → (∀ z : V.X, Δ z ≠ 0 → Δ z ∈ I) → ∀ (η : V.X), Order.coheight η = (n : ℕ∞) → ∃ a : ℝ, HasKollarComponentWithLogDiscrepancy V Δ η a ∧ a ≤ A`. It is not a fact.

The root is open and depends on the needed leaves above; each needs a proof before the reduction can produce the root.

```lean
∀ (n : ℕ), 1 ≤ n →
    ∀ (I : Set ℝ), I ⊆ Set.Icc 0 1 → I.IsWF →
    ∃ A : ℝ,
      ∀ (k : Type u) [Field k] [IsAlgClosed k] [CharZero k]
        (V : NormalVariety k) (Δ : V.X → ℝ),
        IsKlt V Δ →
        (∀ z : V.X, Δ z ≠ 0 → Δ z ∈ I) →
        ∀ (η : V.X), Order.coheight η = (n : ℕ∞) →
        ∃ a : ℝ, HasKollarComponentWithLogDiscrepancy V Δ η a ∧ a ≤ A
```

## Useful lemmas

The statement file `statements/arxiv-2202.06455.lean` declares the root with an unfinished proof and no auxiliary reduction. Formalizes Conjecture 1.6 (BDD for `mld^K`) of Ziquan Zhuang, On boundedness of singularities and minimal log discrepancies of Kollár components* (arXiv:2202.06455): for every positive integer `n` and every DCC subset `I ⊆ [0, 1]`, there exists a constant `A` depending only on `n` and `I` such that every klt pair `(X, Δ)` over an algebraically closed field of characteristic `0` with `Coef(Δ) ⊆ I` and every point `η ∈ X` of codimension `n` has minimal log discrepancy of Kollár components `mld^K(η, X, Δ) ≤ A`. There is no accepted proof file, so no tactic-level evidence exists yet; the declaration is the formal target a solver must establish. [#2314407]

## Attempts and obstacles

The concrete next step is to prove the open root [`OMA.S_arxiv_2202_06455.main`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-2202.06455.lean#L303-L313). Ideal targets are the definitions introduced in the same file and any cited source result; a first lemma should connect the statement to the parsed objects and discharge the quantified hypotheses. No proof artifact for this root is present in the index. [#2314407]

**Verification (2026-12-15).** Wiki pinned index `78a5671e7ce42920894b0be3e79fa4c01eda6f02`, live index `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`. Pinned Git blobs: `statements/arxiv-2202.06455.lean` sha1 `7de73da3d20a25ddddc856ff9281c67429712276` (sha256 `82ba7cefbdcc2adf0978cbe8aed40e9b082cde620193a7840cfa0169b4cd8992`); all byte-identical at upstream `main` `3ce73a190cde9e1e99d81911c6cf4ac38a4aacd7`. Statement, accepted proof and reduction files read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. Claim status unchecked. [#2314407]
