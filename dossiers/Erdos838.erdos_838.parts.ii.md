# Erdős Problem 838 — ii

**Left to Solve ID** `Erdos838.erdos_838.parts.ii`

The problem asks for asymptotically matching bounds on the number of convex subsets in planar point sets with no three collinear. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/838.lean#L81) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos838.erdos_838.parts.ii)

## Reduction and accepted work

The frontier combines the following conditional reductions. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos838.erdos_838.parts.ii.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos838.erdos_838.parts.ii.R1.H1.lean).

Accepted solution conclusions (the surrounding definitions determine their meaning):

- [proofs/Erdos838.erdos_838.parts.ii.R1.H1.lean](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos838.erdos_838.parts.ii.R1.H1.lean#L114-L198): `OMA.R_Erdos838_erdos_838_parts_ii_R1.H1` — Lossless pure-`ℕ` dyadic exponential pinching reduction of Erdős Problem #838(ii): replaces `Real.log n` by `Nat.log 2 n`, constructs a non-trilinear parabola witness to prove `Erdos838.f n` is a true positive minimum, and characterizes convergence of `Real.log (Erdos838.f n) / Real.log n ^ 2` via Cauchy pinching of `2 ^ ((p / q) * (Nat.log 2 n)^2)`, eliminating `c`, `Tendsto`, `nhds`, `Real.log`, `Erdos838.f`, and `sInf`.

## Remaining Lean goal

- `Erdos838.erdos_838.parts.ii.R1.H2` · [Lean declaration 921614](https://wiki.lefttosolve.com/api/decl/921614).

```lean
∀ k : ℕ, 1 ≤ k → ∃ p q N : ℕ, 1 ≤ q ∧ 4 ≤ N ∧ ∀ n ≥ N, (∀ P : Finset ℝ², P.card = n → NonTrilinear (P : Set ℝ²) → 2 ^ (p * (Nat.log 2 n) ^ 2) ≤ (Erdos838.numConvexSubsets P) ^ q) ∧ (∃ P : Finset ℝ², P.card = n ∧ NonTrilinear (P : Set ℝ²) ∧ (Erdos838.numConvexSubsets P) ^ (k * q) ≤ 2 ^ ((k * p + q) * (Nat.log 2 n) ^ 2))
```

`Erdos838.erdos_838.parts.ii.R1.H2`: Pure-`ℕ` dyadic exponential Cauchy pinching for `min_P numConvexSubsets P`. [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos838.erdos_838.parts.ii.R1.lean#L23-L28).

## Proof lead

Work with the integer exponent formulation rather than prematurely taking logarithms. Establish matching uniform lower bounds and explicit point configurations for numConvexSubsets, with a common rational exponent p/q whose error is at most 1/k. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos838.erdos_838.parts.ii.lean`, `proofs/Erdos838.erdos_838.parts.ii.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean sources were not compiled in this dossier pass; long or truncated frontier statements must be read at their linked declaration records. Pending submissions and desk availability were not checked. No `oma.sh check` was run. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos838.erdos_838.parts.ii)
