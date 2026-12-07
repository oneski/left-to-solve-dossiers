# Erdős Problem 597 — baumgartner

**Left to Solve ID** `Erdos597.erdos_597.variants.baumgartner`

This ordinal partition variant seeks Baumgartner's negative relation on the lexicographic square of the first uncountable ordinal, through a graph with competing infinite-pattern conditions. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/597.lean#L96) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos597.erdos_597.variants.baumgartner)

## Reduction and accepted work

The conditional route below reduces the root to the exact open inputs listed here. Each arrow is a reduction, not a proof of its hypotheses. [R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos597.erdos_597.variants.baumgartner.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `Erdos597.erdos_597.variants.baumgartner.R1.H1` · [Lean declaration 912190](https://wiki.lefttosolve.com/api/decl/912190).

```lean
let W := (ω_ 1 : Ordinal.{0}).ToType ∃ G : SimpleGraph (W ×ₗ W), (∀ (l r : ℕ ↪ (W ×ₗ W)), ((∃ a, ∀ i, (ofLex (l i)).1 = a) ∨ Injective (fun i => (ofLex (l i)).1)) → ((∃ a, ∀ i, (ofLex (r i)).1 = a) ∨ Injective (fun i => (ofLex (r i)).1)) → ∃ i j, ¬ G.Adj (l i) (r j)) ∧ ∀ (r : ℕ ↪ W) (c : (ℕ × W) ↪ W), (∀ i j x, r i < c (j,x)) → ∃ i j x y, i ≠ j ∧ G.Adj (toLex (r i,c (i,x))) (toLex (r j,c (j,y)))
```

- `Erdos597.erdos_597.variants.baumgartner.R1.H2` · [Lean declaration 912191](https://wiki.lefttosolve.com/api/decl/912191).

```lean
let W := (ω_ 1 : Ordinal.{0}).ToType ∀ S : Set (W ×ₗ W), (∃ f : (ℕ ×ₗ W) ↪o (W ×ₗ W), ∀ z, f z ∈ S) ↔ {a : W | ¬ {b : W | toLex (a,b) ∈ S}.Countable}.Infinite
```

- `Erdos597.erdos_597.variants.baumgartner.R1.H3` · [Lean declaration 912192](https://wiki.lefttosolve.com/api/decl/912192).

```lean
let W := (ω_ 1 : Ordinal.{0}).ToType ∀ (r : ℕ ↪ W) (S : ℕ → Set W), (∀ i, ¬ (S i).Countable) → ∃ c : (ℕ × W) ↪ W, (∀ i x, c (i,x) ∈ S i) ∧ ∀ i j x, r i < c (j,x)
```

## Proof lead

First prove the fiber criterion for an order embedding of the lexicographic product into S. Then construct the simultaneous injective selections from the uncountable fibers above the countable range of r. The graph-existence leaf remains a separate combinatorial construction with both forbidden and required edge patterns. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki reported no existing dossier. Upstream revision `17b53fc6e6af43569512a7bbb03f2e8452a7e810` has no file at `proofs/Erdos597.erdos_597.variants.baumgartner.lean`, `proofs/Erdos597.erdos_597.variants.baumgartner.R1.H1.lean`, `proofs/Erdos597.erdos_597.variants.baumgartner.R1.H2.lean`, `proofs/Erdos597.erdos_597.variants.baumgartner.R1.H3.lean`. The checks cover the indexed declarations and exact proof paths in the pinned, non-truncated proof tree; this is not a live-main check. Full Lean bodies were not downloaded: the pinned declaration records are the goal evidence. No computation or candidate reuse proof was run through `oma.sh check`; no pending-submission or desk-availability claim is made. [Wiki record](https://wiki.lefttosolve.com/api/problem/Erdos597.erdos_597.variants.baumgartner)
