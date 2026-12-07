# Riemann Hypothesis and its generalizations

**Left to Solve ID** `ERH.extended_riemann_hypothesis`

The extended Riemann hypothesis asserts that the zeros of each number field's Dedekind zeta function in the critical strip lie on its middle line.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/ERH.extended_riemann_hypothesis.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/ERH.extended_riemann_hypothesis)

## Reduction and accepted work

The supplied frontier selects this route (each reduction is conditional on its hypotheses): [`ERH.extended_riemann_hypothesis.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/ERH.extended_riemann_hypothesis.R1.lean) → [`ERH.extended_riemann_hypothesis.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/ERH.extended_riemann_hypothesis.R1.H2.R1.lean) → [`ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.lean) → [`ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.lean).

At `ERH.extended_riemann_hypothesis.R1`, the indexed reduction concludes `H1 → H2 → type_of% @ERH.extended_riemann_hypothesis`.

- [Accepted `ERH.extended_riemann_hypothesis.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/ERH.extended_riemann_hypothesis.R1.H1.lean) discharges Zero reflection in the critical strip, as supplied by the functional equation.

At `ERH.extended_riemann_hypothesis.R1.H2.R1`, the indexed reduction concludes `H1 → H2 → OMA.R_ERH_extended_riemann_hypothesis_R1.H2`.

- [Accepted `ERH.extended_riemann_hypothesis.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H1.lean) discharges The signed prime-ideal sums are the coefficients of the reciprocal Euler product.

At `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1`, the indexed reduction concludes `H1 → H2 → OMA.R_ERH_extended_riemann_hypothesis_R1_H2_R1.H2`.

- [Accepted `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H1.lean) discharges Subpolynomial growth of the individual signed norm coefficients.

At `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1`, the indexed reduction concludes `H1 → H2 → OMA.R_ERH_extended_riemann_hypothesis_R1_H2_R1_H2_R1.H2`.

- [Accepted `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H1.lean) discharges A Möbius factor times the full ideal-counting factor is the Dirichlet unit.

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/811319)

Open leaf: **`ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2`**, declaration `OMA.R_ERH_extended_riemann_hypothesis_R1_H2_R1_H2_R1_H2_R1.H2` ([pinned declaration / declaration record](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.lean#L129-L140); [full reduction](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.lean)).

The exact quantified goal is:

```lean
∀ (K : Type) [Field K] [NumberField K], let P := {I : Ideal (𝓞 K) // I.IsPrime ∧ I ≠ ⊥} let N (S : Finset P) : ℕ := ∏ p ∈ S, Ideal.absNorm p.1 let a (n : ℕ) : ℂ := ∑' S : N ⁻¹' {n}, (-1 : ℂ)^S.1.card let f : ArithmeticFunction ℂ := ⟨fun n => if n = 0 then 0 else a n, by simp⟩ let z : ArithmeticFunction ℂ := ⟨fun n => if n = 0 then 0 else (Nat.card {I : Ideal (𝓞 K) // Ideal.absNorm I = n} : ℂ), by simp⟩ let b (m : ℕ) : ArithmeticFunction ℂ := ⟨fun n => if n ≤ m then f n else 0, by simp⟩ ∀ r : ℝ, 1/2 < r → r < 1 → (fun m : ℕ => ∑ k ∈ Icc 1 (m^2), (b m * b m * z) k) =O[atTop] fun m : ℕ => ((m^2 : ℕ) : ℝ)^r
```

The frontier reports no ready reuse proof for this leaf. No downloaded `OMA.solution` is proposed as a match, and `oma.sh check` was not run.

## Proof lead

Proposed and unverified: Expand the convolution into pairs of squarefree prime-ideal sets and an ideal-counting term; isolate the cancellation estimate uniform in the number field for every 1/2 < r < 1. The analytic cancellation bound is the unresolved step, not a consequence of the formal convolution identity. No new computation or Lean proof was performed for this dossier.

## Verification

Checked 2026-12-07. Wiki index commit `5f302851fdad06232e043f894cce5cc07b09bb80` (built `2026-12-07T18:41:45.201Z`). Batch-11 evidence: the supplied frontier, downloaded problem/declaration metadata and wiki dossier lookup; no full Lean source was downloaded or compiled. Some problem declaration lists are paginated; absence from that list is not a proof of absence.

The supplied upstream `main` proof-tree snapshot is at `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`. Exact paths checked, all absent: `proofs/ERH.extended_riemann_hypothesis.lean`, `proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.lean`. Accepted proof links above are pinned to the wiki index, which can lag this snapshot. Pending submissions and desk availability were not checked; no claim was made.
