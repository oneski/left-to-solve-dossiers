# Bound zeta pole orders and read monodromy multiplicities from a characteristic-polynomial identity

**Left to Solve ID** `generalized-monodromy-conjecture-ideals`

Bound zeta pole orders and read monodromy multiplicities from a characteristic-polynomial identity. [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/generalized-monodromy-conjecture-ideals.lean#L21-L36) [#4108677] · [Wiki](https://wiki.lefttosolve.com/problem/generalized-monodromy-conjecture-ideals) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/generalized-monodromy-conjecture-ideals.lean#L21-L36)

## Reduction and accepted work

The index marks [solution](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/proofs/generalized-monodromy-conjecture-ideals.lean#L133-L164) [#4104178] proved with type `type_of% @OMA.S_generalized_monodromy_conjecture_ideals.main`. Bound zeta pole orders and read monodromy multiplicities from a characteristic-polynomial identity.

For the inv_order step, see [inv_order](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/proofs/generalized-monodromy-conjecture-ideals.lean#L24-L42) [#4104173] (indexed excerpt `(m n : ℕ) (hn : 0 < n) (s : ℂ) : meromorphicOrderAt (fun t : ℂ => (m : ℂ) + (n : ℂ) * t)⁻¹ s = (↑(-(if s = -(m : ℂ) / n then (1 : ℤ) else 0)) : WithTop ℤ)`).

## Remaining Lean goal

No open leaf appears in this brief. [main](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/generalized-monodromy-conjecture-ideals.lean#L21-L36) [#4108677] covers the indexed target.

Lean statement excerpt

```lean
∀ (r : ℕ) (N ν : Fin r → ℕ) (χ : Finset (Fin r) → ℤ), (∀ j, 0 < N j) → ∀ s : ℂ, meromorphicOrderAt (topologicalZeta N ν χ) s < 0 → ∃ (J : Finset (Fin r)) (i : Fin r), χ J ≠ 0 ∧ i ∈ J ∧ s = -(ν i : ℂ) / (N i : ℂ) ∧ (↑(-((J.filter fun j => s = -(ν j : ℂ) / (N j : ℂ)).card : ℤ)) : WithTop ℤ) ≤ meromorphicOrderAt (topologicalZeta N ν χ) s ∧ ∀ (b : Fin r → ℤ) (p q : ℕ) (A : Module.End ℂ (Fin p → ℂ)) (B : Module.End ℂ (Fin q → ℂ)), A.charpoly * factorProduct N (fun j => (-b j).toNat) = B.charpoly * factorProduct N (fun j => (b j).toNat) → let z
```

## Proof lead

Suggested proof check (unverified). At a candidate pole group all indices with equal ratio before bounding the order of a sum. For the polynomial part take root multiplicities on both sides and move the positive and negative contributions into an integer difference.

## Verification

2026-12-28 · Wiki index `2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2`. Compared the current brief, frontier, cited signatures and statuses with the pinned Lean files. No Lean replay.
