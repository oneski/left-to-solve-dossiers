# Ramanujan τ-function — lehmer ramanujan tau

**Left to Solve ID** `RamanujanTau.lehmer_ramanujan_tau`

Lehmer’s conjecture asks whether Ramanujan’s tau function is nonzero at every positive integer. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/RamanujanTau.lean#L70) [#978713] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/RamanujanTau.lehmer_ramanujan_tau)

## Reduction and accepted work

- `RamanujanTau.lehmer_ramanujan_tau.R1` applies [`OMA.R_RamanujanTau_lehmer_ramanujan_tau_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/RamanujanTau.lehmer_ramanujan_tau.R1.lean#L374-L390) [#978713] with dependencies `H1 → H2 → H3 → H4 → type_of% @RamanujanTau.lehmer_ramanujan_tau`.
- `RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1` applies [`OMA.R_RamanujanTau_lehmer_ramanujan_tau_R1_H4_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.lean#L38-L42) [#978685] with dependencies `H1 → H2 → OMA.R_RamanujanTau_lehmer_ramanujan_tau_R1.H4`.
- `RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1` applies [`OMA.R_RamanujanTau_lehmer_ramanujan_tau_R1_H4_R1_H2_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.lean#L37-L41) [#978682] with dependencies `H1 → H2 → OMA.R_RamanujanTau_lehmer_ramanujan_tau_R1_H4_R1.H2`.
- `RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R2` applies [`OMA.R_RamanujanTau_lehmer_ramanujan_tau_R1_H4_R1_H2_R1_H2_R2.main`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R2.lean#L124-L127) [#978679] with dependencies `H1 → H2 → OMA.R_RamanujanTau_lehmer_ramanujan_tau_R1_H4_R1_H2_R1.H2`.
- `RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R2.H2.R1` applies [`OMA.R_RamanujanTau_lehmer_ramanujan_tau_R1_H4_R1_H2_R1_H2_R2_H2_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R2.H2.R1.lean#L21-L24) [#4644019] with dependencies `H1 → H2 → OMA.R_RamanujanTau_lehmer_ramanujan_tau_R1_H4_R1_H2_R1_H2_R2.H2`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H1.lean) for solved input `RamanujanTau.lehmer_ramanujan_tau.R1.H1` [#978686] — `∀ a b : ℕ, a.Coprime b → τ (a*b) = τ a * τ b`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H2.lean) for solved input `RamanujanTau.lehmer_ramanujan_tau.R1.H2` [#978687] — `∀ p : ℕ, p.Prime → p ≠ 23 → ∀ n : ℕ, τ (p^(n+2)) = τ p * τ (p^(n+1)) - (p : ℤ)^11 * τ (p^n)`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H3.lean) for solved input `RamanujanTau.lehmer_ramanujan_tau.R1.H3` [#978688] — `∀ p : ℕ, p.Prime → τ p % 691 = (((1 + (p % 691)^11) % 691 : ℕ) : ℤ)`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H1.lean) for solved input `RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H1` [#978683] — `let w := fun m : ℕ => let t := (Nat.sqrt (24*m+1)+1)/6 if pentagonal (t : ℤ) = m ∨ pentagonal (-(t : ℤ)) = m then (-1 : ZMod 23)^t else 0 ∀ p : ℕ, p.Prime → 5527 ≤ p → p ≤ 62189 → p % 691 = 690 → (∑ j ∈ Finset.range ((p-1)/23+1), w j * w (p-1-23*j)) = 0 → τ p ≠ 0`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H1.lean) for solved input `RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H1` [#978680] — `let w := fun m : ℕ => let t := (Nat.sqrt (24*m+1)+1)/6 if pentagonal (t : ℤ) = m ∨ pentagonal (-(t : ℤ)) = m then (-1 : ZMod 23)^t else 0 ∀ p : ℕ, p.Prime → 62189 < p → p ≤ 125000 → p % 691 = 690 → (∑ j ∈ Finset.range ((p-1)/23+1), w j * w (p-1-23*j)) = 0 → τ p ≠ 0`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R2.H1.lean) for solved input `RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R2.H1` [#978673] — `∀ p : ℕ, p.Prime → p ≠ 3 → (39801600 : ℤ) ∣ 600 * τ p - (600 + 1382 * (p : ℤ)^7 - 691 * (p : ℤ)^3 - 91 * (p : ℤ)^11)`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R2.H2.R1.H1.lean) for solved input `RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R2.H2.R1.H1` [#4644017] — `∀ p : ℕ, p.Prime → 1857407 ≤ p → p % 66336 = 66335 → τ p = 0 → 557222399 ≤ p ∧ p % 79603200 = 79603199 ∧ (p % 7 = 3 ∨ p % 7 = 5 ∨ p % 7 = 6)`.

## Remaining Lean goal

`RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R2.H2.R1.H2` · [`OMA.R_RamanujanTau_lehmer_ramanujan_tau_R1_H4_R1_H2_R1_H2_R2_H2_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/RamanujanTau.lehmer_ramanujan_tau.R1.H4.R1.H2.R1.H2.R2.H2.R1.lean#L18-L19) [#4644018]

```lean
∀ p : ℕ, p.Prime → 557222399 ≤ p → p % 79603200 = 79603199 → (p % 7 = 3 ∨ p % 7 = 5 ∨ p % 7 = 6) → (τ p : ZMod 23) = 0 → τ p ≠ 0
```

## Proof lead

Use the residue restrictions to reduce the prime search to explicit progressions. Test a second congruence for tau modulo an auxiliary prime power that is incompatible with exact vanishing there. The given zero residue modulo 23 is consistent with vanishing and cannot discharge the leaf alone. [#4644018]

## Verification

2026-12-31 · Wiki index `3301b4aad2e73f38eda1e35db40dc238aaca991f`. The [frontier](https://wiki.lefttosolve.com/api/frontier/RamanujanTau.lehmer_ramanujan_tau) selects 1 open input(s). Only the declarations on this route were checked. The linked indexed declarations and brief supply the statements and statuses. No independent Lean replay or upstream main check. The proposed argument remains unverified. [#978713]
