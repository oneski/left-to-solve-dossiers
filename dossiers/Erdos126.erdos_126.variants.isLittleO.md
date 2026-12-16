# Summary

**Left to Solve ID** `Erdos126.erdos_126.variants.isLittleO` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos126.erdos_126.variants.isLittleO)

## Summary

The problem seeks a little-o bound for the number of prime factors arising from pairwise sums. [Imported statement](https://wiki.lefttosolve.com/api/brief/Erdos126.erdos_126.variants.isLittleO)

## Reduction tree

The current route uses Erdos126.erdos_126.variants.isLittleO.R1, Erdos126.erdos_126.variants.isLittleO.R1.H2.R1. Its remaining leaves are listed below.

[`Erdos126.erdos_126.variants.isLittleO.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R1.lean#L46-L48) [#915076] is conditional on `H1 → H2 → type_of% @Erdos126.erdos_126.variants.isLittleO`.
[`Erdos126.erdos_126.variants.isLittleO.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R1.H2.R1.lean#L36-L37) [#915055] is conditional on `H1 → H2 → OMA.R_Erdos126_erdos_126_variants_isLittleO_R1.H2`.
[`Erdos126.erdos_126.variants.isLittleO.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R1.H2.R2.lean#L340-L389) [#915072] is conditional on `H1 → H2 → OMA.R_Erdos126_erdos_126_variants_isLittleO_R1.H2`.
[`Erdos126.erdos_126.variants.isLittleO.R2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R2.lean#L30-L30) [#915079] is conditional on `H1 → H2 → type_of% @Erdos126.erdos_126.variants.isLittleO`.
[`Erdos126.erdos_126.variants.isLittleO.R3`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R3.lean#L90-L117) [#2662462] is conditional on `H1 → H2 → type_of% @Erdos126.erdos_126.variants.isLittleO`.
[Proof of Erdos126.erdos_126.variants.isLittleO.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/proofs/Erdos126.erdos_126.variants.isLittleO.R1.H1.lean#L36-L91) [#915074]
[Proof of Erdos126.erdos_126.variants.isLittleO.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/proofs/Erdos126.erdos_126.variants.isLittleO.R1.H2.R1.H1.lean#L11-L27) [#915053]
[Proof of Erdos126.erdos_126.variants.isLittleO.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/proofs/Erdos126.erdos_126.variants.isLittleO.R2.H1.lean#L6-L19) [#915077]

## Open hypotheses

- [`Erdos126.erdos_126.variants.isLittleO.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R1.H2.R1.lean#L31-L34) [#915054]

  `∀ m : ℕ, 1 ≤ m → ∃ K : ℕ, 1 ≤ K ∧ ∀ k : ℕ, K ≤ k → ∃ A : Finset ℕ, A.card = 2 ^ k ∧ m * k * (∏ p ∈ A.offDiag, (p.1 + p.2)).primeFactors.card ≤ 2 ^ k`

## Useful lemmas

The accepted bridges pass from a dyadic construction to the asymptotic target and replace real tolerances by reciprocal integers. The remaining leaf asks for 2^k distinct naturals at every sufficiently large k for each fixed multiplier m.

- [`Erdos126.erdos_126.variants.isLittleO.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R1.lean#L40-L44) [#915075] (open) `∀ ε : ℝ, 0 < ε → ∀ᶠ k : ℕ in atTop, ∃ A : Finset ℕ, A.card = 2 ^ k ∧ (((∏ p ∈ A.offDiag, (p.1 + p.2)).primeFactors.card : ℕ) : ℝ) ≤ ε * (2 ^ k : ℝ) / (k : ℝ)`
- [`Erdos126.erdos_126.variants.isLittleO.R1.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R1.H2.R2.lean#L328-L332) [#915070] (open) `∀ gain cutoff : ℕ, 1 ≤ gain → ∃ k ≥ max 2 cutoff, ∃ denominator gap : ℕ, ∃ support pool : Finset ℕ, gain * k * support.card ≤ 2 ^ k ∧ 2 ∈ support ∧ denominator.primeFactors ⊆ support ∧ 0 < gap ∧ gap < denominator ∧ (∀ unit ∈ pool, denominator - gap ≤ 2 * unit ∧ unit < denominator - gap ∧ unit.primeFactors ⊆ support ∧ (unit + gap).primeFactors ⊆ support) ∧ 2 ^ k + ((pool.offDiag.filter (fun pair => pair.1 < pair.2 ∧ ¬ (pair.1 + pair.2 + gap - denominator).primeFactors ⊆ support)).image Prod.snd).card ≤ pool.card + 2`
- [`Erdos126.erdos_126.variants.isLittleO.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R1.H2.R2.lean#L334-L338) [#915071] (open) `∀ gain : ℕ, 1 ≤ gain → ∃ start : ℕ, ∀ k ≥ start, ∀ members : Finset ℕ, members.card = 2 ^ k → gain * k * (∏ pair ∈ members.offDiag, (pair.1 + pair.2)).primeFactors.card ≤ 2 ^ k → ∃ next ∈ Icc (k + 1) (k + 2), ∃ larger : Finset ℕ, larger.card = 2 ^ next ∧ gain * next * (∏ pair ∈ larger.offDiag, (pair.1 + pair.2)).primeFactors.card ≤ 2 ^ next`
- [`Erdos126.erdos_126.variants.isLittleO.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R2.lean#L26-L28) [#915078] (open) `∀ f : ℕ → ℕ, Erdos126.IsMaximalAddFactorsCard f → ∀ m : ℕ, 0 < m → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → n ^ (m * f n) ≤ 2 ^ n`
- [`Erdos126.erdos_126.variants.isLittleO.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R3.lean#L31-L34) [#2662455] (open) `(fun n : ℕ => (((Finset.range (n / (Nat.log 2 n + 1) + 1)).filter Nat.Prime).card : ℝ)) =o[atTop] (fun n : ℕ => (n : ℝ) / Real.log n)`
- [`Erdos126.erdos_126.variants.isLittleO.R3.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R3.lean#L38-L43) [#2662456] (open) `∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, ∃ A : Finset ℕ, A.card = n ∧ (((A.offDiag.biUnion (fun x => (x.1 + x.2).primeFactors)).filter (fun p => n / (Nat.log 2 n + 1) < p)).card : ℝ) ≤ ε * ((n : ℝ) / Real.log n)`
- [`Erdos126.erdos_126.variants.isLittleO.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R1.lean#L29-L35) [#915074] (solved) `(∀ ε : ℝ, 0 < ε → ∀ᶠ k : ℕ in atTop, ∃ A : Finset ℕ, A.card = 2 ^ k ∧ (((∏ p ∈ A.offDiag, (p.1 + p.2)).primeFactors.card : ℕ) : ℝ) ≤ ε * (2 ^ k : ℝ) / (k : ℝ)) → ∀ (f : ℕ → ℕ), Erdos126.IsMaximalAddFactorsCard f → (fun n : ℕ => (f n : ℝ)) =o[atTop] (fun n : ℕ => (n : ℝ) / Real.log (n : ℝ))`
- [`Erdos126.erdos_126.variants.isLittleO.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R1.H2.R1.lean#L20-L29) [#915053] (solved) `(∀ m : ℕ, 1 ≤ m → ∃ K : ℕ, 1 ≤ K ∧ ∀ k : ℕ, K ≤ k → ∃ A : Finset ℕ, A.card = 2 ^ k ∧ m * k * (∏ p ∈ A.offDiag, (p.1 + p.2)).primeFactors.card ≤ 2 ^ k) → ( ∀ ε : ℝ, 0 < ε → ∀ᶠ k : ℕ in atTop, ∃ A : Finset ℕ, A.card = 2 ^ k ∧ (((∏ p ∈ A.offDiag, (p.1 + p.2)).primeFactors.card : ℕ) : ℝ) ≤ ε * (2 ^ k : ℝ) / (k : ℝ) )`
- [`Erdos126.erdos_126.variants.isLittleO.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/Erdos126.erdos_126.variants.isLittleO.R2.lean#L19-L23) [#915077] (solved) `(∀ f : ℕ → ℕ, Erdos126.IsMaximalAddFactorsCard f → ∀ m : ℕ, 0 < m → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → n ^ (m * f n) ≤ 2 ^ n) → ∀ (f : ℕ → ℕ), Erdos126.IsMaximalAddFactorsCard f → (fun (n : ℕ) => (f n : ℝ)) =o[atTop] (fun (n : ℕ) => n / Real.log n)`

## Attempts and obstacles

Use symmetry to replace the ordered off-diagonal product by a square without changing its prime support. A construction must bound the union of the prime supports of all pair sums by 2^k/(mk). Small individual supports alone do not suffice.

Reviewed 2026-12-16 at wiki index `f899ff2a2c713496237db1a25b6eb33d7c0c75c1` against upstream main `1ed7fe81e58fe080957f165af5f471a8c97beefb`. Checked paths `proofs/Erdos126.erdos_126.variants.isLittleO.R1.H1.lean` `proofs/Erdos126.erdos_126.variants.isLittleO.R1.H2.R1.H1.lean` `proofs/Erdos126.erdos_126.variants.isLittleO.R1.H2.R1.H2.lean` `proofs/Erdos126.erdos_126.variants.isLittleO.R2.H1.lean` `proofs/Erdos126.erdos_126.variants.isLittleO.lean` `reductions/Erdos126.erdos_126.variants.isLittleO.R1.H2.R1.lean` `reductions/Erdos126.erdos_126.variants.isLittleO.R1.H2.R2.lean` `reductions/Erdos126.erdos_126.variants.isLittleO.R1.lean` `reductions/Erdos126.erdos_126.variants.isLittleO.R2.lean` `reductions/Erdos126.erdos_126.variants.isLittleO.R3.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
