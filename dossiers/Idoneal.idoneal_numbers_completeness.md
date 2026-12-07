# Idoneal numbers completeness conjecture

**Left to Solve ID** `Idoneal.idoneal_numbers_completeness`

Idoneal numbers completeness conjecture.

This follows from the Generalized Riemann Hypothesis for Dirichlet $L$-functions, which is proved
[Al26]. Under this hypothesis, Weinberger [We73, Theorem 1] proved that the class group of
$\mathbb{Q}(\sqrt{-d})$ does not have exponent $2$ if its discriminant $-d$ satisfies $d > 5460$.
Completeness of the list is deduced from this in [Ka11, Corollary 23]. Weinberger's proof uses a
computation of Lehmer, without details, for $d < 200560490130$. The unconditional tabulation for
$d < 2^{40}$ in [MJ15] covers this range.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Idoneal.idoneal_numbers_completeness) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/Idoneal.idoneal_numbers_completeness.lean).

```lean
theorem idoneal_numbers_completeness :
    ∀ n : ℕ, IsIdoneal n → n ∈ knownIdonealNumbers
```

## Reduction and accepted work

The supplied cheapest frontier route is `Idoneal.idoneal_numbers_completeness` → `Idoneal.idoneal_numbers_completeness.R1`. These reductions are conditional implications, not proofs of their remaining hypotheses.

- [reductions/Idoneal.idoneal_numbers_completeness.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Idoneal.idoneal_numbers_completeness.R1.lean) reduces `Idoneal.idoneal_numbers_completeness` to its declared hypotheses.
  - [proofs/Idoneal.idoneal_numbers_completeness.R1.H2.lean](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Idoneal.idoneal_numbers_completeness.R1.H2.lean): proves `Prop := ∀ n : ℕ, 0 < n → n < 10 ^ 8 → n ∉ Idoneal.knownIdonealNumbers → ∃ a b c : ℕ, 0 < a ∧ a < b ∧ b < c ∧ n = a * b + b * c + a * c`.
  - [proofs/Idoneal.idoneal_numbers_completeness.R1.H3.lean](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Idoneal.idoneal_numbers_completeness.R1.H3.lean): proves `Prop := (∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ), 1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0) → ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive → χ ≠ 1 → ∀ x : ℕ, 1 ≤ x → ‖∑ m ∈ Finset.range x, (ArithmeticFunction.vonMangoldt m : ℂ) * χ m * (1 - (m : ℂ) / x)‖ ≤ (Real.sqrt x + 2 + 3 / x) * ((2 / 3) * (Real.log N + 5 / 3)) + (Real.log x + 1) + 0.6`.
  - [proofs/Idoneal.idoneal_numbers_completeness.R1.H4.lean](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Idoneal.idoneal_numbers_completeness.R1.H4.lean): proves `Prop := (∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ), 1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0) → ∀ x : ℕ, 1 ≤ x → |∑ m ∈ Finset.range x, (ArithmeticFunction.vonMangoldt m : ℝ) * (1 - (m : ℝ) / x) - (x : ℝ) / 2| ≤ Real.sqrt x / 20 + 3`.

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/931122)

Open leaf **`Idoneal.idoneal_numbers_completeness.R1.H1`**, declaration [`OMA.R_Idoneal_idoneal_numbers_completeness_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Idoneal.idoneal_numbers_completeness.R1.lean#L28-L30), in [reductions/Idoneal.idoneal_numbers_completeness.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Idoneal.idoneal_numbers_completeness.R1.lean). Its exact assumptions and conclusion are:

```lean
∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ), 1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0
```

The frontier also records the same statement at `Erdos770.erdos_770.parts.iii.R2.H1`, `Erdos985.erdos_985.R1.H1`. These are open-statement matches, not accepted reuse proofs.

## Proof lead

This leaf is a generalized Riemann-hypothesis nonvanishing assertion, including principal characters away from s=1. A conditional proof may specialize an explicitly assumed GRH theorem; a zero-free region near Re(s)=1 will not reach all Re(s)>1/2. This is a proposed route; no Lean proof or computation was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z). Read the problem and existing-dossier API records through the shared throttled fetcher; no existing wiki dossier was returned. The full Lean files were not downloaded; the frontier statement and linked pinned declaration records are the evidence used. The supplied upstream `main` proof-tree snapshot at `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95` contains neither `proofs/Idoneal.idoneal_numbers_completeness.lean` nor `proofs/Idoneal.idoneal_numbers_completeness.R1.H1.lean`. This checks exact proof paths only, not every descendant or pending submission. The frontier lists no ready reuse proof; no adapted `OMA.solution` was proposed or checked with `oma.sh check`. Desk availability and pending submissions were not checked; no claim or submission was made.
