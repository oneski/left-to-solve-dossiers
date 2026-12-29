# Is this six-neuron code convex? Code B.1 (5) of the wheels paper

**Left to Solve ID** `neural-code-six-neurons-triples-5`

Verify an open convex realization for the triples code B.1 (5). [Wiki](https://wiki.lefttosolve.com/problem/neural-code-six-neurons-triples-5) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/statements/neural-code-six-neurons-triples-5.lean#L35-L36) [#3956564]

## Reduction and accepted work

The direct proof [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/proofs/neural-code-six-neurons-triples-5.lean#L918-L935) [#3950890] has indexed type `type_of% @OMA.S_neural_code_six_neurons_triples_5.main`. A local step to inspect is [`OMA_H_nc.hs`](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/proofs/neural-code-six-neurons-triples-5.lean#L5-L12) [#3950820] with signature `(a0 a1 a2 c : ℝ) : IsOpen {x : EuclideanSpace ℝ (Fin 3) | a0 * x 0 + a1 * x 1 + a2 * x 2 < c} ∧ Convex ℝ {x : EuclideanSpace ℝ (Fin 3) | a0 * x 0 + a1 * x 1 + a2 * x 2 < c}`.

## Remaining Lean goal

No open leaves remain in the indexed frontier. Indexed statement or extract [#3956564] 

```lean
IsConvexCode code
```

## Proof lead

Independent verification idea (unverified) — Use the three-dimensional half-space lemma to prove openness and convexity of finite intersections. For excluded words split each failed intersection into a choice of violated facet and seek a nonnegative linear combination contradicting a strict inequality.

## Verification

2026-12-28 · Wiki index `8ad46a3beab31dd65a6bb4f24442e97f2b657bf8`. Checked the brief and frontier against pinned declaration records only. No source replay or Lean compilation.
