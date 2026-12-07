# Erdős Problem 657

**Left to Solve ID** `Erdos657.erdos_657`

Is it true that if $A\subset \mathbb{R}^2$ is a set of $n$ points such that every subset of $3$
points determines $3$ distinct distances (that is, $A$ has no isosceles triangles, degenerate
ones included) then $A$ determines at least $f(n)n$ distinct distances, for some function $f$
with $f(n)\to \infty$?

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/Erdos657.erdos_657.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos657.erdos_657) · [Indexed root declaration](https://wiki.lefttosolve.com/api/problem/Erdos657.erdos_657)

## Reduction and accepted work

The selected frontier dependency tree uses [`Erdos657.erdos_657.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos657.erdos_657.R1.lean). These reductions are conditional implications; the remaining leaf below is required to close this route.

- [Accepted `Erdos657.erdos_657.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos657.erdos_657.R1.H1.lean): discharges the sibling branch `Erdos657.erdos_657.R1.H1`. Indexed conclusion: `Prop := (∀ M : ℕ, ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ A : Finset ℝ², A.card = n → (A : Set ℝ²).IsIsoscelesFree → M * n ≤ distinctDistances A) → ∃ f : ℕ → ℝ, Tendsto f atTop atTop ∧ ∀ n : ℕ, ∀ A : Finset ℝ², A.card = n → (A : Set ℝ²).IsIsoscelesFree → f n * (n : ℝ) ≤ (distinctDistances A : ℝ)`.

## Remaining Lean goal

Open leaf **`Erdos657.erdos_657.R1.H2`**, declaration `OMA.R_Erdos657_erdos_657_R1.H2`: [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos657.erdos_657.R1.lean#L40-L43) · [full declaration record](https://wiki.lefttosolve.com/api/decl/914899).

```lean
Prop := ∀ M : ℕ, ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ A : Finset ℝ², A.card = n → (A : Set ℝ²).IsIsoscelesFree → M * n ≤ distinctDistances A
```

## Proof lead

**Proposed, unverified.** Prove a superlinear distinct-distance bound for isosceles-free planar sets in the exact M*n form. Count equal-distance incidences and use the isosceles-free condition to bound multiplicities before extracting an arbitrary factor M. No proof or computation was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z). Existing local and wiki dossiers were checked; the wiki returned no dossier. Frontier evidence is the supplied `batch-12.json`; full context is the downloaded problem record. Reduction and proof links are pinned to the wiki revision.

Upstream `main` snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: exact paths `proofs/Erdos657.erdos_657.lean`, `proofs/Erdos657.erdos_657.R1.H2.lean` were absent from the supplied proofs-tree inventory. This is a path-presence check, not a fresh build or a check of pending submissions. Full Lean sources were not downloaded; the pinned declaration records are the statement evidence. Desk availability and pending submissions were not checked. No claim or submission was made.
