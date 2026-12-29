# Verify a convex realization for the six-neuron 6max-3 instance

**Left to Solve ID** `neural-code-six-neurons-6max-3`

Verify a convex realization for the six-neuron 6max-3 instance. [Wiki](https://wiki.lefttosolve.com/problem/neural-code-six-neurons-6max-3) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/statements/neural-code-six-neurons-6max-3.lean#L34-L35) [#3930662]

## Reduction and accepted work

The direct proof [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/proofs/neural-code-six-neurons-6max-3.lean#L172-L175) [#3937085] has indexed type `type_of% @OMA.S_neural_code_six_neurons_6max_3.main`. A local step to inspect is [`NeuralSixThree.mem_all`](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/proofs/neural-code-six-neurons-6max-3.lean#L61-L81) [#3937077] with signature `(p : E) : (p ∈ U 0 ↔ p 1 < 0) ∧ (p ∈ U 1 ↔ 0 < p 0 ∧ p 0 < 3) ∧ (p ∈ U 2 ↔ 2 * p 0 < p 1 ∧ p 0 < 1) ∧ (p ∈ U 3 ↔ 3 < p 0) ∧ (p ∈ U 4 ↔ 0 < p 0 ∧ 0 < p 1) ∧ (p ∈ U 5 ↔ 2 < p 0 ∧ 0 < p 1)`.

## Remaining Lean goal

No open leaves remain in the indexed frontier. Indexed statement or extract [#3930662] 

```lean
IsConvexCode code
```

## Proof lead

Independent verification idea (unverified) — Use the membership lemma to split the plane at first coordinates 0, 1 and 3. Within each strip compare the second coordinate with zero and twice the first coordinate. At x = 3 both strict tests for neurons 1 and 3 fail, so check that boundary separately.

## Verification

2026-12-28 · Wiki index `8ad46a3beab31dd65a6bb4f24442e97f2b657bf8`. Checked the brief and frontier against pinned declaration records only. No source replay or Lean compilation.
