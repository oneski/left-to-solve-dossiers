# The Weak Exponential Time Hypothesis

**Left to Solve ID** `weak-exponential-time-hypothesis`

Prove or refute the following: for no fixed `ε ∈ (0,1)` is there a deterministic algorithm deciding 3-SAT on `v` variables in time `2^{O(v^{1−ε})} · poly(L)`, where `L` is the input length. The Lean statement takes the hypothesis side, with algorithms modelled as Mathlib `FinTM2` machines with Boolean input and output alphabets.
[Wiki problem](https://wiki.lefttosolve.com/problem/weak-exponential-time-hypothesis) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c0e3ec23f8e58645c65641185b037a5eb204880c/statements/weak-exponential-time-hypothesis.lean#L63-L71)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_weak_exponential_time_hypothesis.main` [#3435373] is open, with eight definitions: `CNF`, `numVars`, `IsSat`, `encode`, `AnswersIn`, and others.

## Remaining Lean goal

The open leaf is `weak-exponential-time-hypothesis`, declaration [#3435373]:

```lean
∀ ε : ℝ, 0 < ε → ε < 1 → ¬ ∃ (M : FinTM2) (e : M.Γ M.k₀ ≃ Bool) (e' : M.Γ M.k₁ ≃ Bool) (C c : ℕ),
  (∀ k, Finite (M.Γ k)) ∧ ∀ φ : CNF, (∀ cl ∈ φ, cl.length ≤ 3) → ∃ b : Bool,
    AnswersIn M e e' φ (C * 2 ^ ⌈(C : ℝ) * (numVars φ : ℝ) ^ (1 - ε)⌉₊ * (encode φ).length ^ c) b ∧
    (b = true ↔ IsSat φ)
```

`numVars φ` is one more than the largest variable index, so formulas with sparse indices count as having many variables.

## Proof lead

Proving the leaf implies `P ≠ NP`, and refuting it would give 3-SAT algorithms far beyond the best known `O(1.308^v)`-type bounds. Neither is a realistic target. Check the encoding before attempting anything partial. Because `numVars` is the largest index plus one, a formula with few distinct variables but a huge index has a large `v`, which only makes the time bound easier to meet and cannot make the statement false. Unverified: the most a solver can contribute is the conditional implication "ETH implies this statement". It is immediate, because `2^{O(v^{1−ε})}` is `2^{o(v)}`, but formalizing it would still need ETH stated in the same `FinTM2` model. That is not a proof of the leaf.

## Verification

Checked 2026-12-24 against the wiki index as it moved from commit `c0e3ec23f8e58645c65641185b037a5eb204880c` (built 2026-12-25T02:05:55.495Z) to `7fb0f6d227202f1c09580199866a508570c2cd4b` (built 2026-12-25T02:44:12.340Z) between the `/api/info` snapshots around the evidence fetch. Evidence: `/api/brief/weak-exponential-time-hypothesis`, `/api/problem/weak-exponential-time-hypothesis` (files: `statements/weak-exponential-time-hypothesis.lean`; 9 declarations; progress open 1, solved 0, closed false), `/api/frontier/weak-exponential-time-hypothesis` (openNeeded 1, settled false, disproved false), declaration paging (9 records), and declaration records `/api/decl/3435373`. Declaration URLs are pinned at `c0e3ec23f8e58645c65641185b037a5eb204880c`. `GET /api/dossier/weak-exponential-time-hypothesis` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
