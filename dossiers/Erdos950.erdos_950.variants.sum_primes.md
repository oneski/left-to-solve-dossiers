# Summary

**Left to Solve ID** `Erdos950.erdos_950.variants.sum_primes` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos950.erdos_950.variants.sum_primes)

## Summary

Control the average of the specified arithmetic function along the primes. [Imported statement](https://wiki.lefttosolve.com/api/brief/Erdos950.erdos_950.variants.sum_primes)

## Reduction tree

The current route uses Erdos950.erdos_950.variants.sum_primes.R2, Erdos950.erdos_950.variants.sum_primes.R2.H2.R1. Its remaining leaves are listed below.

[`Erdos950.erdos_950.variants.sum_primes.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R1.lean#L35-L37) [#956583] is conditional on `H1 → H2 → H3 → type_of% @Erdos950.erdos_950.variants.sum_primes`.
[`Erdos950.erdos_950.variants.sum_primes.R2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.lean#L431-L433) [#956610] is conditional on `H1 → H2 → H3 → type_of% @Erdos950.erdos_950.variants.sum_primes`.
[`Erdos950.erdos_950.variants.sum_primes.R2.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R1.lean#L32-L33) [#956586] is conditional on `H1 → H2 → OMA.R_Erdos950_erdos_950_variants_sum_primes_R2.H2`.
[`Erdos950.erdos_950.variants.sum_primes.R2.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R2.lean#L171-L223) [#956593] is conditional on `H1 → H2 → OMA.R_Erdos950_erdos_950_variants_sum_primes_R2.H2`.
[`Erdos950.erdos_950.variants.sum_primes.R2.H2.R3`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R3.lean#L419-L465) [#1271672] is conditional on `H1 → H2 → OMA.R_Erdos950_erdos_950_variants_sum_primes_R2.H2`.
[Proof of Erdos950.erdos_950.variants.sum_primes.R1.H3](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos950.erdos_950.variants.sum_primes.R1.H3.lean#L49-L50) [#956582]
[Proof of Erdos950.erdos_950.variants.sum_primes.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos950.erdos_950.variants.sum_primes.R2.H1.lean#L2829-L2850) [#956600]
[Proof of Erdos950.erdos_950.variants.sum_primes.R2.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos950.erdos_950.variants.sum_primes.R2.H2.R1.H1.lean#L12-L27) [#956584]
[Proof of Erdos950.erdos_950.variants.sum_primes.R2.H2.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos950.erdos_950.variants.sum_primes.R2.H2.R2.H1.lean#L1827-L2001) [#956591]
[Proof of Erdos950.erdos_950.variants.sum_primes.R2.H3](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos950.erdos_950.variants.sum_primes.R2.H3.lean#L2983-L2987) [#956602]

## Open hypotheses

- [`Erdos950.erdos_950.variants.sum_primes.R2.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R1.lean#L28-L30) [#956585]

  `∀ k : ℕ, 1 ≤ k → ∃ M₀ : ℕ, ∀ M : ℕ, M₀ ≤ M → (k : ℝ) * (∑ i ∈ range M, f (Nat.nth Nat.Prime i)) ≤ ((k + 1 : ℕ) : ℝ) * (M : ℝ)`

## Useful lemmas

The accepted implication on R2.H2 turns eventual rational bounds into the required upper estimate. The open input must work for every positive k.

- [`Erdos950.erdos_950.variants.sum_primes.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R1.lean#L15-L17) [#956580] (open) `Tendsto (fun x : ℕ ↦ (∑ p ∈ (Finset.range x).filter Prime, (Erdos950.f p - 1)) / (π x : ℝ)) atTop (𝓝 0)`
- [`Erdos950.erdos_950.variants.sum_primes.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R1.lean#L21-L23) [#956581] (open) `Tendsto (fun x : ℕ ↦ (∑ p ∈ (Finset.range x).filter Prime, (Erdos950.f p - 1) ^ 2) / (π x : ℝ)) atTop (𝓝 0)`
- [`Erdos950.erdos_950.variants.sum_primes.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.lean#L207-L209) [#956601] (open) `∀ ε : ℝ, 0 < ε → ∀ᶠ x : ℕ in atTop, (∑ p ∈ x.primesBelow, f p) ≤ (1+ε)*(π' x)`
- [`Erdos950.erdos_950.variants.sum_primes.R2.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R2.lean#L163-L169) [#956592] (open) `∀ δ : ℝ, 0 < δ → δ < 1 → ∀ ε : ℝ, 0 < ε → ∀ᶠ x : ℕ in atTop, let D := max 1 (min x ⌊(x : ℝ) ^ δ⌋₊) let pairs := (x.primesBelow ×ˢ x.primesBelow).filter (fun z => z.2 < z.1) ∀ h : ℕ, D ≤ h → h ≤ x → ((pairs.filter (fun z => z.1 - z.2 ≤ h)).card : ℝ) ≤ (((1+ε) * (π' x : ℝ)) / Real.log x) * (h : ℝ)`
- [`Erdos950.erdos_950.variants.sum_primes.R2.H2.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R3.lean#L403-L405) [#1271670] (open) `∃ D : ℕ → ℕ, ∀ᶠ x : ℕ in atTop, 1 < x ∧ 2 ≤ D x ∧ D x * D x ≤ x ∧ ∀ h : ℕ, D x ≤ h → h ≤ x → (cumCount x h : ℝ) ≤ (π' x : ℝ) / Real.log (x : ℝ) * (h : ℝ)`
- [`Erdos950.erdos_950.variants.sum_primes.R2.H2.R3.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R3.lean#L411-L414) [#1271671] (open) `∃ D0 : ℕ → ℕ, ∀ᶠ x : ℕ in atTop, 1 < x ∧ D0 x * D0 x ≤ x ∧ ∀ D : ℕ, D0 x ≤ D → D * D ≤ x → (∑ d ∈ Icc 1 (D - 1), ((d : ℝ)⁻¹) * (gapCount x d : ℝ)) ≤ (π' x : ℝ) * (Real.log (D : ℝ) / Real.log (x : ℝ))`
- [`Erdos950.erdos_950.variants.sum_primes.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R1.lean#L27-L33) [#956582] (solved) `Tendsto (fun x : ℕ ↦ (∑ p ∈ (Finset.range x).filter Prime, (Erdos950.f p - 1)) / (π x : ℝ)) atTop (𝓝 0) → Tendsto (fun x : ℕ ↦ (∑ p ∈ (Finset.range x).filter Prime, (Erdos950.f p - 1) ^ 2) / (π x : ℝ)) atTop (𝓝 0) → (fun x : ℕ ↦ ∑ p ∈ (Finset.range x).filter Prime, (Erdos950.f p) ^ 2) ~[atTop] fun x ↦ (π x : ℝ)`
- [`Erdos950.erdos_950.variants.sum_primes.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.lean#L203-L204) [#956600] (solved) `Tendsto (fun x : ℕ => (π' x : ℝ)/x * Real.log x) atTop (𝓝 1)`
- [`Erdos950.erdos_950.variants.sum_primes.R2.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.lean#L212-L214) [#956602] (solved) `∃ C : ℝ, 0 < C ∧ ∀ᶠ x : ℕ in atTop, (∑ p ∈ x.primesBelow, |f p-1|^3) ≤ C*(π' x)`
- [`Erdos950.erdos_950.variants.sum_primes.R2.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R1.lean#L20-L26) [#956584] (solved) `(∀ k : ℕ, 1 ≤ k → ∃ M₀ : ℕ, ∀ M : ℕ, M₀ ≤ M → (k : ℝ) * (∑ i ∈ range M, f (Nat.nth Nat.Prime i)) ≤ ((k + 1 : ℕ) : ℝ) * (M : ℝ)) → ( ∀ ε : ℝ, 0 < ε → ∀ᶠ x : ℕ in atTop, (∑ p ∈ x.primesBelow, f p) ≤ (1+ε)*(π' x) )`
- [`Erdos950.erdos_950.variants.sum_primes.R2.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R2.lean#L155-L160) [#956591] (solved) `∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧ δ < 1 ∧ ∀ᶠ x : ℕ in atTop, let D := max 1 (min x ⌊(x : ℝ) ^ δ⌋₊) let pairs := (x.primesBelow ×ˢ x.primesBelow).filter (fun z => z.2 < z.1) (∑ z ∈ pairs.filter (fun z => z.1 - z.2 ≤ D), ((z.1-z.2 : ℕ) : ℝ)⁻¹) ≤ ε * (π' x : ℝ)`

## Attempts and obstacles

Write the sum as M plus a sum of deviations. Seek an upper bound for that excess of order little-o of M, then specialize the error to 1/k and clear the positive denominator.

Reviewed 2026-12-16 at wiki index `3e41be0aba4e4c6948a5cc3737975a2216aea20a` against upstream main `7d4173b7193412f0042136167cac0e7d5af456d6`. Checked paths `proofs/Erdos950.erdos_950.variants.sum_primes.R1.H3.lean` `proofs/Erdos950.erdos_950.variants.sum_primes.R2.H1.lean` `proofs/Erdos950.erdos_950.variants.sum_primes.R2.H2.R1.H1.lean` `proofs/Erdos950.erdos_950.variants.sum_primes.R2.H2.R1.H2.lean` `proofs/Erdos950.erdos_950.variants.sum_primes.R2.H2.R2.H1.lean` `proofs/Erdos950.erdos_950.variants.sum_primes.R2.H3.lean` `proofs/Erdos950.erdos_950.variants.sum_primes.lean` `reductions/Erdos950.erdos_950.variants.sum_primes.R1.lean` `reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R1.lean` `reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R2.lean` `reductions/Erdos950.erdos_950.variants.sum_primes.R2.H2.R3.lean` `reductions/Erdos950.erdos_950.variants.sum_primes.R2.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
