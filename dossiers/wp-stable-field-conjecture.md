# Stable field conjecture

**Left to Solve ID** `wp-stable-field-conjecture`

Conjecture: every infinite field with a stable first-order theory is separably closed. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/statements/wp-stable-field-conjecture.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-stable-field-conjecture)

## Reduction and accepted work

The selected conditional route is shown below; its reduction theorems require the remaining inputs, rather than asserting them unconditionally. [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/wp-stable-field-conjecture.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `wp-stable-field-conjecture.R1.H1` · [Lean declaration 1202076](https://wiki.lefttosolve.com/api/decl/1202076).

```lean
∀ (K : Type) [Field K] [CharZero K], IsStableField K → IsAlgClosed K
```
- `wp-stable-field-conjecture.R1.H2` · [Lean declaration 1202077](https://wiki.lefttosolve.com/api/decl/1202077).

```lean
∀ (p : ℕ) (K : Type) [Field K] [CharP K p], Nat.Prime p → Infinite K → IsStableField K → IsSepClosed K
```

## Proof lead

Treat characteristic zero and positive characteristic separately. Algebraic closure in H1 and separable closure in H2 are different conclusions; neither follows from a definition-level unpacking of stable field. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier. Upstream revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/wp-stable-field-conjecture.lean`, `proofs/wp-stable-field-conjecture.R1.H1.lean`, `proofs/wp-stable-field-conjecture.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean source bodies were not downloaded for this dossier; the linked pinned declarations and indexed signatures supply the goal evidence. No Lean compilation, new numerical experiment, pending-submission audit, or desk-availability check was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/wp-stable-field-conjecture)
