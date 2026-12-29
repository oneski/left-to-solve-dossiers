# 平面图的队列数上界所用的分层划分引理

**Left to Solve ID** `planar-graph-maximum-queue-number`

Lift a q-queue bag layout with layer occupancy ℓ to the stated queue bound for the original graph. [Wiki](https://wiki.lefttosolve.com/problem/planar-graph-maximum-queue-number) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/statements/planar-graph-maximum-queue-number.lean#L23-L30) [#4102206]

## Reduction and accepted work

The direct proof [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/proofs/planar-graph-maximum-queue-number.lean#L201-L237) [#4098494] has indexed type `type_of% @OMA.S_planar_graph_maximum_queue_number.main`.

## Remaining Lean goal

No open leaves remain in the indexed frontier. Indexed statement or extract [#4102206] 

```lean
∀ {V W : Type} [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W) (q ℓ : ℕ) (layer : V → ℕ) (bag : V → W), HasQueueLayout H q → (∀ a b, G.Adj a b → layer a ≤ layer b + 1) → (∀ a b, G.Adj a b → bag a = bag b ∨ H.Adj (bag a) (bag b)) → (∀ i w, Nat.card {v : V // layer v = i ∧ bag v = w} ≤ ℓ) → HasQueueLayout G (3 * ℓ * q + 3 * ℓ / 2)
```

## Proof lead

Independent verification idea (unverified) — Order by layer, bag order and within-cell rank. Separate interbag edges by equal layers or either direction across consecutive layers, then refine each queue by a rank to prevent nesting within repeated bags. Check the same-bag contribution against the floor in 3ℓ/2.

## Verification

2026-12-28 · Wiki index `8ad46a3beab31dd65a6bb4f24442e97f2b657bf8`. Checked the brief and frontier against pinned declaration records only. No source replay or Lean compilation.
