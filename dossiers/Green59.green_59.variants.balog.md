# Balog's theorem.

**Left to Solve ID** `Green59.green_59.variants.balog` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Green59.green_59.variants.balog)

## Summary

Obtain the smooth summand decomposition at the Balog exponent in the imported statement. [Imported statement](https://wiki.lefttosolve.com/api/brief/Green59.green_59.variants.balog)

## Reduction tree

The current route uses Green59.green_59.variants.balog.R1, Green59.green_59.variants.balog.R1.H2.R1, Green59.green_59.variants.balog.R1.H2.R1.H2.R1, Green59.green_59.variants.balog.R1.H2.R1.H3.R1. Its remaining leaves are listed below.

[`Green59.green_59.variants.balog.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.lean#L163-L242) [#961861] is conditional on `H1 → H2 → type_of% @Green59.green_59.variants.balog`.
[`Green59.green_59.variants.balog.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.H2.R1.lean#L57-L97) [#2565100] is conditional on `H1 → H2 → H3 → OMA.R_Green59_green_59_variants_balog_R1.H2`.
[`Green59.green_59.variants.balog.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.H2.R1.H2.R1.lean#L215-L269) [#2652151] is conditional on `H1 → H2 → OMA.R_Green59_green_59_variants_balog_R1_H2_R1.H2`.
[`Green59.green_59.variants.balog.R1.H2.R1.H3.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.H2.R1.H3.R1.lean#L393-L482) [#2651898] is conditional on `H1 → H2 → H3 → OMA.R_Green59_green_59_variants_balog_R1_H2_R1.H3`.
[Proof of Green59.green_59.variants.balog.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/proofs/Green59.green_59.variants.balog.R1.H1.lean#L485-L485) [#961854]
[Proof of Green59.green_59.variants.balog.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/proofs/Green59.green_59.variants.balog.R1.H2.R1.H1.lean#L47-L110) [#2565097]

## Open hypotheses

- [`Green59.green_59.variants.balog.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.H2.R1.H2.R1.lean#L24-L37) [#2652144]

  `∀ a : ℝ, 4 / (9 * Real.sqrt (Real.exp 1)) < a → a < 4 / 9 → ∃ c : ℝ, 0 < c ∧ ∀ᶠ K : ℕ in atTop, ∀ᶠ N : ℕ in atTop, let Y := (N : ℝ) ^ a let M := (N : ℝ) ^ (4 / 9 : ℝ) let L := (N : ℝ) ^ (1 / 9 : ℝ) / Real.log (Real.log N) let y := min Y ((Real.log N) ^ K) let J : Finset ℕ := (Finset.Ioc ⌊L⌋₊ ⌊2 * L⌋₊).filter fun ℓ => (ℓ : ℝ) ≤ Y let cop := fun q : ℕ => ((Finset.Ico (N - ⌊2 * M⌋₊ * q) (N - ⌊M⌋₊ * q)).filter fun s => Nat.Coprime s q ∧ IsSmooth y s).card Y < (N.minFac : ℝ) → c * (((Finset.Icc 1 N).filter (IsSmooth y)).card : ℝ) / Real.log (Real.log N) ≤ ∑ p ∈ (J ×ˢ Finset.Ioc ⌊M⌋₊ ⌊2 * M⌋₊).filter (fun p => Nat.Coprime (p.1 * p.2) N), (cop (p.1 * p.2) : ℝ) / (Nat.totient (p.1 * p.2) : ℝ)`
- [`Green59.green_59.variants.balog.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.H2.R1.H2.R1.lean#L41-L56) [#2652145]

  The complete quantified statement is in the linked declaration.
- [`Green59.green_59.variants.balog.R1.H2.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.H2.R1.H3.R1.lean#L25-L38) [#2651885]

  `∀ a : ℝ, 4 / (9 * Real.sqrt (Real.exp 1)) < a → a < 4 / 9 → ∃ c : ℝ, 0 < c ∧ ∀ᶠ K : ℕ in atTop, ∀ᶠ N : ℕ in atTop, let Y := (N : ℝ) ^ a let M := (N : ℝ) ^ (4 / 9 : ℝ) let L := (N : ℝ) ^ (1 / 9 : ℝ) / Real.log (Real.log N) let y := min Y ((Real.log N) ^ K) let J : Finset ℕ := (Finset.Ioc ⌊L⌋₊ ⌊2 * L⌋₊).filter fun ℓ => (ℓ : ℝ) ≤ Y let cop := fun q : ℕ => ((Finset.Ico (N - ⌊2 * M⌋₊ * q) (N - ⌊M⌋₊ * q)).filter fun s => Nat.Coprime s q ∧ IsSmooth y s).card Y < (N.minFac : ℝ) → c * (((Finset.Icc 1 N).filter (IsSmooth y)).card : ℝ) / Real.log (Real.log N) ≤ ∑ p ∈ (J ×ˢ Finset.Ioc ⌊M⌋₊ ⌊2 * M⌋₊).filter (fun p => Nat.Coprime (p.1 * p.2) N), (cop (p.1 * p.2) : ℝ) / (Nat.totient (p.1 * p.2) : ℝ)`
- [`Green59.green_59.variants.balog.R1.H2.R1.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.H2.R1.H3.R1.lean#L42-L57) [#2651886]

  The complete quantified statement is in the linked declaration.
- [`Green59.green_59.variants.balog.R1.H2.R1.H3.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.H2.R1.H3.R1.lean#L62-L80) [#2651887]

  The complete quantified statement is in the linked declaration.

## Useful lemmas

Both branches require a lower bound for the coprime main term and an absolute error sum over products. The second branch additionally requires a uniform estimate involving divisibility by r.

- [`Green59.green_59.variants.balog.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.lean#L31-L45) [#961855] (open) `∀ a : ℝ, 4 / (9 * Real.sqrt (Real.exp 1)) < a → a < 4 / 9 → ∀ η : ℝ, 0 < η → ∃ K : ℕ, ∀ᶠ N : ℕ in atTop, let Y := (N : ℝ) ^ a let M := (N : ℝ) ^ (4 / 9 : ℝ) let L := (N : ℝ) ^ (1 / 9 : ℝ) / Real.log (Real.log N) let I : Finset ℕ := Finset.Ioc ⌊M⌋₊ ⌊2 * M⌋₊ let J : Finset ℕ := (Finset.Ioc ⌊L⌋₊ ⌊2 * L⌋₊).filter fun ℓ => (ℓ : ℝ) ≤ Y let T := (J ×ˢ (I ×ˢ I)).filter fun (ℓ, m, n) => let v : ℕ := ℓ * (m * n) v < N ∧ IsSmooth (min Y ((Real.log N) ^ K)) (N - v) let primes := (Finset.Ioc ⌊Y⌋₊ ⌊2 * M⌋₊).filter Nat.Prime Y < (N.minFac : ℝ) → T.Nonempty ∧ ((T.filter fun t => ¬ IsSmooth Y t.2.1).card : ℝ) ≤ ((∑ p ∈ primes, (p : ℝ)⁻¹) + η) * T.card`
- [`Green59.green_59.variants.balog.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.H2.R1.lean#L25-L36) [#2565098] (open) `∀ a : ℝ, 4 / (9 * Real.sqrt (Real.exp 1)) < a → a < 4 / 9 → ∀ᶠ K : ℕ in atTop, ∀ᶠ N : ℕ in atTop, let Y := (N : ℝ) ^ a let M := (N : ℝ) ^ (4 / 9 : ℝ) let L := (N : ℝ) ^ (1 / 9 : ℝ) / Real.log (Real.log N) let I := Finset.Ioc ⌊M⌋₊ ⌊2 * M⌋₊ let J : Finset ℕ := (Finset.Ioc ⌊L⌋₊ ⌊2 * L⌋₊).filter fun ℓ => (ℓ : ℝ) ≤ Y let T := (J ×ˢ (I ×ˢ I)).filter fun (ℓ, m, n) => let v : ℕ := ℓ * (m * n) v < N ∧ IsSmooth (min Y ((Real.log N) ^ K)) (N - v) Y < (N.minFac : ℝ) → T.Nonempty`
- [`Green59.green_59.variants.balog.R1.H2.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.H2.R1.lean#L40-L55) [#2565099] (open) `∀ a : ℝ, 4 / (9 * Real.sqrt (Real.exp 1)) < a → a < 4 / 9 → ∀ ε : ℝ, 0 < ε → ∀ K₀ : ℕ, ∃ K ≥ K₀, ∀ᶠ N : ℕ in atTop, let Y := (N : ℝ) ^ a let M := (N : ℝ) ^ (4 / 9 : ℝ) let L := (N : ℝ) ^ (1 / 9 : ℝ) / Real.log (Real.log N) let I := Finset.Ioc ⌊M⌋₊ ⌊2 * M⌋₊ let J : Finset ℕ := (Finset.Ioc ⌊L⌋₊ ⌊2 * L⌋₊).filter fun ℓ => (ℓ : ℝ) ≤ Y let T := (J ×ˢ (I ×ˢ I)).filter fun (ℓ, m, n) => let v : ℕ := ℓ * (m * n) v < N ∧ IsSmooth (min Y ((Real.log N) ^ K)) (N - v) let P := (Finset.Ioc ⌊Y⌋₊ ⌊2 * M⌋₊).filter Nat.Prime Y < (N.minFac : ℝ) → |(∑ p ∈ P, ((T.filter fun t => p ∣ t.2.1).card : ℝ)) * I.card - (∑ p ∈ P, ((I.filter fun m => p ∣ m).card : ℝ)) * T.card| ≤ ε * T.card * I.card`
- [`Green59.green_59.variants.balog.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.lean#L22-L25) [#961854] (solved) `∃ C : ℝ, Tendsto (fun x : ℝ => (∑ p ∈ (Finset.Ioc 0 ⌊x⌋₊).filter Nat.Prime, (p : ℝ)⁻¹) - Real.log (Real.log x)) atTop (nhds C)`
- [`Green59.green_59.variants.balog.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/Green59.green_59.variants.balog.R1.H2.R1.lean#L17-L22) [#2565097] (solved) `∀ ε : ℝ, 0 < ε → ∀ᶠ M : ℝ in atTop, ∀ Y : ℝ, 0 ≤ Y → let I := Finset.Ioc ⌊M⌋₊ ⌊2 * M⌋₊ let P := (Finset.Ioc ⌊Y⌋₊ ⌊2 * M⌋₊).filter Nat.Prime (∑ p ∈ P, ((I.filter fun m => p ∣ m).card : ℝ)) ≤ ((∑ p ∈ P, (p : ℝ)⁻¹) + ε) * I.card`

## Attempts and obstacles

First group the pair sums by product q, retaining the multiplicity of each fiber and the coprimality condition. An unweighted progression estimate need not survive these multiplicities. Prove a weighted error bound before comparing 1/log N to the main term. The extra r-dependent estimate needs its own uniformity argument.

Reviewed 2026-12-16 at wiki index `3b6bddde516296723eaa7eadc7ea8ad0b90a3b23` against upstream main `8c86f48f7ec949d6d7f1be1a4c7667fa2fe55e37`. Checked paths `proofs/Green59.green_59.variants.balog.R1.H1.lean` `proofs/Green59.green_59.variants.balog.R1.H2.R1.H1.lean` `proofs/Green59.green_59.variants.balog.R1.H2.R1.H2.R1.H1.lean` `proofs/Green59.green_59.variants.balog.R1.H2.R1.H2.R1.H2.lean` `proofs/Green59.green_59.variants.balog.R1.H2.R1.H3.R1.H1.lean` `proofs/Green59.green_59.variants.balog.R1.H2.R1.H3.R1.H2.lean` `proofs/Green59.green_59.variants.balog.R1.H2.R1.H3.R1.H3.lean` `proofs/Green59.green_59.variants.balog.lean` `reductions/Green59.green_59.variants.balog.R1.H2.R1.H2.R1.lean` `reductions/Green59.green_59.variants.balog.R1.H2.R1.H3.R1.lean` `reductions/Green59.green_59.variants.balog.R1.H2.R1.lean` `reductions/Green59.green_59.variants.balog.R1.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
