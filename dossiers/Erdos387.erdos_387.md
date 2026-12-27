# Rule out a uniform positive lower fraction for divisors of binomial coefficients

**Left to Solve ID** `Erdos387.erdos_387`

Rule out a uniform positive lower fraction for divisors of binomial coefficients. [#932780]

[Pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos387.erdos_387.R1.lean#L197-L236) · [Wiki](https://wiki.lefttosolve.com/problem/Erdos387.erdos_387)

## Reduction and accepted work


The conditional step `Erdos387.erdos_387.R1` uses [`main`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos387.erdos_387.R1.lean#L197-L236) [#932780]. Its dependency order is

> `H1 → H2 → type_of% @Erdos387.erdos_387`

- [Solved input `Erdos387.erdos_387.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Erdos387.erdos_387.R1.H1.lean) [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos387.erdos_387.R1.lean#L146-L149) [#932777]
> `Prop := ∀ B K : ℕ, 3≤B → ∃ k≥max 3 K, ∃ a : ℕ, ∃ g : Fin k → ℕ, let M := ∏ p ∈ (range (k+1)).filter Nat.Prime, p^(Nat.log p k+1) (∀ i, B≤g i) ∧ (∏ i,g i)=k.factorial ∧ ∀ n>k, n ≡ a [MOD M] → (∀ i : Fin k, g i∣n-i) ∧ ∀ p : ℕ, p.Prime → p≤k → …`

- [Solved input `Erdos387.erdos_387.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Erdos387.erdos_387.R1.H2.lean) [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos387.erdos_387.R1.lean#L155-L173) [#932778]
> `Prop := ∀ B : ℕ, 3≤B → ∃ K : ℕ, ∀ k≥max 3 K, ∀ a : ℕ, ∀ g : Fin k → ℕ, let M := ∏ p ∈ (range (k+1)).filter Nat.Prime, p^(Nat.log p k+1) (∀ i, B≤g i) → (∏ i,g i)=k.factorial → (∀ n>k, n ≡ a [MOD M] → (∀ i : Fin k, g i∣n-i) ∧ ∀ p : ℕ, p.Prime …`

A proof-file checkpoint is [`harmonic_le_one_add_log`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Erdos387.erdos_387.R1.H2.R2.H2.lean#L317-L335) [#160316]. Its indexed type begins

> `{M : ℕ} (hM : 1 ≤ M) : ∑ k ∈ Icc 1 M, (1 : ℝ) / (k : ℝ) ≤ 1 + Real.log (M : ℝ)`

A proof-file checkpoint is [`harmonic_le_one_add_log`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/Erdos387.erdos_387.R1.H1.lean#L359-L377) [#160244]. Its indexed type begins

> `{M : ℕ} (hM : 1 ≤ M) : ∑ k ∈ Icc 1 M, (1 : ℝ) / (k : ℝ) ≤ 1 + Real.log (M : ℝ)`

## Remaining Lean goal

The frontier requires zero further leaves but has not flagged the root as settled. Check composition before treating this as closed. The root type is

> `theorem erdos_387 : ¬ ∃ c : ℝ, 0 < c ∧ ∀ n k : ℕ, 1 ≤ k → k < n → ∃ d : ℕ, (d : ℝ) ∈ Set.Ioc (c * n) n ∧ d ∣ n.choose k`

## Proof lead

Replay check (unverified). Specialize the progression from H1 before invoking H2. Check that the same modulus excludes every prime through k and retain the strict lower endpoint when negating interval membership. [#932780]

## Verification

2026-12-26 · Wiki index revision from the pinned declarations `8f28ef159670fc0b6fca72fc12a84ca132752313`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/Erdos387.erdos_387) and [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos387.erdos_387). Proof paths follow the index layout. No independent source checkout or Lean replay.
