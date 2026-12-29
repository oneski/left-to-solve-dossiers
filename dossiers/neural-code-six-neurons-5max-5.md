# Is this six-neuron code convex? Code A.1 (5) of the wheels paper

**Left to Solve ID** `neural-code-six-neurons-5max-5`

Verify convex realizability of six-neuron code A.1 (5). [Wiki](https://wiki.lefttosolve.com/problem/neural-code-six-neurons-5max-5) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/statements/neural-code-six-neurons-5max-5.lean#L34-L35) [#3956488]

## Reduction and accepted work

The direct proof [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/proofs/neural-code-six-neurons-5max-5.lean#L184-L186) [#3950048] has indexed type `type_of% @OMA.S_neural_code_six_neurons_5max_5.main`. A local step to inspect is [`NeuralFive.pt`](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/proofs/neural-code-six-neurons-5max-5.lean#L147-L162) [#3950046] with signature `(σ : Finset (Fin 6)) (x y : ℝ) (h0 : (2 < x) ↔ 0 ∈ σ) (h1 : (y < 1 ∧ x + y < 1) ↔ 1 ∈ σ) (h2 : (-1 < y ∧ x < -2) ↔ 2 ∈ σ) (h3 : (-1 < y ∧ (-1 < x + y ∧ x + y < 1)) ↔ 3 ∈ σ) (h4 : (-1 < y ∧ y < 1) ↔ 4 ∈ σ) (h5 : ((-1 < y ∧ y < 1) ∧ -1 < x + y) ↔ 5 ∈ σ) : ∃ p : E, ∀ i, p ∈ U i ↔ i …`.

## Remaining Lean goal

No open leaves remain in the indexed frontier. Indexed statement or extract [#3956488] 

```lean
IsConvexCode code
```

## Proof lead

Independent verification idea (unverified) — Use the displayed planar inequalities to exclude simultaneous membership of neurons 0 and 2 from x > 2 and x < −2. Split remaining regions along the slanted line x+y = 1 and include equality in the nonmember case before checking the word list.

## Verification

2026-12-28 · Wiki index `8ad46a3beab31dd65a6bb4f24442e97f2b657bf8`. Checked the brief and frontier against pinned declaration records only. No source replay or Lean compilation.
