# Characterize clearing after compression with at most two defaults by priority cuts and tied payment rates

**Left to Solve ID** `finance-compression-two-defaults`

Characterize clearing after compression with at most two defaults by priority cuts and tied payment rates. [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/finance-compression-two-defaults.lean#L54-L74) [#4101628] · [Wiki](https://wiki.lefttosolve.com/problem/finance-compression-two-defaults) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/finance-compression-two-defaults.lean#L54-L74)

## Reduction and accepted work

The index marks [solution](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/proofs/finance-compression-two-defaults.lean#L117-L184) [#4104100] proved with type `type_of% @OMA.S_finance_compression_two_defaults.main`. Characterize clearing after compression with at most two defaults by priority cuts and tied payment rates.

For the first_shortfall step, see [first_shortfall](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/proofs/finance-compression-two-defaults.lean#L47-L75) [#4104098] (indexed excerpt `(r : Fin n → Fin n) (a p : Fin n → ℝ) (hp : ∀ j, 0 ≤ p j ∧ p j ≤ a j) (hs : (∑ j, p j) < ∑ j, a j) (ho : ∀ j k, r j < r k → p j = a j ∨ p k = 0) (he : ∀ j k, r j = r k → p j * a k = p k * a j) : ∃ (c : Fin n) (q : Set.Ic`).

## Remaining Lean goal

No open leaf appears in this brief. [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/finance-compression-two-defaults.lean#L54-L74) [#4101628] covers the indexed target.

Lean statement excerpt

```lean
∀ (n : ℕ) (M : Market n), (∃ D : Finset (Fin n), D.card ≤ 2 ∧ ∃ C P : Amounts n, (∀ i j, 0 ≤ C i j ∧ C i j ≤ M.face i j) ∧ (∀ i, outflow C i = inflow C i) ∧ Clears M D (M.face - C) P) ↔ ∃ D : Finset (Fin n), D.card ≤ 2 ∧ ∃ (cut : D → Fin n) (rate : {i : D // Tied M i.val (cut i)} → Set.Icc (0 : ℝ) 1) (R Y : Amounts n), (∀ i j, 0 ≤ Y i j ∧ Y i j ≤ R i j ∧ R i j ≤ M.face i j) ∧ (∀ i, outflow R i - inflow R i = outflow M.face i - inflow M.face i) ∧ (∀ i ∉ D, gap M Y i ≤ 0 ∧ ∀ j, Y i j = 0) ∧ (∀ i : D, 0 < gap M Y i.val ∧ outflow Y i.val = (1 - (M.β i.val : ℝ)) * outflow R i.val + (M.β i.val : ℝ) * gap M Y i.val + ((M.β i.val : ℝ) - M.α i.val) * 
```

## Proof lead

Suggested proof check (unverified). For each default row isolate the first shortfall and sum the unpaid entries on both sides of the cut. When ranks are injective check that the tied subtype is empty before eliminating the rate function.

## Verification

2026-12-28 · Wiki index `2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2`. [Brief](https://wiki.lefttosolve.com/api/brief/finance-compression-two-defaults) and pinned declaration records [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/finance-compression-two-defaults.lean#L54-L74) [#4101628]. Signatures may be abbreviated by the index. No independent Lean replay or live desk check.
