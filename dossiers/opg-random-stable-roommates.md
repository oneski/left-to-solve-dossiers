# Mertens' Θ(n^{−1/4}) conjecture for random stable roommates solvability

**Left to Solve ID** `opg-random-stable-roommates`

There exist positive constants c, C such that for every even n ≥ 2, the probability Pₙ that a uniform random stable-roommates instance on n people admits a stable perfect matching satisfies c·n^(−1/4) ≤ Pₙ ≤ C·n^(−1/4). [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/opg-random-stable-roommates.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-random-stable-roommates)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `opg-random-stable-roommates` · [Lean declaration 1190322](https://wiki.lefttosolve.com/api/decl/1190322) (`OMA.S_opg_random_stable_roommates.main`).

```lean
∃ c C : ℝ, 0 < c ∧ 0 < C ∧ ∀ n : ℕ, 2 ≤ n → Even n → c * (n : ℝ) ^ (-(1 / 4 : ℝ)) ≤ solvableProb n ∧ solvableProb n ≤ C * (n : ℝ) ^ (-(1 / 4 : ℝ))
```

## Proof lead

This is Mertens' heuristic from the physics of disordered systems (Mertens, 2005) — rigorously open. Partial progress exists for upper bounds via Pittel's first-moment techniques and for lower bounds via cavity-method intuition. The Lean leaf needs: (a) a counting formulation of `Nat.card {I // ∃ m, IsStableMatching I m}` as a sum over stable matchings with inclusion-exclusion, matching Pittel's integral representation; (b) sharp asymptotics of that integral. None of this is in Mathlib. A tractable first step: prove Pₙ > 0 for all even n ≥ 2 (give an explicit stable instance), and separately prove Pₙ ≤ 1 (trivial). The nontrivial polynomial-decay bounds require probabilistic analytic machinery (saddle-point). State as fully conjectural; even the matching-upper-bound exponent is not proven. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/opg-random-stable-roommates.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/opg-random-stable-roommates)
