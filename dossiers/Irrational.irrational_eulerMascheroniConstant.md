# Open questions on irrationality of numbers — irrational eulerMascheroniConstant

**Left to Solve ID** `Irrational.irrational_eulerMascheroniConstant`

Irrationality of Euler’s constant is reduced to a small linear form and a fractional-part obstruction. The indexed root asks: `theorem irrational_eulerMascheroniConstant :     Irrational eulerMascheroniConstant`. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Irrational.lean#L98) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Irrational.irrational_eulerMascheroniConstant)

## Reduction and accepted work

The indexed frontier selects the linked reductions below; each derives its target only after its displayed open hypotheses are supplied. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Irrational.irrational_eulerMascheroniConstant.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `Irrational.irrational_eulerMascheroniConstant.R1.H1` · [Lean declaration 931331](https://wiki.lefttosolve.com/api/decl/931331).

```lean
let d (n : ℕ) := (Finset.Icc 1 (2*n)).lcm id let L (n : ℕ) : ℝ := ∑ k ∈ Finset.Icc 1 n, ∑ i ∈ Finset.Icc 0 (min (k-1) (n-k)), ∑ j ∈ Finset.Icc (i+1) (n-i), ((2 * (d n / j) * (n.choose i)^2 : ℕ) : ℝ) * Real.log (n+k : ℕ) ∃ N : ℕ, ∀ n ≥ N, ∃ z : ℤ, let r := ((d n * (2*n).choose n : ℕ) : ℝ) * Real.eulerMascheroniConstant + L n - z 0 ≤ r ∧ r < (1/2 : ℝ)^n
```
- `Irrational.irrational_eulerMascheroniConstant.R1.H2` · [Lean declaration 931332](https://wiki.lefttosolve.com/api/decl/931332).

```lean
let d (n : ℕ) := (Finset.Icc 1 (2*n)).lcm id let L (n : ℕ) : ℝ := ∑ k ∈ Finset.Icc 1 n, ∑ i ∈ Finset.Icc 0 (min (k-1) (n-k)), ∑ j ∈ Finset.Icc (i+1) (n-i), ((2 * (d n / j) * (n.choose i)^2 : ℕ) : ℝ) * Real.log (n+k : ℕ) ∀ N : ℕ, ∃ n ≥ N, (1/2 : ℝ)^n ≤ Int.fract (L n)
```

## Proof lead

For H1 seek an integral representation of the displayed binomial-logarithmic form and bound its remainder by 2^−n. H2 is an independent infinitely-often lower bound for the fractional part of L n. A valid approximation formula alone does not establish that nonvanishing condition or irrationality. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Irrational.irrational_eulerMascheroniConstant.lean`, `proofs/Irrational.irrational_eulerMascheroniConstant.R1.H1.lean`, `proofs/Irrational.irrational_eulerMascheroniConstant.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean sources and reuse proofs were not downloaded or checked with `oma.sh check`; no reuse equivalence is asserted. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Irrational.irrational_eulerMascheroniConstant)
