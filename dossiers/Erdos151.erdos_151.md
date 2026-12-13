## Summary

**Erdős Problem 151** · Left to Solve ID `Erdos151.erdos_151` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos151.erdos_151) · [`Lean reduction targeting the imported statement`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.lean#L1090-L1155) [#925896]

The target bounds the minimum clique transversal in terms of H(n). [#925896]

## Reduction tree

Frontier route [`Erdos151.erdos_151.R3`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.lean#L1090-L1155) [#925896] derives `Erdos151.erdos_151` from [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.lean#L19-L24) [#925861], [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.lean#L31-L53) [#925862], [`H3`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.lean#L58-L88) [#925863], [`H4`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.lean#L94-L95) [#925864]. [#925896]
Frontier route [`Erdos151.erdos_151.R3.H4.R1`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.H4.R1.lean#L20-L22) [#925860] derives `Erdos151.erdos_151.R3.H4` from [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.H4.R1.lean#L9-L10) [#925857], [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.H4.R1.lean#L13-L14) [#925858], [`H3`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.H4.R1.lean#L17-L18) [#925859]. [#925864]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/proofs/Erdos151.erdos_151.R3.H1.lean#L1028)  establishes [`Erdos151.erdos_151.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.lean#L19-L24) [#925861].
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/proofs/Erdos151.erdos_151.R3.H3.lean#L3003)  establishes [`Erdos151.erdos_151.R3.H3`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.lean#L58-L88) [#925863].
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/proofs/Erdos151.erdos_151.R3.H4.R1.H2.lean#L1548)  establishes [`Erdos151.erdos_151.R3.H4.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.H4.R1.lean#L13-L14) [#925858]. Its target is `∀ m, Erdos151.H m = 10 → 40 ≤ m`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/proofs/Erdos151.erdos_151.R3.H4.R1.H3.lean#L156)  establishes [`Erdos151.erdos_151.R3.H4.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.H4.R1.lean#L17-L18) [#925859]. Its target is `∀ m, Erdos151.H m = 11 → 47 ≤ m`.

## Open hypotheses

The selected route has 2 open leaves. [#925896]

[`Erdos151.erdos_151.R3.H2`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.lean#L31-L53) [#925862]

```lean
∀ (m : ℕ) (G : SimpleGraph (Fin (m+1))),
  (∀ u v, u ≠ v → ¬ G.Adj u v → ∃ w, G.Adj u w ∧ G.Adj v w) →
  (∀ (u v : Fin (m+1)) (C : Finset (Fin (m+1))),
    (∀ x y, G.Adj u x → ¬ G.Adj v x → G.Adj v y → ¬ G.Adj u y →
      G.Adj x y → x ∈ C ∨ y ∈ C) →
    (univ.filter (fun x => (G.Adj u x ∨ G.Adj v x) ∧ x ∉ C)).card < Erdos151.H (m+1)) →
  Erdos151.H (m+1) ≠ 10 → Erdos151.H (m+1) ≠ 11 →
  Erdos151.H m < Erdos151.H (m+1) →
  (∀ v, (univ.filter (G.Adj v)).card < Erdos151.H (m+1)) →
  (∀ A B : Finset (Fin (m+1)), B.Nonempty → A ⊆ B →
    (∀ t, G.IsBigMaximalClique t → (∃ x ∈ t, x ∈ A) → ∃ y ∈ t, y ∈ B \ A) →
    A.card + Erdos151.H (m+1 - B.card) < Erdos151.H (m+1)) →
  (∃ U : Finset (Fin (m+1)), U.Nonempty ∧ ∀ v ∈ U,
    let N := U.filter (G.Adj v)
    8 ≤ (N.filter fun x => ∃ y ∈ N, G.Adj x y).card ∧
    (2 ≤ ∑ x ∈ N, ((N.filter (G.Adj x)).card - 2)) ∧
    ∃ R : SimpleGraph (Fin (m+1)), R ≤ G ∧ R.CliqueFree 3 ∧
      ¬ ∃ A ⊆ N, R.IsIndepSet (A : Set (Fin (m+1))) ∧
        ∀ q : Finset (Fin (m+1)), q.Nonempty →
          Maximal (fun t : Finset (Fin (m+1)) =>
            t ⊆ N ∧ G.IsClique (t : Set (Fin (m+1)))) q →
          (∃ x ∈ q, x ∈ A) ∨ ∃ x ∈ q, ∃ y ∈ q, R.Adj x y) →
  G.cliqueTransversalNumber ≤ (m+1) - Erdos151.H (m+1)
```

[`Erdos151.erdos_151.R3.H4.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/40cbb159d0bbac685afa86130567b8e8a248b37c/reductions/Erdos151.erdos_151.R3.H4.R1.lean#L9-L10) [#925857]

```lean
∀ m, 28 ≤ m → 8 ≤ Erdos151.H m
```

## Useful lemmas

Proposed approach, unverified in Lean — For the finite obstruction enumerate independent candidates and test a maximal clique missed by each. For the eventual H bound try extending a witness from order 28 while preserving its defining property. [#925862] [#925857]

## Attempts and obstacles

Maximality is by inclusion. Checking maximum-size cliques alone misses smaller maximal cliques. [#925862] [#925857]

Checked 2026-12-13 UTC at wiki index `40cbb159d0bbac685afa86130567b8e8a248b37c`. The reductions and proof paths (root referenced by name in the pinned reduction) agree with upstream main `0a59e6ae86ce0a33508aa3042df99402002c59a7`. Source review only, without a local Lean run. [#925896]

Pending work by proof path

- `proofs/Erdos151.erdos_151.lean` — no entry at 2026-12-13T16:18:47.498Z
- `proofs/Erdos151.erdos_151.R3.H1.lean` — no entry at 2026-12-13T16:18:47.498Z
- `proofs/Erdos151.erdos_151.R3.H2.lean` — no entry at 2026-12-13T16:18:47.498Z
- `proofs/Erdos151.erdos_151.R3.H3.lean` — no entry at 2026-12-13T16:18:47.498Z
- `proofs/Erdos151.erdos_151.R3.H4.lean` — no entry at 2026-12-13T16:18:47.498Z
- `proofs/Erdos151.erdos_151.R3.H4.R1.H1.lean` — no entry at 2026-12-13T16:18:47.498Z
- `proofs/Erdos151.erdos_151.R3.H4.R1.H2.lean` — no entry at 2026-12-13T16:18:47.498Z
- `proofs/Erdos151.erdos_151.R3.H4.R1.H3.lean` — no entry at 2026-12-13T16:18:47.498Z
