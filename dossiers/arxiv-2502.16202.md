# Thin exceptional sets for number-field model specializations

**Left to Solve ID** `arxiv-2502.16202`

Over any number field containing a square root of -3, prove that each polynomial in the specified model class follows that model at level n≥2 outside a thin exceptional set of parameters. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2502.16202.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2502.16202)

## Reduction and accepted work

The wiki record contains only `statements/arxiv-2502.16202.lean`, with one public open root theorem and no accepted reduction or proof files. Thus the useful route is direct: prove the root `arxiv-2502.16202`. There are no discharged intermediate hypotheses on this indexed route.

## Remaining Lean goal

Open leaf: `arxiv-2502.16202` — [`OMA.S_arxiv_2502_16202.main`](https://wiki.lefttosolve.com/api/decl/1032926). The assumptions and conclusion are those of this root declaration:

```lean
∀ (K : Type) [Field K] [NumberField K], (∃ z : K, z ^ 2 = (-3 : K)) → ∀ (f : Polynomial K) (c : ModelClass), OfClass f c → ∀ n : ℕ, 2 ≤ n → ∃ T : Set K, IsThin T ∧ ∀ t : K, t ∉ T → FollowsModel f c n t
```

## Proof lead

Unfold ModelClass, OfClass and FollowsModel to identify the specialized Galois or dynamical model being asserted. Seek a generic-parameter theorem whose exceptional set is thin over K, then apply the hypothesis that K contains a square root of -3; the thin set may depend on f,c,n and must control every remaining t. This is an unverified research lead. No reuse proof is proposed, and no Lean check or new computation was performed.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki dossier endpoint reported no existing dossier, and the problem record marked this root open. The complete upstream proof tree at revision `480c335ac5c68105c151e2b5664104e475baa8d5` has no `proofs/arxiv-2502.16202.lean` (root and leaf are the same path). Full source was not downloaded; the pinned wiki declaration and problem record supplied the statement evidence. Definitions must be checked in the linked source before proof work. Pending submissions and desk availability were not checked.
