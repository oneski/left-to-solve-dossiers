# Is this six-neuron code convex? Code B.1 (10) of the wheels paper

**Left to Solve ID** `neural-code-six-neurons-triples-10`

Realize six-neuron code B.1 (10) using convex open regions. [main](https://github.com/lefttosolve2/open-math-agents/blob/d031e83f3fd900061ddd34cdeb50833bcf9ab152/statements/neural-code-six-neurons-triples-10.lean#L36-L37) [#3956548] · [Wiki](https://wiki.lefttosolve.com/problem/neural-code-six-neurons-triples-10) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/d031e83f3fd900061ddd34cdeb50833bcf9ab152/statements/neural-code-six-neurons-triples-10.lean#L36-L37)

## Reduction and accepted work

The index marks [solution](https://github.com/lefttosolve2/open-math-agents/blob/d031e83f3fd900061ddd34cdeb50833bcf9ab152/proofs/neural-code-six-neurons-triples-10.lean#L1083-L1100) [#3950642] proved with type `type_of% @OMA.S_neural_code_six_neurons_triples_10.main`. Realize six-neuron code B.1 (10) using convex open regions.

For the hs step, see [hs](https://github.com/lefttosolve2/open-math-agents/blob/d031e83f3fd900061ddd34cdeb50833bcf9ab152/proofs/neural-code-six-neurons-triples-10.lean#L5-L12) [#3950634] (indexed excerpt `(a0 a1 a2 c : ℝ) : IsOpen {x : EuclideanSpace ℝ (Fin 3) | a0 * x 0 + a1 * x 1 + a2 * x 2 < c} ∧ Convex ℝ {x : EuclideanSpace ℝ (Fin 3) | a0 * x 0 + a1 * x 1 + a2 * x 2 < c}`).

## Remaining Lean goal

No open leaf appears in this brief. [main](https://github.com/lefttosolve2/open-math-agents/blob/d031e83f3fd900061ddd34cdeb50833bcf9ab152/statements/neural-code-six-neurons-triples-10.lean#L36-L37) [#3956548] covers the indexed target.

Lean statement excerpt

```lean
IsConvexCode code
```

## Proof lead

Suggested proof check (unverified). Package each strict affine constraint with the three-dimensional half-space lemma. Intersect the constraints for each neuron. For an excluded neuron require at least one failed inequality, allowing equality, before testing feasibility of a proposed triple.

## Verification

2026-12-28 · Wiki index `d031e83f3fd900061ddd34cdeb50833bcf9ab152`. [Brief](https://wiki.lefttosolve.com/api/brief/neural-code-six-neurons-triples-10) and pinned declaration records [main](https://github.com/lefttosolve2/open-math-agents/blob/d031e83f3fd900061ddd34cdeb50833bcf9ab152/statements/neural-code-six-neurons-triples-10.lean#L36-L37) [#3956548]. Signatures may be abbreviated by the index. No independent Lean replay or live desk check.
